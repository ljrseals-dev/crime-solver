import { useEffect, useState } from "react";
import IncidentFeed from "./components/IncidentFeed";
import MapCanvas from "./components/MapCanvas";
import UnitPanel from "./components/UnitPanel";
import AnalyticsBar from "./components/AnalyticsBar";
import Timeline from "./components/Timeline";

type Incident = {
  incident_id: string;
  code: number;
  type: string;
  status: string;
  lat: number;
  lon: number;
  label: string;
  assigned_units: string[];
};

type Unit = {
  unit_id: string;
  unit_type: string;
  sector: string;
  status: string;
  lat: number;
  lon: number;
  eta_sec: number;
  officers: string;
};

export default function App() {
  const [incidents, setIncidents] = useState<Incident[]>([]);
  const [units, setUnits] = useState<Unit[]>([]);
  const [clock, setClock] = useState("");
  const [paused, setPaused] = useState(false);

  useEffect(() => {
    const ws = new WebSocket(`ws://${window.location.hostname}:8080/ws/live`);
    ws.onmessage = (ev) => {
      const data = JSON.parse(ev.data);
      setIncidents(data.incidents || []);
      setUnits(data.units || []);
      setClock(data.sim_clock);
      setPaused(data.paused);
    };
    return () => ws.close();
  }, []);

  const call = (path: string) => fetch(`http://${window.location.hostname}:8080${path}`, { method: "POST" });

  return (
    <div className="app">
      <div className="topbar">
        <h1>MEMPHIS LAW ENFORCEMENT SIMULATION SYSTEM</h1>
        <span className="badge">SIM-OPS v4.2</span>
        <span className="badge">STATUS: {paused ? "PAUSED" : "RUNNING (1.0x Real-time)"}</span>
        <span className="badge">SIM CLOCK: {clock || "--:--:--"}</span>
        <div style={{ marginLeft: "auto", display: "flex", gap: 8 }}>
          <button onClick={() => call(paused ? "/api/sim/resume" : "/api/sim/pause")}>{paused ? "RESUME" : "PAUSE"}</button>
          <button onClick={() => call("/api/sim/inject")}>EVENT INJECTOR</button>
          <button onClick={() => call("/api/sim/reset")}>RESET</button>
        </div>
      </div>
      <div className="main">
        <IncidentFeed incidents={incidents} />
        <MapCanvas incidents={incidents} units={units} />
        <UnitPanel units={units} />
      </div>
      <div style={{ display: "grid", gridTemplateColumns: "1fr 420px" }}>
        <AnalyticsBar />
        <Timeline incidents={incidents} />
      </div>
    </div>
  );
}
