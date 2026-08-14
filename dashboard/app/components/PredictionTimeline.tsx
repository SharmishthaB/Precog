// dashboard/app/components/PredictionTimeline.tsx
"use client";
import { useEffect, useState } from "react";

type Row = { time: string; service: string; metric_name: string; explanation: string; status: string };

export function PredictionTimeline() {
  const [rows, setRows] = useState<Row[]>([]);
  useEffect(() => {
    fetch("/api/predictions?status=active").then((r) => r.json()).then(setRows);
  }, []);
  return (
    <ul className="space-y-2">
      {rows.map((r, i) => (
        <li key={i} className="text-sm border-b pb-2">
          <span className="text-gray-400">{new Date(r.time).toLocaleTimeString()}</span> — {r.explanation}
        </li>
      ))}
    </ul>
  );
}
