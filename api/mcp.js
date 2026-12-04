// Energitjekket: skrivebeskyttet MCP-server (Streamable HTTP, JSON-RPC 2.0) på /mcp.
//
// Serveren læser kun den committede site/-mappe: site/api/sider.json (liste over alle sider) og siderne som markdown
// (site/**/index.md). Begge genereres af src/build.py af de samme offentlige sider, der ligger på sitet, så nye sider
// (også dem, den daglige rutine bygger) er med, så snart de ligger i site/. Ingen database, ingen login, ingen hemmeligheder
// og ingen skrivning. Serveren er stateless: der oprettes ingen sessioner, og GET returnerer 405.
//
// Kun blokken SITE nedenfor er sitespecifik. Resten er ens på energitjekket.dk, administratortjekket.dk og frokosttjekket.dk.

const fs = require("fs");
const path = require("path");

const SITE = {
  name: "energitjekket",
  title: "Energitjekket",
  instructions:
    "Skrivebeskyttet adgang til indholdet på energitjekket.dk: danske, kildebaserede sider om solceller og luft til vand-varmepumper " +
    "(regler og byggetilladelse, fjernvarmestatus, tilskud og priser) samt elprisen, med lokale sider pr. by. Brug list_ydelser og " +
    "list_byer til overblik, find_side til at finde en bestemt ydelse i en bestemt by, og hent_side til at læse siden som markdown. " +
    "Priser er typiske prisniveauer med kilde, ikke bud. Energitjekket er en formidlingstjeneste og ikke en installatør.",
  ydelseExample: "'solceller' eller 'varmepumpe'",
  byExample: "'Kolding' eller 'Aarhus'",
  pathExample: "/solceller/kolding/",
  // Hvilken ydelse hører siden til? (null = ingen)
  // /ladeboks/ er en guide under solceller, men ligger ikke under /solceller/, så slugget følger ydelsens navn
  ydelseOf: (p, seg) =>
    p.ydelse ? { slug: { Solceller: "solceller", "Luft til vand-varmepumpe": "varmepumpe" }[p.ydelse] || seg(p, 0), navn: p.ydelse } : null,
  // Hvilken by hører siden til? (null = ingen)
  cityOf: (p, seg) => (p.by ? { slug: seg(p, 1), navn: p.by, kommune: p.kommune || null } : null),
};

const SITE_DIR = path.join(__dirname, "..", "site");
const DATA = JSON.parse(fs.readFileSync(path.join(SITE_DIR, "api", "sider.json"), "utf8"));
const SITE_URL = String(DATA.site).replace(/\/$/, "");
const SERVER_INFO = { name: SITE.name, title: SITE.title, version: "1.0.0" };
const PROTOCOLS = ["2025-06-18", "2025-03-26", "2024-11-05"];

function segs(p) {
  return new URL(p.url).pathname.split("/").filter(Boolean);
}
const seg = (p, i) => segs(p)[i] || "";

const PAGES = DATA.sider.map((p) => ({ ...p, _ydelse: SITE.ydelseOf(p, seg), _by: SITE.cityOf(p, seg), _depth: segs(p).length }));
const BY_URL = new Map(PAGES.map((p) => [p.url, p]));

function norm(text) {
  return String(text || "")
    .toLowerCase()
    .replace(/æ/g, "ae")
    .replace(/ø/g, "oe")
    .replace(/å/g, "aa")
    .replace(/[^a-z0-9]/g, "");
}

const CITY_TYPES = new Set(["byside", "kommuneside", "lokal-underside"]);
const isCityPage = (p) => CITY_TYPES.has(p.type) && p._by;
const isMainCityPage = (p) => isCityPage(p) && p.type !== "lokal-underside";

function ydelser() {
  const map = new Map();
  for (const p of PAGES) {
    if (!p._ydelse) continue;
    const slug = p._ydelse.slug;
    if (!map.has(slug)) map.set(slug, { slug, navn: p._ydelse.navn, side: null, guider: [], byer: new Map() });
    const entry = map.get(slug);
    if (isCityPage(p)) {
      const c = p._by.slug;
      if (!entry.byer.has(c)) entry.byer.set(c, { slug: c, navn: p._by.navn, kommune: p._by.kommune, side: null, undersider: [] });
      const city = entry.byer.get(c);
      if (isMainCityPage(p)) city.side = p;
      else city.undersider.push(p);
    } else if ((p.type === "hub" || p.type === "guide") && p._depth === 1) {
      if (!entry.side || p.type === "hub") entry.side = p;
    } else if (p.type === "guide") {
      entry.guider.push(p);
    }
  }
  return [...map.values()].map((y) => ({ ...y, byer: [...y.byer.values()] }));
}

