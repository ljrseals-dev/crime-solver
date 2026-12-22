"""Human-readable explanation builder."""
from __future__ import annotations

from src.solver.crime_solver import Hypothesis


def explain(top: Hypothesis, fix_quality: float, sources: list[str]) -> str:
    return (
        f"Top hypothesis: {top.incident_type} (score={top.score:.2f}). "
        f"Geo quality={fix_quality:.2f}; fused sources={len(sources)}. "
        f"Rationale: {top.rationale}."
    )
