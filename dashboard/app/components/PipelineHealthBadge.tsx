// dashboard/app/components/PipelineHealthBadge.tsx
"use client";
import { useEffect, useState } from "react";

export function PipelineHealthBadge() {
  const [healthy, setHealthy] = useState<boolean | null>(null);
  useEffect(() => {
    const check = () => fetch("/api/pipeline-health").then((r) => r.json()).then((d) => setHealthy(d.healthy));
    check();
    const id = setInterval(check, 10000);
    return () => clearInterval(id);
  }, []);
  const color = healthy === null ? "bg-gray-300" : healthy ? "bg-green-500" : "bg-red-500";
  const label = healthy === null ? "Checking..." : healthy ? "Pipeline healthy" : "Pipeline stale";
  return (
    <div className="flex items-center gap-2 text-sm">
      <span className={`w-2 h-2 rounded-full ${color}`} /> {label}
    </div>
  );
}
