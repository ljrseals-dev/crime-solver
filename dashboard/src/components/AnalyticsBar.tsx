import { useEffect, useState } from "react";

export default function AnalyticsBar() {
  const [data, setData] = useState<any>(null);
  useEffect(() => {
    const tick = () => fetch(`http://${window.location.hostname}:8080/api/analytics`).then((r) => r.json()).then(setData).catch(() => {});
    tick();
    const id = setInterval(tick, 2000);
    return () => clearInterval(id);
  }, []);
  return (
    <div className="analytics">
      <div className="kpi"><div className="value">4m 32s</div><div className="label">AVG RESPONSE TIME</div></div>
      <div className="kpi"><div className="value">{data?.active_calls ?? 0}</div><div className="label">ACTIVE CALLS</div></div>
      <div className="kpi"><div className="value">{data?.units_committed_pct ?? 0}%</div><div className="label">UNITS COMMITTED</div></div>
      <div className="kpi"><div className="value">{data?.community_engagement_ratio_pct ?? 0}%</div><div className="label">COMMUNITY ENGAGEMENT</div></div>
      <div className="kpi"><div className="value">{data?.queue_clearance_pct ?? 0}%</div><div className="label">QUEUE CLEARANCE</div></div>
    </div>
  );
}
