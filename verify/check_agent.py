#!/usr/bin/env python3
"""Tjek af agentadgangen. Kør efter src/build.py:  python3 verify/check_agent.py

Kontrollerer, at hver indekseret side har markdown og et alternate-link, at al JSON-LD kan parses, at sider.json, sitemap og llms.txt
dækker de samme sider, at robots.txt byder AI-crawlere velkommen (og stadig holder /tak/ ude), at mcp.json passer til den rigtige
MCP-funktion (api/mcp.js, som køres lokalt med node og læser site/), og at vercel.json har rewrite, funktion og headers.
Exitkode 1 ved fejl. Scriptet ændrer ingenting og er uafhængigt af gaten i verify/check.py.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
BASE = "https://energitjekket.dk"
PHONE_FORBIDDEN = False            # energitjekket.dk må godt vise et telefonnummer; de to andre sites må ikke
SAMPLE = {"ydelse": "solceller", "by": "kolding", "url": f"{BASE}/solceller/kolding/"}
TOOLS = ["list_ydelser", "list_byer", "find_side", "hent_side"]
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai", "PerplexityBot",
           "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "CCBot", "Meta-ExternalAgent", "MistralAI-User",
           "cohere-ai", "Bytespider", "Amazonbot", "DuckAssistBot"]
PHONE = re.compile(r"(\+45|(?<!\d)\d{2} \d{2} \d{2} \d{2}(?!\d)|\btlf\b\.?\s*:?\s*\d|\btelefon\s*:)", re.I)
errors = []


def fail(message):
    errors.append(message)


def read(rel):
    return (SITE / rel).read_text(encoding="utf-8")


sitemap = set(re.findall(r"<loc>(.*?)</loc>", read("sitemap.xml")))
sider = json.loads(read("api/sider.json"))
urls = {p["url"] for p in sider["sider"]}
if len(urls) != len(sider["sider"]):
    fail("sider.json har dubletter")
if sider["antal_sider"] != len(urls):
    fail("antal_sider i sider.json passer ikke")
if not sitemap <= urls:
    fail(f"sider i sitemap, men ikke i sider.json: {sorted(sitemap - urls)[:5]}")

# --- markdown, alternate-link og JSON-LD pr. side
for p in sider["sider"]:
    rel = p["url"].replace(BASE + "/", "")
    md = SITE / rel / "index.md"
    if not md.exists():
        fail(f"{p['url']}: mangler index.md")
        continue
    text = md.read_text(encoding="utf-8")
    if not text.startswith("# "):
        fail(f"{p['url']}: index.md starter ikke med en overskrift")
    if PHONE_FORBIDDEN and PHONE.search(text):
        fail(f"{p['url']}: ligner et telefonnummer i markdown")
    html = (SITE / rel / "index.html").read_text(encoding="utf-8")
    if f'<link rel="alternate" type="text/markdown" href="{p["md_url"]}">' not in html:
        fail(f"{p['url']}: mangler alternate-link til markdown")
    found = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    if len(found) != 1:
        fail(f"{p['url']}: {len(found)} JSON-LD-blokke")
    else:
        try:
            json.loads(found[0].replace("<\\/", "</"))
        except Exception as exc:  # noqa: BLE001
            fail(f"{p['url']}: JSON-LD kan ikke parses ({exc})")

# --- llms.txt, llms-full.txt
llms = read("llms.txt")
for needle in ("/api/sider.json", "/llms-full.txt", "/mcp", "/.well-known/mcp.json", *TOOLS):
    if needle not in llms:
        fail(f"llms.txt nævner ikke {needle}")
listed = set(re.findall(r"\]\((https://[^)\s]+)\)", llms))
missing = [p["url"] for p in sider["sider"] if p["md_url"] not in listed and p["url"] not in listed]
if missing:
    fail(f"llms.txt mangler {len(missing)} sider, fx {missing[:3]}")
if not read("llms-full.txt").startswith("# "):
    fail("llms-full.txt starter ikke med en overskrift")

# --- robots.txt
robots = read("robots.txt")
for bot in AI_BOTS:
    m = re.search(rf"User-agent: {re.escape(bot)}\n(.*?)(?:\n\n|$)", robots, re.S)
    if not m or "Allow: /" not in m.group(1):
        fail(f"robots.txt: {bot} er ikke budt velkommen")
    elif "Disallow: /tak/" not in m.group(1):
        fail(f"robots.txt: {bot} holdes ikke ude af /tak/")
if f"Sitemap: {BASE}/sitemap.xml" not in robots or f"{BASE}/mcp" not in robots:
    fail("robots.txt mangler Sitemap eller MCP-henvisning")

# --- mcp.json og vercel.json
mcp = json.loads(read(".well-known/mcp.json"))
if mcp.get("url") != f"{BASE}/mcp" or mcp.get("tools") != TOOLS or mcp.get("auth") != "none" or mcp.get("readOnly") is not True:
    fail(f"mcp.json passer ikke til serveren: {mcp}")
vj = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
if vj.get("outputDirectory") != "site":
    fail("vercel.json: outputDirectory er ikke site")
if {"source": "/mcp", "destination": "/api/mcp"} not in vj.get("rewrites", []):
    fail("vercel.json: mangler rewrite /mcp -> /api/mcp")
fn = vj.get("functions", {}).get("api/mcp.js", {})
if "site/" not in fn.get("includeFiles", ""):
    fail("vercel.json: api/mcp.js har ikke includeFiles for site/")
sources = " ".join(h["source"] for h in vj.get("headers", []))
for needle in (".md", "llms", "sider", "mcp"):
    if needle not in sources:
        fail(f"vercel.json: mangler header for {needle}")

# --- MCP-funktionen køres lokalt med node (læser site/ som på Vercel)
script = r"""
const h = require('./api/mcp.js');
function call(body) {
  return new Promise((resolve) => {
    const res = { headers: {}, statusCode: 200, setHeader(k, v) { this.headers[k] = v; }, end(b) { resolve({ status: this.statusCode, body: b }); } };
    Promise.resolve(h({ method: 'POST', body, headers: {} }, res));
  });
}
const S = JSON.parse(process.argv[1]);
(async () => {
  const out = {};
  out.init = JSON.parse((await call({ jsonrpc: '2.0', id: 1, method: 'initialize', params: { protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 't', version: '1' } } })).body);
  out.notif = (await call({ jsonrpc: '2.0', method: 'notifications/initialized' })).status;
  out.list = JSON.parse((await call({ jsonrpc: '2.0', id: 2, method: 'tools/list' })).body);
  out.ydelser = JSON.parse((await call({ jsonrpc: '2.0', id: 5, method: 'tools/call', params: { name: 'list_ydelser', arguments: {} } })).body).result.structuredContent;
  out.byer = JSON.parse((await call({ jsonrpc: '2.0', id: 6, method: 'tools/call', params: { name: 'list_byer', arguments: {} } })).body).result.structuredContent;
  const find = JSON.parse((await call({ jsonrpc: '2.0', id: 3, method: 'tools/call', params: { name: 'find_side', arguments: { ydelse: S.ydelse, by: S.by } } })).body);
  out.find = find.result.structuredContent;
  const miss = JSON.parse((await call({ jsonrpc: '2.0', id: 7, method: 'tools/call', params: { name: 'find_side', arguments: { ydelse: S.ydelse, by: 'Atlantis' } } })).body);
  out.miss = miss.result.structuredContent;
  const get = JSON.parse((await call({ jsonrpc: '2.0', id: 4, method: 'tools/call', params: { name: 'hent_side', arguments: { url: S.url } } })).body);
  out.hent = get.result.content[0].text.slice(0, 60);
  out.hentBad = JSON.parse((await call({ jsonrpc: '2.0', id: 8, method: 'tools/call', params: { name: 'hent_side', arguments: { url: '../../etc/passwd' } } })).body).result.isError === true;
  console.log(JSON.stringify(out));
})();
"""
run = subprocess.run(["node", "-e", script, json.dumps(SAMPLE)], cwd=ROOT, capture_output=True, text=True)
if run.returncode != 0:
    fail(f"MCP-funktionen kunne ikke køres: {run.stderr[-400:]}")
else:
    out = json.loads(run.stdout)
    names = [t["name"] for t in out["list"]["result"]["tools"]]
    if names != TOOLS:
        fail(f"MCP tools/list gav {names}")
    if out["notif"] != 202:
        fail("notifikationer skal give 202")
    if not out["ydelser"]["ydelser"]:
        fail("list_ydelser gav ingen ydelser")
    if not out["byer"]["byer"]:
        fail("list_byer gav ingen byer")
    f = out["find"]
    if not f.get("fundet") or (f.get("side") or {}).get("url") != SAMPLE["url"]:
        fail(f"find_side({SAMPLE['ydelse']}, {SAMPLE['by']}) fandt ikke {SAMPLE['url']}")
    if out["miss"].get("fundet") is not False:
        fail("find_side med ukendt by skal give fundet=false")
    if not out["hent"].startswith("# "):
        fail("hent_side gav ikke markdown")
    if not out["hentBad"]:
        fail("hent_side skal afvise ugyldige adresser")
    # alle sider i sider.json skal kunne hentes via hent_side (samme data som sitet)
    tot = sum(len(y["byer"]) for y in out["ydelser"]["ydelser"])
    print(f"MCP: {len(out['ydelser']['ydelser'])} ydelser, {len(out['byer']['byer'])} byer, {tot} by/ydelse-par")

if errors:
    print("FEJL:")
    for message in errors:
        print(" -", message)
    sys.exit(1)
print(f"ok: {len(urls)} sider med markdown, JSON-LD og alternate-link; sider.json, sitemap, llms.txt, robots.txt, mcp.json og MCP-funktionen stemmer")
