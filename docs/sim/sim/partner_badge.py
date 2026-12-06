"""
ClearSignal — Partner Badge UX
The state machine. What the partner's phone shows.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional
from datetime import datetime


class PartnerView(Enum):
    GREEN = "🟢"
    YELLOW = "🟡"
    RED = "🔴"
    GHOST = "👻"
    NO_SIGNAL = "⬜"


@dataclass
class BadgeDisplay:
    icon: str
    message: str
    disclaimer: Optional[str] = None


def render_badge(state: PartnerView, confidence: float = 0.0,
                 last_time: Optional[str] = None) -> BadgeDisplay:
    """Render the badge as the partner sees it."""

    if state == PartnerView.GREEN:
        return BadgeDisplay(
            icon="🟢",
            message=f"All clear. Last check: {last_time or 'recent'}."
        )

    elif state == PartnerView.YELLOW:
        return BadgeDisplay(
            icon="🟡",
            message="Worth a check. No details shared."
        )

    elif state == PartnerView.RED:
        return BadgeDisplay(
            icon="🔴",
            message="Talk to a doctor. I'm here."
        )

    elif state == PartnerView.GHOST:
        return BadgeDisplay(
            icon="👻",
            message=f"Last check: clear. {int(confidence*100)}% confidence (ghost signal). Not a new test.",
            disclaimer="The Ghost Signal is not a test. Be gentle with the number."
        )

    else:  # NO_SIGNAL
        return BadgeDisplay(
            icon="⬜",
            message="—"
        )


# --- Demo ---
if __name__ == "__main__":
    print(render_badge(PartnerView.GREEN, last_time="13:45"))
    print(render_badge(PartnerView.YELLOW))
    print(render_badge(PartnerView.RED))
    print(render_badge(PartnerView.GHOST, confidence=0.50))
    print(render_badge(PartnerView.GHOST, confidence=0.25))
    print(render_badge(PartnerView.NO_SIGNAL))   