function byer() {
  const map = new Map();
  for (const y of ydelser()) {
    for (const c of y.byer) {
      if (!map.has(c.slug)) map.set(c.slug, { slug: c.slug, navn: c.navn, kommune: c.kommune, ydelser: [] });
      map.get(c.slug).ydelser.push({ ydelse: y.slug, side: c.side, undersider: c.undersider });
    }
  }
  return [...map.values()];
}

function summary(p) {
  return {
    url: p.url,
    md_url: p.md_url,
    titel: p.titel,
    beskrivelse: p.beskrivelse,
    type: p.type,
    ydelse: p._ydelse ? p._ydelse.slug : null,
    by: p._by ? p._by.slug : null,
    kommune: p.kommune || null,
    opdateret: p.opdateret,
    kilder: p.kilder,
  };
}

function brief(p) {
  return p ? { titel: p.titel, url: p.url, md_url: p.md_url } : null;
}

function matchBy(list, input) {
  const wanted = norm(input);
  if (!wanted) return null;
  return (
    list.find((x) => norm(x.slug) === wanted || norm(x.navn) === wanted) ||
    list.find((x) => norm(x.slug).startsWith(wanted) || norm(x.navn).startsWith(wanted)) ||
    null
  );
}

function pageForPath(input) {
  let value = String(input || "").trim();
  if (!value) return null;
  try {
    if (/^https?:\/\//i.test(value)) {
      const u = new URL(value);
      if (u.hostname.replace(/^www\./, "") !== new URL(SITE_URL).hostname) return null;
      value = u.pathname;
    }
  } catch (e) {
    return null;
  }
  value = value.split("#")[0].split("?")[0].replace(/index\.(md|html)$/, "");
  if (!value.startsWith("/")) value = "/" + value;
  if (!value.endsWith("/")) value += "/";
  return BY_URL.get(SITE_URL + value) || null;
}

