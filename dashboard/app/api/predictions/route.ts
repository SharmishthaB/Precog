import { NextRequest, NextResponse } from "next/server";
import { pool } from "@/lib/db";

export async function GET(req: NextRequest) {
  const { searchParams } = new URL(req.url);
  const status = searchParams.get("status") ?? "active";

  const { rows } = await pool.query(
    `SELECT DISTINCT ON (service, metric_name) *
     FROM predictions WHERE status = $1
     ORDER BY service, metric_name, time DESC`,
    [status]
  );
  return NextResponse.json(rows);
}
