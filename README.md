# Memphis Crime Triangulation & Agentic Observation Dashboard

A city-wide camera and sensor aggregation, triangulation, crime-hypothesis scoring, and live dispatch simulation platform calibrated for a pre-pandemic Memphis metropolitan area (~8,000,000 population parameter).

## Features
- Agentic observation bus (visual, acoustic, CAD/911)
- Multi-view bearing triangulation + acoustic TDOA + Bayesian fusion
- Explainable crime solver with MO/pattern clustering
- Live metro dispatch dashboard (incidents, patrol units, sector map, analytics)
- Deterministic rush-hour simulation
- Hash-chained provenance ledger + six-panel report exporter
- Privacy-first defaults (redaction, no PII logs)

## Quickstart
```bash
git clone https://github.com/ljrseals-dev/memphis-crime-triangulation-dashboard
cd memphis-crime-triangulation-dashboard
cp .env.example .env
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
python scripts/seed_memphis_cameras.py --nodes 12480
python scripts/run_simulation.py --scenario rush-hour --seed 42
uvicorn src.api.main:app --reload --port 8080
cd dashboard && npm i && npm run dev
```

## Tests

```bash
pytest -q
```

## Population Note

The ~8M pre-pandemic Memphis figure is a simulation parameter, not a live census claim.

## Privacy

Faces/plates are redacted by default; no PII is written to logs. See docs/SECURITY_PRIVACY.md.
