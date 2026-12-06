// Shared helpers for the contact form and the admin page.
export const FIELD_LIMITS = { name: 100, email: 120, phone: 40, website: 200, message: 1000, topic: 120, page: 200 };
export const MAX_BODY = 8 * 1024;
export const EMAIL_RE = /^[^\s@,;<>"]{1,64}@[^\s@,;<>"]+\.[^\s@,;<>"]{2,}$/;

const ALLOWED_HOSTS = ["dannygong.com", "www.dannygong.com", "dannygong-site.pages.dev"];
export function hostAllowed(host) {
  host = String(host || "").toLowerCase();
  return ALLOWED_HOSTS.some((h) => host === h || host.endsWith("." + h));
}
export function originOk(request) {
  const o = request.headers.get("Origin");
  if (!o) return false;
  try { return hostAllowed(new URL(o).hostname); } catch { return false; }
}

export function json(body, status = 200, extra = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex", ...extra },
  });
}

// Strip control characters and trim. Single-line fields also lose line breaks.
export function clean(v, max, multiline = false) {
  let s = typeof v === "string" ? v : "";
  s = s.replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F\u2028\u2029]/g, "");
  if (!multiline) s = s.replace(/\s*[\r\n]+\s*/g, " ");
  return s.trim().slice(0, max);
}

export async function sha256Hex(text) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
export async function ipHash(request, env) {
  const ip = request.headers.get("CF-Connecting-IP") || "unknown";
  return (await sha256Hex((env.DANNYGONG_HASH_SALT || "dannygong") + "|" + ip)).slice(0, 32);
}

// Constant-time string compare: both sides are hashed first so length does not leak.
export async function safeEqual(a, b) {
  const [x, y] = await Promise.all([sha256Hex(String(a)), sha256Hex(String(b))]);
  let r = 0;
  for (let i = 0; i < x.length; i++) r |= x.charCodeAt(i) ^ y.charCodeAt(i);
  return r === 0;
}

// Count events for a key in a window. Optionally record one. Returns the count BEFORE recording.
export async function countEvents(env, key, windowSec, record) {
  const now = Date.now();
  await env.DB.prepare("DELETE FROM rl WHERE ts < ?").bind(now - 86400e3).run();
  const row = await env.DB.prepare("SELECT COUNT(*) AS n FROM rl WHERE k = ? AND ts > ?").bind(key, now - windowSec * 1000).first();
  if (record) await env.DB.prepare("INSERT INTO rl (k, ts) VALUES (?, ?)").bind(key, now).run();
  return (row && row.n) || 0;
}

export async function verifyTurnstile(env, request, token, expectedAction) {
  const secret = env.DANNYGONG_TURNSTILE_SECRET;
  if (!secret) return { ok: false, why: "not_configured" };
  if (typeof token !== "string" || !token || token.length > 2048) return { ok: false, why: "missing_token" };
  try {
    const r = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      signal: AbortSignal.timeout(10000),
      body: new URLSearchParams({ secret, response: token, remoteip: request.headers.get("CF-Connecting-IP") || "" }),
    });
    if (!r.ok) return { ok: false, why: "siteverify_" + r.status };
    const j = await r.json();
    if (!j.success) return { ok: false, why: (j["error-codes"] || []).join(",") || "failed" };
    if (j.action && j.action !== expectedAction) return { ok: false, why: "action_mismatch" };
    if (!hostAllowed(j.hostname)) return { ok: false, why: "hostname_mismatch" };
    return { ok: true };
  } catch {
    return { ok: false, why: "siteverify_error" };
  }
}
