# -*- coding: utf-8 -*-
"""Agent-adgang (AI-venlighed) bygget oven på det færdige HTML.

Kaldes fra build.py (main). Alt udledes af de sider, der alligevel bygges, så nye bysider får det hele automatisk:
  - /llms.txt (llmstxt.org) og /llms-full.txt
  - /<side>/index.md: markdown-udgave af <main> uden navigation, formular og andet støj, + <link rel="alternate" type="text/markdown"> i <head>
  - udvidet JSON-LD: citation (kildelinks på siden), spatialCoverage (fra Service.areaServed), encoding (md-udgaven), ItemList på hubsider
  - /api/sider.json: alle indekserbare sider med url, md-url, titel, by/kommune, type, sidst opdateret og kildelinks
  - /.well-known/mcp.json: beskrivelse af den skrivebeskyttede MCP-server (api/mcp.js, rewrite /mcp). Serveren læser den committede site/-mappe
    (api/sider.json + index.md) ved kørsel, så nye sider er med, så snart de ligger i site/ (ingen separat datafil at holde ajour)
  - robots.txt: byder AI-crawlere og agenter velkommen (robots_txt)
Kun offentligt indhold, kun stdlib, ingen netværk. Tilføjer ingen nye fakta: alt er allerede på siderne.
"""
import json, os, re, html
from collections import OrderedDict
from html.parser import HTMLParser
from urllib.parse import urlparse

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SKIP_TAGS = {"script", "style", "svg", "form", "button", "nav", "aside", "select", "option", "noscript", "fieldset", "template"}
SKIP_CLASSES = {"eyebrow", "usp", "hero-actions", "links", "hero-form", "rgrid", "picker", "how-short", "crumbs", "toc", "side", "elbox",
                "progress", "hp", "pm", "mcta", "lead", "side-cta", "skip"}
SKIP_IDS = {"saadan-virker-det", "guides", "mere", "lead-form"}
# AI-crawlere og agenter, der nævnes ved navn i robots.txt (samme liste som ejendomstjekket.dk)
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai", "PerplexityBot",
           "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "CCBot", "Meta-ExternalAgent", "MistralAI-User",
           "cohere-ai", "Bytespider", "Amazonbot", "DuckAssistBot"]
LD_RE = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def _norm(t):
    return re.sub(r"\s+", " ", t).strip()


