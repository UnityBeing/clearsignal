"""
ClearSignal — Ghost Signal
The confidence-decay notification protocol.
Not a test. A memory of a test.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional
from datetime import datetime, timedelta


class BadgeState(Enum):
    GREEN = "green"
    YELLOW = "yellow"
    RED = "red"
    GHOST = "ghost"
    NO_SIGNAL = "no_signal"


@dataclass
class ScanResult:
    timestamp: datetime
    state: BadgeState  # GREEN, YELLOW, or RED (from a real scan)
    details: Optional[str] = None  # Never shared with partner by default


def ghost_confidence(minutes_since_scan: float) -> float:
    """
    The Ghost Signal decay.
    50% → 25% → 10% → 0%.
    """
    if minutes_since_scan <= 5:
        return 0.50
    elif minutes_since_scan <= 15:
        return 0.25
    elif minutes_since_scan <= 30:
        return 0.10
    else:
        return 0.0


def partner_message(
    last_scan: Optional[ScanResult],
    now: Optional[datetime] = None,
) -> Optional[str]:
    """
    What the partner sees.
    
    Ethical core:
    - You only ghost a CLEAR (GREEN).
    - You never ghost a PROBLEM (YELLOW/RED).
    - A bad result gets a real notification, not a ghost.
    """
    now = now or datetime.now()

    if last_scan is None:
        return None  # No signal. "—"

    minutes = (now - last_scan.timestamp).total_seconds() / 60

    # Real scan within the last 5 minutes: show the real state
    if minutes <= 5:
        if last_scan.state == BadgeState.GREEN:
            return f"All clear. Last check: {last_scan.timestamp.strftime('%H:%M')}."
        elif last_scan.state == BadgeState.YELLOW:
            return "Worth a check. No details shared."
        elif last_scan.state == BadgeState.RED:
            return "Talk to a doctor. I'm here."
        return None

    # Ghost signal: only for GREEN, and only if >5 min ago
    if last_scan.state == BadgeState.GREEN:
        confidence = ghost_confidence(minutes)
        if confidence > 0:
            return (
                f"Last check: clear. "
                f"{int(confidence * 100)}% confidence (ghost signal). "
                f"Not a new test."
            )
        return None  # Ghost is gone. Be honest.

    # YELLOW or RED older than 5 min: show the real state (not a ghost)
    if last_scan.state == BadgeState.YELLOW:
        return "Worth a check. No details shared."
    elif last_scan.state == BadgeState.RED:
        return "Talk to a doctor. I'm here."

    return None


def consent_badge(
    last_scan: Optional[ScanResult],
    partner_granularity: str = "all",  # "all", "green_red_only"
    now: Optional[datetime] = None,
) -> dict:
    """
    The full badge response sent to the partner's device.
    
    partner_granularity:
      - "all": partner sees green, yellow, red, ghost
      - "green_red_only": partner skips yellow (sees green, red, ghost, or "—")
    """
    now = now or datetime.now()
    message = partner_message(last_scan, now)

    if partner_granularity == "green_red_only":
        if message and "Worth a check" in message:
            message = None  # Skip yellow

    return {
        "badge": message or "—",
        "raw_data": None,  # Never. Ever.
        "disclaimer": (
            "The Ghost Signal is not a test. It is a memory of a past test, "
            "communicated at reduced confidence. Be gentle with the number."
        ) if (message and "ghost" in message.lower()) else None,
        "timestamp": now.isoformat(),
    }


# --- Demo ---
if __name__ == "__main__":
    now = datetime(2026, 12, 6, 14, 0, 0)

    # Scenario 1: Clear scan 3 min ago
    s1 = ScanResult(timestamp=now - timedelta(minutes=3), state=BadgeState.GREEN)
    print("3 min ago (clear):", partner_message(s1, now))

    # Scenario 2: Clear scan 10 min ago (ghost)
    s2 = ScanResult(timestamp=now - timedelta(minutes=10), state=BadgeState.GREEN)
    print("10 min ago (clear):", partner_message(s2, now))

    # Scenario 3: Clear scan 20 min ago (ghost, fading)
    s3 = ScanResult(timestamp=now - timedelta(minutes=20), state=BadgeState.GREEN)
    print("20 min ago (clear):", partner_message(s3, now))

    # Scenario 4: Clear scan 45 min ago (ghost gone)
    s4 = ScanResult(timestamp=now - timedelta(minutes=45), state=BadgeState.GREEN)
    print("45 min ago (clear):", partner_message(s4, now))

    # Scenario 5: Yellow scan 3 min ago (real, not ghost)
    s5 = ScanResult(timestamp=now - timedelta(minutes=3), state=BadgeState.YELLOW)
    print("3 min ago (yellow):", partner_message(s5, now))

    # Scenario 6: Red scan 3 min ago (real, not ghost)
    s6 = ScanResult(timestamp=now - timedelta(minutes=3), state=BadgeState.RED)
    print("3 min ago (red):", partner_message(s6, now))

    # Scenario 7: No scan
    print("No scan:", partner_message(None, now))   