function markdownOf(page) {
  // Stien kommer fra sider.json (aldrig fra brugerens input), så der kan kun læses sitets egne index.md-filer.
  const rel = new URL(page.md_url).pathname.replace(/^\//, "");
  return fs.readFileSync(path.join(SITE_DIR, rel), "utf8");
}

const TOOLS = [
  {
    name: "list_ydelser",
    title: "Liste over ydelser og emner",
    description:
      "Viser alle ydelser og emner, sitet har sider om (fx " + SITE.ydelseExample + "), med adresse til hovedsiden, guides og de byer, der har en lokal side.",
    inputSchema: { type: "object", properties: {}, additionalProperties: false },
  },
  {
    name: "list_byer",
    title: "Liste over byer",
    description:
      "Viser de byer, der har lokale sider, og hvilke ydelser hver by har side om. Angiv ydelse for kun at se byer med den ydelse.",
    inputSchema: {
      type: "object",
      properties: { ydelse: { type: "string", description: "Valgfri ydelse, fx " + SITE.ydelseExample + "." } },
      additionalProperties: false,
    },
  },
  {
    name: "find_side",
    title: "Find side",
    description:
      "Finder siden for en ydelse, evt. i en bestemt by, fx ydelse " + SITE.ydelseExample + " og by " + SITE.byExample + ". Giver adresser, opdateringsdato og kilder. Brug hent_side for at læse teksten.",
    inputSchema: {
      type: "object",
      properties: {
        ydelse: { type: "string", description: "Ydelse eller emne, fx " + SITE.ydelseExample + "." },
        by: { type: "string", description: "Valgfri by, fx " + SITE.byExample + ". Udelades den, returneres ydelsens hovedside." },
      },
      required: ["ydelse"],
      additionalProperties: false,
    },
  },
  {
    name: "hent_side",
    title: "Hent side som markdown",
    description: "Henter en side på " + new URL(SITE_URL).hostname + " som markdown. Angiv adressen (hel adresse eller sti, fx '" + SITE.pathExample + "').",
    inputSchema: {
      type: "object",
      properties: { url: { type: "string", description: "Adresse eller sti til en side på " + new URL(SITE_URL).hostname + "." } },
      required: ["url"],
      additionalProperties: false,
    },
  },
].map((tool) => ({ ...tool, annotations: { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false } }));

function result(data, text) {
  return { content: [{ type: "text", text: text || JSON.stringify(data, null, 2) }], ...(data ? { structuredContent: data } : {}) };
}

function toolError(message) {
  return { content: [{ type: "text", text: message }], isError: true };
}

function unknownYdelse(input) {
  return toolError(`Ukendt ydelse '${input}'. Ydelser: ${ydelser().map((x) => x.slug).join(", ")}.`);
}

function callTool(name, args) {
  args = args && typeof args === "object" ? args : {};
  if (name === "list_ydelser") {
    return result({
      ydelser: ydelser().map((y) => ({
        slug: y.slug,
        navn: y.navn,
        hovedside: brief(y.side),
        guides: y.guider.map(brief),
        byer: y.byer.map((c) => ({ slug: c.slug, navn: c.navn, url: c.side ? c.side.url : null })),
      })),
    });
  }
  if (name === "list_byer") {
    const y = args.ydelse ? matchBy(ydelser(), args.ydelse) : null;
    if (args.ydelse && !y) return unknownYdelse(args.ydelse);
    return result({
      byer: byer()
        .map((b) => ({ ...b, ydelser: b.ydelser.filter((e) => !y || e.ydelse === y.slug) }))
        .filter((b) => b.ydelser.length)
        .map((b) => ({
          slug: b.slug,
          navn: b.navn,
          kommune: b.kommune,
          ydelser: b.ydelser.map((e) => ({ ydelse: e.ydelse, side: brief(e.side), undersider: e.undersider.map(brief) })),
        })),
    });
  }
  if (name === "find_side") {
    if (!args.ydelse) return toolError("Angiv ydelse, fx " + SITE.ydelseExample + ".");
    const y = matchBy(ydelser(), args.ydelse);
    if (!y) return unknownYdelse(args.ydelse);
    if (!args.by) {
      if (!y.side) return toolError(`Der er ingen hovedside for '${y.slug}'.`);
      return result({ fundet: true, side: summary(y.side), guides: y.guider.map(brief), byer: y.byer.map((c) => c.slug) });
    }
    const city = matchBy(y.byer, args.by);
    if (!city || (!city.side && !city.undersider.length)) {
      const others = byer().filter((b) => matchBy([{ slug: b.slug, navn: b.navn }], args.by));
      const hint = y.byer.length ? `Byer med side om ${y.slug}: ${y.byer.map((c) => c.slug).join(", ")}.` : `Der er endnu ingen lokale sider om ${y.slug}.`;
      return result(
        {
          fundet: false,
          ydelse: y.slug,
          by: args.by,
          hovedside: brief(y.side),
          andre_ydelser_i_byen: others.flatMap((b) => b.ydelser.map((e) => ({ ydelse: e.ydelse, side: brief(e.side) }))),
        },
        `Ingen side om ${y.slug} i '${args.by}'. ${hint}` + (y.side ? ` Hovedsiden er ${y.side.url}.` : "")
      );
    }
    return result({
      fundet: true,
      side: city.side ? summary(city.side) : null,
      undersider: city.undersider.map(summary),
    });
  }
  if (name === "hent_side") {
    const page = pageForPath(args.url);
    if (!page) return toolError(`Fandt ingen side på '${args.url}'. Brug find_side eller list_ydelser til at finde en adresse.`);
    const markdown = markdownOf(page);
    return { content: [{ type: "text", text: markdown }], structuredContent: { url: page.url, md_url: page.md_url, opdateret: page.opdateret, markdown } };
  }
  return null;
}

function rpcError(id, code, message) {
  return { jsonrpc: "2.0", id: id === undefined ? null : id, error: { code, message } };
}

// Returnerer et svar for en forespørgsel, eller null for en notifikation/et svar.
function handleMessage(msg) {
  if (!msg || typeof msg !== "object" || Array.isArray(msg) || msg.jsonrpc !== "2.0") return rpcError(msg && msg.id, -32600, "Ugyldig JSON-RPC-besked");
  const isRequest = typeof msg.method === "string" && msg.id !== undefined && msg.id !== null;
  if (typeof msg.method !== "string") return null; // et svar fra klienten
  if (!isRequest) return null; // notifikation, fx notifications/initialized
  switch (msg.method) {
    case "initialize": {
      const asked = msg.params && msg.params.protocolVersion;
      const version = PROTOCOLS.includes(asked) ? asked : PROTOCOLS[0];
      return {
        jsonrpc: "2.0",
        id: msg.id,
        result: { protocolVersion: version, capabilities: { tools: { listChanged: false } }, serverInfo: SERVER_INFO, instructions: SITE.instructions },
      };
    }
    case "ping":
      return { jsonrpc: "2.0", id: msg.id, result: {} };
    case "tools/list":
      return { jsonrpc: "2.0", id: msg.id, result: { tools: TOOLS } };
    case "tools/call": {
      const params = msg.params || {};
      if (!TOOLS.some((t) => t.name === params.name)) return rpcError(msg.id, -32602, `Ukendt værktøj: ${params.name}`);
      let out;
      try {
        out = callTool(params.name, params.arguments);
      } catch (error) {
        out = toolError("Værktøjet fejlede. Prøv igen.");
      }
      return { jsonrpc: "2.0", id: msg.id, result: out };
    }
    case "resources/list":
      return { jsonrpc: "2.0", id: msg.id, result: { resources: [] } };
    case "prompts/list":
      return { jsonrpc: "2.0", id: msg.id, result: { prompts: [] } };
    default:
      return rpcError(msg.id, -32601, `Metoden findes ikke: ${msg.method}`);
  }
}

function setCors(res) {
  res.setHeader("Access-Control-Allow-Origin", "*");
  res.setHeader("Access-Control-Allow-Methods", "POST, GET, DELETE, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "Content-Type, Accept, Mcp-Session-Id, Mcp-Protocol-Version, Last-Event-ID");
  res.setHeader("Access-Control-Expose-Headers", "Mcp-Session-Id");
  res.setHeader("Access-Control-Max-Age", "86400");
}

function send(res, status, body) {
  res.statusCode = status;
  res.setHeader("Content-Type", "application/json; charset=utf-8");
  res.setHeader("Cache-Control", "no-store");
  res.end(JSON.stringify(body));
}

async function readBody(req) {
  if (req.body !== undefined && req.body !== null) {
    if (typeof req.body === "string") return req.body;
    if (Buffer.isBuffer(req.body)) return req.body.toString("utf8");
    return req.body; // allerede parset af platformen
  }
  const chunks = [];
  let size = 0;
  for await (const chunk of req) {
    size += chunk.length;
    if (size > 100000) throw new Error("for stor");
    chunks.push(chunk);
  }
  return Buffer.concat(chunks).toString("utf8");
}

module.exports = async function handler(req, res) {
  setCors(res);
  if (req.method === "OPTIONS") {
    res.statusCode = 204;
    return res.end();
  }
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST, OPTIONS");
    return send(res, 405, rpcError(null, -32000, `Brug POST med JSON-RPC. Beskrivelse: ${DATA.llms_txt}`));
  }
  let payload;
  try {
    const body = await readBody(req);
    payload = typeof body === "string" ? JSON.parse(body) : body;
  } catch (error) {
    return send(res, 400, rpcError(null, -32700, "Ugyldig JSON"));
  }
  if (Array.isArray(payload)) {
    if (payload.length === 0) return send(res, 400, rpcError(null, -32600, "Tom batch"));
    const replies = payload.map(handleMessage).filter((r) => r !== null);
    if (replies.length === 0) {
      res.statusCode = 202;
      return res.end();
    }
    return send(res, 200, replies);
  }
  const reply = handleMessage(payload);
  if (reply === null) {
    res.statusCode = 202;
    return res.end();
  }
  return send(res, reply.error && reply.error.code === -32600 ? 400 : 200, reply);
};
