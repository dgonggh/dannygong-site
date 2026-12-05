/**
 * Preview gate (HTTP Basic Auth). Easy to remove at launch:
 * set the Pages env var GATE_ON to "0" (or delete this file and redeploy).
 * Gated when GATE_ON is "1" or unset. Not gated when GATE_ON is any other value.
 */
const REALM = 'Danny Gong (preview)';
const WINDOW_SEC = 600;
const MAX_FAILURES = 10;

function withPreviewHeaders(response) {
  const headers = new Headers(response.headers);
  headers.set('X-Robots-Tag', 'noindex, nofollow');
  headers.set('Cache-Control', 'no-store');
  return new Response(response.body, {
    status: response.status,
    statusText: response.statusText,
    headers,
  });
}

function gatedResponse(status, body, extra) {
  const headers = new Headers(extra);
  headers.set('X-Robots-Tag', 'noindex, nofollow');
  headers.set('Cache-Control', 'no-store');
  headers.set('Content-Type', 'text/plain; charset=utf-8');
  return new Response(body, { status, headers });
}

function timingSafeEqualString(a, b) {
  const enc = new TextEncoder();
  const left = enc.encode(String(a ?? ''));
  const right = enc.encode(String(b ?? ''));
  const len = Math.max(left.length, right.length, 1);
  const pa = new Uint8Array(len);
  const pb = new Uint8Array(len);
  pa.set(left);
  pb.set(right);
  let diff = left.length ^ right.length;
  for (let i = 0; i < len; i++) diff |= pa[i] ^ pb[i];
  return diff === 0;
}

function parseBasicAuth(header) {
  if (!header || !header.startsWith('Basic ')) return null;
  try {
    const decoded = atob(header.slice(6).trim());
    const idx = decoded.indexOf(':');
    if (idx < 0) return null;
    return { user: decoded.slice(0, idx), pass: decoded.slice(idx + 1) };
  } catch {
    return null;
  }
}

function clientIp(request) {
  return (
    request.headers.get('CF-Connecting-IP') ||
    request.headers.get('X-Forwarded-For')?.split(',')[0]?.trim() ||
    'unknown'
  );
}

async function failureCount(ip) {
  try {
    const cache = caches.default;
    const key = new Request(`https://preview-auth-rate.invalid/${encodeURIComponent(ip)}`);
    const hit = await cache.match(key);
    if (!hit) return 0;
    return parseInt(await hit.text(), 10) || 0;
  } catch {
    return 0;
  }
}

async function recordFailure(ip, context) {
  try {
    const cache = caches.default;
    const key = new Request(`https://preview-auth-rate.invalid/${encodeURIComponent(ip)}`);
    const next = (await failureCount(ip)) + 1;
    const entry = new Response(String(next), {
      headers: { 'Cache-Control': `max-age=${WINDOW_SEC}` },
    });
    const put = cache.put(key, entry);
    if (context.waitUntil) context.waitUntil(put);
    else await put;
  } catch {
    // best-effort
  }
}

export async function onRequest(context) {
  const { request, env, next } = context;
  const gateOn = env.GATE_ON;
  const gated = gateOn === undefined || gateOn === null || gateOn === '' || gateOn === '1';
  // When the gate is off, pass the asset through unchanged (no noindex/no-store override).
  if (!gated) return next();

  const user = env.DEMO_USER;
  const pass = env.DEMO_PASS;
  if (!user || !pass || String(pass).length < 10) {
    return gatedResponse(503, 'Preview gate is not configured.');
  }

  const ip = clientIp(request);
  if ((await failureCount(ip)) >= MAX_FAILURES) {
    return gatedResponse(429, 'Too many failed login attempts. Try again in a few minutes.');
  }

  const creds = parseBasicAuth(request.headers.get('Authorization') || '');
  if (!creds) {
    return gatedResponse(401, 'Authentication required.', {
      'WWW-Authenticate': `Basic realm="${REALM}", charset="UTF-8"`,
    });
  }

  const ok = timingSafeEqualString(creds.user, user) & timingSafeEqualString(creds.pass, pass);
  if (!ok) {
    await recordFailure(ip, context);
    return gatedResponse(401, 'Authentication required.', {
      'WWW-Authenticate': `Basic realm="${REALM}", charset="UTF-8"`,
    });
  }

  return withPreviewHeaders(await next());
}
