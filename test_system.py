"""
test_system.py
==============
Automated tests for the Disease Diagnosis Expert System.
Runs two test cases and prints clear pass/fail output.

Run with:
    python test_system.py
"""

from knowledge_base import DiseaseExpert, Symptom, Diagnosis


# ─────────────────────────────────────────
# HELPER
# ─────────────────────────────────────────

def run_test(test_name: str, symptoms: list[str], expected_disease: str):
    """
    Run one test case and print result.

    Args:
        test_name      : Short label for the test.
        symptoms       : List of symptom strings to feed the engine.
        expected_disease: Substring that should appear in one diagnosis.
    """
    print(f"\n{'─'*55}")
    print(f"  TEST: {test_name}")
    print(f"  Symptoms   : {', '.join(symptoms)}")
    print(f"  Expected   : {expected_disease}")

    engine = DiseaseExpert()
    engine.reset()
    for s in symptoms:
        engine.declare(Symptom(name=s))
    engine.run()

    diagnoses = [
        f["disease"]
        for f in engine.facts.values()
        if isinstance(f, Diagnosis)
    ]

    print(f"  Got        : {diagnoses}")

    passed = any(expected_disease.lower() in d.lower() for d in diagnoses)
    status = "✅ PASS" if passed else "❌ FAIL"
    print(f"  Result     : {status}")
    return passed


# ─────────────────────────────────────────
# TEST CASES
# ─────────────────────────────────────────

def main():
    print("=" * 55)
    print("  DISEASE DIAGNOSIS EXPERT SYSTEM — TEST SUITE")
    print("=" * 55)

    results = []

    # ── Test 1: Flu diagnosis ──────────────────────────────────
    results.append(run_test(
        test_name="Flu Diagnosis",
        symptoms=["fever", "body_ache", "fatigue"],
        expected_disease="Influenza",
    ))

    # ── Test 2: COVID-19 diagnosis ────────────────────────────
    results.append(run_test(
        test_name="COVID-19 Diagnosis",
        symptoms=["fever", "loss_of_smell", "dry_cough"],
        expected_disease="COVID-19",
    ))

    # ── Test 3: Multiple diseases (Flu + Cold) ────────────────
    results.append(run_test(
        test_name="Mixed Symptoms (Cold + no match)",
        symptoms=["runny_nose", "sneezing", "sore_throat"],
        expected_disease="Common Cold",
    ))

    # ── Test 4: Fallback / Unknown ────────────────────────────
    results.append(run_test(
        test_name="Unknown Symptoms (fallback)",
        symptoms=["headache"],           # Only one symptom — no rule fires
        expected_disease="Unknown",
    ))

    # ── Summary ───────────────────────────────────────────────
    passed = sum(results)
    total  = len(results)
    print(f"\n{'='*55}")
    print(f"  SUMMARY: {passed}/{total} tests passed")
    print(f"{'='*55}\n")


if __name__ == "__main__":
    main()
