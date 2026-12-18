// Cloudflare Worker — secure proxy to Claude for the PMP portal's "Upload & analyse".
// Your Anthropic API key lives here as a SECRET named ANTHROPIC_API_KEY — never in the app.
const ALLOWED = ["https://pmp-portal-a488e.web.app", "https://pmp-portal-a488e.firebaseapp.com"];
const MODEL = "claude-sonnet-5-5"; // change if your API key doesn't have this model

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const allow = ALLOWED.includes(origin) ? origin : ALLOWED[0];
    const cors = { "Access-Control-Allow-Origin": allow, "Access-Control-Allow-Methods": "POST, OPTIONS", "Access-Control-Allow-Headers": "content-type", "Vary": "Origin" };
    if (request.method === "OPTIONS") return new Response(null, { headers: cors });
    if (request.method !== "POST") return jsonRes({ error: "POST only" }, 405, cors);
    let body;
    try { body = await request.json(); } catch (e) { return jsonRes({ error: "Bad request" }, 400, cors); }
    const messages = Array.isArray(body.messages) ? body.messages : [{ role: "user", content: String(body.input || "") }];
    let r;
    try {
      r = await fetch("https://api.anthropic.com/v1/messages", {
        method: "POST",
        headers: { "content-type": "application/json", "x-api-key": env.ANTHROPIC_API_KEY, "anthropic-version": "2023-06-01" },
        body: JSON.stringify({ model: MODEL, max_tokens: 4096, messages })
      });
    } catch (e) { return jsonRes({ error: "Upstream error" }, 502, cors); }
    if (!r.ok) { const t = await r.text(); return jsonRes({ error: "Claude error " + r.status, detail: t.slice(0, 300) }, r.status, cors); }
    const d = await r.json();
    const text = ((d.content || []).find(c => c.type === "text") || {}).text || "";
    return jsonRes({ text }, 200, cors);
  }
};
function jsonRes(o, status, cors) { return new Response(JSON.stringify(o), { status, headers: { ...cors, "content-type": "application/json" } }); }
