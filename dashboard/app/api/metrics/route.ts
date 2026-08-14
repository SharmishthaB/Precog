import { NextRequest, NextResponse } from "next/server";
import { pool } from "@/lib/db";

export async function GET(req: NextRequest) {
  const { searchParams } = new URL(req.url);
  const service = searchParams.get("service");
  const metricName = searchParams.get("metric_name");
  const minutes = Number(searchParams.get("minutes") ?? "60");

  if (!service || !metricName) {
    return NextResponse.json({ error: "service and metric_name are required" }, { status: 400 });
  }

  const { rows } = await pool.query(
    `SELECT time, value FROM metrics
     WHERE service = $1 AND metric_name = $2 AND time >= now() - ($3 || ' minutes')::interval
     ORDER BY time`,
    [service, metricName, minutes]
  );
  return NextResponse.json(rows);
}
