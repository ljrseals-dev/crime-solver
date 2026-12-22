# Security & Privacy

- Faces and license plates are redacted by default (`config/sensor_calibration.yaml`).
- PII retention is 0 days by default.
- Logs contain IDs only, never raw media.
- Role-based access stubs are in `src/api/main.py` for future auth integration.
- Use the deterministic simulator until lawful data-sharing agreements and privacy review are complete.
