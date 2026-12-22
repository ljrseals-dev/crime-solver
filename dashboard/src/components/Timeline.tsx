type Incident = { incident_id: string; type: string; status: string; created_utc: string };

export default function Timeline({ incidents }: { incidents: Incident[] }) {
  return (
    <div className="panel" style={{ maxHeight: 120 }}>
      <h2>SIMULATION EVENT TIMELINE</h2>
      {incidents.slice(-6).reverse().map((i) => (
        <div key={i.incident_id} style={{ fontSize: 11, color: "#9fb3c8", marginBottom: 4 }}>
          <span style={{ color: "#38bdf8" }}>[{i.created_utc?.slice(11, 19) || "--:--:--"}]</span> {i.incident_id} — {i.type} ({i.status})
        </div>
      ))}
    </div>
  );
}
