"""Camera feed aggregator with deterministic simulator fallback."""
from __future__ import annotations

import math
import random
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CameraNode:
    camera_id: str
    sector: str
    precinct: str
    lat: float
    lon: float
    heading_deg: float
    fov_deg: float = 58.0
    range_m: float = 420.0
    online: bool = True
    calibration_status: str = "OK"


@dataclass
class ObservationEvent:
    observation_id: str
    agent_id: str
    camera_id: str
    sector: str
    precinct: str
    timestamp_utc: str
    lat: float
    lon: float
    bearing_deg: float
    fov_deg: float
    range_m: float
    confidence: float
    detections: list[dict[str, Any]] = field(default_factory=list)
    calibration_version: str = "2026.11.3"
    provenance: dict[str, Any] = field(default_factory=dict)


class CameraRegistry:
    def __init__(self, nodes: list[CameraNode]):
        self._nodes = {n.camera_id: n for n in nodes}

    @property
    def all(self) -> list[CameraNode]:
        return list(self._nodes.values())

    def get(self, camera_id: str) -> CameraNode | None:
        return self._nodes.get(camera_id)

    def in_sector(self, sector: str) -> list[CameraNode]:
        return [n for n in self._nodes.values() if n.sector == sector]


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class CameraFeedAggregator:
    """Aggregates live or simulated camera observations."""

    def __init__(self, registry: CameraRegistry, seed: int = 42):
        self.registry = registry
        self.rng = random.Random(seed)
        self._seq = 0

    def next_observation_id(self) -> str:
        self._seq += 1
        return f"obs_{self._seq:08d}"

    def simulate_observation(self, camera: CameraNode, detections: list[dict[str, Any]] | None = None) -> ObservationEvent:
        self._seq += 1
        bearing = (camera.heading_deg + self.rng.uniform(-camera.fov_deg / 2, camera.fov_deg / 2)) % 360
        return ObservationEvent(
            observation_id=f"obs_{self._seq:08d}",
            agent_id=f"cam-agent-{camera.camera_id[-4:]}",
            camera_id=camera.camera_id,
            sector=camera.sector,
            precinct=camera.precinct,
            timestamp_utc=_utc_now(),
            lat=camera.lat,
            lon=camera.lon,
            bearing_deg=round(bearing, 2),
            fov_deg=camera.fov_deg,
            range_m=camera.range_m,
            confidence=round(self.rng.uniform(0.75, 0.98), 3),
            detections=detections or [],
            provenance={"source": "SIM", "model": "yolo-agent-v4"},
        )
