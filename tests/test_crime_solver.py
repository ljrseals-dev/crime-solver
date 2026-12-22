from src.solver.crime_solver import score_hypotheses


def test_solver_ranks_cad_type_high():
    results = score_hypotheses("IN PROGRESS DISTURBANCE", 0.93, 0.8, 0.9, 0.95, 0.1)
    assert results[0].incident_type == "IN PROGRESS DISTURBANCE"
    assert 0.0 <= results[0].score <= 1.0
