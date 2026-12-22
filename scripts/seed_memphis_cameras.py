"""Seed deterministic camera registry across sectors."""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path


def seed(nodes: int, sectors: int = 64, precincts: int = 14, seed_val: int = 42) -> list[dict]:
    rng = random.Random(seed_val)
    out = []
    for i in range(nodes):
        sector_id = (i % sectors) + 1
        precinct_id = (sector_id % precincts) + 1
        lat = 35.1495 + rng.uniform(-0.06, 0.06)
        lon = -90.0490 + rng.uniform(-0.08, 0.08)
        out.append({
            "camera_id": f"MEM-SEC-{sector_id:02d}-C{i:05d}",
            "sector": f"Sector {sector_id}",
            "precinct": f"Precinct {precinct_id}",
            "lat": round(lat, 6),
            "lon": round(lon, 6),
            "heading_deg": round(rng.uniform(0, 360), 1),
            "fov_deg": 58.0,
            "range_m": 420.0,
            "online": True,
            "calibration_status": "OK",
        })
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--nodes", type=int, default=12480)
    p.add_argument("--out", type=str, default="config/camera_registry.json")
    args = p.parse_args()
    data = seed(args.nodes)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"seeded {len(data)} cameras -> {args.out}")


if __name__ == "__main__":
    main()
