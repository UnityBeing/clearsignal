# ClearSignal

**Optical Urine Diagnostics with Consent-Based Partner Sharing**

> *Open-source defensive patent. TRL 2. Concept + simulation.*

---

## ⚖️ Open Patent Declaration

This repository constitutes a **defensive open-source patent disclosure** under the
[Open Invention Network (OIN)](https://openinventionnetwork.com/) principles and
the [Creative Commons CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/)
dedication for all code, documentation, and specifications herein.

**What is claimed (novel contributions):**

1. **The Ghost Signal** — a confidence-decay notification protocol for
   consent-based partner health sharing, where a *past* clear result is
   communicated at reduced confidence (50% → 25% → 0%) to reassure without
   overclaiming. A *negative* (problem) result is **never** ghosted.
   See `docs/ghost-signal.md`.

2. **The Pupil Gate** — an autonomic confirmation signal using pupil
   constriction/dilation during micturition as a sensor-quality gate,
   validating that the optical reading was captured in a valid physiological
   state. See `docs/pupil-gate.md`.

3. **The Consent Badge Protocol** — a three-state (green/yellow/red)
   partner-sharing interface where the *recipient* controls granularity,
   and the *sender* can revoke at any time. Non-judgmental language.
   No raw data shared by default. See `docs/consent-protocol.md`.

**What is NOT claimed (prior art, cited below):**
- SERS-based urine analysis (multiple groups, 2024–2026)
- iPRISM photonic chip UTI detection (Jiang et al., 2026)
- Smartphone spectrometer urinalysis (SpectraPhone, 2026)
- Raman spectroscopy for metabolic biomarkers (extensive literature)

This patent is **defensive**: if any entity sues the authors or contributors
for infringement of the claimed protocols, all OIN-member patents held by
that entity are licensed to the contributors royalty-free.

---

## 🔬 The Science (What's Real)

| Technology | Status | Key Reference |
|---|---|---|
| SERS urine analysis (metabolic, UTI, cancer) | **Published, working in labs** | *Analyst* (RSC), May 2026 — review of SERS urinalysis: renal function, UTI pathogens, AMR signatures, cancer screening. EF > 10⁸. LODs: 15 CFU/mL *E. coli*. |
| iPRISM photonic chip (UTI + AST) | **Double-blind clinical trial, 2026** | Jiang et al., *ACS Meas. Sci. Au* 6(2):454–465, 2026. 97% sensitivity, 90 min. 100% gentamicin classification in 30 min. |
| Smartphone spectrometer (SpectraPhone) | **Published, 2026** | *Sci. Rep.* 16:8517, Feb 2026. R² = 0.9913 (RBC), R² = 0.9981 (albumin). Point-of-care. |
| SERS + CNN for pathogen ID | **97.6% accuracy, 2025** | *PMC* 13010292, Oct 2025. 368 clinical isolates. CNN > RF > SVM. |
| Wash-free SERS multiplexed biomarkers | **2026** | *PubMed* 42600304, Aug 2026. Albumin, uric acid, creatinine, urea. No washing. |
| SERS + isothermal amplification (miR-21) | **2026** | *PMC* 13382247, Feb 2026. AKI detection 24–48 h earlier than traditional. |

**The gap ClearSignal addresses:** none of these systems include
(a) a consent-based partner-sharing layer, (b) a confidence-decay
"ghost signal" for reassurance, or (c) a pupil-gate quality confirmation.
The optics are real. The *protocol* is new.

---

## 🧬 What ClearSignal Does

A wearable (glasses or toilet-mounted optical head) that:

1. **Scans urine in real-time** via SERS or iPRISM (depending on hardware tier)
2. **Detects:** glucose, albumin, creatinine, pH, hydration, UTI markers,
   early metabolic/cancer biomarkers
3. **Pupil Gate:** confirms the reading was captured in a valid autonomic
   state (micturition → parasympathetic → pupil constriction)
4. **Bluetooth → phone app**
5. **Consent Badge:** partner sees green/yellow/red. No details unless
   explicitly shared. Non-judgmental.
6. **Ghost Signal:** if last scan was <30 min ago and was clear, partner
   gets a fading "last known clear" badge. 50% → 25% → 10% → 0%.
   **Never ghosts a problem result.**

## 🚫 What ClearSignal Does NOT Do

- Does **NOT** detect STDs in real-time (requires PCR or culture, 1–2 hr)
- Does **NOT** perform genetic analysis
- Does **NOT** replace a doctor
- The ghost signal is a **reassurance**, not a diagnosis
- The 50% disclaimer is in the README. Always.

---

## 👁️ The Pupil Gate (Novel)

During micturition, the parasympathetic nervous system triggers:
- Bladder detrusor contraction
- Sphincter relaxation
- **Pupil constriction** (miosis, 1–3 mm reduction)

This is a measurable, involuntary, species-consistent autonomic response.

**Use case:** the optical sensor in the glasses detects pupil size
before and after the micturition event. If constriction is detected
(≥1 mm change, sustained ≥2 s), the reading is **validated**.
If no constriction is detected, the reading is **flagged as unconfirmed**
and the partner badge shows "—" (no signal) rather than a false green.

This is a **quality gate**, not a diagnostic signal. It answers:
"Was the sensor in the right position, at the right time, in the right
physiological state?"

---

## 👻 The Ghost Signal (Novel)

```python
def ghost_confidence(minutes_since_scan: float) -> float:
    """
    The Ghost Signal.
    Not a test. A memory of a test.
    Decays. Honest. Fading.
    """
    if minutes_since_scan <= 5:
        return 0.50
    elif minutes_since_scan <= 15:
        return 0.25
    elif minutes_since_scan <= 30:
        return 0.10
    else:
        return 0.0  # Ghost is gone. Be honest.


def partner_message(confidence: float, last_result: str) -> str | None:
    """
    Ethical core: you only ghost a CLEAR.
    You never ghost a PROBLEM.
    """
    if confidence == 0.0:
        return None  # No signal. Don't bother them.
    if last_result == "clear":
        return (
            f"Last check: clear. "
            f"{int(confidence * 100)}% confidence (ghost signal). "
            f"Not a new test."
        )
    else:
        return None  # Never ghost a bad result. Real notification only.
