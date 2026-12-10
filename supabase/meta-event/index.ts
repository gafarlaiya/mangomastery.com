// mangofarming.in first-party server-side Meta events (Conversions API).
// Browser beacon -> this function -> Meta, same event_id as the browser pixel so Meta deduplicates.
// Pixel/dataset 1658848235548809. Token: Supabase secret META_TOKEN_MANGO (else META_TOKEN_GBO) (never logged or returned).
// Only PageView, Contact and Lead are accepted. Always answers 204 (fire and forget), except test mode.
const PIXEL = Deno.env.get("META_MANGO_PIXEL_ID") ?? "1658848235548809";
// Same fallback as the CRM "conversions" function: the www token if no mango token is set.
const TOKEN = Deno.env.get("META_TOKEN_MANGO") ?? Deno.env.get("META_TOKEN_GBO") ?? "";
const SITE = "https://mangofarming.in";
const ALLOWED = /^https:\/\/(www\.)?mangofarming\.in$|^http:\/\/localhost(:\d+)?$/;
const NAMES = new Set(["PageView", "Contact", "Lead"]);
const cors = (o: string) => ({
  "Access-Control-Allow-Origin": ALLOWED.test(o) ? o : SITE,
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "content-type",
  "Vary": "Origin",
});
const str = (v: unknown, n: number) => typeof v === "string" ? v.trim().slice(0, n) : "";
async function sha(v: string) {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(v));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
}
function phone(p: string) {
  let d = p.replace(/\D/g, "");
  if (d.length === 10) d = "91" + d;
  return d.length === 12 && d.startsWith("91") ? d : "";
}
Deno.serve(async (req) => {
  const origin = req.headers.get("origin") ?? "";
  const h = cors(origin);
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: h });
  if (req.method !== "POST" || !ALLOWED.test(origin)) return new Response(null, { status: 204, headers: h });
  let d: Record<string, any> = {};
  try { const t = await req.text(); if (t.length < 8000) d = JSON.parse(t); } catch { /* ignore */ }
  const name = str(d.event_name, 20), id = str(d.event_id, 80);
  const test = /^TEST\d{3,10}$/.test(str(d.test_event_code, 20)) ? str(d.test_event_code, 20) : "";
  if (!NAMES.has(name) || id.length < 6 || !TOKEN) {
    if (test) return new Response(JSON.stringify({ skipped: !TOKEN ? "no token" : "bad event" }), { status: 200, headers: { ...h, "Content-Type": "application/json" } });
    return new Response(null, { status: 204, headers: h });
  }

  const ip = (req.headers.get("cf-connecting-ip") ?? req.headers.get("x-forwarded-for") ?? "").split(",")[0].trim();
  const u: Record<string, unknown> = { country: [await sha("in")] };
  if (ip) u.client_ip_address = ip;
  const ua = str(req.headers.get("user-agent"), 400); if (ua) u.client_user_agent = ua;
  const fbp = str(d.fbp, 120), fbc = str(d.fbc, 200);
  if (/^fb\.\d\.\d+\.\d+$/.test(fbp)) u.fbp = fbp;
  if (/^fb\.\d\.\d+\.[\w-]+$/.test(fbc)) u.fbc = fbc;
  const vid = str(d.vid, 80).toLowerCase(); if (vid) u.external_id = [await sha(vid)];
  if (name === "Lead") { // only the form's own details, hashed; nothing is stored here
    const ph = phone(str(d.mobile, 20)); if (ph) u.ph = [await sha(ph)];
    const parts = str(d.name, 80).toLowerCase().split(/\s+/).filter(Boolean);
    if (parts[0]) u.fn = [await sha(parts[0])];
    if (parts.length > 1) u.ln = [await sha(parts[parts.length - 1])];
    const ct = str(d.city, 60).toLowerCase().replace(/[^a-z]/g, ""); if (ct) u.ct = [await sha(ct)];
  }
  const path = str(d.path, 200).startsWith("/") ? str(d.path, 200) : "/";
  const ev: Record<string, unknown> = {
    event_name: name, event_time: Math.floor(Date.now() / 1000), event_id: id, action_source: "website",
    event_source_url: SITE + path, user_data: u,
  };
  const ch = str(d.channel, 20); if (name === "Contact" && ch) ev.custom_data = { contact_channel: ch };
  const body: Record<string, unknown> = { data: [ev] };
  if (test) body.test_event_code = test;
  const work = fetch(`https://graph.facebook.com/v21.0/${PIXEL}/events?access_token=${TOKEN}`, {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
  }).then(async (r) => {
    const t = await r.text();
    if (!r.ok) console.error("capi error", r.status, t.slice(0, 160).replaceAll(TOKEN, "***"));
    return { status: r.status, reply: t.slice(0, 300).replaceAll(TOKEN, "***") };
  }).catch((e) => { console.error("capi network", String(e).replaceAll(TOKEN, "***").slice(0, 80)); return { status: 0, reply: "network" }; });
  if (test) { const r = await work; return new Response(JSON.stringify(r), { status: 200, headers: { ...h, "Content-Type": "application/json" } }); }
  // @ts-ignore EdgeRuntime exists on Supabase
  if (typeof EdgeRuntime !== "undefined") EdgeRuntime.waitUntil(work); else await work;
  return new Response(null, { status: 204, headers: h });
});
