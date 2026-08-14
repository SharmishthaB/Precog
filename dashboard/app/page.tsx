// dashboard/app/page.tsx
"use client";
import { useEffect, useState } from "react";
import { ServiceHealthCard } from "./components/ServiceHealthCard";
import { PredictionCard } from "./components/PredictionCard";
import { PipelineHealthBadge } from "./components/PipelineHealthBadge";
import { PredictionTimeline } from "./components/PredictionTimeline";

const TRACKED = [
  { service: "db", metricName: "connection_pool_usage" },
  { service: "web", metricName: "memory_pct" },
  { service: "web", metricName: "cpu_pct" },
];

export default function Home() {
  const [predictions, setPredictions] = useState([]);
  useEffect(() => {
    const fetchP = () => fetch("/api/predictions?status=active").then((r) => r.json()).then(setPredictions);
    fetchP();
    const id = setInterval(fetchP, 15000);
    return () => clearInterval(id);
  }, []);

  return (
    <main className="p-8 space-y-8">
      <PipelineHealthBadge />
      <section>
        <h2 className="text-lg font-semibold mb-3">Service Health</h2>
        <div className="grid grid-cols-3 gap-4">
          {TRACKED.map((t) => <ServiceHealthCard key={`${t.service}-${t.metricName}`} {...t} />)}
        </div>
      </section>
      <section>
        <h2 className="text-lg font-semibold mb-3">Active Predictions</h2>
        <div className="grid grid-cols-2 gap-4">
          {predictions.map((p: any) => <PredictionCard key={`${p.service}-${p.metric_name}`} prediction={p} />)}
        </div>
      </section>
      <section>
        <h2 className="text-lg font-semibold mb-3">History</h2>
        <PredictionTimeline />
      </section>
    </main>
  );
}
