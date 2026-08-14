// dashboard/app/components/ServiceHealthCard.tsx
"use client";
import { useEffect, useState } from "react";
import { LineChart, Line, ResponsiveContainer } from "recharts";

export function ServiceHealthCard({ service, metricName }: { service: string; metricName: string }) {
  const [data, setData] = useState<{ time: string; value: number }[]>([]);

  useEffect(() => {
    const fetchData = () =>
      fetch(`/api/metrics?service=${service}&metric_name=${metricName}&minutes=30`)
        .then((r) => r.json()).then(setData);
    fetchData();
    const id = setInterval(fetchData, 10000);
    return () => clearInterval(id);
  }, [service, metricName]);

  const latest = data.at(-1)?.value;
  return (
    <div className="bg-white p-4 rounded shadow-sm">
      <div className="text-sm text-gray-500">{service}.{metricName}</div>
      <div className="text-2xl font-semibold">{latest !== undefined ? latest.toFixed(1) : "—"}</div>
      <div className="h-16">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data}>
            <Line type="monotone" dataKey="value" stroke="#2563eb" dot={false} strokeWidth={2} />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
