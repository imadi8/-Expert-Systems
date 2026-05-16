"""
knowledge_base.py
=================
Disease Diagnosis Expert System using experta (backward-chaining style).
Domain: Medical symptom → disease diagnosis.

Team: [Your Name]
"""

from experta import *


# ─────────────────────────────────────────
# FACTS
# ─────────────────────────────────────────

class Symptom(Fact):
    """Represents a symptom reported by the patient."""
    pass


class Diagnosis(Fact):
    """Represents a concluded diagnosis."""
    pass


# ─────────────────────────────────────────
# EXPERT SYSTEM ENGINE
# ─────────────────────────────────────────

class DiseaseExpert(KnowledgeEngine):
    """
    A rule-based expert system that diagnoses diseases
    based on patient-reported symptoms.

    Rules follow a forward-chaining execution model (experta),
    but are designed to mimic backward-chaining logic by
    checking combinations of symptoms to confirm a hypothesis.
    """

    # ── Rule 1: Flu ────────────────────────────────────────────
    @Rule(
        Symptom(name="fever"),
        Symptom(name="body_ache"),
        Symptom(name="fatigue"),
    )
    def diagnose_flu(self):
        """Flu: fever + body ache + fatigue."""
        self.declare(Diagnosis(disease="Influenza (Flu)",
                               advice="Rest, stay hydrated, take antipyretics."))

    # ── Rule 2: Common Cold ────────────────────────────────────
    @Rule(
        Symptom(name="runny_nose"),
        Symptom(name="sneezing"),
        Symptom(name="sore_throat"),
    )
    def diagnose_cold(self):
        """Common Cold: runny nose + sneezing + sore throat."""
        self.declare(Diagnosis(disease="Common Cold",
                               advice="Rest, drink warm fluids, use decongestants."))

    # ── Rule 3: COVID-19 ───────────────────────────────────────
    @Rule(
        Symptom(name="fever"),
        Symptom(name="loss_of_smell"),
        Symptom(name="dry_cough"),
    )
    def diagnose_covid(self):
        """COVID-19: fever + loss of smell + dry cough."""
        self.declare(Diagnosis(disease="COVID-19",
                               advice="Isolate, consult a doctor, get tested."))

    # ── Rule 4: Allergies ──────────────────────────────────────
    @Rule(
        Symptom(name="sneezing"),
        Symptom(name="itchy_eyes"),
        Symptom(name="runny_nose"),
    )
    def diagnose_allergy(self):
        """Allergic Rhinitis: sneezing + itchy eyes + runny nose."""
        self.declare(Diagnosis(disease="Allergic Rhinitis",
                               advice="Avoid allergens, take antihistamines."))

    # ── Rule 5: Migraine ───────────────────────────────────────
    @Rule(
        Symptom(name="headache"),
        Symptom(name="nausea"),
        Symptom(name="light_sensitivity"),
    )
    def diagnose_migraine(self):
        """Migraine: headache + nausea + light sensitivity."""
        self.declare(Diagnosis(disease="Migraine",
                               advice="Rest in a dark room, take prescribed pain relievers."))

    # ── Rule 6: Hypertension ───────────────────────────────────
    @Rule(
        Symptom(name="headache"),
        Symptom(name="dizziness"),
        Symptom(name="blurred_vision"),
    )
    def diagnose_hypertension(self):
        """Hypertension: headache + dizziness + blurred vision."""
        self.declare(Diagnosis(disease="Hypertension (High Blood Pressure)",
                               advice="Reduce salt, exercise, consult a cardiologist."))

    # ── Rule 7: Diabetes ───────────────────────────────────────
    @Rule(
        Symptom(name="excessive_thirst"),
        Symptom(name="frequent_urination"),
        Symptom(name="fatigue"),
    )
    def diagnose_diabetes(self):
        """Diabetes: excessive thirst + frequent urination + fatigue."""
        self.declare(Diagnosis(disease="Diabetes Mellitus",
                               advice="Check blood sugar, follow a low-sugar diet, see a doctor."))

    # ── Rule 8: Asthma ─────────────────────────────────────────
    @Rule(
        Symptom(name="shortness_of_breath"),
        Symptom(name="wheezing"),
        Symptom(name="chest_tightness"),
    )
    def diagnose_asthma(self):
        """Asthma: shortness of breath + wheezing + chest tightness."""
        self.declare(Diagnosis(disease="Asthma",
                               advice="Use inhaler, avoid triggers, consult a pulmonologist."))

    # ── Fallback: Unknown ──────────────────────────────────────
    @Rule(NOT(Diagnosis()))
    def no_diagnosis(self):
        """If no rule matched, suggest seeing a doctor."""
        self.declare(Diagnosis(disease="Unknown / Inconclusive",
                               advice="Symptoms do not match known patterns. Please consult a physician."))
