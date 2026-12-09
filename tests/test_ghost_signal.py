"""
ClearSignal — Ghost Signal Tests
Run: python -m pytest tests/ -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sim"))

from ghost_signal import (
    BadgeState,
    ScanResult,
    ghost_confidence,
    partner_message,
    consent_badge,
)
from datetime import datetime, timedelta


NOW = datetime(2026, 12, 9, 12, 0, 0)


# --- Ghost confidence decay ---

def test_3min_is_50():
    assert ghost_confidence(3) == 0.50

def test_10min_is_25():
    assert ghost_confidence(10) == 0.25

def test_20min_is_10():
    assert ghost_confidence(20) == 0.10

def test_45min_is_zero():
    assert ghost_confidence(45) == 0.0

def test_boundary_5min_is_50():
    assert ghost_confidence(5) == 0.50

def test_boundary_15min_is_25():
    assert ghost_confidence(15) == 0.25

def test_boundary_30min_is_10():
    assert ghost_confidence(30) == 0.10


# --- Partner message: clear results ---

def test_clear_3min_shows_real():
    s = ScanResult(timestamp=NOW - timedelta(minutes=3), state=BadgeState.GREEN)
    msg = partner_message(s, NOW)
    assert "All clear" in msg
    assert "ghost" not in msg

def test_clear_10min_shows_ghost():
    s = ScanResult(timestamp=NOW - timedelta(minutes=10), state=BadgeState.GREEN)
    msg = partner_message(s, NOW)
    assert "ghost" in msg
    assert "25%" in msg

def test_clear_45min_no_signal():
    s = ScanResult(timestamp=NOW - timedelta(minutes=45), state=BadgeState.GREEN)
    msg = partner_message(s, NOW)
    assert msg is None


# --- Partner message: flagged results NEVER ghost ---

def test_yellow_never_ghosts():
    s = ScanResult(timestamp=NOW - timedelta(minutes=10), state=BadgeState.YELLOW)
    msg = partner_message(s, NOW)
    assert "ghost" not in msg
    assert "Worth a check" in msg

def test_red_never_ghosts():
    s = ScanResult(timestamp=NOW - timedelta(minutes=10), state=BadgeState.RED)
    msg = partner_message(s, NOW)
    assert "ghost" not in msg
    assert "Talk to a doctor" in msg


# --- No scan ---

def test_no_scan_no_message():
    assert partner_message(None, NOW) is None


# --- Consent badge: granularity ---

def test_green_red_only_skips_yellow():
    s = ScanResult(timestamp=NOW - timedelta(minutes=3), state=BadgeState.YELLOW)
    badge = consent_badge(s, partner_granularity="green_red_only", now=NOW)
    assert badge["badge"] == "—"

def test_all_shows_yellow():
    s = ScanResult(timestamp=NOW - timedelta(minutes=3), state=BadgeState.YELLOW)
    badge = consent_badge(s, partner_granularity="all", now=NOW)
    assert "Worth a check" in badge["badge"]


# --- Disclaimer always present on ghost ---

def test_ghost_has_disclaimer():
    s = ScanResult(timestamp=NOW - timedelta(minutes=10), state=BadgeState.GREEN)
    badge = consent_badge(s, now=NOW)
    assert badge["disclaimer"] is not None
    assert "not a test" in badge["disclaimer"]   
