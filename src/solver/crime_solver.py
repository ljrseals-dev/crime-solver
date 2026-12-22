"""Explainable crime-hypothesis scorer."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Hypothesis:
    incident_type: str
    score: float
    rationale: str
    evidence: list[str] = field(default_factory=list)


WEIGHTS = {
    "geo": 0.40,
    "mo": 0.20,
    "temporal": 0.15,
    "cad": 0.15,
    "penalty": 0.10,
}


def score_hypotheses(
    cad_type: str,
    fix_quality: float,
    mo_match: float,
    recency: float,
    cad_alignment: float,
    calibration_penalty: float,
) -> list[Hypothesis]:
    candidates = [
        ("TRAFFIC COLLISION", 0.7),
        ("IN PROGRESS DISTURBANCE", 0.9),
        ("COMMERCIAL ALARM", 0.5),
        ("REPORTED TRESPASS / PROPERTY CRIME", 0.6),
        ("SUSPICIOUS VEHICLE", 0.4),
    ]
    results = []
    for name, prior in candidates:
        base = (
            WEIGHTS["geo"] * fix_quality
            + WEIGHTS["mo"] * mo_match * prior
            + WEIGHTS["temporal"] * recency
            + WEIGHTS["cad"] * (cad_alignment if name == cad_type else 0.3)
            - WEIGHTS["penalty"] * calibration_penalty
        )
        score = round(max(0.0, min(1.0, base)), 3)
        results.append(
            Hypothesis(
                incident_type=name,
                score=score,
                rationale=(
                    f"geo={fix_quality:.2f} mo={mo_match:.2f} recency={recency:.2f} "
                    f"cad_align={cad_alignment:.2f} cal_pen={calibration_penalty:.2f}"
                ),
                evidence=[f"prior={prior}", f"cad_type={cad_type}"],
            )
        )
    results.sort(key=lambda h: h.score, reverse=True)
    return results
