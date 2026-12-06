// POST /api/lead: contact form. Order: origin, honeypot, rate limit, Turnstile, validation, save to D1, email.
// A failed D1 insert never blocks the email, and the email result is recorded in leads.notification_status.
import { FIELD_LIMITS, MAX_BODY, EMAIL_RE, json, originOk, clean, ipHash, countEvents, verifyTurnstile } from "../_lib/common.js";

const PER_IP_PER_HOUR = 5;
const GLOBAL_PER_DAY = 150;

function normalizeWebsite(v) {
  if (!v) return "";
  const s = /^https?:\/\//i.test(v) ? v : "https://" + v;
  try {
    const u = new URL(s);
    if (!/^https?:$/.test(u.protocol) || !u.hostname.includes(".") || u.username || u.password) return null;
    return u.href.slice(0, FIELD_LIMITS.website);
  } catch { return null; }
}

export async function onRequestPost({ request, env }) {
  if (!originOk(request)) return json({ error: "forbidden" }, 403);
  const len = Number(request.headers.get("Content-Length") || 0);
  if (len > MAX_BODY) return json({ error: "too_large" }, 413);
  let raw;
  try {
    const text = await request.text();
    if (text.length > MAX_BODY) return json({ error: "too_large" }, 413);
    raw = JSON.parse(text);
    if (!raw || typeof raw !== "object" || Array.isArray(raw)) throw new Error("shape");
  } catch { return json({ error: "bad_request" }, 400); }

  // Honeypot: bots fill the hidden field. Pretend it worked and stop.
  if (clean(raw.company, 50)) return json({ ok: true });

  const ih = await ipHash(request, env);
  try {
    if ((await countEvents(env, "lead:" + ih, 3600, false)) >= PER_IP_PER_HOUR) return json({ error: "rate_limited" }, 429, { "Retry-After": "3600" });
    if ((await countEvents(env, "lead:all", 86400, false)) >= GLOBAL_PER_DAY) return json({ error: "rate_limited" }, 429, { "Retry-After": "3600" });
  } catch { /* if the counter table is unavailable, Turnstile still protects the form */ }

  const ts = await verifyTurnstile(env, request, raw.turnstile, "lead");
  if (!ts.ok) {
    console.log(JSON.stringify({ event: "lead_turnstile_rejected", why: ts.why }));
    return json({ error: ts.why === "not_configured" ? "unavailable" : "verification_failed" }, ts.why === "not_configured" ? 503 : 403);
  }

  const lead = {
    name: clean(raw.name, FIELD_LIMITS.name),
    email: clean(raw.email, FIELD_LIMITS.email),
    phone: clean(raw.phone, FIELD_LIMITS.phone),
    website: clean(raw.website, FIELD_LIMITS.website),
    message: clean(raw.message, FIELD_LIMITS.message, true),
    topic: clean(raw.topic, FIELD_LIMITS.topic) || "General inquiry",
    page: clean(raw.page, FIELD_LIMITS.page),
  };
  if (!lead.name || !lead.email) return json({ error: "missing_fields" }, 400);
  if (!EMAIL_RE.test(lead.email)) return json({ error: "bad_email" }, 400);
  if (lead.phone && (lead.phone.replace(/\D/g, "").length < 7 || !/^[0-9+().\s-]+$/.test(lead.phone))) return json({ error: "bad_phone" }, 400);
  const site = normalizeWebsite(lead.website);
  if (site === null) return json({ error: "bad_website" }, 400);
  lead.website = site;

  // Count this submission only once it passed every check.
  try { await countEvents(env, "lead:" + ih, 3600, true); await countEvents(env, "lead:all", 86400, true); } catch { /* ignore */ }

  lead.created_at = new Date().toISOString();
  const ua = clean(request.headers.get("User-Agent") || "", 200);
  let id = null;
  try {
    const r = await env.DB.prepare(
      "INSERT INTO leads (created_at, name, email, phone, website, topic, message, page, user_agent, ip_hash, notification_status) VALUES (?,?,?,?,?,?,?,?,?,?,'pending')"
    ).bind(lead.created_at, lead.name, lead.email, lead.phone, lead.website, lead.topic, lead.message, lead.page, ua, ih).run();
    id = r.meta && r.meta.last_row_id != null ? r.meta.last_row_id : null;
  } catch (e) {
    console.error(JSON.stringify({ event: "lead_insert_failed", err: String(e).slice(0, 200) }));
  }

  // Email always runs, even when the insert failed.
  let status = "failed:no-mailer";
  if (env.MAILER) {
    try {
      const r = await env.MAILER.fetch("https://mailer/notify", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ lead: { ...lead, id } }),
      });
      status = r.ok ? "sent" : "failed:mailer-" + r.status;
    } catch { status = "failed:mailer-error"; }
  }
  if (status !== "sent") console.error(JSON.stringify({ event: "lead_email_failed", id, status }));
  if (id != null) {
    try { await env.DB.prepare("UPDATE leads SET notification_status = ? WHERE id = ?").bind(status, id).run(); }
    catch { console.error(JSON.stringify({ event: "lead_status_update_failed", id })); }
  }

  // The visitor is told it worked if at least one copy of the lead was kept.
  if (id == null && status !== "sent") return json({ error: "unavailable" }, 503);
  return json({ ok: true });
}

export function onRequest() {
  return new Response("Method not allowed", { status: 405, headers: { Allow: "POST", "Cache-Control": "no-store" } });
}
