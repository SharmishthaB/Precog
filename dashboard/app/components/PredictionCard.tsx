// dashboard/app/components/PredictionCard.tsx
type Prediction = {
  service: string; metric_name: string; current_value: number;
  threshold: number; projected_breach_time: string | null;
  confidence: number; explanation: string; status: string;
};

export function PredictionCard({ prediction }: { prediction: Prediction }) {
  const severity = prediction.status === "insufficient_data" ? "gray"
    : prediction.projected_breach_time ? "red" : "green";
  return (
    <div className={`border-l-4 border-${severity}-500 bg-white p-4 rounded shadow-sm`}>
      <div className="text-sm text-gray-500">{prediction.service}.{prediction.metric_name}</div>
      <p className="mt-1 font-medium">{prediction.explanation}</p>
      {prediction.projected_breach_time && (
        <div className="mt-1 text-xs text-gray-400">
          Confidence: {(prediction.confidence * 100).toFixed(0)}%
        </div>
      )}
    </div>
  );
}
