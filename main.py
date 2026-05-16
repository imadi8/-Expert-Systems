"""
main.py
=======
Entry point for the Disease Diagnosis Expert System.
Collects symptoms from the user and runs the inference engine.

Usage:
    python main.py
"""

from knowledge_base import DiseaseExpert, Symptom, Diagnosis


# ─────────────────────────────────────────
# AVAILABLE SYMPTOMS (shown to user)
# ─────────────────────────────────────────

AVAILABLE_SYMPTOMS = [
    "fever",
    "body_ache",
    "fatigue",
    "runny_nose",
    "sneezing",
    "sore_throat",
    "loss_of_smell",
    "dry_cough",
    "itchy_eyes",
    "headache",
    "nausea",
    "light_sensitivity",
    "dizziness",
    "blurred_vision",
    "excessive_thirst",
    "frequent_urination",
    "shortness_of_breath",
    "wheezing",
    "chest_tightness",
]


# ─────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────

def display_symptoms():
    """Print all available symptoms with index numbers."""
    print("\n" + "="*50)
    print("  DISEASE DIAGNOSIS EXPERT SYSTEM")
    print("="*50)
    print("\nAvailable symptoms:")
    for i, s in enumerate(AVAILABLE_SYMPTOMS, 1):
        print(f"  [{i:2}] {s.replace('_', ' ').title()}")


def get_user_symptoms():
    """
    Interactively collect symptoms from the user.
    Returns a list of symptom name strings.
    """
    display_symptoms()
    print("\nEnter symptom numbers separated by commas (e.g. 1,3,5):")
    raw = input(">>> ").strip()

    selected = []
    for part in raw.split(","):
        part = part.strip()
        if part.isdigit():
            idx = int(part) - 1
            if 0 <= idx < len(AVAILABLE_SYMPTOMS):
                selected.append(AVAILABLE_SYMPTOMS[idx])
            else:
                print(f"  [!] Index {part} out of range — skipped.")
    return selected


def run_diagnosis(symptom_names: list[str]) -> list[dict]:
    """
    Run the expert system engine with the given symptoms.

    Args:
        symptom_names: list of symptom identifier strings.

    Returns:
        List of dicts with 'disease' and 'advice' keys.
    """
    engine = DiseaseExpert()
    engine.reset()

    # Declare each symptom as a Fact
    for name in symptom_names:
        engine.declare(Symptom(name=name))

    # Fire all applicable rules
    engine.run()

    # Collect results
    results = []
    for fact in engine.facts.values():
        if isinstance(fact, Diagnosis):
            results.append({
                "disease": fact["disease"],
                "advice":  fact["advice"],
            })
    return results


def print_results(results: list[dict], symptoms: list[str]):
    """Display the diagnosis results in a readable format."""
    print("\n" + "="*50)
    print("  DIAGNOSIS RESULTS")
    print("="*50)
    print(f"\nSymptoms entered: {', '.join(s.replace('_',' ') for s in symptoms)}")
    print(f"\nDiagnoses found: {len(results)}\n")

    for i, r in enumerate(results, 1):
        print(f"  Diagnosis #{i}: {r['disease']}")
        print(f"  Advice      : {r['advice']}")
        print()


# ─────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────

def main():
    while True:
        symptoms = get_user_symptoms()

        if not symptoms:
            print("[!] No valid symptoms entered. Please try again.")
            continue

        results = run_diagnosis(symptoms)
        print_results(results, symptoms)

        again = input("Run another diagnosis? (y/n): ").strip().lower()
        if again != "y":
            print("\nGoodbye! Stay healthy.")
            break


if __name__ == "__main__":
    main()
