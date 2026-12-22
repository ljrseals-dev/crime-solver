# Architecture

```
Camera/Sensor Adapters ──▶ Agent Observation Bus ──▶ Triangulation (Geo + TDOA) ──▶ Sensor Fusion
CAD/911 Bridge ─────────▶ Scenario Engine ─────────▶ Crime Solver ────────────────▶ Provenance Ledger
Patrol Fleet Sim ───────▶ FastAPI REST + WS ───────▶ React Dashboard
```

- **Ingest** normalizes heterogeneous camera/acoustic/CAD events into `ObservationEvent`.
- **Triangulation** produces `GeoFix` with CEP and confidence ellipse.
- **Fusion** covariance-weights multiple fixes.
- **Solver** ranks incident hypotheses with explainable scores.
- **Simulation** drives patrol movement, ETA, and dispatch policy.
- **API/WS** exposes state to the dashboard at 1 Hz.
- **Ledger** hash-chains every inference for audit.
