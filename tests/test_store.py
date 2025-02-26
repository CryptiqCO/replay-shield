"""Tests for ReplayShield TTL semantics."""

from __future__ import annotations

import pytest

from replay_shield import ReplayShield


def test_first_seen_not_replay() -> None:
    clock = {"t": 0.0}

    def fake_clock() -> float:
        return clock["t"]

    shield = ReplayShield(10.0, clock=fake_clock)
    assert shield.is_replay("req-1") is False


def test_duplicate_inside_ttl_is_replay() -> None:
    clock = {"t": 0.0}

    def fake_clock() -> float:
        return clock["t"]

    shield = ReplayShield(10.0, clock=fake_clock)
    assert shield.is_replay("req-1") is False
    assert shield.is_replay("req-1") is True


def test_ttl_window_resets_key() -> None:
    clock = {"t": 0.0}

    def fake_clock() -> float:
        return clock["t"]

    shield = ReplayShield(5.0, clock=fake_clock)
    assert shield.is_replay("req-2") is False
    clock["t"] = 6.0
    assert shield.is_replay("req-2") is False


def test_rejects_non_positive_ttl() -> None:
    with pytest.raises(ValueError):
        ReplayShield(0.0)

def test_active_keys_counts_live_entries() -> None:
    clock = {"t": 0.0}

    def fake_clock() -> float:
        return clock["t"]

    shield = ReplayShield(10.0, clock=fake_clock)
    assert shield.active_keys() == 0
    shield.is_replay("session-a")
    assert shield.active_keys() == 1

