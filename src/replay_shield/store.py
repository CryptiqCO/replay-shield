"""TTL-backed replay detection."""

from __future__ import annotations

import time
from typing import Callable, Dict


class ReplayShield:
    """Tracks replay keys with monotonic timestamps for TTL eviction."""

    def __init__(self, ttl_seconds: float, *, clock: Callable[[], float] | None = None) -> None:
        if ttl_seconds <= 0:
            raise ValueError("ttl_seconds must be positive")
        self.ttl_seconds = ttl_seconds
        self._clock = clock or time.monotonic
        self._seen: Dict[str, float] = {}

    def _purge_expired(self, now: float) -> None:
        expired = [key for key, ts in self._seen.items() if now - ts > self.ttl_seconds]
        for key in expired:
            del self._seen[key]

    def is_replay(self, key: str) -> bool:
        """Return True when key was seen inside the TTL window."""
        now = self._clock()
        self._purge_expired(now)
        if key in self._seen:
            return True
        self._seen[key] = now
        return False

    def active_keys(self) -> int:
        """Return count of keys currently tracked."""
        now = self._clock()
        self._purge_expired(now)
        return len(self._seen)

