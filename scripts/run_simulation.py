"""Run deterministic rush-hour simulation."""
from __future__ import annotations

import argparse
import json

from src.simulation.scenario_engine import ScenarioEngine


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--scenario", default="rush-hour")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--steps", type=int, default=8)
    args = p.parse_args()
    eng = ScenarioEngine(args.seed)
    for _ in range(args.steps):
        eng.inject()
    print(json.dumps([i.__dict__ for i in eng.incidents], indent=2, default=str))


if __name__ == "__main__":
    main()
