type Incident = {
  incident_id: string;
  code: number;
  type: string;
  status: string;
  label: string;
  assigned_units: string[];
};

export default function IncidentFeed({ incidents }: { incidents: Incident[] }) {
  return (
    <div className="panel">
      <h2>ACTIVE INCIDENTS (SIMULATED)</h2>
      {incidents.length === 0 && <div style={{ color: "#9fb3c8", fontSize: 12 }}>No incidents yet. Click EVENT INJECTOR.</div>}
      {incidents.map((i) => (
        <div className="incident" key={i.incident_id}>
          <div style={{ display: "flex", justifyContent: "space-between" }}>
            <strong>ID: {i.incident_id}</strong>
            <span className={`code${i.code}`}>CODE {i.code}</span>
          </div>
          <div style={{ fontSize: 13, marginTop: 4 }}>{i.type}</div>
          <div style={{ fontSize: 11, color: "#9fb3c8" }}>📍 {i.label}</div>
          <div style={{ fontSize: 11, color: "#9fb3c8" }}>STATUS: {i.status}</div>
          <div style={{ fontSize: 11, color: "#9fb3c8" }}>Units: {i.assigned_units.join(", ") || "—"}</div>
        </div>
      ))}
    </div>
  );
}