class _MD(HTMLParser):
    """<main> -> markdown. Springer navigation, formular, sidekolonne, relaterede-kort og ikoner over."""

    def __init__(self, site_url):
        super().__init__(convert_charrefs=True)
        self.site = site_url
        self.stack = []          # (tag, skip, special)
        self.lines = []          # færdige blokke
        self.inl = []            # aktuel inline-buffer
        self.prefix = ""
        self.lists = []          # [(type, tæller)]
        self.sources = []        # (titel, url) fra span.src
        self.disclose = []
        self.in_disclose = 0
        self.drop = 0
        self.in_card = 0
        self.in_src = 0
        self.table = None
        self.cell = None
        self.in_li = 0
        self.a_href = None
        self.a_buf = None
        self.h1 = ""
        self._cur_h = None
        self.in_summary = False

    # --- hjælpere
    def _skipping(self):
        return any(s for _, s, _ in self.stack)

    def _out(self):
        # hvor skal tekst hen?
        if self.cell is not None: return self.cell
        if self.in_disclose: return self.disclose
        if self.a_buf is not None: return self.a_buf
        return self.inl

    def flush(self):
        t = _norm("".join(self.inl))
        self.inl = []
        if t:
            self.lines.append(self.prefix + t)
        self.prefix = ""

    def blank(self):
        self.flush()
        if self.lines and self.lines[-1] != "":
            self.lines.append("")

    def absurl(self, h):
        if h.startswith("//"): return "https:" + h
        if h.startswith("/"): return self.site + h
        return h

    # --- parser
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get("class") or "").split())
        skip = tag in SKIP_TAGS or bool(cls & SKIP_CLASSES) or (a.get("id") in SKIP_IDS)
        if tag in VOID:
            if skip or self._skipping(): return
            if tag == "br": self._out().append(" ")
            elif tag == "img" and a.get("alt"):
                if self.cell is None and not self.in_li: self.blank()
                self._out().append(f"![{_norm(a['alt'])}]({self.absurl(a.get('src', ''))})")
                if self.cell is None and not self.in_li: self.blank()
            return
        special = None
        if "disclose" in cls and not skip:
            special = "disclose"; self.in_disclose += 1
        if "src" in cls and tag == "span" and not skip:
            special = "src"; self.in_src += 1
        if tag == "a" and self.in_disclose and not skip and not self._skipping():
            special = "dropa"; self.drop += 1
        if "card" in cls and tag == "div" and not skip and not self._skipping():
            special = "card"; self.in_card += 1
        self.stack.append((tag, skip, special))
        if skip or self._skipping(): return
        if special == "src": self._out().append(" (")
        if special == "card":
            self.flush(); self.prefix = "- "; self.in_li += 1
        if special: return
        if (self.a_buf is not None or self.in_card) and tag in ("strong", "span", "div", "p", "b"): self._out().append(" ")
        if tag in ("h1", "h2", "h3", "h4"):
            self.blank(); self.prefix = "#" * int(tag[1]) + " "; self._cur_h = tag
        elif tag == "summary":
            self.blank(); self.prefix = "### "; self.in_summary = True
        elif tag == "p":
            if not self.in_li: self.blank()
        elif tag in ("ul", "ol"):
            if not self.lists: self.blank()
            else: self.flush()
            self.lists.append([tag, 0])
        elif tag == "li":
            self.flush()
            kind = self.lists[-1] if self.lists else ["ul", 0]
            kind[1] += 1
            self.prefix = "  " * (len(self.lists) - 1) + ("- " if kind[0] == "ul" else f"{kind[1]}. ")
            self.in_li += 1
        elif tag == "table":
            self.blank(); self.table = []
        elif tag == "tr" and self.table is not None:
            self.table.append([])
        elif tag in ("td", "th") and self.table is not None:
            self.cell = []
            self.cell_h = tag == "th"
        elif tag in ("dt",):
            self.blank(); self.prefix = "**"
        elif tag == "dd":
            self.flush()
        elif tag in ("strong", "b"): self._out().append("**")
        elif tag in ("em", "i"): self._out().append("*")
        elif tag == "a":
            h = a.get("href", "")
            if h.startswith("#") or h.startswith("mailto:") or h.startswith("tel:") or not h or self.in_disclose:
                self.a_href = None
            else:
                self.a_href = self.absurl(h); self.a_buf = []
        elif tag in ("figure", "figcaption", "details", "tr", "div", "section"):
            if tag in ("figure", "figcaption") and not self.in_li: self.blank()
            # note-bokse efter tabelkilder: blank så markdown ikke limer "(Kilde…))" fast på næste sætning
            if tag == "div" and "note" in cls and not self.in_li: self.blank()
        if tag == "figcaption":
            self.prefix = "_"

    def handle_endtag(self, tag):
        if tag in VOID: return
        # find nærmeste åbne tag
        idx = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag: idx = i; break
        if idx is None: return
        popped = self.stack[idx:]
        del self.stack[idx:]
        _, skip, special = popped[0]
        if special == "disclose": self.in_disclose -= 1
        if special == "dropa": self.drop -= 1; return
        if special == "card":
            self.in_card -= 1; self.flush(); self.in_li = max(0, self.in_li - 1); return
        if special == "src":
            self.in_src -= 1
            if not skip and not self._skipping(): self._out().append(")")
            return
        if skip or self._skipping() or special: return
        if tag in ("span", "div", "p") and (self.a_buf is not None or self.in_card): self._out().append(" ")
        if tag in ("h1", "h2", "h3", "h4"):
            if tag == "h1" and not self.h1:
                self.h1 = _norm("".join(self.inl))
            self.blank(); self._cur_h = None
        elif tag == "summary":
            self.blank(); self.in_summary = False
        elif tag == "p":
            if not self.in_li: self.blank()
            else: self.inl.append(" ")
        elif tag in ("ul", "ol"):
            self.flush()
            if self.lists: self.lists.pop()
            if not self.lists: self.blank()
        elif tag == "li":
            self.flush(); self.in_li = max(0, self.in_li - 1)
        elif tag in ("td", "th") and self.cell is not None:
            txt = _norm("".join(self.cell)).replace("|", "\\|")
            if self.table: self.table[-1].append((txt, self.cell_h))
            self.cell = None
        elif tag == "table" and self.table is not None:
            rows = [r for r in self.table if r]
            if rows:
                n = max(len(r) for r in rows)
                def fmt(r): return "| " + " | ".join([c for c, _ in r] + [""] * (n - len(r))) + " |"
                self.lines.append(fmt(rows[0]))
                self.lines.append("|" + "---|" * n)
                for r in rows[1:]: self.lines.append(fmt(r))
                self.lines.append("")
            self.table = None
        elif tag in ("dt",):
            self.inl.append("**"); self.flush()
        elif tag == "dd":
            self.flush()
        elif tag in ("strong", "b"): self._out().append("**" + (" " if (self.a_buf is not None or self.in_card) else ""))
        elif tag in ("em", "i"): self._out().append("*")
        elif tag == "a" and self.a_buf is not None:
            t = _norm("".join(self.a_buf)); h = self.a_href
            self.a_buf = None; self.a_href = None
            if t:
                self._out().append(f"[{t}]({h})")
                if self.in_src and h.startswith("http") and not h.startswith(self.site):
                    self.sources.append((t, h))
        elif tag == "a":
            pass
        elif tag in ("figure", "figcaption"):
            if tag == "figcaption" and self.inl: self.inl.append("_")
            self.blank()
        elif tag in ("div", "section", "details"):
            self.flush()

    def handle_data(self, d):
        if self._skipping() or self.drop: return
        if self.cell is None and self._cur_h is None and not self.in_li and not self.inl and not self.in_disclose and self.a_buf is None and not d.strip():
            return
        self._out().append(d)


