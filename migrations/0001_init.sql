-- D1 schema for the contact form. Apply once per database.
CREATE TABLE IF NOT EXISTS leads (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  created_at TEXT NOT NULL,
  name TEXT NOT NULL,
  email TEXT NOT NULL,
  phone TEXT,
  website TEXT,
  topic TEXT,
  message TEXT,
  page TEXT,
  user_agent TEXT,
  ip_hash TEXT,
  notification_status TEXT NOT NULL DEFAULT 'pending'
);
CREATE INDEX IF NOT EXISTS idx_leads_created ON leads (created_at);
-- Rate-limit events (form submits and failed admin logins). Old rows are pruned on use.
CREATE TABLE IF NOT EXISTS rl (
  k TEXT NOT NULL,
  ts INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_rl_k_ts ON rl (k, ts);
