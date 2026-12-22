type Incident = { incident_id: string; code: number; lat: number; lon: number; label: string; type: string };
type Unit = { unit_id: string; lat: number; lon: number; status: string };

const W = 800;
const H = 560;
const LAT_MIN = 35.09;
const LAT_MAX = 35.21;
const LON_MIN = -90.14;
const LON_MAX = -89.96;

function project(lat: number, lon: number) {
  const x = ((lon - LON_MIN) / (LON_MAX - LON_MIN)) * W;
  const y = H - ((lat - LAT_MIN) / (LAT_MAX - LAT_MIN)) * H;
  return { x, y };
}

export default function MapCanvas({ incidents, units }: { incidents: Incident[]; units: Unit[] }) {
  return (
    <div className="map">
      <svg viewBox={`0 0 ${W} ${H}`}>
        <defs>
          <radialGradient id="heat" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor="#ef4444" stopOpacity="0.55" />
            <stop offset="100%" stopColor="#ef4444" stopOpacity="0" />
          </radialGradient>
        </defs>
        {[...Array(9)].map((_, i) => (
          <line key={`h${i}`} x1={0} x2={W} y1={(H / 8) * i} y2={(H / 8) * i} stroke="#1b2a44" strokeWidth={1} />
        ))}
        {[...Array(13)].map((_, i) => (
          <line key={`v${i}`} x1={(W / 12) * i} x2={(W / 12) * i} y1={0} y2={H} stroke="#1b2a44" strokeWidth={1} />
        ))}
        {incidents.map((inc) => {
          const { x, y } = project(inc.lat, inc.lon);
          const color = inc.code === 3 ? "#ef4444" : inc.code === 2 ? "#f59e0b" : "#38bdf8";
          return (
            <g key={inc.incident_id}>
              <circle cx={x} cy={y} r={46} fill="url(#heat)" />
              <circle cx={x} cy={y} r={8} fill={color} stroke="#0b1220" strokeWidth={2} />
              <text x={x + 12} y={y - 6} fill="#e2e8f0" fontSize={11} fontWeight={700}>{inc.incident_id}</text>
              <text x={x + 12} y={y + 8} fill="#9fb3c8" fontSize={9}>{inc.type}</text>
            </g>
          );
        })}
        {units.map((u) => {
          const { x, y } = project(u.lat, u.lon);
          return (
            <g key={u.unit_id}>
              <rect x={x - 7} y={y - 7} width={14} height={14} rx={3} fill="#38bdf8" stroke="#0b1220" strokeWidth={2} />
              <text x={x + 10} y={y + 4} fill="#38bdf8" fontSize={10} fontWeight={700}>{u.unit_id}</text>
            </g>
          );
        })}
      </svg>
      <div style={{ position: "absolute", top: 10, left: 12, fontSize: 11, color: "#9fb3c8", letterSpacing: 1 }}>
        METRO DISTRICT — SECTOR 4 & 5
      </div>
    </div>
  );
}
