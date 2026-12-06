"""
ClearSignal — Pupil Gate
Autonomic confirmation signal.
Quality gate, not diagnostic.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class GateState(Enum):
    VALIDATED = "validated"
    UNCONFIRMED = "unconfirmed"
    NO_DATA = "no_data"


@dataclass
class PupilReading:
    before_mm: float  # Pupil diameter before micturition
    after_mm: float   # Pupil diameter after micturition
    duration_s: float # How long the constriction lasted


def pupil_gate(reading: Optional[PupilReading]) -> GateState:
    """
    The Pupil Gate.
    
    Validated if:
      - Pupil constriction >= 1 mm
      - Sustained >= 2 seconds
    
    This is a quality gate. It says: "the reading was captured
    in a valid physiological state." It does NOT diagnose anything.
    """
    if reading is None:
        return GateState.NO_DATA

    constriction = reading.before_mm - reading.after_mm

    if constriction >= 1.0 and reading.duration_s >= 2.0:
        return GateState.VALIDATED
    else:
        return GateState.UNCONFIRMED


def gate_message(state: GateState) -> str:
    if state == GateState.VALIDATED:
        return "Reading validated. Autonomic state confirmed."
    elif state == GateState.UNCONFIRMED:
        return "Reading unconfirmed. No autonomic signal detected. Badge: —"
    else:
        return "No data. Badge: —"


# --- Demo ---
if __name__ == "__main__":
    # Valid: 5mm before, 3.5mm after, 3s duration
    r1 = PupilReading(before_mm=5.0, after_mm=3.5, duration_s=3.0)
    print("Valid:", gate_message(pupil_gate(r1)))

    # Invalid: 5mm before, 4.5mm after (only 0.5mm)
    r2 = PupilReading(before_mm=5.0, after_mm=4.5, duration_s=3.0)
    print("Weak:", gate_message(pupil_gate(r2)))

    # No data
    print("None:", gate_message(pupil_gate(None)))   
