"""In-memory pub/sub bus for agentic observations."""
from __future__ import annotations

from collections import deque
from typing import Callable
from src.ingest.camera_feed_aggregator import ObservationEvent


class ObservationBus:
    def __init__(self, maxlen: int = 10000):
        self._buffer: deque[ObservationEvent] = deque(maxlen=maxlen)
        self._subscribers: list[Callable[[ObservationEvent], None]] = []

    def publish(self, event: ObservationEvent) -> None:
        self._buffer.append(event)
        for fn in self._subscribers:
            fn(event)

    def subscribe(self, fn: Callable[[ObservationEvent], None]) -> None:
        self._subscribers.append(fn)

    def recent(self, n: int = 100) -> list[ObservationEvent]:
        return list(self._buffer)[-n:]