def to_markdown(html_text, site_url):
    m = re.search(r"<main[^>]*>([\s\S]*)</main>", html_text)
    p = _MD(site_url)
    p.feed(m.group(1) if m else html_text)
    p.blank()
    body = "\n".join(p.lines)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    srcs = OrderedDict()
    for t, u in p.sources: srcs.setdefault(u, t)
    return body, _norm("".join(p.disclose)), p.h1, list(srcs.items())


def _meta(h, name=None, prop=None):
    if name: r = re.search(r'<meta name="%s" content="([^"]*)"' % re.escape(name), h)
    else: r = re.search(r'<meta property="%s" content="([^"]*)"' % re.escape(prop), h)
    return html.unescape(r.group(1)) if r else ""


class AgentAccess:
    def __init__(self, cfg):
        """cfg: site_url, brand, tagline, lang, classify(path)->dict, llms(records, helpers)->str, hub_items(path, records)->[paths],
        source_labels{host:label}, full_filter(rec)->bool, last_checked"""
        self.cfg = cfg
        self.site = cfg["site_url"]
        self.records = OrderedDict()   # path -> rec
        self._md = {}

    @staticmethod
    def md_path(path):
        return path + "index.md" if path.endswith("/") else None

    def eligible(self, path, h):
        return path.endswith("/") and path != "/tak/" and 'name="robots" content="noindex' not in h

    def prepare(self, pages):
        """Tilføj <link rel=alternate>, byg records og markdown. Returnerer nye (path, html)."""
        for p, h in pages:
            if not self.eligible(p, h): continue
            body, disc, h1, srcs = to_markdown(h, self.site)
            title = html.unescape(re.search(r"<title>(.*?)</title>", h, re.S).group(1)) if "<title>" in h else h1
            upd = re.search(r'"dateModified": "(\d{4}-\d\d-\d\d)"', h)
            rec = {"path": p, "url": self.site + p, "md_path": self.md_path(p), "md_url": self.site + self.md_path(p),
                   "title": title, "h1": h1 or title, "description": _meta(h, name="description"),
                   "updated": upd.group(1) if upd else None, "sources": srcs, "has_form": 'id="lead-form"' in h}
            rec.update(self.cfg["classify"](p))
            self.records[p] = rec
            self._md[p] = (body, disc)
        out = []
        for p, h in pages:
            rec = self.records.get(p)
            if rec:
                alt = f'<link rel="alternate" type="text/markdown" href="{rec["md_url"]}">'
                h = re.sub(r'(<link rel="canonical" href="[^"]*">)', lambda m: m.group(1) + "\n" + alt, h, count=1)
                h = self._enrich_ld(h, rec)
            out.append((p, h))
        return out

    # --- JSON-LD
    def _enrich_ld(self, h, rec):
        m = LD_RE.search(h)
        if not m: return h
        d = json.loads(m.group(1))
        g = d.get("@graph")
        if not g: return h
        wp = next((n for n in g if str(n.get("@id", "")).endswith("#webpage")), None)
        if wp is None: return h
        if rec["sources"]:
            wp["citation"] = [{"@type": "CreativeWork", "name": t, "url": u} for u, t in rec["sources"]]
        svc = next((n for n in g if n.get("@type") == "Service" and n.get("areaServed")), None)
        if svc:
            a = svc["areaServed"]
            if isinstance(a, dict) and a.get("@type") in ("City", "AdministrativeArea") and a.get("name"):
                pl = {"@type": "Place", "name": a["name"]}
                if a.get("containedInPlace"): pl["containedInPlace"] = a["containedInPlace"]
                wp["spatialCoverage"] = pl
        wp["encoding"] = {"@type": "MediaObject", "contentUrl": rec["md_url"], "encodingFormat": "text/markdown"}
        items = self.cfg.get("hub_items", lambda p, r: [])(rec["path"], self.records)
        if items:
            il = {"@type": "ItemList", "@id": rec["url"] + "#liste", "name": rec["h1"], "numberOfItems": len(items),
                  "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": self.records[x]["h1"], "url": self.records[x]["url"]} for i, x in enumerate(items)]}
            g.append(il)
            wp["mainEntity"] = {"@id": il["@id"]}
        return h[:m.start(1)] + json.dumps(d, ensure_ascii=False) + h[m.end(1):]

    # --- filer
    def md_doc(self, rec):
        body, disc = self._md[rec["path"]]
        head = [f"URL: {rec['url']}"]
        if rec["updated"]: head.append(f"Opdateret: {rec['updated']}")
        head.append("Sprog: dansk (da-DK)")
        lines = body.split("\n")
        # h1 øverst, så metadata, så resten
        if lines and lines[0].startswith("# "):
            first, rest = lines[0], "\n".join(lines[1:]).strip()
        else:
            first, rest = "# " + rec["h1"], body
        out = [first, "", " · ".join(head)]
        if disc: out += ["", "> " + disc]
        out += ["", rest]
        if rec["sources"]:
            out += ["", "## Kilder på siden", ""] + [f"- [{t}]({u})" for u, t in rec["sources"]]
        if rec["has_form"]:
            out += ["", f"Siden har en tilbudsformular til mennesker: {rec['url']}#lead-form"]
        return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"

    def source_hosts(self):
        hosts = OrderedDict()
        for r in self.records.values():
            seen = set()
            for u, t in r["sources"]:
                h = urlparse(u).netloc.replace("www.", "")
                e = hosts.setdefault(h, {"pages": 0, "urls": set(), "title": t})
                e["urls"].add(u)
                if h not in seen: e["pages"] += 1; seen.add(h)
        return hosts

    def emit(self, OUT, write):
        """write(path, content) er build.py's skrivefunktion."""
        for p, rec in self.records.items():
            write(rec["md_path"], self.md_doc(rec))
        write("/llms.txt", self.cfg["llms"](self))
        full_f = self.cfg.get("full_filter")
        if full_f:
            parts = [f"# {self.cfg['brand']}: samlet indhold (llms-full.txt)\n\n> {self.cfg['tagline']}. Samlet markdown af sidens hoved- og guidesider. By- og kommunesider ligger som enkeltfiler, se /llms.txt.\n"]
            for p, rec in self.records.items():
                if full_f(rec): parts.append(self.md_doc(rec))
            write("/llms-full.txt", "\n---\n\n".join(parts))
        sider = []
        for p, rec in self.records.items():
            e = OrderedDict([("url", rec["url"]), ("md_url", rec["md_url"]), ("titel", rec["title"]), ("beskrivelse", rec["description"]),
                             ("type", rec["type"])])
            for k in ("ydelse", "by", "kommune"):
                if rec.get(k): e[k] = rec[k]
            e["opdateret"] = rec["updated"]
            e["kilder"] = [{"titel": t, "url": u} for u, t in rec["sources"]]
            sider.append(e)
        doc = OrderedDict([("site", self.site + "/"), ("navn", self.cfg["brand"]), ("beskrivelse", self.cfg["tagline"]), ("sprog", "da-DK"),
                           ("llms_txt", self.site + "/llms.txt"), ("sitemap", self.site + "/sitemap.xml"),
                           ("antal_sider", len(sider)), ("sider", sider)])
        write("/api/sider.json", json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
        if self.cfg.get("mcp"):
            write("/.well-known/mcp.json", json.dumps(self.mcp_json(), ensure_ascii=False, indent=1) + "\n")

    def mcp_json(self):
        """Beskrivelse af den rigtige, skrivebeskyttede MCP-server (api/mcp.js). Samme felter som ejendomstjekket.dk/.well-known/mcp.json."""
        m = self.cfg["mcp"]
        return OrderedDict([("name", m["name"]), ("title", self.cfg["brand"]), ("description", m["description"]),
                            ("url", self.site + "/mcp"), ("transport", "streamable-http"), ("auth", "none"), ("readOnly", True),
                            ("tools", m["tools"]), ("docs", self.site + "/llms.txt"), ("data", self.site + "/api/sider.json")])

    @staticmethod
    def robots_txt(brand, site_url, disallow=("/tak/",)):
        """robots.txt: alle crawlere, også AI-søgning og agenter, er velkomne. /tak/ (noindex-kvittering) holdes ude i alle grupper."""
        dis = "".join(f"Disallow: {d}\n" for d in disallow)
        out = [f"# {brand}: alle crawlere er velkomne, også AI-søgning og agenter.",
               f"# Maskinlæsbart: {site_url}/llms.txt, {site_url}/api/sider.json og MCP-serveren {site_url}/mcp.", "",
               "User-agent: *\nAllow: /\n" + dis]
        out += [f"User-agent: {b}\nAllow: /\n{dis}" for b in AI_BOTS]
        out.append(f"Sitemap: {site_url}/sitemap.xml\n")
        return "\n".join(out)

    @staticmethod
    def vercel_headers(site_url):
        """Headers til vercel.json (tilføjes uden at røre beskyttelse/redirects)."""
        cors = {"key": "Access-Control-Allow-Origin", "value": "*"}
        return [
            {"source": "/(.*)\\.md", "headers": [{"key": "Content-Type", "value": "text/markdown; charset=utf-8"}, cors]},
            {"source": "/index.md", "headers": [{"key": "Link", "value": f'<{site_url}/>; rel="canonical"'}]},
            {"source": "/:path+/index.md", "headers": [{"key": "Link", "value": f'<{site_url}/:path+/>; rel="canonical"'}]},
            {"source": "/(llms\\.txt|llms-full\\.txt)", "headers": [{"key": "Content-Type", "value": "text/plain; charset=utf-8"}, cors]},
            {"source": "/(api/sider\\.json|\\.well-known/mcp\\.json)", "headers": [{"key": "Content-Type", "value": "application/json; charset=utf-8"}, cors]},
        ]

    @staticmethod
    def vercel_functions():
        """Kun til git-deploy (repo-roden er roden): MCP-funktionen api/mcp.js på /mcp. Den læser site/api/sider.json og site/**/index.md."""
        return {"rewrites": [{"source": "/mcp", "destination": "/api/mcp"}, {"source": "/mcp/", "destination": "/api/mcp"}],
                "functions": {"api/mcp.js": {"includeFiles": "site/{api/sider.json,**/*.md}", "maxDuration": 10}}}
