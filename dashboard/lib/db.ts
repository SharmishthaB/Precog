import { Pool } from "pg";

export const pool = new Pool({
  connectionString: process.env.DATABASE_URL || "postgresql://monitoring:monitoring@localhost:5432/monitoring",
});
