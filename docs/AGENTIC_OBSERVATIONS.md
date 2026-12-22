# Agentic Observations

Each observation carries `agent_id`, `camera_id`, `bearing_deg`, `fov_deg`, `range_m`, `confidence`, `detections[]`, and a provenance hash. Agents are stateless; the bus handles ordering and deduplication.
