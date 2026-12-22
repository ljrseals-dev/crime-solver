type Unit = { unit_id: string; unit_type: string; sector: string; status: string; officers: string; eta_sec: number };

export default function UnitPanel({ units }: { units: Unit[] }) {
  return (
    <div className="panel units">
      <h2>SIMULATED PATROL UNITS</h2>
      {units.map((u) => (
        <div className="unit" key={u.unit_id}>
          <div>
            <div style={{ fontWeight: 700, color: "#38bdf8" }}>{u.unit_id}</div>
            <div style={{ color: "#9fb3c8", fontSize: 11 }}>{u.unit_type} • {u.sector}</div>
            <div style={{ color: "#9fb3c8", fontSize: 11 }}>{u.officers}</div>
          </div>
          <div style={{ textAlign: "right" }}>
            <div style={{ fontSize: 11 }}>{u.status}</div>
            {u.eta_sec > 0 && <div style={{ fontSize: 10, color: "#f59e0b" }}>ETA {Math.round(u.eta_sec)}s</div>}
          </div>
        </div>
      ))}
    </div>
  );
}
