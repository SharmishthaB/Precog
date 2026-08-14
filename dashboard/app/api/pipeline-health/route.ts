// dashboard/app/api/pipeline-health/route.ts
import { NextResponse } from "next/server";
import { pool } from "@/lib/db";

export async function GET() {
  const { rows } = await pool.query("SELECT max(time) as last_metric_time FROM metrics");
  const lastTime = rows[0]?.last_metric_time;
  const staleSeconds = lastTime ? (Date.now() - new Date(lastTime).getTime()) / 1000 : Infinity;
  return NextResponse.json({ healthy: staleSeconds < 30, last_metric_time: lastTime, stale_seconds: staleSeconds });
}
