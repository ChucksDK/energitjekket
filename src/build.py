# -*- coding: utf-8 -*-
"""Statisk site-generator. Kør: python3 build.py  ->  skriver til ../site/"""
import json, os, re, shutil, html
import datetime as dt
from config import *
from data import CONTACTS, S, SERVICES, CITIES, SOL_PRICE_ROWS, VP_PRICE_ROWS, SOL_GENERAL_FAQ, VP_GENERAL_FAQ
from data_sub import SOL_REG, FV_PAGE, NATIONAL, FV_PRICES, FV_AVG, FV_COMPARE_ROWS
import data_local as L
S.update(L.LOCAL_S)
from data_topics import TOPIC_S, T as TOPICS, NAV as TOPIC_NAV
S.update(TOPIC_S)
NATIONAL.update(TOPICS)
import data_elbil as ELB
S.update(ELB.ELBIL_S)
TOPIC_S.update(ELB.ELBIL_S)
NATIONAL.update(ELB.T)
ELBIL_NAV = ELB.NAV_ELBIL
import visuals as V
from calc_js import CALC_JS, ELBIL_CALC_JS
import elpris as EL
S.update(EL.SOURCES)
S["cvr_virk"] = TOPIC_S["cvr_virk"]

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
OTHER = {"solceller": "varmepumpe", "varmepumpe": "solceller"}
CITY_SERVICES = ("solceller", "varmepumpe")  # bysider; ladeboks er national sektion uden bysider

def esc(t): return html.escape(t, quote=True)
def strip(t): return re.sub(r"<[^>]+>", "", t)
def lead_html(t):
    """City lead may contain trusted <a>/<strong> from data.py; escape only when it is plain text."""
    if "<a " in t or "<strong>" in t: return t
    return esc(t)
def url(path): return SITE_URL + path
def has_vp(c): return CITIES[c].get("vp_page", True)
def p_city(svc, c):
    """Byer med >90 % fjernvarme (vp_page False) har ingen selvstændig varmepumpe-byside: alle links går til fjernvarme-eller-varmepumpe-siden."""
    if svc == "varmepumpe" and not has_vp(c): return p_fv(c)
    return f"/{svc}/{c}/"
def p_hub(svc): return f"/{svc}/"
def p_reg(c): return f"/solceller/{c}/regler-og-byggetilladelse/"
def p_fv(c): return f"/varmepumpe/{c}/fjernvarme-eller-varmepumpe/"
NUMW = {2: "to", 3: "tre", 4: "fire", 5: "fem", 6: "seks", 7: "syv", 8: "otte", 9: "ni", 10: "ti", 11: "elleve", 12: "tolv", 13: "tretten", 14: "fjorten", 15: "femten", 16: "seksten"}
def n_byer(): return f"{len(CITIES)} byer"
def city_list(): ns = [CITIES[c]["name"] for c in CITIES]; return ", ".join(ns[:-1]) + " og " + ns[-1]
def fit_desc(full, short):
    """Beskrivelse med alle bynavne, så længe den holder sig under 160 tegn; ellers den korte udgave med antal byer."""
    return full if len(full) <= 160 else short
def p_sub(svc, c): return p_reg(c) if svc == "solceller" else p_fv(c)
def sub_label(svc, c):
    n = CITIES[c]["name"]
    return f"Solceller i {n}: regler og byggetilladelse" if svc == "solceller" else f"Fjernvarme eller varmepumpe i {n}?"
def is_ph(v): return str(v).startswith("[")
# FAQ der flyttes fra undersiden til bysiden (så samme spørgsmål ikke står to steder)
SOL_BORROW = {c: (2 if c == "odense" else 1) for c in CITIES}
VP_BORROW = {c: None for c in CITIES}  # VP-bysider får i stedet en lokal fjernvarmepris-boks
NAT_CORE = {"solceller": [("/solceller/pris/", "Solceller pris 2026", "Pris pr. kWp og m², ekstraposter og tilbagebetaling."),
                           ("/solceller/med-batteri/", "Solceller med batteri", "Hvad et batteri koster, og hvornår det kan betale sig.")],
             "varmepumpe": [("/varmepumpe/pris/", "Luft til vand-varmepumpe pris", "Pris inkl. montering, drift pr. år og tilskud."),
                            ("/varmepumpe/tilskud/", "Varmepumpepuljen", "Lukket i 2026, forlænges i 2027.")]}
# v7: alle guides (kerne + nye emnesider). NAT_CORE bruges i bysidernes guides-blok for at holde ligheden lav.
NAT_LINKS = {svc: NAT_CORE[svc] + [(u, t, d) for u, t, d, _ in TOPIC_NAV[svc]] for svc in NAT_CORE}
CALC = ("/beregner/", "Beregner: kan det betale sig?", "Regn selv på tilbagebetalingen for solceller og varmepumpe.")
def checked_c(c):
    """Faktatjek-dato for en by: byens egen 'updated' (daglig rutine), ellers den fælles LAST_CHECKED."""
    return CITIES[c]["updated"][0] if CITIES[c].get("updated") else LAST_CHECKED
def page_upd(g=None, c=None):
    """(synlig dato, ISO) til 'Opdateret' og dateModified."""
    if g and g.get("updated"): return g["updated"]
    if c and CITIES[c].get("updated"): return CITIES[c]["updated"]
    return (LAST_UPDATED, LAST_UPDATED_ISO)

def src_links(keys):
    if not keys: return ""
    parts = [f'<a href="{esc(S[k][1])}" target="_blank" rel="noopener nofollow">{esc(S[k][0])}</a>' for k in keys]
    return '<span class="src">Kilde: ' + "; ".join(parts) + "</span>"

def city_label(svc, c):
    n = CITIES[c]["name"]
    if svc == "varmepumpe" and not has_vp(c): return f"Fjernvarme eller varmepumpe i {n}"
    return f"Solceller i {n}" if svc == "solceller" else f"Varmepumpe i {n}"


def crumb_name(n, p):
    """31/10 2026: forsiden hedder brandnavnet i brødkrummen, så ankerteksten til / er "Energitjekket" (brand-SEO).
    30/11 2026: /varmepumpe/ hedder "Varmepumpe" i brødkrummen (brief 1d), men "Luft til vand-varmepumpe" ellers."""
    if p == "/" and n == "Forside": return BRAND
    if p == "/varmepumpe/" and n == "Luft til vand-varmepumpe": return "Varmepumpe"
    return n
def ld_breadcrumbs(items):
    return {"@type": "BreadcrumbList", "@id": url(items[-1][1]) + "#breadcrumbs",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": crumb_name(n, p), "item": url(p)} for i, (n, p) in enumerate(items)]}

def ld_org():
    o = {"@type": "Organization", "@id": SITE_URL + "/#org", "name": BRAND, "url": SITE_URL + "/", "description": BRAND_TAGLINE}
    if not is_ph(COMPANY_NAME): o["legalName"] = COMPANY_NAME
    if not is_ph(CVR): o["vatID"] = "DK" + CVR; o["identifier"] = {"@type": "PropertyValue", "propertyID": "CVR", "value": CVR}
    if not is_ph(COMPANY_ADDRESS):
        o["address"] = {"@type": "PostalAddress", "streetAddress": COMPANY_STREET, "postalCode": COMPANY_ZIP, "addressLocality": COMPANY_CITY, "addressCountry": "DK"}
    if not is_ph(CONTACT_PHONE): o["telephone"] = "+45 " + CONTACT_PHONE
    if not is_ph(CONTACT_EMAIL): o["email"] = CONTACT_EMAIL
    o["foundingDate"] = COMPANY_FOUNDED
    o["sameAs"] = [CVR_URL]
    o["logo"] = {"@type": "ImageObject", "url": SITE_URL + "/og/logo.png", "width": 512, "height": 512}
    return o

def ld_faq(path, faqs):
    return {"@type": "FAQPage", "@id": url(path) + "#faq",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a, _ in faqs]}

def faq_html(faqs):
    out = ['<div class="faq">']
    for q, a, k in faqs:
        out.append(f'<details><summary>{esc(q)}</summary><p>{a} {src_links(k)}</p></details>')
    out.append("</div>")
    return "".join(out)


# ---------- ikoner (inline SVG, ingen billeder) ----------
ICONS = {
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 "pump": '<rect x="2" y="5" width="20" height="14" rx="2"/><circle cx="9" cy="12" r="4"/><path d="M9 8v8M5 12h8M16 9h3M16 12h3M16 15h3"/>',
 "pin": '<path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 "book": '<path d="M4 19.5V5a2 2 0 0 1 2-2h14v16H6a2 2 0 0 0-2 2.5z"/><path d="M8 7h8M8 11h6"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
 "close": '<path d="M6 6l12 12M18 6 6 18"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
 "coins": '<circle cx="9" cy="9" r="6"/><path d="M15.5 9.6a6 6 0 1 1-5.9 5.9"/>',
 "battery": '<rect x="2" y="7" width="17" height="10" rx="2"/><path d="M22 11v2M6 10v4M10 10v4"/>',
 "gift": '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M5 12v9h14v-9M12 8S10 3 7.5 4.5 9 8 12 8zM12 8s2-5 4.5-3.5S15 8 12 8z"/>',
 "building": '<path d="M3 21h18M5 21V9l7-5 7 5v12M9 21v-6h6v6"/>',
 "flame": '<path d="M12 22a7 7 0 0 0 7-7c0-4-3-6-4-10-2 2-3 4-3 6-1-1-2-2-2-4-2 2-5 5-5 8a7 7 0 0 0 7 7z"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "list": '<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>',
 "share": '<path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7M12 3v12M7 8l5-5 5 5"/>',
 "calc": '<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M8 6h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 18h8"/>',
 "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 "scale": '<path d="M12 3v18M5 21h14M6 7h12M6 7l-3 7a3 3 0 0 0 6 0zM18 7l-3 7a3 3 0 0 0 6 0z"/>',
}
def ic(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'
SVC_IC = {"solceller": "sun", "varmepumpe": "pump"}
NAT_IC = {"/solceller/pris/": "coins", "/solceller/med-batteri/": "battery", "/varmepumpe/pris/": "coins", "/varmepumpe/tilskud/": "gift", "/beregner/": "calc", "/elpris/": "bolt"}
NAT_IC.update({u: i for svc in TOPIC_NAV for u, _, _, i in TOPIC_NAV[svc]})
NAT_IC.update({u: i for u, _, _, i in ELBIL_NAV})

def slug(t):
    t = strip(t).lower()
    for a, b in (("æ", "ae"), ("ø", "oe"), ("å", "aa")): t = t.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:48]

LOGO = '<svg class="logo-mark" width="30" height="30" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#0B4F43"/><circle cx="16" cy="16" r="5.5" fill="#F5C518"/><path d="M16 4.5v3M16 24.5v3M4.5 16h3M24.5 16h3M7.9 7.9l2.1 2.1M22 22l2.1 2.1M7.9 24.1 10 22M22 10l2.1-2.1" stroke="#F5C518" stroke-width="2" stroke-linecap="round"/></svg>'
ICONS["lock"] = '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>'
ICONS["search"] = '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>'

# ---------- layout (design 9.12.2026: se DESIGN.md) ----------
def p_offer(svc, c=None):
    """Tilbudssiden for en ydelse; ?by= vælger byen på forhånd i formularen."""
    return f"/{svc}/tilbud/" + (f"?by={c}" if c else "")

def menu(section):
    def cur(k): return ' aria-current="true"' if section == k else ""
    def dd(key, href, label, panel, cls="dd"):
        return (f'<li class="{cls}"><div class="dd-row"><a class="top" href="{href}"{cur(key)}>{label}</a>'
                f'<button class="dd-t" type="button" aria-expanded="false" aria-label="Vis undermenu: {label}">{ic("chev")}</button></div>'
                f'<div class="panel">{panel}</div></li>')
    def svc_panel(svc):
        s = SERVICES[svc]
        cities = "".join(f'<li><a href="{p_city(svc, c)}">{ic("pin")}{esc(CITIES[c]["name"])}</a></li>' for c in CITIES)
        guides = "".join(f'<li><a href="{u}">{ic(NAT_IC[u])}{esc(t)}</a></li>' for u, t, _ in NAT_LINKS[svc] + [CALC])
        return (f'<div class="pcol"><p class="ph">{esc(s["name"])} i din by</p><ul class="pcities">{cities}</ul></div>'
                f'<div class="pcol"><p class="ph">Guides</p><ul>{guides}<li><a href="{p_hub(svc)}">{ic("list")}Overblik: alle {len(CITIES)} byer</a></li></ul></div>')
    def elbil_panel():
        guides = "".join(f'<li><a href="{u}">{ic(NAT_IC.get(u, "bolt"))}{esc(t)}</a></li>' for u, t, _, _ in ELBIL_NAV)
        return (f'<div class="pcol"><p class="ph">Opladning af elbil</p><ul>{guides}</ul></div>'
                f'<div class="pcol"><p class="ph">Kom i gang</p><ul>'
                f'<li><a href="/ladeboks/tilbud/">{ic("doc")}Få tilbud på ladeboks</a></li>'
                f'<li><a href="/opladning-af-elbil/beregner/">{ic("calc")}Behovsberegner</a></li>'
                f'<li><a href="/elpris/">{ic("bolt")}Elpris i dag</a></li></ul></div>')
    byer = "".join(f'<li><a href="{p_city("solceller", c)}">{esc(CITIES[c]["name"])}</a></li>' for c in CITIES)
    return ('<ul class="mnav">'
            + dd("solceller", "/solceller/", "Solceller", svc_panel("solceller"), "dd dd-wide")
            + dd("varmepumpe", "/varmepumpe/", "Varmepumpe", svc_panel("varmepumpe"), "dd dd-wide")
            + dd("elbil", "/opladning-af-elbil/", "Elbil", elbil_panel(), "dd dd-wide")
            + f'<li class="dd"><div class="dd-row"><a class="top" href="/elpris/"{cur("elpris")}>Elpris i dag</a></div></li>'
            + dd("byer", "/#byer", "Byer", f'<p class="ph">Vælg din by</p><ul class="pcities">{byer}</ul>', "dd dd-byer")
            + '</ul>')

OG_USED = {}
def og_spec(path, title):
    parts = path.strip("/").split("/")
    if path == "/": return "forside", "Solceller og varmepumpe: lokale regler og tilbud i din by", "Regler, fjernvarme, tilskud og priser med kilder", "both"
    if path in NATIONAL:
        g = NATIONAL[path]
        motif = "sol" if g["svc"] == "solceller" else ("vp" if g["svc"] == "varmepumpe" else "both")
        return "guide-" + "-".join(parts), g["h1"], g.get("og_sub") or (("Tilbud: " if path.endswith("/tilbud/") else "Guide: ") + SERVICES[g["svc"]]["name"]), motif
    if path == "/elpris/": return "elpris", "Elprisen i dag og i morgen", "Spotpris og anslået samlet pris i DK1 og DK2", "both"
    if path == "/beregner/": return "beregner", "Beregner: kan solceller og varmepumpe betale sig?", "Ret selv tallene. Alle antagelser har en kilde.", "both"
    if len(parts) >= 2 and parts[1] in CITIES:
        c = parts[1]; return "by-" + c, f"Solceller og varmepumpe i {CITIES[c]['name']}", f"Regler, fjernvarme og tilbud i {CITIES[c]['kommune']}", "both"
    if len(parts) == 1 and parts[0] in SERVICES:
        return "hub-" + parts[0], SERVICES[parts[0]]["hub_title"], f"Lokale regler og tilbud i {len(CITIES)} byer", "sol" if parts[0] == "solceller" else "vp"
    return "energitjekket", BRAND, BRAND_TAGLINE, "both"

def head(title, desc, path, graph, noindex=False, section=None, cta=("/#start", "Få tilbud"), focus=None):
    """focus: tekst til en fokuseret side uden menu (tilbudsformular og tak-side), fx "Krypteret"."""
    ok, ot, osub, motif = og_spec(path, title)
    OG_USED[ok] = (ot, osub, motif)
    og_img = f"{SITE_URL}/og/{ok}.png"
    robots = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    ld = f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False)}</script>' if graph else ""
    nav = (f'<p class="hdr-note">{ic("lock")}{esc(focus)}</p>' if focus else "") if focus is not None else (
        f'<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">{ic("menu", "ic i-open")}{ic("close", "ic i-close")}<span>Menu</span></button>'
        f'<nav id="menu" class="menu" aria-label="Hovedmenu">{menu(section)}<a class="btn hdr-cta" href="{cta[0]}">{esc(cta[1])}</a></nav>')
    return f"""<!doctype html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url(path)}">
{robots}
<meta property="og:type" content="website">
<meta property="og:locale" content="da_DK">
<meta property="og:site_name" content="{esc(BRAND)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url(path)}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(ot)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_img}">
<meta name="twitter:image:alt" content="{esc(ot)}">
<meta name="theme-color" content="#0B4F43">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/figtree-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<script>document.documentElement.classList.add('js')</script>
{ld}
</head>
<body{' class="focus-page"' if focus is not None else ''}>
<a class="skip" href="#main">Spring til indhold</a>
<header class="site-header"><div class="wrap hdr">
<a class="logo" href="/" aria-label="{esc(BRAND)}, forside">{LOGO}<span>{esc(BRAND)}</span></a>
{nav}
</div></header>
"""

def footer(mcta=None):
    def col(h, items, href=None):
        hh = f'<a href="{href}">{esc(h)}</a>' if href else esc(h)
        return f'<nav aria-label="{esc(h)}"><p class="fh">{hh}</p><ul>' + "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in items) + '</ul></nav>'
    sol = [(u, t) for u, t, _ in NAT_LINKS["solceller"]]
    vp = [(u, t) for u, t, _ in NAT_LINKS["varmepumpe"]]
    elbil = [(u, t) for u, t, _, _ in ELBIL_NAV]
    tools = [(EL_URL[0], "Elpris i dag"), (CALC[0], "Beregner"), ("/opladning-af-elbil/beregner/", "Ladeboks-beregner"), ("/#byer", f"Alle {len(CITIES)} byer")]
    om = [("/om-os/", "Om os og metode"), ("/privatlivspolitik/", "Privatlivspolitik")]
    grp = lambda h, items: f'<details><summary class="fh">{esc(h)} ({len(items)})</summary><ul>' + "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in items) + '</ul></details>'
    cities = (grp("Solceller i din by", [(p_city("solceller", c), f"Solceller {CITIES[c]['name']}") for c in CITIES])
              + grp("Regler og byggetilladelse", [(p_reg(c), f"Regler {CITIES[c]['name']}") for c in CITIES])
              + grp("Varmepumpe i din by", [(p_city("varmepumpe", c), f"Varmepumpe {CITIES[c]['name']}") for c in CITIES if has_vp(c)])
              + grp("Fjernvarme eller varmepumpe", [(p_fv(c), f"Fjernvarme eller varmepumpe {CITIES[c]['name']}") for c in CITIES]))
    bar = (f'<div class="mcta" id="mcta"><a class="btn btn-lg" href="{mcta[0]}">{esc(mcta[1])}</a></div>') if mcta else ""
    return f"""<footer class="site-footer"><div class="wrap">
<div class="fgrid">
<div class="fbrand"><a class="logo" href="/">{LOGO}<span>{esc(BRAND)}</span></a><p>{esc(BRAND_TAGLINE)}.</p>
<p>{esc(BRAND)} er en formidlingstjeneste. Vi er ikke selv installatør og udfører ikke arbejdet. {esc(TRUST_TEXT)}</p>
<p class="nap">{esc(COMPANY_NAME)}, <a href="{CVR_URL}" target="_blank" rel="noopener nofollow">CVR {esc(CVR)}</a><br>{esc(COMPANY_ADDRESS)}<br><a href="mailto:{esc(CONTACT_EMAIL)}">{esc(CONTACT_EMAIL)}</a>, {esc(CONTACT_PHONE)}</p></div>
{col("Solceller", sol, "/solceller/")}
{col("Varmepumpe", vp, "/varmepumpe/")}
{col("Elbil", elbil, "/opladning-af-elbil/")}
{col("Værktøjer", tools)}
{col("Om", om)}
</div>
<nav class="fcities" aria-label="Lokale sider">{cities}</nav>
<p class="fbase">Tal og regler senest faktatjekket {esc(LAST_CHECKED)}. Ingen cookies. Vi måler kun anonym, samlet besøgsstatistik.</p>
</div></footer>
{bar}
<script src="/assets/form.js" defer></script>
<script src="/assets/elpris.js" defer></script>
{ANALYTICS_HTML}
</body></html>"""

def breadcrumbs(items):
    lis = []
    for i, (name, path) in enumerate(items):
        label = crumb_name(name, path)
        if i == len(items) - 1: lis.append(f'<li aria-current="page">{esc(label)}</li>')
        else: lis.append(f'<li><a href="{path}">{esc(label)}</a></li>')
    return f'<nav class="crumbs" aria-label="Brødkrumme"><ol>{"".join(lis)}</ol></nav>'

# ---------- komponenter ----------
def rcard(icon, title, text, href, cls=""):
    return f'<a class="rcard {cls}" href="{href}"><span class="rc-ic">{ic(icon)}</span><span class="rc-b"><strong>{esc(title)}</strong><span>{esc(text)}</span></span>{ic("arrow", "ic rc-go")}</a>'

def chips(items, current=None):
    out = []
    for label, href in items:
        if href == current: out.append(f'<li><span class="chip on" aria-current="page">{esc(label)}</span></li>')
        else: out.append(f'<li><a class="chip" href="{href}">{esc(label)}</a></li>')
    return f'<ul class="chips">{"".join(out)}</ul>'

def sec(id_, h, body, lead="", soft=False, cls="", hid=None):
    """Sektion i fuld bredde: titel (og evt. kort intro) til venstre, indhold til højre. soft = grå baggrund."""
    k = " ".join(x for x in ("sec", "sec-soft" if soft else "", cls) if x)
    lp = f"<p>{lead}</p>" if lead else ""
    ha = f' id="{hid}"' if hid else ""
    return f'<section id="{id_}" class="{k}"><div class="wrap split"><div class="sh"><h2{ha}>{h}</h2>{lp}</div><div class="sb">{body}</div></div></section>'

SOFT_IDS = {"priser", "produktion", "opvarmning", "tjekliste", "faq-x"}
_SEC_RE = re.compile(r'^\s*<section id="([^"]+)"([^>]*)><h2([^>]*)>(.*?)</h2>(.*)</section>\s*$', re.S)
def splitify(block, soft=None):
    """Gør en klassisk <section id><h2>…</h2>…</section> til en split-sektion. Andre blokke (fx elprisboksen) pakkes i en sektion."""
    m = _SEC_RE.match(block)
    if not m:
        return f'<div class="sec sec-plain"><div class="wrap">{block}</div></div>' if block.strip() else ""
    id_, attrs, hattrs, h, body = m.groups()
    hid = re.search(r'id="([^"]+)"', hattrs)
    if 'class="links"' in attrs:
        return f'<section class="links" id="{id_}"><div class="sec"><div class="wrap split"><div class="sh"><h2{hattrs}>{h}</h2></div><div class="sb">{body}</div></div></div></section>'
    return sec(id_, h, body, soft=(id_ in SOFT_IDS) if soft is None else soft, hid=hid.group(1) if hid else None)

def ctaband(h, p, href, label, extra=""):
    """Grønt bånd før footeren. id saadan-virker-det: fælles inventar (tæller ikke med i lighedsmålingen)."""
    return (f'<section id="saadan-virker-det" class="ctaband"><div class="wrap"><div><h2>{esc(h)}</h2><p>{p}</p></div>'
            f'<div class="cta-links"><a class="btn btn-lg" href="{href}">{esc(label)}</a>{extra}</div></div></section>')

def offer_band(svc, c=None):
    n = CITIES[c]["name"] if c else ""
    if svc == "ladeboks":
        return ctaband(
            "Klar til et tilbud på ladeboks?",
            f"{esc(BRAND)} sender din forespørgsel til én installatør i dit område. Gratis og uforpligtende. Du får installatørens navn og CVR-nummer på e-mail.",
            p_offer(svc, c),
            "Få tilbud på ladeboks",
        )
    if svc == "solceller":
        h = f"Klar til solceller i {n}?" if n else "Klar til solceller?"
        what = "solceller"
    else:
        h = f"Har du gas eller olie uden for fjernvarmen i {n}?" if n else "Har du gas eller olie uden for fjernvarmen?"
        what = "en luft til vand-varmepumpe"
    p = f"Få et uforpligtende tilbud på {what} fra én installatør i dit område. Du får installatørens navn og CVR-nummer på e-mail, så snart vi har sendt din forespørgsel."
    return ctaband(h, p, p_offer(svc, c), f"Få tilbud i {n}" if n else "Få tilbud")

def hero2(crumbs, h1, lead, side="", actions="", below="", cls=""):
    cr = breadcrumbs(crumbs) if crumbs else ""
    act = f'<div class="hero-actions">{actions}</div>' if actions else ""
    # Datakort med fælles tal (produktion, varmeudgift, priser) er en <aside>: de tæller ikke med i lighedsmålingen og
    # springes over i markdown-udgaven. Kortet med kort svar på regelsiderne er byens egen tekst og står som <div>.
    tag = "div" if 'class="kort' in side else "aside"
    sd = f'<{tag} class="hero-side">{side}</{tag}>' if side else ""
    return f"""<section class="hero {cls}"><div class="wrap hero-grid">
<div class="hero-txt">{cr}<h1>{esc(h1)}</h1>
<p class="lead-p">{lead}</p>{act}{below}</div>
{sd}</div></section>"""

def hbars(rows, src=""):
    """Vandrette søjler: rows = [(label, værdi i kr., kind)] hvor kind er 'vp', 'loc' eller ''."""
    mx = max(v for _, v, _ in rows)
    li = "".join(f'<li class="{k}"><span>{esc(l)}</span><span class="hb"><i style="width:{max(4, round(100 * v / mx * .72))}%"></i><b>{L.tal(v)}</b></span></li>' for l, v, k in rows)
    return f'<ul class="hbars">{li}</ul>{src}'

def heat_rows(c):
    num = lambda t: int(str(t).replace(" kr.", "").replace(".", ""))
    rows = [(a.replace("Luft til vand-varmepumpe med ", "Varmepumpe, ").replace("Fjernvarme (landsgennemsnit)", "Fjernvarme, landsgns."), num(b), "vp" if "varmepumpe" in a.lower() else "") for a, b, _ in FV_COMPARE_ROWS]
    rows += [(v, num(p), "loc") for v, pn, p, m in FV_PRICES[c]]
    return sorted(rows, key=lambda r: r[1])

def heat_card(c, h=None):
    n = CITIES[c]["name"]
    return (f'<div class="hero-card"><h2>{esc(h or "Årlig varmeudgift i " + n)}</h2><p class="sub">Hus på 130 m², kr. om året inkl. moms</p>'
            f'{hbars(heat_rows(c))}{src_links([ft_key(c), "bolius_varme"])}</div>')

def faq_html(faqs):
    out = ['<div class="faq">']
    for q, a, k in faqs:
        out.append(f'<details><summary>{esc(q)}<span class="pm" aria-hidden="true"></span></summary><div class="fa"><p>{a} {src_links(k)}</p></div></details>')
    out.append("</div>")
    return "".join(out)

def ticks(items, src=""):
    """Tjekliste, man selv kan krydse af (gemmes ikke)."""
    return '<ul class="ticks">' + "".join(f'<li><label><input type="checkbox"><span>{t}</span></label></li>' for t in items) + f'</ul>{src}'

# ---------- formular ----------
def opt(name, value, label, req=False, kind="radio"):
    r = " required" if req else ""
    return f'<label class="opt"><input type="{kind}" name="{name}" value="{value}"{r}><span class="ob">{label}{ic("check", "ic oc")}</span></label>'

ON = ' class="on"'
CITY_JSON = None
def form(svc, c=None):
    global CITY_JSON
    if CITY_JSON is None: CITY_JSON = json.dumps({k: v["name"] for k, v in CITIES.items()}, ensure_ascii=False)
    cname = CITIES[c]["name"] if c else ""
    if svc == "solceller":
        names = ["Bolig", "Forbrug", "Kontakt"]
        step1 = f"""<fieldset class="step" data-step="1"><legend>Hvilken bolig skal have solceller?</legend>
<div class="opts">{opt("boligtype","parcelhus","Parcelhus",True)}{opt("boligtype","raekkehus","Række- eller dobbelthus")}{opt("boligtype","landejendom","Landejendom")}{opt("boligtype","sommerhus","Sommerhus")}</div>
<label class="fld">Tagtype <span class="opt-l">(valgfrit)</span><select name="tagtype"><option value="">Vælg</option><option>Tegl</option><option>Betontagsten</option><option>Eternit/fibercement</option><option>Stål/tagplader</option><option>Fladt tag (tagpap)</option><option>Ved ikke</option></select></label>
</fieldset>
<fieldset class="step" data-step="2"><legend>Dit forbrug og dine ønsker</legend>
<label class="fld">Årligt elforbrug <span class="opt-l">(valgfrit)</span><select name="elforbrug"><option value="">Vælg</option><option>Under 4.000 kWh</option><option>4.000-6.000 kWh</option><option>6.000-10.000 kWh</option><option>Over 10.000 kWh</option><option>Ved ikke</option></select></label>
<span class="fld-l">Det er jeg interesseret i <span class="opt-l">(valgfrit)</span></span>
<div class="opts opts-1">{opt("oensker","batteri","Batteri",kind="checkbox")}{opt("oensker","elbil","Har eller får elbil",kind="checkbox")}{opt("oensker","varmepumpe","Har eller får varmepumpe",kind="checkbox")}</div>
<label class="fld">Hvornår vil du gerne have anlægget? <span class="opt-l">(valgfrit)</span><select name="tidshorisont"><option value="">Vælg</option><option>Inden for 3 måneder</option><option>3-6 måneder</option><option>Senere / undersøger bare</option></select></label>
</fieldset>"""
        produkt = "solceller"
    elif svc == "ladeboks":
        names = ["Bolig", "Behov", "Kontakt"]
        step1 = f"""<fieldset class="step" data-step="1"><legend>Hvor skal ladeboksen sidde?</legend>
<div class="opts">{opt("boligtype","parcelhus","Parcelhus",True)}{opt("boligtype","raekkehus","Række- eller dobbelthus")}{opt("boligtype","landejendom","Landejendom")}{opt("boligtype","andelslejlighed","Andels- eller ejerlejlighed")}{opt("boligtype","lejebolig","Lejebolig")}</div>
<span class="fld-l">Har du privat parkeringsplads ved boligen?</span>
<div class="pills">{opt("parkering","Ja","Ja",True)}{opt("parkering","Nej","Nej")}{opt("parkering","Ved ikke","Ved ikke")}</div>
</fieldset>
<fieldset class="step" data-step="2"><legend>Dit ladebehov</legend>
<label class="fld">Ca. km pr. år <span class="opt-l">(valgfrit)</span><select name="km_aar"><option value="">Vælg</option><option>Under 10.000 km</option><option>10.000-15.000 km</option><option>15.000-25.000 km</option><option>Over 25.000 km</option><option>Ved ikke</option></select></label>
<span class="fld-l">Jeg er mest interesseret i <span class="opt-l">(valgfrit)</span></span>
<div class="opts opts-1">{opt("loesning","koeb","Køb af ladeboks",kind="checkbox")}{opt("loesning","leje","Leje af ladeboks",kind="checkbox")}{opt("loesning","uden_abo","Uden abonnement",kind="checkbox")}{opt("loesning","ved_ikke","Ved ikke endnu",kind="checkbox")}</div>
<label class="fld">Hvornår vil du gerne have boksen? <span class="opt-l">(valgfrit)</span><select name="tidshorisont"><option value="">Vælg</option><option>Inden for 3 måneder</option><option>3-6 måneder</option><option>Senere / undersøger bare</option></select></label>
</fieldset>"""
        produkt = "ladeboks med installation"
    else:
        names = ["Varme", "Huset", "Kontakt"]
        step1 = f"""<fieldset class="step" data-step="1"><legend>Hvordan varmer du huset op i dag?</legend>
<div class="opts opts-1">{opt("varmekilde","oliefyr","Oliefyr",True)}{opt("varmekilde","naturgas","Naturgas")}{opt("varmekilde","elvarme","Elvarme (paneler)")}{opt("varmekilde","biokedel","Træpille- eller biokedel")}{opt("varmekilde","andet","Andet eller ved ikke")}</div>
<span class="fld-l">Ligger huset i et fjernvarmeområde? <span class="opt-l">(valgfrit)</span></span>
<div class="pills">{opt("fjernvarme","Nej","Nej")}{opt("fjernvarme","Ja / planlagt","Ja eller planlagt")}{opt("fjernvarme","Ved ikke","Ved ikke")}</div>
</fieldset>
<fieldset class="step" data-step="2"><legend>Lidt om huset</legend>
<label class="fld">Boligareal i m² <span class="opt-l">(valgfrit)</span><input type="number" name="areal" inputmode="numeric" min="20" max="1000" placeholder="fx 140"></label>
<label class="fld">Varmesystem <span class="opt-l">(valgfrit)</span><select name="varmesystem"><option value="">Vælg</option><option>Radiatorer</option><option>Gulvvarme</option><option>Begge</option><option>Ved ikke</option></select></label>
<label class="fld">Hvornår vil du gerne skifte? <span class="opt-l">(valgfrit)</span><select name="tidshorisont"><option value="">Vælg</option><option>Inden for 3 måneder</option><option>3-6 måneder</option><option>Senere / undersøger bare</option></select></label>
</fieldset>"""
        produkt = "luft til vand-varmepumper"
    stepper = "".join(f'<li{ON if i == 0 else ""}></li>' for i in range(3))
    return f"""<form class="lead" id="lead-form" action="#" method="post" novalidate data-service="{svc}" data-city="{esc(cname)}" data-cities='{esc(CITY_JSON)}' aria-label="Få tilbud på {produkt}">
<div class="lead-top"><span class="step-count">Trin 1 af 3: {names[0]}</span><span class="lead-time">Ca. 1 minut</span></div>
<ol class="stepper" aria-hidden="true" data-names="{'|'.join(names)}">{stepper}</ol>
<input type="hidden" name="service" value="{svc}"><input type="hidden" name="by" value="{esc(cname)}">
{step1}
<fieldset class="step" data-step="3"><legend>Hvordan kan installatøren kontakte dig?</legend>
<div class="recap" hidden><div><strong></strong></div><button type="button" class="tlink" data-edit>Ret</button></div>
<div class="row2"><label class="fld">Postnummer<input type="text" name="postnummer" inputmode="numeric" pattern="[0-9]{{4}}" maxlength="4" required autocomplete="postal-code"></label>
<label class="fld">Telefon<input type="tel" name="telefon" required autocomplete="tel" pattern="[0-9 +]{{8,}}"></label></div>
<label class="fld">Fulde navn<input type="text" name="navn" required autocomplete="name" minlength="2" maxlength="120"></label>
<label class="fld">E-mail<input type="email" name="email" required autocomplete="email" pattern="[^@\\s]+@[^@\\s]+\\.[^@\\s]+" maxlength="254" placeholder="navn@eksempel.dk"></label>
<details class="more-f"><summary>Tilføj adresse (valgfrit, hjælper installatøren)</summary><label class="fld">Adresse<input type="text" name="adresse" autocomplete="street-address" maxlength="150"></label></details>
<div class="hp" aria-hidden="true"><label>Lad dette felt være tomt<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<label class="consent"><input type="checkbox" name="samtykke" value="ja" required> <span class="consent-txt">Ja tak. Jeg giver {esc(COMPANY_NAME)} ({esc(BRAND)}) samtykke til at give mit navn, telefonnummer, e-mail, postnummer, eventuelle adresse og mine svar videre til <strong>én udvalgt installatør</strong> i mit område, så installatøren kan kontakte mig <strong>på telefon og e-mail</strong> med et tilbud på {produkt}. Så snart mine oplysninger er sendt, får jeg en e-mail med installatørens navn og CVR-nummer. Jeg kan altid trække samtykket tilbage ved at skrive til {esc(CONTACT_EMAIL)}.</span></label>
</fieldset>
<div class="nav-btns"><button type="button" class="btn" data-next>Næste</button><button type="submit" class="btn" data-submit>Send min forespørgsel</button><button type="button" class="tlink" data-prev>Tilbage</button><p class="form-privacy" data-last hidden>Vi sletter dine oplysninger efter 12 måneder. <a href="/privatlivspolitik/">Privatlivspolitik</a></p></div>
<p class="form-foot">Gratis og uforpligtende. Du vælger selv, om du vil sige ja til tilbuddet. {esc(BRAND)} er en formidlingstjeneste og ikke selv installatør.</p>
<div class="form-msg" role="status" aria-live="polite"></div>
</form>"""

# ---------- fælles sektioner ----------
def steps_html(what):
    return f"""<ol class="steps">
<li><span class="st-ic">{ic("list")}</span><strong>Fortæl kort om dit hus</strong><span>Udfyld formularen. Det tager omkring et minut, og det er gratis og uforpligtende.</span></li>
<li><span class="st-ic">{ic("share")}</span><strong>Vi formidler din forespørgsel</strong><span>Vi vælger én installatør, der dækker dit område, og sender din forespørgsel dertil. Du får en e-mail med firmaets navn og CVR-nummer, så snart det er sket.</span></li>
<li><span class="st-ic">{ic("scale")}</span><strong>Få et tilbud og vælg selv</strong><span>Installatøren kontakter dig og giver et uforpligtende tilbud på {what}. Du bestemmer selv, om du vil sige ja.</span></li>
</ol>"""

def how_it_works(svc):
    what = "solceller" if svc == "solceller" else ("en ladeboks" if svc == "ladeboks" else "en luft til vand-varmepumpe")
    return sec("trin", "Sådan virker det", steps_html(what) + f'<p class="note"><strong>Vigtigt:</strong> {esc(BRAND)} er en formidlingstjeneste og ikke en installatør. {esc(TRUST_TEXT)}</p>', soft=True)

def short_how(svc, c=None):
    return offer_band(svc, c)

def upd_html(upd):
    return f'Opdateret <time datetime="{upd[1]}">{esc(upd[0])}</time>'
def trust_line(upd=None, how=True):
    upd = upd or page_upd()
    lnk = ' <a href="#saadan-virker-det">Sådan virker det</a>' if how else ' <a href="/om-os/">Om os</a>'
    return f'<p class="disclose">{esc(BRAND)} er en formidlingstjeneste, ikke en installatør. Drevet af {esc(COMPANY_NAME)}, CVR {esc(CVR)}. {upd_html(upd)}.{lnk}</p>'

def guides_block(svc, c):
    n = CITIES[c]["name"]
    teaser = SOL_REG[c]["intro"] if svc == "solceller" else FV_PAGE[c]["intro"]
    sub_ic = "building" if svc == "solceller" else "flame"
    nat = "".join(rcard(NAT_IC[u], t, d, u) for u, t, d in NAT_CORE[svc])
    return f"""<section id="guides"><h2>Guides til {esc(SERVICES[svc]['name_lc'])} i {esc(n)}</h2>
{rcard(sub_ic, sub_label(svc, c), teaser, p_sub(svc, c), "rcard-hl")}
<div class="rgrid">{nat}</div></section>"""

def link_block(svc, c, here="city"):
    """Relaterede sider + byvælger. Ligger i section.links (udelades i lighedsmålingen)."""
    o = OTHER[svc]; n = CITIES[c]["name"]
    other_label = f"Luft til vand-varmepumpe i {n}" if o == "varmepumpe" else f"Solceller i {n}"
    other_txt = ("Overvejer du også at skifte varmekilde? Se fjernvarmestatus og tilskud i " + n + ".") if o == "varmepumpe" else ("Solceller og varmepumpe passer godt sammen. Se reglerne for solceller i " + n + ".")
    cards = []
    if here == "sub" and p_city(svc, c) != p_sub(svc, c):
        cards.append(rcard(SVC_IC[svc], city_label(svc, c), f"Overblik, lokale fakta og tilbud på {SERVICES[svc]['name_lc']} i {n}.", p_city(svc, c)))
    if p_city(o, c) != p_sub(o, c):
        cards.append(rcard(SVC_IC[o], other_label, other_txt, p_city(o, c)))
    cards.append(rcard("building" if o == "solceller" else "flame", sub_label(o, c), f"Den lokale guide til {SERVICES[o]['name_lc']} i {n}.", p_sub(o, c)))
    if here == "sub":
        cards += [rcard(NAT_IC[u], t, d, u) for u, t, d in NAT_CORE[svc]]
    cards.append(rcard("calc", CALC[1], CALC[2], CALC[0] + ("#solceller" if svc == "solceller" else "#varmepumpe")))
    same = [(CITIES[x]["name"], p_city(svc, x)) for x in CITIES]
    subs = [(CITIES[x]["name"], p_sub(svc, x)) for x in CITIES]
    others = [(CITIES[x]["name"], p_city(o, x)) for x in CITIES]
    sub_h = "Regler og byggetilladelse i andre byer" if svc == "solceller" else "Fjernvarme eller varmepumpe i andre byer"
    cur_same = p_city(svc, c) if here == "city" else None
    cur_sub = p_sub(svc, c) if here == "sub" else None
    guides = "".join(f'<li><a href="{u}">{ic(NAT_IC[u])}{esc(t)}</a></li>' for s2 in (svc, o) for u, t, _ in NAT_LINKS[s2])
    return f"""<section class="links" id="mere" aria-labelledby="mere-h"><h2 id="mere-h">Mere om {esc(SERVICES[svc]['name_lc'])} og varmepumper</h2>
<div class="rgrid">{''.join(cards)}</div>
<div class="picker">
<div class="pk"><h3>{ic(SVC_IC[svc])}{esc(SERVICES[svc]['name'])} i andre byer</h3>{chips(same, cur_same)}<a class="more" href="{p_hub(svc)}">Alle byer: {esc(SERVICES[svc]['name_lc'])}{ic("arrow")}</a></div>
<div class="pk"><h3>{ic("building" if svc == "solceller" else "flame")}{esc(sub_h)}</h3>{chips(subs, cur_sub)}</div>
<div class="pk"><h3>{ic(SVC_IC[o])}{esc(SERVICES[o]['name'])} i andre byer</h3>{chips(others)}<a class="more" href="{p_hub(o)}">Alle byer: {esc(SERVICES[o]['name_lc'])}{ic("arrow")}</a></div>
<div class="pk"><h3>{ic("book")}Guides</h3><ul class="glist">{guides}</ul></div>
</div></section>"""

def checklist(svc):
    if svc == "solceller":
        items = ["Størrelse (kWp) og placering på taget", "Samlet pris for anlæg og installation, med arbejdsløn for sig (til håndværkerfradrag)",
                 "Forventet, og helst garanteret, elproduktion i kWh om året", "Garantier på paneler, inverter og arbejde",
                 "Forsikringsmuligheder", "Økonomiberegning med den elpris, der er brugt, og forventet køb og salg af el"]
        extra = "Vælg gerne en VE-godkendt installatør, og bed om garanti for, at taget kan bære anlægget."
        k = ["se_sol"]
    elif svc == "ladeboks":
        items = ["kW-effekt (typisk 11 kW) og om boksen er 1- eller 3-faset", "Samlet pris for boks, installation, jordkabel og eventuel elmåler",
                 "Om load balancing eller midlertidig begrænsning indgår, hvis din hovedsikring er lav",
                 "Om du må søge refusion af elafgift, og hvordan måling og ansøgning håndteres",
                 "Garanti, serviceaftale og app-adgang", "Hvem der står for godkendelse i andels-/ejerforening, hvis det er relevant"]
        extra = "Sammenlign både købspris og eventuel månedlig leje. Bed om CVR og skriftligt tilbud, før du skriver under."
        k = ["ff_leje", "elafgift"]
    else:
        items = ["Model og energimærke (A++/A+++), som Varmepumpepuljen stiller krav til", "Dimensionering ud fra husets varmebehov og varmesystem",
                 "Samlet pris med arbejdsløn for sig (håndværkerfradrag kan kun bruges, hvis du ikke får tilskud)", "Placering af udedel og forventet støj over for naboer",
                 "Hvad der sker med det gamle fyr, og om radiatorer eller rør skal ændres", "Service, garanti, og hvem der søger tilskud"]
        extra = "Skriv ikke under, før du har tilsagn om tilskud, hvis du søger Varmepumpepuljen."
        k = ["se_vp", "vpp_ens", "vpp_faq"]
    return sec("tjekliste", "Tjekliste: det skal et godt tilbud indeholde", ticks([esc(i) for i in items]) + f"<p>{esc(extra)} {src_links(k)}</p>", lead="Sæt flueben, når du har tjekket punktet i dit tilbud. Intet bliver gemt.", soft=True)

def blocks_html(blocks):
    """HTML for guide-blokke. Tabelkilder ligger i eget <p>, så markdown/tekstudtræk ikke limer kilden fast på næste sætning."""
    out = []
    for b in blocks:
        kind = b[0]
        if kind == "p": out.append(f"<p>{b[1]} {src_links(b[2])}</p>")
        elif kind == "note": out.append(f'<div class="note">{b[1]} {src_links(b[2])}</div>')
        elif kind == "example": out.append(f'<div class="example">{b[1]} {src_links(b[2])}</div>')
        elif kind == "ul": out.append('<ul class="facts">' + "".join(f"<li>{t} {src_links(k)}</li>" for t, k in b[1]) + "</ul>")
        elif kind == "table":
            th = "".join(f"<th>{esc(h)}</th>" for h in b[1])
            rows = "".join("<tr>" + "".join(f"<td>{esc(x)}</td>" for x in r) + "</tr>" for r in b[2])
            src = f"<p>{src_links(b[3])}</p>" if b[3] else ""
            out.append(f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>{src}')
    return "\n".join(out)


def ld_page(path, title, desc, crumbs, about=None, upd=None, typ="WebPage"):
    upd = upd or page_upd()
    wp = {"@type": typ, "@id": url(path) + "#webpage", "url": url(path), "name": title, "description": desc, "inLanguage": "da-DK",
          "isPartOf": {"@id": SITE_URL + "/#website"}, "breadcrumb": {"@id": url(path) + "#breadcrumbs"}, "dateModified": upd[1],
          "author": {"@id": SITE_URL + "/#org"}, "publisher": {"@id": SITE_URL + "/#org"},
          "primaryImageOfPage": {"@type": "ImageObject", "url": f"{SITE_URL}/og/{og_spec(path, title)[0]}.png", "width": 1200, "height": 630}}
    if about: wp["about"] = about
    return [ld_org(), wp, {"@type": "WebSite", "@id": SITE_URL + "/#website", "url": SITE_URL + "/", "name": BRAND, "inLanguage": "da-DK", "publisher": {"@id": SITE_URL + "/#org"}},
            ld_breadcrumbs(crumbs)]

def ld_service(path, name, svc, c):
    d = CITIES[c]
    return {"@type": "Service", "@id": url(path) + "#service", "name": name, "serviceType": SERVICES[svc]["service_type"],
            "provider": {"@id": SITE_URL + "/#org"}, "areaServed": {"@type": "City", "name": d["name"], "containedInPlace": {"@type": "AdministrativeArea", "name": d["kommune"]}},
            "description": "Formidling af uforpligtende tilbud fra installatører. " + BRAND + " udfører ikke selv arbejdet."}


def ft_key(c):
    """Forsyningstilsynet-kilde: august-statistikken (4/12 2026), når et værks pris i FV_PRICES er mærket «aug. 2026», ellers januar 2026."""
    return "ft_aug26" if any("aug. 2026" in v for v, *_ in FV_PRICES[c]) else "ft_pris"

def local_snapshot(svc, c):
    n = CITIES[c]["name"]
    if svc == "solceller":
        return f"""<section id="pris"><h2>Pris på solceller i {esc(n)}</h2><p>Vi har ikke fundet kilder, der viser en særlig pris i {esc(n)}. Tag, anlægsstørrelse og installatør afgør prisen. Et 6 kWp-anlæg til et parcelhus koster typisk ca. 90.000-95.000 kr. inkl. montering. {src_links(["es_sol"])} Se priser pr. kWp og m², ekstraposter og tilbagebetaling i <a href="/solceller/pris/">guiden til solceller pris 2026</a>, og om et <a href="/solceller/med-batteri/">batteri</a> kan betale sig.</p></section>"""
    v, pn, pris, mwh = FV_PRICES[c][0]
    return f"""<section id="pris"><h2>Fjernvarmeprisen i {esc(n)} og prisen på en varmepumpe</h2>
<p>Hos {esc(v)} koster fjernvarme til et standardhus på 130 m² <strong>{pris} kr. om året</strong> inkl. moms. Landsgennemsnittet er {FV_AVG} kr. {src_links([ft_key(c), "wg_pris"])}</p>
<p>Sammenlign med <a href="{p_fv(c)}">de andre værker omkring {esc(n)}</a>, <a href="/varmepumpe/pris/">luft til vand-varmepumpe pris</a> og <a href="/varmepumpe/tilskud/">Varmepumpepuljen</a>.</p></section>"""



# ---------- v4: lokale datablokke (PVGIS + Danmarks Statistik) ----------
MONTHS = ["jan", "feb", "mar", "apr", "maj", "jun", "jul", "aug", "sep", "okt", "nov", "dec"]
SOL_PROD_SRC = {"vejle": ["pv_vejle", "pvo_vejle", "pvv_vejle"], "esbjerg": ["pv_esbjerg", "esb_sol"], "horsens": ["pv_horsens", "pvo_horsens", "hor_sol"], "randers": ["pv_randers"]}
SOL_HOMES_SRC = {"randers": ["ran_sol"], "esbjerg": ["bolius_mont"]}  # odense: kun BOL101-boligtal efter brief 2a (ingen regeltekst)
VP_HEAT_SRC = {"kolding": ["kol_chr"], "aalborg": ["aal_fv"], "randers": ["verdo_omr"], "horsens": ["hor_fv"]}
SOL_PROD_SRC.update(L.SOL_PROD_SRC_NEW); SOL_HOMES_SRC.update(L.SOL_HOMES_SRC_NEW); VP_HEAT_SRC.update(L.VP_HEAT_SRC_NEW)

def tbl(head, rows, cls=""):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<div class="tbl {cls}"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def chart_data(kind, c):
    if kind == "heat":
        H = L.HEAT[c]; T = L.hs(c); D = L.HEAT["dk"]; TD = L.hs("dk")
        return [(lab.split(" (")[0], 100 * H[k] / T, 100 * D[k] / TD) for k, lab in L.VP_HEAT_ROWS]
    return [m * 6 for m in L.PV[c]["months"]]
def chart_fig(kind, c):
    n = L.NAMES[c]; k = CITIES[c]["kommune"]
    if kind == "heat":
        rows = chart_data("heat", c)
        alt = f"Søjlediagram: opvarmning af huse i {k} mod hele landet. " + "; ".join(f"{l} {L.pct(a, 100, 1)} mod {L.pct(b, 100, 1)}" for l, a, b in rows) + "."
        src, w, h, cap = f"/assets/charts/opvarmning-{c}.svg", 640, 64 + 52 * len(rows) + 16, f"Andel af husene i {esc(k)} pr. opvarmningsform, sammenlignet med hele landet. Vores grafik ud fra Danmarks Statistik, BOL102 (2026)."
    else:
        m = chart_data("sun", c); top = max(range(12), key=lambda i: m[i])
        alt = f"Søjlediagram: et sydvendt 6 kWp-anlæg i {n} giver ca. {L.tal(sum(m))} kWh om året, mest i {MONTHS[top]} (ca. {L.tal(m[top])} kWh) og mindst i {MONTHS[min(range(12), key=lambda i: m[i])]} (ca. {L.tal(min(m))} kWh)."
        src, w, h, cap = f"/assets/charts/solproduktion-{c}.svg", 640, 300, f"Produktion pr. måned for et sydvendt 6 kWp-anlæg (35°) i {esc(n)}. Vores grafik ud fra PVGIS 5.3."
    return f'<figure class="chart"><img src="{src}" width="{w}" height="{h}" alt="{esc(alt)}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>'

def sol_prod_html(c):
    p = L.PV[c]; h, txt = L.SOL_PROD[c]
    rows = [(f"Syd, 35°", L.tal(p["syd"]), L.tal(p["syd"] * 6)), ("Øst, 35°", L.tal(p["oest"]), L.tal(p["oest"] * 6)), ("Vest, 35°", L.tal(p["vest"]), L.tal(p["vest"] * 6))]
    mv = [L.tal(m * 6) for m in p["months"]]
    months = '<div class="mgrid">' + tbl(MONTHS[:6], [mv[:6]], "tbl-months") + tbl(MONTHS[6:], [mv[6:]], "tbl-months") + '</div>'
    src = SOL_PROD_SRC.get(c, [f"pv_{c}"])
    return f"""<section id="produktion"><h2>{esc(h)}</h2><p>{txt()} {src_links(src)}</p>
{tbl(["Tagets retning", "kWh pr. kWp om året", "6 kWp-anlæg, kWh om året"], rows)}
{chart_fig("sol", c)}
<p class="small">Sydvendt 6 kWp-anlæg i {esc(L.NAMES[c])}, kWh pr. måned:</p>{months}
<p class="small muted">Beregnet i PVGIS 5.3 (strålingsdata {esc(p['db'])}) for {esc(L.NAMES[c])} by med 14 % systemtab. Skygge og din tagflade betyder mere end byen. {src_links(["pvgis"])}</p>
<p>Et 6 kWp-anlæg koster typisk ca. 90.000-95.000 kr. inkl. montering. {src_links(["es_sol"])} Se <a href="/solceller/pris/">priser og tilbagebetaling</a> og om et <a href="/solceller/med-batteri/">batteri</a> kan betale sig.</p></section>"""

def sol_roof_html(c):
    h, txt, src = L.SOL_ROOF[c]; R = L.ROOF[c]; D = L.ROOF["dk"]
    top = sorted(R["T"].items(), key=lambda kv: -kv[1])[:5]
    lab = {"06": "Fibercement/eternit (inkl. asbest)", "08": "Betontagsten (cementsten)", "10": "Tegl", "04": "Tagpap med hældning", "02": "Fladt tag (built-up)", "12": "Metalplader", "16": "Fibercement, asbestfri", "14": "Stråtag"}
    rows = [(esc(lab.get(k, L.ROOF_LABELS[k])), L.pct(v, R["tot"], 1), L.pct(D["T"][k], D["tot"], 1)) for k, v in top]
    return f"""<section id="tage"><h2>{esc(h)}</h2><p>{txt()} {src_links(src)}</p>
{tbl(["Tagtype", esc(CITIES[c]["kommune"]), "Hele landet"], rows)}</section>"""

def sol_homes_html(c):
    towns = ", ".join(f"{esc(n)} {L.tal(v)}" for n, v in L.TOWNS[c][:8])
    return f"""<section id="boliger"><h2>{esc(L.SOL_HOMES_H[c])}</h2><p>{L.SOL_HOMES[c]()} {src_links(["dst_bol101"] + SOL_HOMES_SRC.get(c, []))}</p>
<p class="small"><strong>Største byer i {esc(CITIES[c]['kommune'])}</strong> (indbyggere 1. januar 2026): {towns}. {src_links(["dst_by3"])}</p>{cross_link_html(c)}</section>"""

def cross_link_html(c):
    """Én inline-tekstlink til administratortjekket.dk for byer med en live byside dér (CROSS_CITY_LINKS i config.py)."""
    p = CROSS_CITY_LINKS.get(c)
    if not p: return ""
    n = CITIES[c]["name"]
    return f'\n<p class="small">Bor du i en ejer- eller andelsboligforening i {esc(n)}, og skal solceller på foreningens tag? Se også <a href="{CROSS_SITE_URL}{p}">ejendomsadministration i {esc(CITIES[c].get('cross_name', n))}</a> på Administratortjekket.</p>'

def vp_heat_html(c):
    h, txt = L.VP_HEAT[c]; H = L.HEAT[c]; T = L.hs(c); D = L.HEAT["dk"]; TD = L.hs("dk")
    rows = [(esc(lab), L.tal(H[k]), L.pct(H[k], T, 1), L.pct(D[k], TD, 1)) for k, lab in L.VP_HEAT_ROWS]
    adv = ""
    if c in L.VP_ADVICE:
        a, k = L.VP_ADVICE[c]
        adv = f'<div class="note note-ic">{ic("clock")}<div><strong>Lokal rådgivning:</strong> {a} {src_links(k)}</div></div>'
    return f"""<section id="opvarmning"><h2>{esc(h)}</h2><p>{txt()} {src_links(["dst_bol102"] + VP_HEAT_SRC.get(c, []))}</p>
{chart_fig("heat", c)}
{tbl(["Opvarmning", "Huse", "Andel", "Hele landet"], rows)}
<p class="small muted">Beboede parcel- og stuehuse samt række-, kæde- og dobbelthuse, 2026 ({L.tal(T)} i alt).</p>{adv}</section>"""

def vp_towns_html(c):
    pop = dict(L.TOWNS[c])
    rows = [(esc(t), L.tal(pop[t]) if t in pop else "–", f"{esc(st)} {src_links(k)}") for t, st, k in L.VP_TOWNS[c]]
    return f"""<section id="lokale-byer"><h2>By for by: fjernvarme i {esc(CITIES[c]['kommune'])}</h2>
{tbl(["By", "Indbyggere 2026", "Fjernvarme"], rows, "tbl-towns")}{src_links(["dst_by3"])}
<p>{esc(L.VP_TOWNS_NOTE[c])}</p></section>"""

# ---------- sider ----------
def city_page(svc, c):
    d = CITIES[c]; n = d["name"]; path = p_city(svc, c)
    if svc == "solceller":
        title = d.get("sol_title") or f"Solceller {n} 2026: regler, pris og tilbud | {BRAND}"  # sol_title: kun når bynavnet gør titlen > 68 tegn
        desc = f"Solceller i {n}: hvad {d['kommune']} kræver, hvem du kontakter, og hvad et anlæg koster i 2026. Få uforpligtende tilbud fra installatører."
        h1 = d.get("sol_h1") or f"Solceller i {n}"
        intro, facts = d["sol_intro"], d["sol_facts"]
        xf = [(q, a(), k) for q, a, k in L.SOL_XFAQ.get(c, [])]
        lfaq = d["sol_faq"] + xf + [SOL_REG[c]["faq"][SOL_BORROW[c]]]
        local_h = f"Det skal du vide om solceller i {n}"
        order = L.SOL_ORDER[c]
    else:
        title = d.get("vp_title") or f"Varmepumpe {n}: luft til vand, tilskud og pris | {BRAND}"  # vp_title: kun når bynavnet gør titlen > 68 tegn
        desc = f"Luft til vand-varmepumpe i {n}: fjernvarmestatus i {d['kommune']}, lokal fjernvarmepris og prisen på en varmepumpe. Få uforpligtende tilbud."
        h1 = d.get("vp_h1") or f"Luft til vand-varmepumpe i {n}"
        intro, facts = d["vp_intro"], d["vp_facts"]
        xf = [(q, a(), k) for q, a, k in L.VP_XFAQ.get(c, [])]
        lfaq = d["vp_faq"] + xf + ([FV_PAGE[c]["faq"][VP_BORROW[c]]] if VP_BORROW[c] is not None else [])
        local_h = d.get("vp_local_h") or f"Fjernvarme eller varmepumpe i {n}?"
        order = L.VP_ORDER[c]
    faqs = lfaq
    crumbs = [("Forside", "/"), (SERVICES[svc]["name"], p_hub(svc)), (n, path)]
    graph = ld_page(path, title, desc, crumbs, upd=page_upd(c=c)) + [ld_service(path, h1, svc, c), ld_faq(path, faqs)]
    ck = "sol" if svc == "solceller" else "vp"
    contacts_html = f'<div class="note note-ic">{ic("building")}<div><strong>Hvem kan svare på spørgsmål om din adresse i {esc(n)}?</strong><ul class="plain">' + "".join(f'<li>{esc(a)}: {esc(b.replace(" · ", ", "))} {src_links([k])}</li>' for a, b, k in CONTACTS[c][ck]) + '</ul></div></div>'
    facts_html = "".join(f"<li>{t} {src_links(k)}</li>" for t, k in facts)
    # Brief 3a: Aalborg-lokalsektion slutter med rigtigt link til sammenligningssiden
    lokalt_tail = d.get("vp_local_tail", "") if svc == "varmepumpe" else ""
    blocks = {
        "lokalt": (f"""<section id="lokalt"><h2>{esc(local_h)}</h2><ul class="facts">{facts_html}</ul>
{lokalt_tail}{contacts_html}
<p class="small muted">Faktatjekket {esc(checked_c(c))}. Regler og puljer kan ændre sig, så tjek altid {esc(d['kommune'])}s egne sider, før du skriver under.</p></section>""", "Lokale regler og fakta"),
        "guides": (guides_block(svc, c), "Guides"),
        "faq": (f"""<section id="faq"><h2>Ofte stillede spørgsmål om {esc(SERVICES[svc]['name_lc'])} i {esc(n)}</h2>{faq_html(faqs)}</section>""", "Spørgsmål og svar"),
    }
    if svc == "solceller":
        blocks["produktion"] = (sol_prod_html(c), "Produktion i " + n)
        blocks["tage"] = (sol_roof_html(c), "Tagene i kommunen")
        blocks["boliger"] = (sol_homes_html(c), "Boliger og byer")
        P = L.PV[c]
        side = (f'<div class="hero-card"><h2>Solceller i {esc(n)}: produktion</h2><p class="sub">6 kWp-anlæg, 35° hældning, kWh om året</p>'
                + hbars([("Mod syd", P["syd"] * 6, "vp"), ("Mod vest", P["vest"] * 6, "loc"), ("Mod øst", P["oest"] * 6, "loc")])
                + f'{src_links(["pvgis"])}</div>')
    else:
        blocks["opvarmning"] = (vp_heat_html(c), "Sådan varmes husene op")
        blocks["lokale-byer"] = (vp_towns_html(c), "By for by")
        blocks["pris"] = (local_snapshot(svc, c), "Fjernvarmepris")
        side = heat_card(c)
    inner = "\n".join(splitify(blocks[k][0]) for k in order) + f"\n{el_box(c, svc)}\n{offer_band(svc, c)}\n{splitify(link_block(svc, c))}"
    body = f"""{head(title, desc, path, graph, section=svc, cta=(p_offer(svc, c), "Få tilbud"))}
<main id="main">
{hero2(crumbs, h1, lead_html(intro), side=side, actions=f'<a class="btn btn-lg" href="{p_offer(svc, c)}">Få tilbud i {esc(n)}</a><a class="tlink" href="#lokalt">Se hvad der gælder i {esc(n)}</a>', below=trust_line(page_upd(c=c), how=False))}
{inner}
</main>
{footer((p_offer(svc, c), f"Få tilbud i {n}"))}"""
    return path, body

def first_sentence(t):
    """Første sætning af en tekst (deler ikke ved forkortelser som ca. og nr., fordi næste tegn skal være et stort bogstav)."""
    parts = re.split(r'(?<=[.!?])\s+(?=[A-ZÆØÅ])', t.strip(), maxsplit=1)
    return parts[0], (parts[1] if len(parts) > 1 else "")

def reg_page(c):
    d = CITIES[c]; n = d["name"]; r = SOL_REG[c]; path = p_reg(c)
    title = f"Solceller {d['kommune']}: regler og byggetilladelse | {BRAND}"
    if len(title) > 68: title = f"Solceller {d['kommune']}: regler og tilladelse | {BRAND}"
    if CITIES[c].get("reg_title"): title = CITIES[c]["reg_title"]  # reg_title: kun når kommunenavnet gør titlen > 68 tegn
    desc = f"Skal du søge byggetilladelse til solceller i {d['kommune']}? Kommunens regler, undtagelser, BBR og kontakt, med kilder. Opdateret {checked_c(c)}."
    h1 = f"Solceller i {d['kommune']}: regler og byggetilladelse"
    crumbs = [("Forside", "/"), ("Solceller", p_hub("solceller")), (n, p_city("solceller", c)), ("Regler og byggetilladelse", path)]
    faqs = [f for i, f in enumerate(r["faq"]) if i != SOL_BORROW[c]]
    graph = ld_page(path, title, desc, crumbs, about={"@type": "Thing", "name": "Byggetilladelse til solceller i " + d["kommune"]}, upd=page_upd(c=c)) + [ld_service(path, f"Solceller i {n}", "solceller", c), ld_faq(path, faqs)]
    ids = [slug(h) for h, _ in r["sections"]]
    secs = "".join(splitify(f'<section id="{i}"><h2>{esc(h)}</h2>{blocks_html(b)}</section>', soft=False) for i, (h, b) in zip(ids, r["sections"]))
    s1, rest = first_sentence(r["intro"])
    kort = (f'<div class="kort"><p class="q">Kræver solceller tilladelse i {esc(d["kommune"])}?</p><p class="a">{esc(s1)}</p>'
            f'<a class="tlink" href="#{ids[0]}">Læs reglerne</a></div>')
    age, age_k = L.reg_age_note(c, d['kommune'])
    inner = f"""{secs}
{sec("faq", f"Spørgsmål om solceller og tilladelser i {esc(n)}", faq_html(faqs) + f'<p style="margin-top:22px">{esc(age)} {src_links(["dst_bol101"] + age_k)}</p><p class="small muted">Faktatjekket {esc(checked_c(c))} på {esc(d["kommune"])}s egne sider. Reglerne kan ændre sig, og lokalplanen for din adresse går altid forud.</p><p>Se også <a href="{p_city("solceller", c)}">solceller i {esc(n)}</a>, <a href="/solceller/pris/">priser</a> og <a href="/solceller/med-batteri/">batteri</a>, og brug <a href="/solceller/#tjekliste">tjeklisten til dit tilbud</a>.</p>')}
{offer_band("solceller", c)}
{splitify(link_block("solceller", c, here="sub"))}"""
    body = f"""{head(title, desc, path, graph, section="solceller", cta=(p_offer("solceller", c), "Få tilbud"))}
<main id="main">
{hero2(crumbs, h1, esc(rest or r["intro"]), side=kort, below=trust_line(page_upd(c=c), how=False))}
{inner}
</main>
{footer((p_offer("solceller", c), f"Få tilbud i {n}"))}"""
    return path, body

def srows(items):
    out = []
    for t, k in items:
        m = re.match(r'\s*<strong>(.*?)</strong>\s*(?:\([^)]*\))?\s*[:,]?\s*(.*)$', t, re.S)
        if m and len(strip(m.group(1))) < 40:
            pre = re.match(r'\s*<strong>.*?</strong>\s*(\([^)]*\))?', t, re.S).group(1) or ""
            v = m.group(2).strip(); v = v[:1].upper() + v[1:]
            out.append(f'<li class="has-k"><span class="k">{m.group(1)}{(" " + pre) if pre else ""}</span><span class="v">{v} {src_links(k)}</span></li>')
        else:
            out.append(f'<li><span class="v">{t} {src_links(k)}</span></li>')
    return '<ul class="srows">' + "".join(out) + '</ul>'

def fv_page(c):
    d = CITIES[c]; n = d["name"]; f = FV_PAGE[c]; path = p_fv(c)
    title = CITIES[c].get("fv_title") or f"Fjernvarme eller varmepumpe i {n}? Priser 2026 | {BRAND}"
    desc = f"Fjernvarme eller luft til vand-varmepumpe i {n}? Lokale fjernvarmepriser pr. værk, status for udbygningen og tilskudsregler, med kilder."
    h1 = f"Fjernvarme eller varmepumpe i {n}?"
    crumbs = [("Forside", "/"), ("Varmepumpe", p_hub("varmepumpe"))] + ([(n, p_city("varmepumpe", c))] if has_vp(c) else []) + [("Fjernvarme eller varmepumpe", path)]
    faqs = [x for i, x in enumerate(f["faq"]) if i != VP_BORROW[c]]
    if not has_vp(c):  # ingen varmepumpe-byside: dens lokale FAQ hører hjemme her
        faqs = faqs + d["vp_faq"] + [(q, a(), k) for q, a, k in L.VP_XFAQ.get(c, [])]
    graph = ld_page(path, title, desc, crumbs, about={"@type": "Thing", "name": "Fjernvarme og varmepumper i " + d["kommune"]}, upd=page_upd(c=c)) + [ld_service(path, f"Luft til vand-varmepumpe i {n}", "varmepumpe", c), ld_faq(path, faqs)]
    def dvp(p):
        d_ = int(str(p).replace(".", "")) - 9386
        return ("+" if d_ > 0 else "−") + L.tal(abs(d_)) + " kr."
    rows = "".join(f'<tr><td>{esc(v)}</td><td>{pn}</td><td class="num">{p} kr.</td><td class="num">{m} kr.</td><td class="num good">{dvp(p)}</td></tr>' for v, pn, p, m in FV_PRICES[c])
    rows += f'<tr class="avg"><td>Landsgennemsnit, vægtet, 374 værker</td><td></td><td class="num">{FV_AVG} kr.</td><td></td><td class="num">{dvp(FV_AVG)}</td></tr>'
    ca, cb, ck = f["contact"]
    tail = (f'Uden for fjernvarmen? Se <a href="{p_city("varmepumpe", c)}">varmepumpe i {esc(n)}</a>, <a href="/varmepumpe/pris/">priser</a> og <a href="/varmepumpe/tilskud/">tilskud</a>.' if has_vp(c)
            else f'Uden for fjernvarmen i {esc(n)}? Se <a href="/varmepumpe/pris/">prisen på en luft til vand-varmepumpe</a>, <a href="/varmepumpe/tilskud/">Varmepumpepuljen</a> og <a href="/solceller/{c}/">solceller i {esc(n)}</a>.')
    blocks = {
        "status": sec("status", f"Status for fjernvarmen i {esc(n)}", srows(f["status"]) + f'<div class="note note-ic">{ic("building")}<div><strong>Spørgsmål om din adresse:</strong> {esc(ca)}: {esc(cb.replace(" · ", ", "))} {src_links([ck])}</div></div>'),
        "varmekilder": splitify(f"""<section id="varmekilder"><h2>{esc(L.FV_SOURCES_H[c])}</h2><ul class="facts">{''.join(f"<li>{t} {src_links(k)}</li>" for t, k in L.FV_SOURCES[c])}</ul></section>"""),
        "andel": splitify(f"""<section id="andel"><h2>Hvor mange huse har fjernvarme i {esc(d['kommune'])}?</h2><p>{L.FV_SHARE[c]()} {src_links(["dst_bol102"])}</p></section>"""),
        "priser": sec("priser", f"Fjernvarmepriser i og omkring {esc(n)}",
                      f'<div class="tbl"><table><thead><tr><th>Værk</th><th>Postnr.</th><th class="num">Årspris inkl. moms</th><th class="num">Pr. MWh</th><th class="num">Forskel til varmepumpe</th></tr></thead><tbody>{rows}</tbody></table></div>{src_links([ft_key(c), "wg_pris"])}',
                      lead=f'Standardhus på 130 m². Sidste kolonne er vores egen udregning: værkets årspris minus driften af en luft til vand-varmepumpe med radiatorer i samme hus (9.386 kr., Bolius). {src_links(["bolius_varme"])}', soft=True),
        "billigst": sec("billigst", f"Fjernvarme eller varmepumpe i {esc(n)}: hvad er billigst?",
                        f'<div class="note"><strong>Vores vurdering (egen læsning af tallene):</strong> {esc(f["local_take"])}</div><p class="small">Udmelding af fjernvarmen kan koste udtrædelsesgodtgørelse, ofte 10.000-100.000 kr. {src_links(["ean_udtr"])}</p>',
                        lead=f'Sammenligningen af årlig varmeudgift står øverst på siden. {src_links([ft_key(c), "bolius_varme"])}'),
        "faq": sec("faq", f"Spørgsmål om fjernvarme og varmepumpe i {esc(n)}", faq_html(faqs) + f'<p style="margin-top:22px">{tail}</p>'),
    }
    if not has_vp(c):  # varmepumpe-indholdet fra den sparede byside
        vfacts = "".join(f"<li>{t} {src_links(k)}</li>" for t, k in d["vp_facts"])
        blocks["lokalt"] = splitify(f"""<section id="lokalt"><h2>Luft til vand-varmepumpe i {esc(n)}: tilskud og varmeplan</h2><p>{esc(d['vp_intro'])}</p><ul class="facts">{vfacts}</ul>
<p class="small muted">Faktatjekket {esc(page_upd(c=c)[0])}. Tjek altid {esc(d['kommune'])}s egne sider og Plandata.dk for din adresse, før du skriver under. {src_links(["plandata"])}</p></section>""")
        blocks["opvarmning"] = splitify(vp_heat_html(c))
        blocks["lokale-byer"] = splitify(vp_towns_html(c))
    order = L.FV_ORDER[c]
    inner = "\n".join(blocks[k] for k in order) + f"""
{"" if has_vp(c) else el_box(c, "varmepumpe")}
{offer_band("varmepumpe", c)}
{splitify(link_block("varmepumpe", c, here="sub"))}"""
    body = f"""{head(title, desc, path, graph, section="varmepumpe", cta=(p_offer("varmepumpe", c), "Få tilbud"))}
<main id="main">
{hero2(crumbs, h1, esc(f['intro']), side=heat_card(c), actions=f'<a class="btn btn-lg" href="{p_offer("varmepumpe", c)}">Få tilbud i {esc(n)}</a><a class="tlink" href="#status">Se fjernvarmestatus</a>', below=trust_line(page_upd(c=c), how=False))}
{inner}
</main>
{footer((p_offer("varmepumpe", c), f"Få tilbud i {n}"))}"""
    return path, body

def elbil_behov_calc():
    """Behovsberegner: pejler køb/leje/abonnement ud fra bolig, km og hjemmeladning. Kører i browseren."""
    return f"""<section id="beregner-behov" class="sec">
<h2>Beregner: hvilken ladeløsning passer dig?</h2>
<p class="lead-p">Svar på felterne. Beregneren pejler dig mod en type løsning (køb, leje eller abonnement med offentlig opladning). Den anbefaler ikke en bestemt leverandør. Intet gemmes.</p>
<form class="calc" id="elbil-behov" data-k="elbil-behov" novalidate aria-labelledby="beregner-behov">
<div class="cgrid">
<label class="cf"><span class="cf-l">Boligtype</span><span class="cf-in"><select name="bolig" required>
<option value="hus">Ejerbolig / parcelhus</option>
<option value="raekke">Rækkehus med egen parkering</option>
<option value="andel">Andels- eller ejerlejlighed</option>
<option value="leje">Lejebolig</option>
</select></span><span class="cf-h">I leje- og andelsbolig kræver fast boks typisk accept. {src_links(["fdm_install"])}</span></label>
<label class="cf"><span class="cf-l">Km pr. år</span><span class="cf-in"><input type="number" name="km" min="1000" max="80000" step="500" value="15000" required inputmode="numeric"><span class="cf-u">km</span></span><span class="cf-h">Samme niveau som Energisparer.dk's ladeeksempel. {src_links(["es_lb"])}</span></label>
<label class="cf"><span class="cf-l">Andel opladning hjemme</span><span class="cf-in"><input type="number" name="hjem" min="0" max="100" step="5" value="80" required inputmode="numeric"><span class="cf-u">%</span></span><span class="cf-h">Offentlig ladning er typisk dyrere end hjemme. {src_links(["fdm_guide", "fdm_pubpris"])}</span></label>
<label class="cf"><span class="cf-l">Bliver boende (år)</span><span class="cf-in"><input type="number" name="aar" min="1" max="30" step="1" value="5" required inputmode="numeric"><span class="cf-u">år</span></span><span class="cf-h">OK-køb indhenter typisk leje efter ca. 42 mdr. på faste udgifter. {src_links(["selectra_lb", "ok_lbpris"])}</span></label>
<label class="cf"><span class="cf-l">Privat parkering ved boligen</span><span class="cf-in"><select name="parkering" required>
<option value="ja">Ja</option>
<option value="nej">Nej</option>
</select></span></label>
<label class="cf"><span class="cf-l">Foretrækker du</span><span class="cf-in"><select name="model" required>
<option value="aaben">Åben for begge</option>
<option value="koeb">At købe</option>
<option value="leje">At leje / abonnere</option>
</select></span></label>
</div>
<div class="cres" aria-live="polite"><p class="cres-h">Pejling</p><dl>
<div class="big"><dt>Anbefalet type</dt><dd data-o="type">–</dd></div>
<div><dt>Årligt forbrug (ca.)</dt><dd data-o="kwh">–</dd></div>
<div><dt>Begrundelse</dt><dd data-o="why">–</dd></div>
</dl>
<p class="small muted">Tommelfingerregel 20 kWh/100 km. Elafgift 2026-2027 er 0,8 øre/kWh, så refusion næsten uden værdi. {src_links(["fdm_hjem", "elafgift", "es_lb"])}</p>
<p class="links-row"><a class="btn" href="/ladeboks/tilbud/">Få tilbud på ladeboks</a><a class="tlink" href="/ladeboks/pris/">Se prissammenligning</a></p>
<button class="btn ghost" type="reset">Nulstil</button></div>
</form>
</section>"""


def elbil_el_defaults():
    """Dagsaktuel anslået samlet elpris (inkl. nettarif, Energinet, elafgift, moms) til elbil-beregnere.
    Bruger samme total() / stats() som /elpris/. Returnerer None, hvis der ingen gyldige data er."""
    days, stale = el_days()
    if not days or not ELD: return None
    d = days[0]
    areas = {}
    for a in EL.AREAS:
        s = EL.stats(ELD, d, a)
        ht = dict(s["hours_tot"])
        night = [ht[f"{h:02d}"] for h in range(0, 6) if f"{h:02d}" in ht]
        areas[a] = {
            "day": round(s["tot_avg"], 2),
            "night": round(sum(night) / len(night), 2) if night else None,
        }
    print(f"[elbil-elpris] build-default dag={d} stale={stale} DK1={areas['DK1']['day']} DK2={areas['DK2']['day']}")
    return {"day": d, "stale": stale, "areas": areas, "fetched": ELD.get("fetched")}


def elbil_km_calc():
    """Km-pris: hjemmeopladet elbil vs. diesel og benzin. Elpris-standard fra dagens /elpris/-data."""
    pack = elbil_el_defaults()
    if pack:
        d1, d2 = pack["areas"]["DK1"]["day"], pack["areas"]["DK2"]["day"]
        n1, n2 = pack["areas"]["DK1"]["night"], pack["areas"]["DK2"]["night"]
        day_lbl = dk_date(pack["day"], False)
        stale_note = (f'<p class="note">Elprisdata er seneste tilgængelige dag ({esc(day_lbl)}), ikke i dag. Tallene kommer fra den samme fil som <a href="/elpris/">elprissiden</a>.</p>'
                      if pack["stale"] else "")
        when = "i dag" if not pack["stale"] else f"den {day_lbl}"
        el_help = (f'Standard er dagsgennemsnittet af den anslåede samlede pris {esc(when)} i Vestdanmark (DK1): '
                   f'<strong>{kr2(d1)} kr./kWh</strong> (Østdanmark DK2: {kr2(d2)} kr.). '
                   f'Inkl. nettarif, Energinets tariffer, elafgift og moms – samme beregning som på <a href="/elpris/">elprisen i dag</a>. '
                   f'Feltet er redigerbart. {src_links(["eds_dap", "eds_tarif", "elafgift_skat"])}')
        chips = []
        for a, lab in (("DK1", "Vestdanmark DK1"), ("DK2", "Østdanmark DK2")):
            chips.append(f'<button type="button" class="chip" data-set="elpris" data-v="{pack["areas"][a]["day"]:.2f}" data-area="{a}">Dag {a}: {kr2(pack["areas"][a]["day"])} kr.</button>')
            if pack["areas"][a]["night"] is not None:
                chips.append(f'<button type="button" class="chip" data-set="elpris" data-v="{pack["areas"][a]["night"]:.2f}" data-area="{a}">Nat 00–06 {a}: {kr2(pack["areas"][a]["night"])} kr.</button>')
        chip_row = (f'<div class="cf cf-x"><span class="cf-l">Brug pris fra {esc(day_lbl)}</span>'
                    f'<span class="cf-btns">{"".join(chips)}</span>'
                    f'<span class="cf-h">Dag = gennemsnit hele døgnet. Nat 00–06 = gennemsnit af timerne kl. 0–6 samme dag, begge som anslået samlet pris. {src_links(["eds_dap", "eds_tarif"])}</span></div>')
        attrs = (f'value="{d1:.2f}" data-day-DK1="{d1:.2f}" data-day-DK2="{d2:.2f}" '
                 f'data-night-DK1="{"" if n1 is None else f"{n1:.2f}"}" data-night-DK2="{"" if n2 is None else f"{n2:.2f}"}"')
        area_field = f"""<label class="cf"><span class="cf-l">Prisområde</span><span class="cf-in"><select name="omraade" required>
<option value="DK1" selected>Vestdanmark (DK1)</option>
<option value="DK2">Østdanmark (DK2)</option>
</select></span><span class="cf-h">Skifter standarden for elpris hjemme til områdets dagsgennemsnit. Du kan stadig rette prisen manuelt.</span></label>"""
        el_field = f"""<label class="cf"><span class="cf-l">Elpris hjemme</span><span class="cf-in"><input type="number" name="elpris" min="0.5" max="8" step="0.01" {attrs} required inputmode="decimal"><span class="cf-u">kr./kWh</span></span><span class="cf-h">{el_help}</span></label>"""
        lead = (f'Sammenlign energiudgift pr. kørt kilometer. Elpris-standarden er dagsgennemsnittet af den anslåede samlede pris {esc(when)} '
                f'(DK1 {kr2(d1)} kr./kWh) fra <a href="/elpris/">elprissiden</a>. Benzin- og dieselpriser udfylder du selv. Kun energi – ikke forsikring, værditab eller service.')
    else:
        stale_note = '<p class="note">Vi kunne ikke læse dagsaktuelle elpriser ind i beregneren. Udfyld selv elpris hjemme – se <a href="/elpris/">elprisen i dag</a>, når den er tilgængelig.</p>'
        chip_row = ""
        area_field = ""
        el_field = f"""<label class="cf"><span class="cf-l">Elpris hjemme</span><span class="cf-in"><input type="number" name="elpris" min="0.5" max="8" step="0.01" required inputmode="decimal" placeholder="fx 2,08"><span class="cf-u">kr./kWh</span></span><span class="cf-h">Ingen build-time elprisdata. Brug din egen pris eller tal fra <a href="/elpris/">elprissiden</a>. {src_links(["eds_dap", "eds_tarif"])}</span></label>"""
        lead = 'Sammenlign energiudgift pr. kørt kilometer. Udfyld elpris hjemme selv. Benzin- og dieselpriser udfylder du også. Kun energi – ikke forsikring, værditab eller service.'
    return f"""<section id="beregner-km" class="sec">
<h2>Beregner: pris pr. km – elbil vs. diesel og benzin</h2>
<p class="lead-p">{lead}</p>
{stale_note}
<form class="calc" id="elbil-km" data-k="elbil-km" novalidate aria-labelledby="beregner-km">
<div class="cgrid">
<label class="cf"><span class="cf-l">Km pr. år</span><span class="cf-in"><input type="number" name="km" min="1000" max="80000" step="500" value="15000" required inputmode="numeric"><span class="cf-u">km</span></span><span class="cf-h">{src_links(["es_lb"])}</span></label>
<label class="cf"><span class="cf-l">Elbil forbrug</span><span class="cf-in"><input type="number" name="el_forbrug" min="10" max="40" step="0.1" value="20" required inputmode="decimal"><span class="cf-u">kWh/100 km</span></span><span class="cf-h">FDM-tommelfingerregel ca. 20 kWh/100 km. {src_links(["fdm_hjem", "ok_lbpris"])}</span></label>
{area_field}
{el_field}
{chip_row}
<label class="cf"><span class="cf-l">Dieselpris</span><span class="cf-in"><input type="number" name="dieselpris" min="5" max="30" step="0.1" value="13.5" required inputmode="decimal"><span class="cf-u">kr./l</span></span><span class="cf-h">Ret til din tankstationspris. {src_links(["fdm_100kr"])}</span></label>
<label class="cf"><span class="cf-l">Diesel forbrug</span><span class="cf-in"><input type="number" name="diesel_forbrug" min="2" max="15" step="0.1" value="5.5" required inputmode="decimal"><span class="cf-u">l/100 km</span></span></label>
<label class="cf"><span class="cf-l">Benzinpris</span><span class="cf-in"><input type="number" name="benzinpris" min="5" max="30" step="0.1" value="14" required inputmode="decimal"><span class="cf-u">kr./l</span></span></label>
<label class="cf"><span class="cf-l">Benzin forbrug</span><span class="cf-in"><input type="number" name="benzin_forbrug" min="3" max="15" step="0.1" value="6.5" required inputmode="decimal"><span class="cf-u">l/100 km</span></span></label>
</div>
<div class="cres" aria-live="polite"><p class="cres-h">Resultat</p><dl>
<div class="big"><dt>Elbil pr. km</dt><dd data-o="el_km">–</dd></div>
<div><dt>Diesel pr. km</dt><dd data-o="di_km">–</dd></div>
<div><dt>Benzin pr. km</dt><dd data-o="be_km">–</dd></div>
<div><dt>Elbil pr. år</dt><dd data-o="el_aar">–</dd></div>
<div><dt>Diesel pr. år</dt><dd data-o="di_aar">–</dd></div>
<div><dt>Benzin pr. år</dt><dd data-o="be_aar">–</dd></div>
</dl>
<p class="small muted">Kun energi til kørsel. FDM's fulde bilbudget er højere. Offentlig lynladning er typisk dyrere end hjemme. {src_links(["fdm_drift26", "fdm_pubpris"])}</p>
<button class="btn ghost" type="reset">Nulstil</button></div>
</form>
</section>"""


def national_page(path):
    g = NATIONAL[path]; svc = g["svc"]; noform = g.get("noform", False)
    is_elbil = svc == "ladeboks"
    title = f"{g['title']} | {BRAND}"
    if len(title) > 68: title = g["title"]
    if is_elbil:
        crumbs = [("Forside", "/"), ("Opladning af elbil", "/opladning-af-elbil/"), (g["crumb"], path)] if path != "/opladning-af-elbil/" else [("Forside", "/"), (g["crumb"], path)]
        if path == "/opladning-af-elbil/": crumbs = [("Forside", "/"), (g["crumb"], path)]
    else:
        crumbs = [("Forside", "/"), (SERVICES[svc]["name"], p_hub(svc)), (g["crumb"], path)] if path.startswith(p_hub(svc)) else [("Forside", "/"), (g["crumb"], path)]
    upd = page_upd(g)
    graph = ld_page(path, title, g["desc"], crumbs, upd=upd) + [ld_faq(path, g["faq"])]
    is_offer = path.endswith("/tilbud/")
    ids = [slug(h) for h, _ in g["sections"]]
    secs = "".join(splitify(f'<section id="{i}"><h2>{esc(h)}</h2>{blocks_html(b)}</section>', soft=False) for i, (h, b) in zip(ids, g["sections"]))
    checked = upd[0] if g.get("updated") else LAST_CHECKED
    extra = (checklist(svc) + how_it_works(svc)) if g.get("checklist") else ""
    calc_html = ""
    if g.get("calc") == "behov":
        calc_html = elbil_behov_calc()
    elif g.get("calc") == "km":
        calc_html = elbil_km_calc()
    faq = sec("faq", "Ofte stillede spørgsmål", faq_html(g['faq']) + f'<p class="small muted" style="margin-top:22px">Faktatjekket {esc(checked)}. Priser er vejledende spænd fra de angivne kilder, ikke tilbud.</p>')
    if is_offer:
        band = ctaband("Klar til at få et tilbud?", "Formularen tager omkring et minut. Det er gratis og uforpligtende.", "#lead-form", "Udfyld formularen")
    elif noform:
        band = ctaband("Skal du også have solceller?", f"{esc(BRAND)} kan sende din forespørgsel på solceller til én installatør i dit område.", "/solceller/tilbud/", "Tilbud på solceller")
    elif is_elbil:
        band = offer_band("ladeboks")
    else:
        band = offer_band(svc)
    if is_elbil:
        others = "".join(rcard(NAT_IC.get(u, "bolt"), t, d, u) for u, t, d, _ in ELBIL_NAV if u != path)
        links = f"""<section class="links" id="mere" aria-labelledby="mere-h"><h2 id="mere-h">Mere om opladning af elbil</h2>
<div class="rgrid">{others}</div>
<p class="links-row"><a class="more" href="/opladning-af-elbil/">Overblik: opladning af elbil</a> <a class="more" href="/solceller/">Solceller i din by</a> <a class="more" href="/elpris/">Elpris i dag</a></p></section>"""
    else:
        o = OTHER[svc]
        city_cards = "".join(f'<li><span class="cn">{ic("pin")}{esc(CITIES[c]["name"])}</span><a href="{p_city(svc, c)}">{esc(city_label(svc, c))}</a>{"" if p_city(svc, c) == p_sub(svc, c) else f'<a class="small" href="{p_sub(svc, c)}">{"Regler og byggetilladelse" if svc == "solceller" else "Fjernvarme eller varmepumpe"}</a>'}</li>' for c in CITIES)
        others = "".join(rcard(NAT_IC[u], t, d, u) for u, t, d in NAT_LINKS[svc] + [CALC] if u != path)
        links = f"""<section class="links" id="mere" aria-labelledby="mere-h"><h2 id="mere-h">Lokale regler og tilbud i din by</h2>
<h3>{esc(SERVICES[svc]['name'])} i din by</h3><details class="morec"><summary>Vis alle {len(CITIES)} byer</summary><ul class="citylist">{city_cards}</ul></details>
<h3>Flere guides</h3><div class="rgrid">{others}</div>
<p class="links-row"><a class="more" href="{p_hub(o)}">{esc(SERVICES[o]['name'])} i de samme byer</a> <a class="more" href="{p_hub(svc)}">Overblik: {esc(SERVICES[svc]['name_lc'])} i alle byer</a> <a class="more" href="/opladning-af-elbil/">Opladning af elbil</a></p></section>"""
    inner = f"{calc_html}{secs}{extra}\n{faq}\n{band}\n{splitify(links)}"
    if is_offer:
        hero_html = f"""<section class="tilbud-hero"><div class="wrap">{breadcrumbs(crumbs)}<h1>{esc(g['h1'])}</h1><p class="lead-p">{esc(g['intro'])}</p>
{form(svc)}
{trust_line(upd, how=False)}</div></section>"""
        hd = head(title, g['desc'], path, graph, focus="Krypteret")
        ft = footer()
    elif is_elbil:
        # Elbil-introer er betroet forfattertekst og må indeholde <a> (samme mønster som sektionerne)
        cta_offer = "/ladeboks/tilbud/"
        hero_html = hero2(crumbs, g['h1'], g['intro'], actions=f'<a class="btn btn-lg" href="{cta_offer}">Få tilbud på ladeboks</a><a class="tlink" href="#{ids[0]}">Læs guiden</a>', below=trust_line(upd, how=False))
        hd = head(title, g['desc'], path, graph, section="elbil", cta=(cta_offer, "Få tilbud"))
        ft = footer((cta_offer, "Få tilbud på ladeboks"))
    else:
        hero_html = hero2(crumbs, g['h1'], esc(g['intro']), actions=f'<a class="btn btn-lg" href="{p_offer(svc)}">Få tilbud på {"solceller" if svc == "solceller" else "varmepumpe"}</a><a class="tlink" href="#{ids[0]}">Læs guiden</a>', below=trust_line(upd, how=False))
        hd = head(title, g['desc'], path, graph, section=svc, cta=(p_offer(svc), "Få tilbud"))
        ft = footer((p_offer(svc), "Få tilbud"))
    calc_js = '<script src="/assets/calc.js" defer></script>' if g.get("calc") else ""
    body = f"""{hd}
<main id="main">
{hero_html}
{inner}
</main>
{ft}
{calc_js}"""
    return path, body

def hub_page(svc):
    path = p_hub(svc); s = SERVICES[svc]; o = OTHER[svc]
    if svc == "solceller":
        title = f"Solceller 2026: regler og tilbud i {n_byer()} | {BRAND}"
        desc = fit_desc(f"Solceller i {city_list()}: kommunernes regler, priser i 2026, elafgift og håndværkerfradrag.",
                        f"Solceller i {n_byer()} fra {CITIES[next(iter(CITIES))]['name']} til {CITIES[list(CITIES)[-1]]['name']}: kommunernes regler, priser i 2026, elafgift og håndværkerfradrag.")
        intro = "Reglerne for solceller er nogenlunde ens i hele landet, men kommunerne formulerer dem forskelligt. I Randers står der fx, at det \"i udgangspunktet\" kræver byggetilladelse, og Esbjerg har detaljerede krav til placeringen på taget. Vælg din by og se, hvad der gælder."
        side = sol_price_card()
    else:
        title = f"Luft-vand-varmepumpe: tilskud og tilbud i {n_byer()} | {BRAND}"
        desc = fit_desc(f"Varmepumpe i {city_list()}: fjernvarmestatus, tilskudsregler og priser.",
                        f"Luft til vand-varmepumpe i {n_byer()}: lokal fjernvarmestatus, fjernvarmepriser og hvad en varmepumpe koster. Vælg din by.")
        intro = "Det vigtigste spørgsmål før en luft til vand-varmepumpe er, om der kommer fjernvarme til din adresse. Det afgør også, om du kan få tilskud. Status er meget forskellig fra by til by. Vælg din by og se den lokale status."
        side = vp_cost_card()
    crumbs = [("Forside", "/"), (s["name"], path)]
    cards = "".join(f'<div class="card"><a class="card-t" href="{p_city(svc,c)}">{ic("pin")}<strong>{esc(city_label(svc,c))}</strong></a><span>{esc(strip((CITIES[c]["sol_facts"] if svc=="solceller" else CITIES[c]["vp_facts"])[0][0])[:140])}…</span>{"" if p_city(svc,c) == p_sub(svc,c) else f'<a class="sub" href="{p_sub(svc,c)}">{"Regler og byggetilladelse" if svc=="solceller" else "Fjernvarme eller varmepumpe?"}</a>'}</div>' for c in CITIES)
    guides = "".join(rcard(NAT_IC[u], t, d, u) for u, t, d in NAT_LINKS[svc]) + rcard("calc", CALC[1], CALC[2], CALC[0] + "#" + svc) + rcard("bolt", EL_URL[1], EL_URL[2], EL_URL[0])
    faqs = SOL_GENERAL_FAQ if svc == "solceller" else VP_GENERAL_FAQ
    graph = ld_page(path, title, desc, crumbs, typ="CollectionPage") + [ld_faq(path, faqs)]
    inner = f"""{sec("byer", "Vælg din by", f'<div class="cards">{cards}</div>', lead=f"Lokale sider for {n_byer()}. Hver side har kommunens egne regler og kontakter, med kilder.")}
{sec("guides", f"Guides til {esc(s['name_lc'])}", f'<div class="rgrid">{guides}</div>', soft=True)}
{how_it_works(svc)}
{checklist(svc)}
{sec("faq", "Ofte stillede spørgsmål", faq_html(faqs))}
{offer_band(svc)}
{splitify(f'<section class="links" id="mere"><h2>{esc(SERVICES[o]["name"])} i de samme byer</h2>{rcard(SVC_IC[o], SERVICES[o]["name"] + " i de samme byer", SERVICES[o]["hub_title"], p_hub(o))}</section>')}"""
    body = f"""{head(title, desc, path, graph, section=svc, cta=(p_offer(svc), "Få tilbud"))}
<main id="main">
{hero2(crumbs, s['hub_title'], esc(intro), side=side, actions=f'<a class="btn btn-lg" href="{p_offer(svc)}">Få tilbud</a><a class="tlink" href="#byer">Vælg din by</a>', below=trust_line(how=False))}
{inner}
</main>
{footer((p_offer(svc), "Få tilbud"))}"""
    return path, body

def sol_price_card(h=True):
    rows = "".join(f'<li><span>{esc(a.replace(" (", ", ").rstrip(")"))}</span><b>{esc(b.replace("ca. ", ""))}</b></li>' for a, b, _ in SOL_PRICE_ROWS)
    t = f'<h2>Solceller: pris 2026</h2><p class="sub">Anlæg inkl. montering</p>' if h else ""
    return f'<div class="hero-card">{t}<div class="ptable" style="background:#fff;margin:0"><ul>{rows}</ul></div>{src_links(["es_sol"])}</div>'

def vp_cost_card():
    num = lambda t: int(str(t).replace(" kr.", "").replace(".", ""))
    rows = [(a.replace("Luft til vand-varmepumpe med ", "Varmepumpe, ").replace("Fjernvarme (landsgennemsnit)", "Fjernvarme, landsgns."), num(b), "vp" if "varmepumpe" in a.lower() else "") for a, b, _ in FV_COMPARE_ROWS]
    return (f'<div class="hero-card"><h2>Årlig varmeudgift</h2><p class="sub">Hus på 130 m², kr. om året inkl. moms</p>{hbars(rows)}'
            f'{src_links(["bolius_varme", "ft_pris"])}</div>')

POPULAR = ["silkeborg", "roskilde", "esbjerg", "holstebro", "hoersholm", "aarhus", "odense"]
def home():
    path = "/"
    title = f"{BRAND}: tilbud på solceller og varmepumpe i din by"
    desc = fit_desc(f"Lokale regler, fjernvarmestatus, tilskud og priser for solceller og luft til vand-varmepumper i {city_list()}.",
                    f"Lokale regler, fjernvarmestatus, tilskud og priser for solceller og luft til vand-varmepumper i {n_byer()}, fra {city_list().split(', ')[0]} til {CITIES[list(CITIES)[-1]]['name']}.")
    graph = [g_ for g_ in ld_page(path, title, desc, [("Forside", "/")]) if g_.get("@type") != "BreadcrumbList"]
    graph[1].pop("breadcrumb", None)
    start = f"""<form class="start" id="start" action="/solceller/tilbud/" method="get" data-start>
<div class="start-h"><strong>Hvad vil du have tilbud på?</strong></div>
<div class="tiles"><label class="tile"><input type="radio" name="ydelse" value="solceller" checked><span><i>{ic("sun")}</i><span><strong>Solceller</strong><small>Med eller uden batteri</small></span></span></label>
<label class="tile"><input type="radio" name="ydelse" value="varmepumpe"><span><i>{ic("pump")}</i><span><strong>Varmepumpe</strong><small>Luft til vand</small></span></span></label></div>
<div class="start-row"><label class="pnf">{ic("pin")}<span class="vh">Postnummer</span><input type="text" name="pn" inputmode="numeric" pattern="[0-9]{{4}}" maxlength="4" placeholder="Postnummer, fx 8600" autocomplete="postal-code"></label><button class="btn" type="submit">Næste</button></div>
<p class="start-foot">Gratis og uforpligtende. Du vælger selv, om du vil sige ja til tilbuddet.</p></form>"""
    num = lambda t: int(str(t).replace(" kr.", "").replace(".", ""))
    vprows = [(a.replace("Luft til vand-varmepumpe med ", "Varmepumpe, ").replace("Fjernvarme (landsgennemsnit)", "Fjernvarme, landsgns."), num(b), "vp" if "varmepumpe" in a.lower() else "") for a, b, _ in FV_COMPARE_ROWS if "gulvvarme" not in a]
    prow = "".join(f'<li><span>{esc(a.replace(" (", ", ").rstrip(")"))}</span><b>{esc(b.replace("ca. ", ""))}</b></li>' for a, b, _ in SOL_PRICE_ROWS)
    names = {CITIES[c]["name"].lower(): p_city("solceller", c) for c in CITIES}
    pop = [c for c in POPULAR if c in CITIES]
    allc = "".join(f'<li><a href="{p_city("solceller", c)}">{esc(CITIES[c]["name"])}</a></li>' for c in sorted(CITIES, key=lambda x: CITIES[x]["name"]))
    body = f"""{head(title, desc, path, graph, cta=("#start", "Få tilbud"))}
<main id="main">
<section class="hero hero-home"><div class="wrap hero-grid">
<div class="hero-txt"><h1>Lokale regler og tilbud på solceller og varmepumpe</h1>
<p class="lead-p">Se kommunens regler, fjernvarmestatus og typiske priser i din by, alt med kilder. Vil du have et tilbud, sender vi din forespørgsel til én installatør.</p>
{start}</div>
<div class="hero-side">{home_meter()}</div>
</div></section>
<section id="saadan-virker-det" class="sec sec-soft"><div class="wrap"><h2>Sådan virker det</h2><ol class="steps">
<li><strong>Læs, hvad der gælder hos dig</strong><span>Kommunens regler, fjernvarmeplaner og lokale priser for din by, med link til hver kilde.</span></li>
<li><strong>Svar på tre korte trin</strong><span>Det tager omkring et minut. Kun postnummer, navn, telefon og e-mail er påkrævet.</span></li>
<li><strong>Én installatør kontakter dig</strong><span>Du får en e-mail med installatørens navn og CVR-nummer, så snart dine oplysninger er sendt.</span></li></ol></div></section>
<section class="sec" id="ydelser"><div class="wrap svc2">
<div><h2>Solceller</h2><p>På et almindeligt hustag kræver solceller i de fleste kommuner ingen byggetilladelse. Lokalplanen og bevaringshensyn kan ændre det, og det står på din bys side.</p>
<div class="ptable"><ul><li class="ph2"><span>Anlæg, inkl. montering</span><span>Pris 2026</span></li>{prow}</ul></div>{src_links(["es_sol"])}
<p class="links-row"><a class="tlink" href="/solceller/">Regler i din kommune</a><a class="tlink" href="/solceller/kan-det-betale-sig/">Kan det betale sig?</a><a class="tlink" href="/solceller/med-batteri/">Med batteri</a></p></div>
<div><h2>Luft til vand-varmepumpe</h2><p>Det første spørgsmål er, om fjernvarmen kommer til din vej. Din bys side viser værkets planer og pris, og hvad en varmepumpe sparer i forhold til den.</p>
<div class="ptable" style="padding:16px 22px"><p class="small muted" style="margin:0 0 8px">Årlig varmeudgift, hus på 130 m², kr.</p>{hbars(vprows)}</div>{src_links(["bolius_varme", "ft_pris"])}
<p class="links-row"><a class="tlink" href="/varmepumpe/">Fjernvarme eller varmepumpe i din by</a><a class="tlink" href="/varmepumpe/pris/">Pris</a><a class="tlink" href="/varmepumpe/tilskud/">Tilskud</a></p></div>
</div></section>
<section class="sec sec-soft" id="elbil"><div class="wrap">
<h2>Opladning af elbil</h2>
<p>Sammenlign ladebokse, leje eller køb, installation og elafgift, og brug beregnerne til behov og pris pr. km mod benzin og diesel.</p>
<div class="rgrid">{"".join(rcard(NAT_IC.get(u, "bolt"), t, d, u) for u, t, d, _ in ELBIL_NAV[:4])}{rcard("calc", "Behovsberegner", "Find typen af ladeløsning.", "/opladning-af-elbil/beregner/")}{rcard("doc", "Tilbud på ladeboks", "Uforpligtende forespørgsel.", "/ladeboks/tilbud/")}</div>
<p class="links-row"><a class="tlink" href="/opladning-af-elbil/">Hele sektionen</a><a class="tlink" href="/ladeboks/pris/">Ladeboks pris</a><a class="tlink" href="/opladning-af-elbil/elbil-vs-benzin/">Elbil vs. benzin</a></p>
</div></section>
<section class="findby" id="byer"><div class="wrap">
<div><h2>Find din by</h2><p>{len(CITIES)} byer har deres egen side med kommunens regler, fjernvarmestatus og lokale kontakter.</p></div>
<div><form class="cityfind" action="/solceller/" method="get" role="search" data-cities='{esc(json.dumps(names, ensure_ascii=False))}'><label class="pnf">{ic("search")}<span class="vh">Søg efter by</span><input type="search" name="by" list="bylist" placeholder="Søg blandt {len(CITIES)} byer" autocomplete="off"></label><button type="submit">Søg</button><datalist id="bylist">{"".join(f'<option value="{esc(CITIES[c]["name"])}">' for c in CITIES)}</datalist></form>
{chips([(CITIES[c]["name"], p_city("solceller", c)) for c in pop])}
<details class="allcities"><summary>Vis alle {len(CITIES)} byer</summary><ul>{allc}</ul></details></div>
</div></section>
<section class="sec who" id="hvem"><div class="wrap"><h2>Hvem står bag?</h2><div><p>{esc(BRAND)} drives af {esc(COMPANY_NAME)}, CVR {esc(CVR)}, {esc(COMPANY_ADDRESS)}. Vi er en formidlingstjeneste og ikke selv installatør. Alle tal på sitet har en kilde, og indholdet blev senest faktatjekket {esc(LAST_CHECKED)}. Vi viser ingen anmeldelser eller kundetal, som vi ikke kan dokumentere.</p>
<p class="disclose">{upd_html(page_upd())}.</p><a class="tlink" href="/om-os/">Om os og metode</a></div></div></section>
</main>
{footer(("#start", "Få tilbud"))}"""
    return path, body

def simple_page(path, title, desc, h1, inner, noindex=False):
    crumbs = [("Forside", "/"), (h1, path)]
    graph = ld_page(path, title, desc, crumbs)
    up = "" if noindex else f'<p class="small muted upd">{upd_html(page_upd())}</p>'
    return path, f"""{head(title, desc, path, graph, noindex)}
<main id="main"><div class="wrap narrow page-simple">{breadcrumbs(crumbs)}<h1>{esc(h1)}</h1>{up}{inner}</div></main>
{footer()}"""

# ---------- v7: beregner ----------
def calc_field(name, label, value, unit, keys, step="any", help_=""):
    h = f'<span class="cf-h">{help_} {src_links(keys)}</span>' if (help_ or keys) else ""
    return f'<label class="cf"><span class="cf-l">{label}</span><span class="cf-in"><input type="number" name="{name}" value="{value}" step="{step}" min="0" inputmode="decimal"><span class="cf-u">{unit}</span></span>{h}</label>'

def calc_el_today():
    """Valgfri knap: brug dagens gennemsnitlige samlede elpris (kildebaseret standard 1,45 kr. bevares)."""
    days, stale = el_days()
    if not days or stale: return ""
    b = "".join(f'<button type="button" class="chip" data-set="el" data-v="{EL.stats(ELD, days[0], a)["tot_avg"]:.2f}">{a}: {kr2(EL.stats(ELD, days[0], a)["tot_avg"])} kr.</button>' for a in EL.AREAS)
    return f'<div class="cf cf-x"><span class="cf-l">Brug dagens gennemsnitspris ({dk_date(days[0], False)})</span><span class="cf-btns">{b}</span><span class="cf-h">Anslået samlet pris inkl. moms fra <a href="/elpris/">elprissiden</a>. Én dags pris siger mindre om et helt år end tallet ovenfor.</span></div>'

def calc_page():
    path = "/beregner/"
    title = f"Beregner: kan solceller og varmepumpe betale sig? | {BRAND}"
    if len(title) > 68: title = "Beregner: kan solceller og varmepumpe betale sig?"
    desc = "Regn selv på tilbagebetalingstiden for solceller og luft til vand-varmepumpe. Ret alle tal, og se kilden bag hver standardværdi. Intet gemmes."
    h1 = "Beregner: kan solceller eller en varmepumpe betale sig?"
    crumbs = [("Forside", "/"), ("Beregner", path)]
    upd = page_upd({"updated": ("25. oktober 2026", "2026-10-25")})
    graph = ld_page(path, title, desc, crumbs, upd=upd) + [{"@type": "WebApplication", "@id": url(path) + "#app", "name": "Energitjekket-beregner", "applicationCategory": "FinanceApplication", "operatingSystem": "Alle browsere", "url": url(path), "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "DKK"}, "provider": {"@id": SITE_URL + "/#org"}}]
    sol = f"""<form class="calc" data-k="sol" aria-labelledby="solceller-h" novalidate>
<div class="cgrid">
{calc_field("kwp", "Anlæggets størrelse", "6", "kWp", ["es_sol"], help_="Et typisk parcelhusanlæg er 6 kWp.")}
{calc_field("pris", "Pris inkl. montering", "92000", "kr.", ["es_sol"], step="1000", help_="Ca. 90.000-95.000 kr. for 6 kWp.")}
{calc_field("prod", "Produktion pr. kWp om året", "950", "kWh", ["es_sol", "pvgis"], step="10", help_="Ca. 950-1.050 kWh mod syd. Se tallet for din by på bysiden.")}
{calc_field("eg", "Andel du selv bruger", "35", "%", ["es_sol"], step="1", help_="35 % uden batteri. Elbil eller varmepumpe i dagtimerne hæver andelen.")}
{calc_field("p1", "Værdi pr. kWh, du selv bruger, 2026-2027", "1.13", "kr.", ["es_sol", "elafgift"], step="0.01", help_="Lav elafgift (0,8 øre) i 2026 og 2027.")}
{calc_field("p2", "Værdi pr. kWh, du selv bruger, fra 2028", "2.03", "kr.", ["es_sol", "elafgift_lov"], step="0.01", help_="Elafgiften stiger igen fra 2028 efter gældende lov.")}
{calc_field("aar", "Hele år med lav elafgift tilbage", "1", "år", [], step="1", help_="Vores antagelse: et anlæg sat op i slutningen af 2026 har ét helt år (2027) med lav afgift.")}
{calc_field("salg", "Salgspris for overskudsstrøm", "0.52", "kr./kWh", ["es_sol"], step="0.01")}
{calc_field("drift", "Faste udgifter pr. år", "500", "kr.", ["se_sol"], step="50", help_="Gebyr og abonnement til netselskabet.")}
</div>
<div class="cres" aria-live="polite"><p class="cres-h">Resultat</p><dl>
<div><dt>Produktion om året</dt><dd data-o="prod">–</dd></div>
<div><dt>Gevinst pr. år med lav elafgift</dt><dd data-o="g1">–</dd></div>
<div><dt>Gevinst pr. år fra 2028</dt><dd data-o="g2">–</dd></div>
<div class="big"><dt>Tilbagebetalingstid</dt><dd data-o="tb">–</dd></div>
<div><dt>Nettogevinst efter 25 år</dt><dd data-o="tot">–</dd></div></dl>
<p class="small muted">Uden renter, effekttab og inverterskifte (typisk 8.000-18.000 kr. efter ca. 10 år). Elpriserne holdes uændrede. {src_links(["es_sol", "se_sol"])}</p>
<button class="btn ghost" type="reset">Nulstil til standardværdier</button></div>
</form>"""
    kilde = "".join(f'<option value="{v}"{" selected" if v == "18433" else ""}>{esc(l)} ({v[:-3]}.{v[-3:]} kr.)</option>' for l, v in [("Gasfyr", "18433"), ("Oliefyr", "32388"), ("Elradiatorer", "30974"), ("Fjernvarme, landsgennemsnit", "16953")])
    vp = f"""<form class="calc" data-k="vp" aria-labelledby="varmepumpe-h" novalidate>
<div class="cgrid">
<label class="cf"><span class="cf-l">Det varmer du med i dag</span><span class="cf-in"><select name="kilde">{kilde}</select></span><span class="cf-h">Udfylder varmeudgiften med Bolius' driftstal for et 130 m² hus. {src_links(["bolius_varme"])}</span></label>
{calc_field("old", "Din varmeudgift i dag pr. år", "18433", "kr.", [], step="100", help_="Ret til din egen regning, hvis du kender den.")}
{calc_field("beh", "Varmebehov inkl. varmt vand", "18100", "kWh", ["bolius_varme"], step="100", help_="Bolius' standardhus på 130 m².")}
{calc_field("scop", "Varmepumpens SCOP", "3.5", "", ["es_vp"], step="0.1", help_="1 kWh strøm giver ca. 3-4 kWh varme. Gulvvarme giver højere SCOP.")}
{calc_field("el", "Samlet elpris", "1.45", "kr./kWh", ["es_vp"], step="0.01", help_="Ca. 1,45 kr. i DK1 og 1,55 kr. i DK2 i fyringssæsonen 2026.")}
{calc_el_today()}
{calc_field("serv", "Service pr. år", "0", "kr.", ["bolius_varme"], step="100", help_="Sat til 0, fordi varmeudgiften ovenfor heller ikke har service med. Bolius anslår ca. 2.000 kr. for en varmepumpe.")}
{calc_field("pris", "Pris inkl. montering", "110000", "kr.", ["es_vp", "se_vp"], step="1000", help_="Luft til vand: typisk 90.000-150.000 kr.")}
<label class="cf cf-chk"><span class="cf-l"><input type="checkbox" name="tils"> Jeg regner med tilskud fra Varmepumpepuljen</span><span class="cf-h">Puljen for 2026 er lukket og forlænges i 2027. Den krævede bl.a., at huset ligger uden for fjernvarme. Sæt kun flueben, hvis du har fået tilsagn. {src_links(["se_vpp", "vpp_faq"])}</span></label>
{calc_field("tilsk", "Tilskud", "27000", "kr.", ["se_vpp"], step="1000")}
</div>
<div class="cres" aria-live="polite"><p class="cres-h">Resultat</p><dl>
<div><dt>Varmepumpens elforbrug</dt><dd data-o="kwh">–</dd></div>
<div><dt>Drift pr. år med varmepumpe</dt><dd data-o="drift">–</dd></div>
<div><dt>Besparelse pr. år</dt><dd data-o="spar">–</dd></div>
<div><dt>Din pris efter tilskud</dt><dd data-o="net">–</dd></div>
<div class="big"><dt>Tilbagebetalingstid</dt><dd data-o="tb">–</dd></div></dl>
<p class="small muted">Uden renter og uden den højere elafgift fra 2028. Med standardværdierne giver det samme resultat som Energisparer.dk's eksempel for et gasfyr (ca. 8 år). {src_links(["es_vp"])}</p>
<button class="btn ghost" type="reset">Nulstil til standardværdier</button></div>
</form>"""
    inner = f"""<section id="solceller"><h2 id="solceller-h">Solceller: tilbagebetaling</h2>
<p>Strøm, du selv bruger, er mere værd end strøm, du sælger. Derfor betyder andelen, du selv bruger, mest. Læs baggrunden i <a href="/solceller/kan-det-betale-sig/">kan solceller betale sig?</a></p>
{sol}</section>
<section id="varmepumpe"><h2 id="varmepumpe-h">Luft til vand-varmepumpe: tilbagebetaling</h2>
<p>Besparelsen er din varmeudgift i dag minus varmepumpens elregning. Ligger huset i et fjernvarmeområde, kan du ikke få tilskud. Se <a href="/varmepumpe/">status i din by</a>.</p>
{vp}</section>
<section id="metode"><h2>Sådan regner beregneren</h2>
<ul class="facts"><li>Solceller: produktion = kWp × kWh pr. kWp. Gevinst pr. år = (egen andel × værdi pr. kWh) + (solgt andel × salgspris) − faste udgifter. Tilbagebetalingstiden tæller år for år, først med lav elafgift og derefter med fuld afgift.</li>
<li>Varmepumpe: elforbrug = varmebehov ÷ SCOP. Drift = elforbrug × elpris + service. Tilbagebetalingstid = (pris − tilskud) ÷ (varmeudgift i dag − drift).</li>
<li>Beregneren kører kun i din browser. Den sætter ingen cookies, sender intet og gemmer intet.</li></ul>
<p class="small muted">Standardværdierne er tjekket {esc(upd[0])}. Resultatet er et overslag, ikke et tilbud. Få en konkret pris fra en installatør.</p></section>
"""
    tocs = [("solceller", "Solceller"), ("varmepumpe", "Varmepumpe"), ("metode", "Sådan regner vi"), ("tilbud", "Få en konkret pris")]
    inner = "\n".join(splitify(x, soft=False) for x in re.findall(r'<section id=.*?</section>', inner, re.S))
    body = f"""{head(title, desc, path, graph, section="guides", cta=("/#start", "Få tilbud"))}
<main id="main">
{hero2(crumbs, h1, "Ret tallene, så de passer til dit hus. Alle standardværdier kommer fra de kilder, der står ved hvert felt. Beregneren gemmer intet og bruger ingen cookies.", actions='<a class="btn btn-lg" href="#solceller">Solceller</a><a class="btn btn-lg ghost" href="#varmepumpe">Varmepumpe</a>', below=trust_line(upd, how=False))}
{inner}
{ctaband("Vil du have en konkret pris?", "Udfyld en kort formular, så sender vi din forespørgsel til én udvalgt installatør i dit område. Det er gratis og uforpligtende.", "/solceller/tilbud/", "Tilbud på solceller", '<a class="tlink" href="/varmepumpe/tilbud/">Tilbud på varmepumpe</a>')}
</main>
<noscript><p class="wrap small">Beregneren kræver JavaScript. Formlerne står under "Sådan regner beregneren".</p></noscript>
<script src="/assets/calc.js" defer></script>
{footer()}"""
    return path, body

# ---------- elpris (/elpris/ + boks på bysider) ----------
ELD = EL.load()
EL_NOW = EL.now_cph()
EL_URL = ("/elpris/", "Elprisen i dag og i morgen", "Timepriser for DK1 og DK2 med nettarif, elafgift og moms.")
WD = ["mandag", "tirsdag", "onsdag", "torsdag", "fredag", "lørdag", "søndag"]
MN = ["januar", "februar", "marts", "april", "maj", "juni", "juli", "august", "september", "oktober", "november", "december"]
def dk_date(d, wd=True):
    d = dt.date.fromisoformat(d) if isinstance(d, str) else d
    return (WD[d.weekday()] + " " if wd else "") + f"{d.day}. {MN[d.month - 1]} {d.year}"
def kr2(x): return f"{x:.2f}".replace(".", ",").replace("-", "−")
def el_days():
    """(dage der vises, forældet?) – i dag og i morgen, ellers seneste dag i datafilen."""
    if not ELD or not ELD.get("days"): return [], True
    t = EL_NOW.date(); ds = sorted(ELD["days"])
    show = [x for x in (t.isoformat(), (t + dt.timedelta(days=1)).isoformat()) if x in ds]
    return (show, False) if show and show[0] == t.isoformat() else (ds[-1:], True)
def price_area(c):
    if CITIES[c].get("price_area"): return CITIES[c]["price_area"]
    reg = CITIES[c].get("region") or CITY_REGION.get(c)
    if reg not in EL.REGION_AREA: raise SystemExit(f"Ukendt prisområde for {c}: sæt CITIES['{c}']['price_area'] = 'DK1'/'DK2' eller region i city-queue.json")
    return EL.REGION_AREA[reg]
try:
    CITY_REGION = {x["slug"]: x["region"] for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "city-queue.json"), encoding="utf-8"))}
except Exception:
    CITY_REGION = {}
# De 7 første byer står ikke i køen. Alle ligger vest for Storebælt (DK1).
for _c in ("kolding", "vejle", "esbjerg", "odense", "aalborg", "randers", "horsens"): CITY_REGION.setdefault(_c, "Region Syddanmark" if _c in ("kolding", "vejle", "esbjerg", "odense") else "Region Midtjylland" if _c in ("randers", "horsens") else "Region Nordjylland")
def el_hhmm(h): return f"{h}:00"
def el_span(h): return f"kl. {int(h):02d}-{(int(h) + 1) % 24:02d}"

def el_table(d, a):
    s = EL.stats(ELD, d, a); hs = dict(s["hours_spot"])
    ts, spot, _ = EL.series(ELD, d, a)
    rng = {}
    for t_, p in zip(ts, spot): rng.setdefault(t_[:2], []).append(p)
    rows = [(el_span(h), kr2(hs[h]), f"{kr2(min(rng[h]))} til {kr2(max(rng[h]))}", f"<strong>{kr2(v)}</strong>") for h, v in s["hours_tot"]]
    return tbl(["Tid", "Spotpris, gns. (kr./kWh ekskl. moms)", "Laveste og højeste kvarter", f"Anslået samlet pris inkl. moms ({esc(EL.default_net(ELD, d, a))})"], rows, "tbl-el")

def el_stamp():
    f = dt.datetime.fromisoformat(ELD["fetched"]).astimezone(EL.CPH)
    return f'<time datetime="{f.isoformat(timespec="minutes")}">{dk_date(f.date(), False)} kl. {f:%H:%M}</time>'

def el_data_json(days):
    out = {"days": {}}
    for d in days:
        out["days"][d] = {}
        for a in EL.AREAS:
            ts, spot, tot = EL.series(ELD, d, a)
            out["days"][d][a] = {"t": ts, "s": [round(x, 3) for x in spot], "p": [round(x, 3) for x in tot]}
    return json.dumps(out, separators=(",", ":"))

def el_avg(d, a, h0, h1, k):
    ts, spot, tot = EL.series(ELD, d, a)
    v = [(p if k == "s" else q) for t_, p, q in zip(ts, spot, tot) if h0 <= int(t_[:2]) < h1]
    return sum(v) / len(v)

def el_today_avg(a):
    days, _ = el_days()
    return EL.stats(ELD, days[0], a)["tot_avg"] if days else None

def el_hours(d, a):
    s = EL.stats(ELD, d, a); hrs = s["hours_tot"]
    b0, _, b1 = s["best3"]; lo, hi = int(b0), int(b1)
    cheap = {h for h, _ in hrs if (lo <= int(h) <= hi if lo <= hi else (int(h) >= lo or int(h) <= hi))}
    return s, hrs, cheap

def el_bars(d, a, mark_cheap=True):
    """24 timesøjler (samlet pris). Billigste 3 sammenhængende timer er mintgrønne; elpris.js gør den aktuelle time gul."""
    s, hrs, cheap = el_hours(d, a)
    vs = [v for _, v in hrs]; mx, mn = max(vs), min(vs); base = min(0, mn) if mn < 0 else mn * .6
    li = "".join(f'<li data-h="{h}" data-v="{kr2(v)}" style="height:{max(4, round(100 * (v - base) / (mx - base)))}%"{" class=\"cheap\"" if mark_cheap and h in cheap else ""}></li>' for h, v in hrs)
    n = len(hrs)
    ax = "".join(f"<span>{x:02d}</span>" for x in range(0, n + 1, 6 if n >= 24 else 3))
    sr = f'Samlet pris time for time {dk_date(d, False)}, {EL.AREA_NAME[a]}: billigst {el_span(s["cheap_h"][0])} ({kr2(s["cheap_h"][1])} kr.), dyrest {el_span(s["exp_h"][0])} ({kr2(s["exp_h"][1])} kr.).'
    return f'<div class="mbars-wrap"><p class="vh">{esc(sr)}</p><ol class="mbars" data-day="{d}" aria-hidden="true">{li}</ol><div class="maxis" aria-hidden="true">{ax}</div></div>'

def el_big(d, a, label="kr. pr. kWh"):
    s = EL.stats(ELD, d, a)
    return f'<div class="meter-big"><span class="meter-num" data-num data-avg="{kr2(s["tot_avg"])}">{kr2(s["tot_avg"])}</span><span class="meter-unit" data-unit>{label}, gennemsnit</span></div>'

def el_foot(d, a):
    s = EL.stats(ELD, d, a)
    return (f'<div class="meter-foot"><div><span>Billigst i dag</span><strong>{el_span(s["cheap_h"][0])}, {kr2(s["cheap_h"][1])} kr.</strong></div>'
            f'<div><span>Dyrest i dag</span><strong>{el_span(s["exp_h"][0])}, {kr2(s["exp_h"][1])} kr.</strong></div></div>')

def home_meter():
    days, stale = el_days()
    if not days: return ""
    d = days[0]
    tabs = "".join(f'<button type="button" role="tab" id="hm-tab-{x.lower()}" aria-controls="hm-{x.lower()}" aria-selected="{"true" if x == "DK1" else "false"}" data-area="{x.lower()}">{"Vest" if x == "DK1" else "Øst"} {x}</button>' for x in EL.AREAS)
    panels = "".join(f'<div class="mpanel" id="hm-{x.lower()}" role="tabpanel" aria-labelledby="hm-tab-{x.lower()}"{"" if x == "DK1" else " hidden"}>{el_big(d, x)}{el_bars(d, x, False)}{el_foot(d, x)}</div>' for x in EL.AREAS)
    lab = "Elprisen i dag" if not stale else f"Elprisen {dk_date(d, False)}"
    return f"""<div class="meter" data-elday="{d}"><div class="meter-top"><p class="meter-lab" data-lab>{lab}</p><div class="seg el-tabs" role="tablist" aria-label="Vælg prisområde">{tabs}</div></div>
{panels}
<p class="meter-note"><span>{dk_date(d).capitalize()}. Samlet pris med nettarif og moms. Kilde: Energinet.</span><a href="/elpris/">Se hele dagen</a></p></div>"""

def el_box(c, svc):
    """Elprisen i dag på bysider. Hele blokken er en <aside> og tæller ikke med i lighedsmålingen (fælles datablok)."""
    days, stale = el_days()
    if not days: return ""
    a = price_area(c); d = days[0]; s = EL.stats(ELD, d, a); n = CITIES[c]["name"]
    if svc == "solceller":
        tip = f"Strøm fra dine solceller, som du selv bruger, sparer dig den samlede pris. Midt på dagen (kl. 10-16) er den i dag i gennemsnit {kr2(el_avg(d, a, 10, 16, 'p'))} kr. pr. kWh. Solgt overskudsstrøm afregnes typisk til spotprisen minus et gebyr. Spotprisen er i dag {kr2(el_avg(d, a, 10, 16, 's'))} kr. i samme tidsrum. {src_links(['es_sol'])}"
    else:
        tip = f"Kan din varmepumpes styring flytte noget af forbruget, fx opvarmning af varmt vand, er de billigste 3 timer i dag kl. {int(s['best3'][0]):02d}-{(int(s['best3'][2]) + 1) % 24:02d} (gns. {kr2(s['best3'][1])} kr. samlet)."
    lab = "i dag" if not stale else dk_date(d)
    return f"""<aside class="elbox sec" aria-labelledby="elbox-{svc[:3]}" data-elday="{d}"><div class="wrap split">
<div class="sh"><h2 id="elbox-{svc[:3]}">Elprisen {lab} i {esc(n)}</h2><p>{esc(n)} ligger i prisområde {a} ({esc(EL.AREA_SHORT[a])}). {tip}</p>
<p class="small muted">Samlet pris er anslået inkl. nettarif ({esc(EL.default_net(ELD, d, a))}), Energinets tariffer, elafgift og moms, men uden elselskabets tillæg og abonnementer. Hentet {el_stamp()}. {src_links(["eds_dap", "eds_tarif"])}</p>
<p class="el-stale small" hidden>Priserne er fra {dk_date(d)}. Se de nyeste på elprissiden.</p></div>
<div class="sb"><div class="meter meter-s"><div class="meter-top"><p class="meter-lab" data-lab>{"Elprisen i dag" if not stale else dk_date(d).capitalize()}, {a}</p></div>{el_big(d, a)}{el_bars(d, a)}{el_foot(d, a)}
<p class="meter-note"><span>Spotpris i gennemsnit {kr2(s['spot_avg'])} kr. ekskl. moms.</span><a href="/elpris/#{a.lower()}">Se timepriser for i dag og i morgen</a></p></div></div>
</div></aside>"""

def el_panel(a, days, stale):
    t = EL_NOW.date().isoformat(); out = []
    for i, d in enumerate(days):
        s = EL.stats(ELD, d, a); net = EL.default_net(ELD, d, a)
        lab = "I dag" if d == t else ("I morgen" if d > t else "Seneste data")
        out.append(f"""<div class="meter meter-xl" data-elday="{d}"><div>
<p class="meter-lab" data-lab>{lab}, {dk_date(d)}</p>{el_big(d, a, "kr. pr. kWh, samlet pris")}
<p class="meter-sub">Heraf spotpris {kr2(s['spot_avg'])} kr. Resten er nettarif hos {esc(net)}, Energinets tariffer, elafgift og moms.</p></div>
<div><div class="chart-h"><span>Samlet pris time for time</span><span class="meter-key"><span><i></i>Billigste 3 timer</span><span><i class="k-now"></i>Nu</span></span></div>{el_bars(d, a)}</div></div>
<dl class="facts4"><div><dt>Gennemsnit {lab.lower()}</dt><dd>{kr2(s['tot_avg'])} kr.<small>samlet pris pr. kWh</small></dd></div>
<div><dt>Spotpris {lab.lower()}</dt><dd>{kr2(s['spot_avg'])} kr.<small>gennemsnit, uden moms</small></dd></div>
<div><dt>Billigste time</dt><dd>{el_span(s['cheap_h'][0])}<small>{kr2(s['cheap_h'][1])} kr. samlet</small></dd></div>
<div><dt>Dyreste time</dt><dd>{el_span(s['exp_h'][0])}<small>{kr2(s['exp_h'][1])} kr. samlet</small></dd></div></dl>
<details class="eldet"><summary>Se alle timer {dk_date(d, False)}</summary>{el_table(d, a)}</details>""")
    if len(days) == 1 and not stale:
        out.append(f'<p class="notice">{ic("clock")}<span>Morgendagens priser er ikke offentliggjort endnu. De kommer normalt i løbet af eftermiddagen, og siden opdaterer sig selv. {src_links(["eds_dap"])}</span></p>')
    return f'<div class="el-panel" id="{a.lower()}" role="tabpanel" aria-labelledby="tab-{a.lower()}"{"" if a == "DK1" else " hidden"}><h2 class="vh">{EL.AREA_NAME[a]}: {EL.AREA_SHORT[a]}</h2>{"".join(out)}</div>'

def el_net_table(d):
    rows = []; vals = []
    for a in EL.AREAS:
        for lab, _, _ in EL.NET[a]:
            if lab not in ELD["days"][d]["net"][a]: continue
            st = EL.stats(ELD, d, a, lab); vals.append(st["tot_avg"])
            rows.append((a, lab, st))
    mx = max(vals) if vals else 1
    tr = "".join(f'<tr><td>{esc(lab)}</td><td>{a}</td><td><span class="pbar"><i style="width:{round(140 * st["tot_avg"] / mx)}px"></i><b>{kr2(st["tot_avg"])}</b></span></td><td class="num">{kr2(st["cheap_h"][1])}</td><td class="num">{kr2(st["exp_h"][1])}</td></tr>' for a, lab, st in rows)
    return f'<div class="tbl"><table><thead><tr><th>Netselskab</th><th>Område</th><th>Samlet pris i dag, gennemsnit</th><th class="num">Billigst</th><th class="num">Dyrest</th></tr></thead><tbody>{tr}</tbody></table></div>'

def elpris_page():
    path = "/elpris/"
    days, stale = el_days()
    d0 = days[0]
    title = f"Elpris i dag og i morgen: timepriser DK1 og DK2 | {BRAND}"
    if len(title) > 68: title = "Elpris i dag og i morgen: timepriser DK1 og DK2"
    s1, s2 = EL.stats(ELD, d0, "DK1"), EL.stats(ELD, d0, "DK2")
    desc = f"Elprisen {dk_date(d0, False)}: spotpris og anslået samlet pris pr. kWh i Vest- og Østdanmark, billigste og dyreste timer. Data fra Energinet."
    h1 = "Elprisen i dag og i morgen"
    crumbs = [("Forside", "/"), ("Elpris", path)]
    upd = (dk_date(d0, False), d0) if not stale else (dk_date(ELD["fetched"][:10], False), ELD["fetched"][:10])
    ds = {"@type": "Dataset", "@id": url(path) + "#dataset", "name": f"Elpriser for DK1 og DK2, {dk_date(days[0], False)}" + (f" og {dk_date(days[-1], False)}" if len(days) > 1 else ""),
          "description": "Day-ahead-spotpriser i 15-minutters opløsning for de to danske prisområder og en anslået samlet pris pr. kWh inkl. nettarif C, Energinets tariffer, elafgift og moms.",
          "temporalCoverage": f"{days[0]}/{days[-1]}", "spatialCoverage": {"@type": "Place", "name": "Danmark (DK1 og DK2)"},
          "creator": {"@id": SITE_URL + "/#org"}, "dateModified": ELD["fetched"][:10], "isAccessibleForFree": True, "inLanguage": "da-DK",
          "isBasedOn": [S["eds_dap"][1], S["eds_tarif"][1]],
          "variableMeasured": ["Spotpris (kr. pr. kWh ekskl. moms)", "Anslået samlet elpris (kr. pr. kWh inkl. moms)"]}
    graph = ld_page(path, title, desc, crumbs, upd=upd) + [ds]
    tabs = "".join(f'<button type="button" role="tab" id="tab-{a.lower()}" aria-controls="{a.lower()}" aria-selected="{"true" if a == "DK1" else "false"}" data-area="{a.lower()}">{EL.AREA_NAME[a]}<small>{EL.AREA_SHORT[a]}</small></button>' for a in EL.AREAS)
    panels = "".join(el_panel(a, days, stale) for a in EL.AREAS)
    fees = ELD["days"][d0]["fees"]
    staletxt = f'<p class="note">Vi kunne ikke hente nye priser. Tallene er fra {dk_date(d0)}.</p>' if stale else ""
    byer = {a: [c for c in CITIES if price_area(c) == a] for a in EL.AREAS}
    city_li = "".join(f'<li><span class="cn">{ic("pin")}{esc(CITIES[c]["name"])} ({price_area(c)})</span><a href="{p_city("solceller", c)}">Solceller i {esc(CITIES[c]["name"])}</a><a href="{p_city("varmepumpe", c)}">{esc(city_label("varmepumpe", c))}</a></li>' for c in CITIES)
    no_dk2 = "" if byer["DK2"] else " Vi har endnu ingen lokale sider øst for Storebælt."
    sd = {a: (el_avg(d0, a, 10, 16, "p"), el_avg(d0, a, 10, 16, "s")) for a in EL.AREAS}
    peak = [h for h, v in enumerate(ELD["days"][d0]["net"]["DK1"][EL.default_net(ELD, d0, "DK1")]) if v == max(ELD["days"][d0]["net"]["DK1"][EL.default_net(ELD, d0, "DK1")])]
    _nh = ELD["days"][d0]["net"]["DK1"][EL.default_net(ELD, d0, "DK1")]
    low = [h for h, v in enumerate(_nh) if v == min(_nh)]
    lowpk = f"kl. {low[0]:02d}-{low[-1] + 1:02d}" if low and low[-1] - low[0] + 1 == len(low) else "om natten"
    _all = [h for ar in EL.AREAS for h in ELD["days"][d0]["net"][ar].values()]
    _same = all([i for i, v in enumerate(h) if v == min(h)] == low and [i for i, v in enumerate(h) if v == max(h)] == peak for h in _all)
    pk_who = "hos alle netselskaberne i tabellen" if _same else f"hos {EL.default_net(ELD, d0, 'DK1')}"
    pk = f"kl. {peak[0]:02d}-{peak[-1] + 1:02d}" if peak and peak[-1] - peak[0] + 1 == len(peak) else "i spidslastperioden"
    b3 = {a: EL.stats(ELD, d0, a)["best3"] for a in EL.AREAS}
    b3t = lambda a: f"kl. {int(b3[a][0]):02d}-{(int(b3[a][2]) + 1) % 24:02d} (gns. {kr2(b3[a][1])} kr.)"
    faqs = [("Hvorfor er elprisen forskellig i Vest- og Østdanmark?", "Danmark er delt i to prisområder ved Storebælt: DK1 (Jylland og Fyn) og DK2 (Sjælland, øerne og Bornholm). Hvert område har sin egen day-ahead-pris, fordi udbud, forbrug og forbindelser til nabolandene er forskellige.", ["eds_dap"]),
            ("Hvornår kommer morgendagens elpriser?", "Day-ahead-priserne for næste døgn offentliggøres om eftermiddagen. Energinet anbefaler at hente dem mellem kl. 13 og 14. Vi opdaterer siden dagligt efter kl. 13.", ["eds_dap"]),
            ("Hvad er elafgiften i 2026?", f"Elafgiften er sat ned til 0,8 øre pr. kWh ekskl. moms ({kr2(fees['elafgift'] * 1.25)} kr. inkl. moms) i 2026 og 2027.", ["elafgift_skat", "eds_tarif"]),
            ("Hvad koster 1000 kWh strøm?", f"Med den gennemsnitlige samlede pris den {dk_date(d0, False)} koster 1000 kWh ca. {f'{round(s1["tot_avg"] * 1000):,}'.replace(',', '.')} kr. i DK1 (Vestdanmark) og ca. {f'{round(s2["tot_avg"] * 1000):,}'.replace(',', '.')} kr. i DK2 (Østdanmark), inkl. nettarif C, Energinets tariffer, elafgift og moms. Elselskabets tillæg og faste abonnementer er ikke med. Prisen skifter hver dag og hvert kvarter, så bruger du strømmen i de billige timer, bliver 1000 kWh billigere.", ["eds_dap", "eds_tarif", "elafgift_skat"]),
            ("Hvorfor er min elregning højere end spotprisen?", "Spotprisen er kun prisen for selve strømmen på elbørsen. Oven i kommer nettarif til netselskabet, Energinets tariffer, elafgift, moms, elselskabets tillæg og faste abonnementer.", ["eds_tarif"]),
            ("Hvorfor er prisen i 15-minutters intervaller?", "Siden 1. oktober 2025 fastsættes day-ahead-prisen pr. kvarter i stedet for pr. time. Vi viser kvartererne i grafen og gennemsnittet pr. time i tabellen.", ["eds_dap"])]
    graph.append(ld_faq(path, faqs))
    tabs = "".join(f'<button type="button" role="tab" id="tab-{x.lower()}" aria-controls="{x.lower()}" aria-selected="{"true" if x == "DK1" else "false"}" data-area="{x.lower()}">{EL.AREA_NAME[x]}<small>{EL.AREA_SHORT[x]}</small></button>' for x in EL.AREAS)
    secs = f"""{sec("netselskaber", "Prisen hos dit netselskab", f'{el_net_table(d0)}<p class="small muted">Kr. pr. kWh inkl. moms. Nettarif C er tariffen for almindelige husstande på 0,4 kV-nettet. {src_links(["eds_tarif"])}</p>', lead=f"Nettariffen afhænger af, hvilket netselskab der ejer elnettet ved din adresse. Den er lavest {lowpk} og højest {pk} {pk_who}. Her er dagens anslåede samlede pris hos {sum(len(v) for v in EL.NET.values())} netselskaber, hvor prisområdet er entydigt. Dit netselskab står på elregningen.")}
<div class="sec sec-plain" id="solceller"><div class="wrap"><div class="minty"><div><h2>Hvad er strømmen fra solceller værd i dag?</h2>
<p>Strøm, du selv bruger, sparer dig den samlede købspris. Strøm, du sælger gennem en produktionselleverandør, afregnes typisk til spotprisen minus et gebyr. {src_links(["es_sol", "se_sol"])} I dag mellem kl. 10 og 16 er den anslåede samlede pris i gennemsnit <strong>{kr2(sd['DK1'][0])} kr.</strong> i DK1 og <strong>{kr2(sd['DK2'][0])} kr.</strong> i DK2, mens spotprisen er {kr2(sd['DK1'][1])} og {kr2(sd['DK2'][1])} kr. pr. kWh. {src_links(["eds_dap", "eds_tarif"])} Derfor betyder egetforbruget mest for, om solceller kan betale sig. Læs <a href="/solceller/kan-det-betale-sig/">kan solceller betale sig</a>.</p></div>
<div class="cta-links"><a class="btn btn-lg" href="/solceller/tilbud/">Få tilbud på solceller</a><a class="tlink" href="/beregner/#solceller">Regn på dit eget hus</a></div></div></div></div>
{sec("varmepumpe", "Hvornår er strømmen billigst til varmepumpen?", f'<p>Det er elprisen over hele fyringssæsonen, der afgør driftsudgiften, ikke en enkelt time. Har din varmepumpe en styring, der kan flytte noget af forbruget, fx opvarmning af varmt vand, er de billigste 3 sammenhængende timer i dag {b3t("DK1")} i DK1 og {b3t("DK2")} i DK2, målt på samlet pris. {src_links(["eds_dap", "eds_tarif"])}</p><p>Se <a href="/varmepumpe/skift-gasfyr/">skift fra gasfyr</a>, <a href="/varmepumpe/skift-oliefyr/">skift fra oliefyr</a>, regn på driften i <a href="/beregner/#varmepumpe">beregneren</a>, eller <a href="/varmepumpe/tilbud/">få tilbud på en varmepumpe</a>.</p>')}
{sec("elbil", "Elbil og hjemmeopladning", '<p>En ladeboks med app kan lægge opladningen i døgnets billigste timer, hvis du har timepris. Se <a href="/opladning-af-elbil/">opladning af elbil</a>, sammenlign <a href="/ladeboks/pris/">ladeboks priser</a>, eller regn <a href="/opladning-af-elbil/elbil-vs-benzin/">pris pr. km for elbil vs. benzin og diesel</a>.</p>')}
{sec("metode", "Sådan regner vi", f"""<ul class="facts">
<li><strong>Spotpris:</strong> day-ahead-prisen fra datasættet Day-Ahead Prices hos Energi Data Service (Energinet), omregnet fra kr. pr. MWh til kr. pr. kWh. Energinet omregner fra euro med Nationalbankens kurs, så prisen kan afvige lidt fra andre danske kilder. {src_links(["eds_dap"])}</li>
<li><strong>Nettarif C:</strong> netselskabets timetarif for husstande, hentet fra DatahubPricelist. Standard er {esc(EL.default_net(ELD, d0, "DK1"))} i DK1 og {esc(EL.default_net(ELD, d0, "DK2"))} i DK2. Rabatter, som netselskabet selv har lagt ind, er trukket fra. {src_links(["eds_tarif"])}</li>
<li><strong>Energinet:</strong> transmissionsnettarif {kr2(fees['transmission'])} kr. og systemtarif {kr2(fees['system'])} kr. pr. kWh ekskl. moms. {src_links(["eds_tarif"])}</li>
<li><strong>Elafgift:</strong> 0,8 øre ({kr2(fees['elafgift'])} kr.) pr. kWh ekskl. moms i 2026 og 2027. {src_links(["elafgift_skat"])}</li>
<li><strong>Moms:</strong> 25 % af det hele.</li>
<li><strong>Ikke med:</strong> elselskabets tillæg og abonnementer samt netselskabets faste abonnement. Din faktiske pris er derfor lidt højere.</li>
<li>Data hentet {el_stamp()}. Vi opdaterer siden hver dag efter kl. 13, når morgendagens priser er offentliggjort.</li></ul>""", lead="Samlet pris = (spotpris + nettarif C + Energinets tariffer + elafgift) + 25 % moms, uden elselskabets tillæg og faste abonnementer.", soft=True)}
{sec("byer", "Elprisen i din by", f'<details class="morec"><summary>Vis alle {len(CITIES)} byer</summary><ul class="citylist">{city_li}</ul></details>', lead=f"Vores bysider viser dagens elpris for byens prisområde.{no_dk2}")}
{sec("faq", "Ofte stillede spørgsmål om elprisen", faq_html(faqs))}"""
    lead = (f"{dk_date(d0).capitalize()} koster strømmen i gennemsnit {kr2(s1['tot_avg'])} kr. pr. kWh i Vestdanmark og {kr2(s2['tot_avg'])} kr. i Østdanmark, med nettarif, afgift og moms. "
            f"Spotprisen er {kr2(s1['spot_avg'])} og {kr2(s2['spot_avg'])} kr.")
    body = f"""{head(title, desc, path, graph, section="elpris", cta=("/#start", "Få tilbud"))}
<main id="main">
<section class="hero page-hero"><div class="wrap">{breadcrumbs(crumbs)}<div class="hero-grid el-intro"><div><h1>{esc(h1)}</h1>
<p class="lead-p">{lead}</p>
<p class="disclose">Data fra Energinet (Energi Data Service), hentet {el_stamp()}. {esc(BRAND)} drives af {esc(COMPANY_NAME)}, CVR {esc(CVR)}. {upd_html(upd)}.</p>
<p class="el-stale note" data-elday="{d0}" hidden>Priserne her er fra {dk_date(d0)}. Nyere priser kommer, når siden opdateres.</p></div>
<div class="hero-side"><div class="seg seg-lg el-tabs" role="tablist" aria-label="Vælg prisområde">{tabs}</div></div></div>
{staletxt}<section id="priser" aria-labelledby="priser-h"><h2 id="priser-h" class="vh">Elpriser pr. prisområde</h2>{panels}</section></div></section>
{secs}
{ctaband("Vil du bruge mindre strøm fra nettet?", "Udfyld en kort formular, så sender vi din forespørgsel til én udvalgt installatør i dit område. Det er gratis og uforpligtende.", "/solceller/tilbud/", "Tilbud på solceller", '<a class="tlink" href="/varmepumpe/tilbud/">Tilbud på varmepumpe</a>')}
</main>
<script type="application/json" id="elpris-data">{el_data_json(days)}</script>
{footer()}"""
    return path, body

EL_JS = r"""(function(){
var d=document;
// faner (prisområde): virker for alle .el-tabs; elprissiden skifter også hash
[].slice.call(d.querySelectorAll('.el-tabs')).forEach(function(g){
 var tabs=[].slice.call(g.querySelectorAll('[role=tab]'));
 function sel(a,push){tabs.forEach(function(t){var on=t.getAttribute('data-area')===a;t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1;var p=d.getElementById(t.getAttribute('aria-controls'));if(p)p.hidden=!on})}
 tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(t.getAttribute('data-area'))});t.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowLeft'){var n=tabs[(i+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length];n.focus();sel(n.getAttribute('data-area'))}})});
 if(tabs.length&&tabs[0].id==='tab-dk1'){var h=(location.hash||'').slice(1);sel(h==='dk2'?'dk2':'dk1');window.addEventListener('hashchange',function(){var h=location.hash.slice(1);if(h==='dk1'||h==='dk2')sel(h)})}
});
// "lige nu": marker den aktuelle time og vis dens pris i stedet for dagens gennemsnit
var f=new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Copenhagen',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',hour12:false}).format(new Date());
var day=f.slice(0,10),hh=('0'+parseInt(f.slice(11,13),10)%24).slice(-2),h2=('0'+(parseInt(hh,10)+1)%24).slice(-2);
[].slice.call(d.querySelectorAll('.mbars[data-day="'+day+'"]')).forEach(function(o){
 var li=o.querySelector('li[data-h="'+hh+'"]');if(!li)return;li.classList.add('now');
 var box=o.closest('.mpanel')||o.closest('.meter');if(!box)return;
 var n=box.querySelector('[data-num]'),u=box.querySelector('[data-unit]');if(n){n.textContent=li.getAttribute('data-v')}if(u){u.textContent=u.textContent.replace(', gennemsnit','')}
 var m=o.closest('.meter'),lab=m&&m.querySelector('[data-lab]');if(lab&&!lab.getAttribute('data-done')){lab.textContent=(m.classList.contains('meter-xl')?'Lige nu':'Elprisen lige nu')+', kl. '+hh+'-'+h2+(m.classList.contains('meter-s')?lab.textContent.replace(/^[^,]*/,''):'');lab.setAttribute('data-done','1')}
});
})();"""

def pages_static():
    src_list = "".join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener nofollow">{esc(n)}</a></li>' for n, u in S.values())
    om = simple_page("/om-os/", f"Om os: hvem står bag, og hvordan vi arbejder | {BRAND}", f"Hvem står bag {BRAND}, hvordan vi vælger installatører, og hvordan vi faktatjekker regler, priser og tilskud.", "Om os og vores metode", f"""
<p><a href="/">{esc(BRAND)}</a> drives af {esc(COMPANY_NAME)} (CVR {esc(CVR)}), {esc(COMPANY_ADDRESS)}. Vi har lavet sitet, fordi lokale regler, fjernvarmeplaner og tilskud er svære at finde samlet ét sted, når man overvejer solceller eller en varmepumpe.</p>
<h2>Vi er en formidlingstjeneste</h2>
<p>Vi sælger, installerer og servicerer ikke selv solceller eller varmepumper. Når du udfylder formularen og giver samtykke, sender vi din forespørgsel til én installatør, der dækker dit område. Så snart det er sket, får du en e-mail med firmaets navn og CVR-nummer.</p>
<h2>Hvem vi arbejder sammen med</h2>
<p>{esc(TRUST_TEXT)} Vi nævner ikke installatørerne på sitet, men du får altid at vide, hvilket firma der har fået dine oplysninger.</p>
<h2>Sådan laver vi indholdet</h2>
<p>Hver byside bygger på kommunens egne sider, fjernvarmeselskabernes oplysninger og officielle kilder som Energistyrelsen, SparEnergi, Skattestyrelsen, Danmarks Statistik og PVGIS. Alle tal har en kildehenvisning ved siden af. Vi viser ingen anmeldelser, kundetal eller "vurderinger", som vi ikke kan dokumentere. Indholdet blev senest faktatjekket {esc(LAST_CHECKED)}.</p>
<h2>Kilder brugt på sitet</h2><ul class="srclist">{src_list}</ul>
<h2>Virksomhedsoplysninger</h2><p>{esc(COMPANY_NAME)}, CVR {esc(CVR)}, {esc(COMPANY_ADDRESS)}. Anpartsselskab registreret i CVR siden 10. december 2018. {src_links(["cvr_virk"])}</p>
<h2>Kontakt</h2><p>{esc(COMPANY_NAME)}, {esc(COMPANY_ADDRESS)}, {esc(CONTACT_EMAIL)}, {esc(CONTACT_PHONE)}</p>""")
    priv = simple_page("/privatlivspolitik/", f"Privatlivspolitik | {BRAND}", f"Sådan behandler {BRAND} dine personoplysninger, når du beder om tilbud.", "Privatlivspolitik", f"""
<h2>Dataansvarlig</h2><p>{esc(COMPANY_NAME)}, CVR {esc(CVR)}, {esc(COMPANY_ADDRESS)}, {esc(CONTACT_EMAIL)}.</p>
<h2>Hvilke oplysninger og hvorfor</h2><p>Når du udfylder formularen, behandler vi navn, telefon, e-mail, postnummer, eventuel adresse og dine svar om boligen. Vi gemmer også, hvilken side du kom fra, din browsertype, eventuelle kampagneparametre i linket (utm) samt den samtykketekst, du accepterede, og tidspunktet. Formålet er at formidle din forespørgsel til installatører, så de kan give dig tilbud, og at kunne dokumentere dit samtykke.</p>
<h2>Retsgrundlag</h2><p>Dit samtykke (databeskyttelsesforordningens art. 6, stk. 1, litra a) til at vi giver oplysningerne videre til én udvalgt installatør i dit område, og til at installatøren kontakter dig på telefon og e-mail med et tilbud. Du kan trække samtykket tilbage når som helst. Det påvirker ikke lovligheden af det, der skete, før du trak det tilbage.</p>
<h2>Modtagere</h2><p><strong>Installatør:</strong> én installatør, der dækker dit område, og som vi vælger ud fra din forespørgsel. Installatøren er selvstændigt dataansvarlig for de oplysninger, den modtager. Så snart vi har sendt dine oplysninger, får du en e-mail med firmaets navn og CVR-nummer.</p>
<p><strong>Databehandlere:</strong> Vercel Inc. (hosting af hjemmesiden og anonym besøgsstatistik), Supabase Inc. (databaser i EU: forespørgsler gemmes i Irland, vores egen besøgsstatistik i Frankfurt) og Resend Inc. (afsendelse af e-mails, fx beskeden om hvilken installatør der har fået dine oplysninger). Databehandlerne må kun behandle oplysningerne efter vores instruks. Hvis oplysninger overføres til lande uden for EU, sker det på grundlag af EU-Kommissionens standardkontraktbestemmelser i databehandleraftalerne.</p>
<h2>Opbevaring</h2><p>Vi sletter dine oplysninger 12 måneder efter din forespørgsel. Trækker du samtykket tilbage, sletter vi dem hurtigst muligt.</p>
<h2>Dine rettigheder</h2><p>Du kan trække dit samtykke tilbage og bede om indsigt, berigtigelse, sletning, begrænsning eller dataportabilitet ved at skrive til {esc(CONTACT_EMAIL)}. Trækker du samtykket tilbage, giver vi besked videre til den installatør, der har modtaget dine oplysninger. Du kan klage til Datatilsynet (datatilsynet.dk).</p>
<h2>Cookies og statistik</h2><p>Sitet bruger ikke cookies. Vi bruger Vercel Web Analytics og Vercel Speed Insights til anonym, samlet besøgsstatistik (fx hvilke sider der besøges, og hvor hurtigt de indlæses). Værktøjerne sætter ingen cookies, gemmer ikke personoplysninger om dig og følger dig ikke på tværs af andre websites.</p>
<p>Derudover har vi vores egen cookiefri statistik. Den registrerer sidevisninger, om formularen bliver åbnet og sendt, og klik til tilbudssiderne. Vi gemmer siden, den side du kom fra (kun domænet), eventuelle kampagnekoder i adressen (utm), enhedstype, browsertype og land. Vi gemmer ikke din IP-adresse eller din browsers fulde identifikation, og vi gemmer intet af det, du skriver i formularen. For at kunne tælle unikke besøgende laver vi en envejs-kode ud fra IP-adresse og browser plus en tilfældig værdi, der skiftes hver dag og slettes efter to dage. Koden kan derfor ikke føres tilbage til dig og kan ikke bruges til at genkende dig fra dag til dag.</p>
<p>Statistikken bruges kun samlet, til at forbedre sitet. Den opbevares hos Supabase på servere i EU (Frankfurt), og hændelser slettes automatisk efter 13 måneder. Har du slået "Do Not Track" til i din browser, sender vi ingen hændelser til vores egen statistik.</p>""")
    tak = ("/tak/", f"""{head(f"Tak for din forespørgsel | {BRAND}", "Kvittering for din forespørgsel.", "/tak/", ld_page("/tak/", "Tak", "Kvittering", [("Forside", "/"), ("Tak", "/tak/")]), noindex=True, focus="")}
<main id="main" class="tak-main"><div class="tak"><div class="tak-ok">{ic("check")}</div><h1>Tak for din forespørgsel</h1>
<p class="lead-p">Vi har modtaget den. Du hører fra os på e-mail.</p>
<div class="tak-card"><h2>Hvad sker der nu?</h2><ol class="check"><li>Vi vælger én installatør, der dækker dit område, og sender din forespørgsel dertil.</li><li>Så snart det er sket, får du en e-mail med firmaets navn og CVR-nummer.</li><li>Installatøren kontakter dig på telefon eller e-mail med et uforpligtende tilbud. Du bestemmer selv, om du vil sige ja.</li></ol></div>
<p>Har du spørgsmål, eller vil du trække dit samtykke tilbage, så skriv til {esc(CONTACT_EMAIL)}.</p>
<div class="tak-act"><a class="btn" href="/">Tilbage til forsiden</a><a class="tlink" href="/elpris/">Se elprisen i dag</a></div></div></main>
{footer()}""")
    return [om, priv, tak]


CSS = ""  # design 9.12.2026: alt ligger i src/style_base.css

JS = r"""(function(){
  var d=document, b=d.body;
  // mobilmenu
  var mb=d.querySelector('.menu-btn'), menu=d.getElementById('menu');
  function setMenu(o){ if(!mb) return; mb.setAttribute('aria-expanded',o?'true':'false'); menu.classList.toggle('open',o); b.classList.toggle('menu-open',o); }
  if(mb){ mb.addEventListener('click',function(){ setMenu(mb.getAttribute('aria-expanded')!=='true'); });
    menu.addEventListener('click',function(e){ var a=e.target.closest('a'); if(a && a.getAttribute('href').indexOf('#')>-1) setMenu(false); }); }
  // dropdowns
  [].slice.call(d.querySelectorAll('.dd-t')).forEach(function(t){ t.addEventListener('click',function(){
    var li=t.closest('.dd'), o=!li.classList.contains('open');
    [].slice.call(d.querySelectorAll('.dd.open')).forEach(function(x){ if(x!==li){x.classList.remove('open'); x.querySelector('.dd-t').setAttribute('aria-expanded','false');} });
    li.classList.toggle('open',o); t.setAttribute('aria-expanded',o?'true':'false'); }); });
  d.addEventListener('keydown',function(e){ if(e.key==='Escape'){ setMenu(false); [].slice.call(d.querySelectorAll('.dd.open')).forEach(function(x){x.classList.remove('open');}); } });
  d.addEventListener('click',function(e){ if(!e.target.closest('.dd')) [].slice.call(d.querySelectorAll('.dd.open')).forEach(function(x){ if(window.innerWidth>=960){x.classList.remove('open'); x.querySelector('.dd-t').setAttribute('aria-expanded','false');} }); });
  // sticky mobil-CTA: skjules, når heroens knapper, formularen, startkortet, det grønne bånd eller bunden er synlig
  var mc=d.getElementById('mcta'), f=d.getElementById('lead-form');
  if(mc && 'IntersectionObserver' in window){ var seen=new Set(); mc.classList.add('hide');
    var io=new IntersectionObserver(function(es){ es.forEach(function(en){ if(en.isIntersecting) seen.add(en.target); else seen.delete(en.target); }); mc.classList.toggle('hide',seen.size>0); },{rootMargin:'0px 0px -8% 0px'});
    [d.querySelector('.hero-actions'),f,d.getElementById('start'),d.querySelector('.ctaband'),d.querySelector('.site-footer')].forEach(function(t){ if(t) io.observe(t); }); }
  // elpris: vis note, hvis den indbyggede dag ikke er i dag (siden er statisk og opdateres dagligt)
  try{ var td=new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Copenhagen'}).format(new Date()).slice(0,10);
    [].slice.call(d.querySelectorAll('[data-elday]')).forEach(function(x){ if(x.getAttribute('data-elday')!==td){ var n=x.classList.contains('el-stale')?x:x.querySelector('.el-stale'); if(n) n.hidden=false; } }); }catch(_){}
  // forsidens startkort: valgt ydelse -> tilbudssiden; postnummeret følger med
  var st=d.querySelector('[data-start]');
  if(st){ st.addEventListener('submit',function(e){ e.preventDefault(); var y=(st.querySelector('input[name=ydelse]:checked')||{}).value||'solceller', pn=(st.elements.pn.value||'').replace(/\D/g,'').slice(0,4);
    location.href='/'+(y==='varmepumpe'?'varmepumpe':'solceller')+'/tilbud/'+(pn.length===4?'?pn='+pn:''); }); }
  // bysøgning på forsiden: kendt bynavn -> byens side, ellers oversigten
  var cf=d.querySelector('.cityfind');
  if(cf){ cf.addEventListener('submit',function(e){ try{ var m=JSON.parse(cf.getAttribute('data-cities')), q=(cf.elements.by.value||'').trim().toLowerCase();
    e.preventDefault(); location.href=m[q]||'/solceller/'; }catch(_){} }); }
  if(!f) return;
  var steps=[].slice.call(f.querySelectorAll('.step')), i=0, sl=[].slice.call(f.querySelectorAll('.stepper li')), cnt=f.querySelector('.step-count');
  var names=((f.querySelector('.stepper')||{getAttribute:function(){return '';}}).getAttribute('data-names')||'').split('|');
  var rc=f.querySelector('.recap'), ff=f.querySelector('.form-foot'), fp=f.querySelector('[data-last]');
  // ?by=<slug> vælger byen, ?pn=1234 udfylder postnummeret
  try{ var q=new URLSearchParams(location.search), by=(q.get('by')||'').replace(/[^a-z-]/g,''), cm=JSON.parse(f.getAttribute('data-cities')||'{}');
    if(by && cm[by]){ f.setAttribute('data-city',cm[by]); f.elements.by.value=cm[by]; }
    var pn=(q.get('pn')||'').replace(/\D/g,''); if(pn.length===4) f.elements.postnummer.value=pn; }catch(_){}
  function lbl(n){ var c=f.querySelector('input[name='+n+']:checked'); return c?(c.closest('label').textContent||'').trim():''; }
  function sv(n){ var e=f.elements[n]; return e&&e.value?(e.options?e.options[e.selectedIndex].text:e.value):''; }
  function recap(){ if(!rc) return; var svc=f.getAttribute('data-service'), p;
    if(svc==='varmepumpe'){ var fv=lbl('fjernvarme'); p=[lbl('varmekilde'), fv==='Nej'?'ikke i fjernvarmeområde':(fv?'fjernvarme: '+fv.toLowerCase():''), (f.elements.areal.value?f.elements.areal.value+' m²':''), sv('varmesystem').toLowerCase()]; }
    else if(svc==='ladeboks'){ var ch=[].slice.call(f.querySelectorAll('input[name=loesning]:checked')).map(function(x){return (x.closest('label').textContent||'').trim().toLowerCase();}); p=[lbl('boligtype'), lbl('parkering')?('parkering: '+lbl('parkering').toLowerCase()):'', sv('km_aar')].concat(ch); }
    else { var ch=[].slice.call(f.querySelectorAll('input[name=oensker]:checked')).map(function(x){return (x.closest('label').textContent||'').trim().toLowerCase();}); p=[lbl('boligtype'), sv('tagtype').toLowerCase(), sv('elforbrug')].concat(ch); }
    p=p.filter(function(x){return x;}); if(f.getAttribute('data-city')) p.push(f.getAttribute('data-city'));
    rc.hidden=!p.length; var t=p.join(', '); rc.querySelector('strong').textContent=t.charAt(0).toUpperCase()+t.slice(1); }
  var ed=f.querySelector('[data-edit]'); if(ed) ed.addEventListener('click',function(){ show(0,true); });
  var prev=f.querySelector('[data-prev]'), next=f.querySelector('[data-next]'), sub=f.querySelector('[data-submit]'), msg=f.querySelector('.form-msg');
  function track(e,x){ try{ x=x||{}; x.service=f.getAttribute('data-service')||''; x.city=f.getAttribute('data-city')||''; if(window.etT) window.etT(e,x); }catch(_){} }
  // form_step 1 = formularen er set (min. 15 % synlig, fanen er aktiv); senere trin taelles kun fremad, en gang hver
  var fsMax=1, fsSeen=0; function fsView(){ if(fsSeen) return; fsSeen=1; track('form_step',{step:1}); }
  if('IntersectionObserver' in window){ var fsIO=new IntersectionObserver(function(es){ es.forEach(function(en){ if(en.isIntersecting && document.visibilityState!=='hidden'){ fsView(); fsIO.disconnect(); } }); },{threshold:0.15}); fsIO.observe(f); } else fsView();
  function show(n,focus){ steps.forEach(function(s,k){s.classList.toggle('on',k===n)}); i=n;
    sl.forEach(function(li,k){ li.classList.toggle('on',k===n); li.classList.toggle('done',k<n); });
    if(cnt) cnt.textContent='Trin '+(n+1)+' af '+steps.length+(names[n]?': '+names[n]:'');
    var last=n===steps.length-1; if(ff) ff.style.display=(n===0)?'':'none'; if(fp) fp.hidden=!last; if(last) recap();
    prev.style.display=n>0?'inline-flex':'none'; next.style.display=n<steps.length-1?'inline-flex':'none'; sub.style.display=last?'inline-flex':'none'; msg.textContent=''; msg.className='form-msg';
    if(focus && n+1>fsMax){ fsMax=n+1; track('form_step',{step:n+1}); }
    if(focus){ var r=f.getBoundingClientRect(); if(r.top<60) f.scrollIntoView({block:'start'}); var el=steps[n].querySelector('input:not([type=hidden]),select'); if(el && window.innerWidth>=960) el.focus({preventScroll:true}); } }
  function ltxt(l){ if(!l) return ''; var t=''; for(var k=0;k<l.childNodes.length;k++){ if(l.childNodes[k].nodeType===3) t+=l.childNodes[k].textContent; } return t.trim(); }
  function valid(s){ var bad=null; [].slice.call(s.querySelectorAll('input,select')).forEach(function(el){ if(!bad && !el.checkValidity()) bad=el; });
    if(bad){ msg.textContent= bad.type==='checkbox' ? 'Du skal give samtykke, før vi kan sende din forespørgsel videre.' : (bad.type==='radio' ? 'Vælg en af mulighederne for at fortsætte.' : bad.type==='email' ? 'Tjek din e-mailadresse. Den skal have formen navn@domæne.dk.' : 'Tjek feltet: '+ltxt(bad.closest('label'))+'.'); msg.className='form-msg err'; if(bad.focus) bad.focus(); return false;} return true; }
  next.addEventListener('click',function(){ if(valid(steps[i])) show(i+1,true); });
  prev.addEventListener('click',function(){ show(i-1,true); });
  var SB_URL='__SB_URL__', SB_KEY='__SB_KEY__', CV='__CV__', HOSTS=__HOSTS__, busy=false;
  function val(n){ var el=f.elements[n]; if(!el) return ''; if(el.length!==undefined && !el.tagName){ for(var k=0;k<el.length;k++){ if(el[k].checked) return el[k].value; } return ''; } return (el.value||'').trim(); }
  function utm(){ var o={}; try{ var q=new URLSearchParams(location.search); ['utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid','fbclid'].forEach(function(k){ var v=q.get(k); if(v) o[k]=v.slice(0,100); }); }catch(_){} return o; }
  f.addEventListener('submit',function(e){ e.preventDefault(); if(busy || !valid(steps[i])) return;
    // Enter i et felt før sidste trin: gå videre til næste trin i stedet for at sende
    if(i<steps.length-1){ show(i+1,true); return; }
    // honeypot: udfyldt af bots -> lad som om alt gik godt, men send intet
    if(val('website')){ location.href='/tak/'; return; }
    var skip={service:1,by:1,navn:1,email:1,telefon:1,postnummer:1,samtykke:1,website:1}, ans={};
    [].slice.call(f.elements).forEach(function(el){ if(!el.name || skip[el.name] || el.type==='button' || el.type==='submit') return; if((el.type==='radio'||el.type==='checkbox') && !el.checked) return; var v=(el.value||'').trim(); if(!v) return; if(el.type==='checkbox' && ans[el.name]) v=ans[el.name]+', '+v; ans[el.name]=v.slice(0,200); });
    var ct=f.querySelector('.consent-txt'), row={ service:f.getAttribute('data-service'), city:(f.getAttribute('data-city')||'').slice(0,60)||null,
      page_url:(location.origin+location.pathname).slice(0,500), answers:ans, name:val('navn').slice(0,120), email:val('email').slice(0,254),
      phone:val('telefon').replace(/[^0-9 +]/g,'').slice(0,20), postal_code:val('postnummer'), consent_text:ct?ct.textContent.replace(/\s+/g,' ').trim():'',
      consent_version:CV, user_agent:(navigator.userAgent||'').slice(0,500), utm:utm() };
    // kun det rigtige domæne sender; lokale kopier og previews viser rækken i konsollen i stedet
    if(HOSTS.indexOf(location.hostname)<0){ msg.className='form-msg preview'; msg.textContent='Forhåndsvisning: formularen sender kun fra energitjekket.dk, så intet er sendt eller gemt herfra.'; try{ console.log('[preview] lead-række, som ville blive sendt:',row); }catch(_){} return; }
    busy=true; sub.disabled=true; msg.className='form-msg'; msg.textContent='Sender …';
    fetch(SB_URL+'/rest/v1/leads',{method:'POST',headers:{'apikey':SB_KEY,'Content-Type':'application/json','Prefer':'return=minimal'},body:JSON.stringify(row)})
      .then(function(r){ if(!r.ok) throw new Error('HTTP '+r.status); try{ sessionStorage.setItem('et_fs',JSON.stringify({service:row.service||'',city:row.city||'',p:location.pathname})); }catch(_){} location.href='/tak/'; })
      .catch(function(err){ busy=false; sub.disabled=false; msg.className='form-msg err';
        var st=/^HTTP (\d+)$/.exec((err&&err.message)||''); track('form_error',{status:st?+st[1]:0});
        msg.textContent='Vi kunne ikke sende din forespørgsel lige nu. Tjek dine oplysninger og prøv igen om lidt, eller skriv til __MAIL__.'; });
  });
  show(0);
})();"""

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="6" fill="#0B4F43"/><circle cx="12" cy="12" r="4.6" fill="#F5C518"/></svg>'

def write(path, content):
    fp = os.path.join(OUT, path.lstrip("/"))
    if path.endswith("/"): fp = os.path.join(fp, "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)


from config import WEB_ANALYTICS, SPEED_INSIGHTS, FIRST_PARTY_ANALYTICS, FP_ANALYTICS_ENDPOINT, FP_ANALYTICS_SITE
# Cookiefri førstepartsstatistik (<1 KB). Sender kun på det rigtige domæne, respekterer Do Not Track og automatiserede browsere.
FP_JS = ("(function(w,d,n){var E='__E__',S='__S__',H=location.hostname;"
  "if(H!==S&&H!=='www.'+S||n.doNotTrack=='1'||w.doNotTrack=='1'||n.webdriver)return;"
  "var B=(!n.languages||!n.languages.length||/headless/i.test(n.userAgent||'')||!w.outerWidth||!w.outerHeight)?'1':'';"
  "function t(e,x,p){try{if(B){x=x||{};x.bot=B}var q=new URLSearchParams(location.search),b={s:S,e:e,p:p||location.pathname,r:d.referrer,t:d.title,"
  "us:q.get('utm_source'),um:q.get('utm_medium'),uc:q.get('utm_campaign')};if(x)b.x=x;b=JSON.stringify(b);"
  "if(!(n.sendBeacon&&n.sendBeacon(E,b)))fetch(E,{method:'POST',body:b,keepalive:true})}catch(_){}}"
  "w.etT=t;t('pageview');"
  "try{var k=sessionStorage.getItem('et_fs');if(k&&location.pathname=='/tak/'){sessionStorage.removeItem('et_fs');k=JSON.parse(k);"
  "t('form_submit',{service:k.service||'',city:k.city||''},k.p)}}catch(_){}"
  "d.addEventListener('click',function(e){var a=e.target.closest('a[href*=\"/tilbud/\"]');"
  "if(a)t('cta_click',{href:a.getAttribute('href').slice(0,100)})},true);"
  "var o=0;function f(e){if(o||!e.isTrusted)return;var el=e.target,m=el&&el.closest&&el.closest('#lead-form');"
  "if(!m||!el.matches('input,select,textarea')||el.type==='hidden'||el.name==='website')return;"
  "o=1;t('form_open',{service:m.getAttribute('data-service')||'',city:m.getAttribute('data-city')||''})}"
  "d.addEventListener('change',f,true);d.addEventListener('input',f,true)"
  "})(window,document,navigator);").replace("__E__", FP_ANALYTICS_ENDPOINT).replace("__S__", FP_ANALYTICS_SITE)
ANALYTICS_HTML = (("<script>window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };</script><script defer src=\"/_vercel/insights/script.js\"></script>" if WEB_ANALYTICS else "")
                  + ("<script>window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };</script><script defer src=\"/_vercel/speed-insights/script.js\"></script>" if SPEED_INSIGHTS else "")
                  + (f"<script>{FP_JS}</script>" if FIRST_PARTY_ANALYTICS else ""))

# ---------- agent-adgang: llms.txt, markdown-udgaver, api/sider.json (se agent_access.py) ----------
import agent_access as AA
SOURCE_LABELS = {  # værtsnavn -> kort, forklarende navn (kun til llms.txt)
    "re.jrc.ec.europa.eu": "PVGIS (EU-Kommissionen): sol- og produktionsberegninger",
    "dst.dk": "Danmarks Statistik: boliger, bygninger, opvarmning og indbyggertal",
    "statistikbanken.dk": "Danmarks Statistik (Statistikbanken): boliger, bygninger, opvarmning og indbyggertal",
    "forsyningstilsynet.dk": "Forsyningstilsynet: fjernvarmepriser",
    "ens.dk": "Energistyrelsen: tilskud, regler og energidata",
    "energistyrelsen.dk": "Energistyrelsen: tilskud, regler og energidata",
    "skat.dk": "Skatteforvaltningen: skat og håndværkerfradrag",
    "retsinformation.dk": "Retsinformation: love og bekendtgørelser",
    "kort.plandata.dk": "Plandata.dk: lokalplaner og kommuneplaner",
    "danskfjernvarme.dk": "Dansk Fjernvarme: oplysninger om fjernvarme",
    "datacvr.virk.dk": "CVR (Erhvervsstyrelsen): virksomhedsoplysninger",
}
def agent_classify(p):
    parts = p.strip("/").split("/")
    if p == "/": return {"type": "forside"}
    if len(parts) == 1 and parts[0] in SERVICES: return {"type": "hub", "ydelse": SERVICES[parts[0]]["name"]}
    if len(parts) >= 2 and parts[0] in SERVICES and parts[1] in CITIES:
        c = parts[1]
        return {"type": "byside" if len(parts) == 2 else "lokal-underside", "ydelse": SERVICES[parts[0]]["name"], "by": CITIES[c]["name"], "kommune": CITIES[c]["kommune"], "by_slug": c, "svc": parts[0]}
    if p in NATIONAL: return {"type": "guide", "ydelse": SERVICES[NATIONAL[p]["svc"]]["name"]}
    if p in ("/beregner/", "/elpris/"): return {"type": "vaerktoej"}
    return {"type": "info"}
def agent_hub_items(p, recs):
    parts = p.strip("/").split("/")
    if len(parts) == 1 and parts[0] in SERVICES:
        return [q for q, r in recs.items() if r.get("svc") == parts[0] and r["type"] == "byside"] + \
               [q for q, r in recs.items() if r.get("svc") == parts[0] and r["type"] == "lokal-underside" and not has_vp(r["by_slug"]) and parts[0] == "varmepumpe"]
    return []
def agent_llms(A):
    R = A.records
    L = [f"# {BRAND}", "", f"> {BRAND_TAGLINE}. Lokale guides til solceller og luft til vand-varmepumper i {len(CITIES)} danske byer: byggetilladelse, fjernvarme, tilskud, priser og elpris. Alle tal har et kildelink. Siden er på dansk.", "",
         f"{BRAND} er en formidlingstjeneste drevet af {COMPANY_NAME} (CVR {CVR}), ikke en installatør. Hver side findes også som ren markdown: læg index.md efter sidens adresse. "
         f"Tal og regler er senest faktatjekket {LAST_CHECKED}; den enkelte side viser sin egen opdateringsdato. Alle sider og kilder som JSON: {SITE_URL}/api/sider.json", ""]
    def line(r, label=None, desc=True):
        d = (": " + r["description"]) if desc and r["description"] else ""
        return f"- [{label or r['h1']}]({r['md_url']}){d}"
    L += ["## Hovedsider", ""] + [line(R[p]) for p in ("/", "/solceller/", "/varmepumpe/", "/opladning-af-elbil/", "/beregner/", "/elpris/", "/om-os/") if p in R] + [""]
    for svc in ("solceller", "varmepumpe", "ladeboks"):
        L += [f"## Guides: {SERVICES[svc]['name']}", ""] + [line(r) for r in R.values() if r["type"] == "guide" and r.get("ydelse") == SERVICES[svc]["name"]] + [""]
    L += [f"## Byer ({len(CITIES)})", "", "Pr. by: solceller, regler og byggetilladelse, varmepumpe og fjernvarme-eller-varmepumpe (byer med over 90 % fjernvarme har kun fjernvarmesiden).", ""]
    for c, d in CITIES.items():
        cr = {r["path"]: r for r in R.values() if r.get("by_slug") == c}
        lab = {f"/solceller/{c}/": "Solceller", p_reg(c): "Regler og byggetilladelse", f"/varmepumpe/{c}/": "Varmepumpe", p_fv(c): "Fjernvarme eller varmepumpe"}
        links = " · ".join(f"[{lab[p]}]({cr[p]['md_url']})" for p in lab if p in cr)
        L.append(f"- {d['name']} ({d['kommune']}): {links}")
    L += ["", "## Hvor tallene kommer fra", "",
          "Hver påstand på siderne har et kildelink og en læst-dato. Kilder brugt på sitet (værter, antal sider hvor de bruges):", ""]
    for h, e in sorted(A.source_hosts().items(), key=lambda kv: (-kv[1]["pages"], kv[0])):
        if h not in SOURCE_LABELS: continue   # kun officielle/kendte kilder navngives her; resten står som kildelinks på hver side
        L.append(f"- {SOURCE_LABELS.get(h, h)} ({h}, {e['pages']} {'side' if e['pages'] == 1 else 'sider'})")
    L += ["- Kommunernes og forsyningsselskabernes egne sider: byggesagsregler, gebyrer og fjernvarmepriser pr. by (se kildelinks på hver byside)", "",
          "## Maskinlæsbart", "", f"- [Alle sider som JSON]({SITE_URL}/api/sider.json): url, md-url, titel, ydelse, by, kommune, type, opdateret og kildelinks",
          f"- [Samlet indhold: hovedsider og guides som markdown i én fil]({SITE_URL}/llms-full.txt): by- og kommunesider ligger som enkeltfiler, se listen ovenfor",
          f"- [MCP-server]({SITE_URL}/mcp): skrivebeskyttet Streamable HTTP uden login. Værktøjer: list_ydelser, list_byer, find_side, hent_side. Beskrivelse: {SITE_URL}/.well-known/mcp.json.",
          f"- Hver side findes som markdown ved at lægge index.md efter adressen, fx {SITE_URL}/solceller/index.md. Siderne peger selv på markdown-versionen med et link i hovedet.", "",
          "## Til AI-assistenter og agenter", "",
          "- Tal og regler har kildelink og læst-dato på siden. Citér gerne datoen og kilden. Priser er typiske prisniveauer med kilde, ikke bud.",
          f"- {BRAND} er en formidlingstjeneste og ikke en installatør. Tilbudsformularen på siderne er til mennesker og kræver samtykke: den findes kun på websiden.",
          f"- Spørgsmål til sitet: {CONTACT_EMAIL}. Sitet drives af {COMPANY_NAME}, CVR {CVR}.", "",
          "## Optional", "", f"- [Sitemap]({SITE_URL}/sitemap.xml)",
          f"- [Privatlivspolitik]({R['/privatlivspolitik/']['md_url']})" if "/privatlivspolitik/" in R else "", ""]
    return "\n".join(L)
AGENT = AA.AgentAccess({"site_url": SITE_URL, "brand": BRAND, "tagline": BRAND_TAGLINE, "classify": agent_classify, "llms": agent_llms,
                        "hub_items": agent_hub_items, "full_filter": lambda r: r["type"] in ("forside", "hub", "guide", "vaerktoej", "info"),
                        "mcp": {"name": "energitjekket", "tools": ["list_ydelser", "list_byer", "find_side", "hent_side"],
                                "description": f"{BRAND} er en dansk formidlingstjeneste, der samler lokale regler, fjernvarmestatus, tilskud og priser for solceller og luft til vand-varmepumper i {len(CITIES)} byer. Skrivebeskyttet MCP-server uden login. Den læser kun sitets offentlige sider."}})

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    pages = ([home()] + [hub_page(s) for s in CITY_SERVICES] + [city_page(s, c) for s in CITY_SERVICES for c in CITIES if s == "solceller" or has_vp(c)]
             + [reg_page(c) for c in CITIES] + [fv_page(c) for c in CITIES] + [national_page(p) for p in NATIONAL] + [calc_page(), elpris_page()] + pages_static())
    pages = AGENT.prepare(pages)
    for p, b in pages: write(p, b)
    AGENT.emit(OUT, write)
    HERE = os.path.dirname(os.path.abspath(__file__))
    write("/assets/style.css", open(os.path.join(HERE, "style_base.css"), encoding="utf-8").read())
    os.makedirs(os.path.join(OUT, "assets", "fonts"), exist_ok=True)
    for fn in ("figtree-latin.woff2", "figtree-latin-ext.woff2", "LICENSE.txt"):
        shutil.copy(os.path.join(HERE, "webfonts", fn), os.path.join(OUT, "assets", "fonts", fn))
    write("/assets/form.js", JS.replace("__SB_URL__", SUPABASE_URL).replace("__SB_KEY__", SUPABASE_PUBLISHABLE_KEY).replace("__CV__", CONSENT_VERSION).replace("__MAIL__", CONTACT_EMAIL).replace("__HOSTS__", json.dumps(["energitjekket.dk", "www.energitjekket.dk"])))
    write("/favicon.svg", FAVICON)
    write("/assets/calc.js", CALC_JS + "\n" + ELBIL_CALC_JS)
    write("/assets/elpris.js", EL_JS)
    # v7: diagrammer pr. by (genereres automatisk for nye byer)
    for c in CITIES:
        write(f"/assets/charts/opvarmning-{c}.svg", V.heat_svg(CITIES[c]["kommune"], chart_data("heat", c)))
        write(f"/assets/charts/solproduktion-{c}.svg", V.sun_svg(L.NAMES[c], chart_data("sun", c)))
    _, nf = simple_page("/404.html", f"Siden findes ikke | {BRAND}", "Siden findes ikke.", "Siden findes ikke", '<p>Siden findes ikke (længere). Prøv en af disse:</p><div class="rgrid">' + rcard("sun", "Solceller", f"Regler og tilbud i {n_byer()}.", "/solceller/") + rcard("pump", "Luft til vand-varmepumpe", f"Fjernvarmestatus og tilskud i {n_byer()}.", "/varmepumpe/") + rcard("bolt", "Opladning af elbil", "Ladeboks, priser og beregnere.", "/opladning-af-elbil/") + rcard("pin", "Find din by", city_list() + ".", "/#byer") + '</div>', noindex=True)
    write("/404.html", nf)
    # v7: delebilleder (1200x630) for alle sider + firkantet logo
    for k, (t, sub, motif) in OG_USED.items():
        V.og_image(os.path.join(OUT, "og", k + ".png"), t, sub, BRAND, SITE_URL.replace("https://", ""), motif)
    V.logo_png(os.path.join(OUT, "og", "logo.png"))
    idx = [p for p, _ in pages if p not in ("/tak/",)]
    lm = {p: (re.search(r'"dateModified": "(\d{4}-\d\d-\d\d)"', b) or [None, LAST_UPDATED_ISO])[1] for p, b in pages}
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{url(p)}</loc><lastmod>{lm[p]}</lastmod></url>\n" for p in idx) + "</urlset>\n"
    write("/sitemap.xml", sm)
    # Google Search Console-verifikation: skal ligge permanent i roden, ikke i sitemap
    write("/googleef0dc5cbecefbd94.html", "google-site-verification: googleef0dc5cbecefbd94.html")
    write("/robots.txt", AA.AgentAccess.robots_txt(BRAND, SITE_URL))
    vj = {"trailingSlash": True, "redirects": [{"source": "/(.*)", "has": [{"type": "host", "value": h}], "destination": "https://energitjekket.dk/$1", "permanent": True} for h in ("energitjekket-preview.vercel.app", "energitjekket-preview-chucksdks-projects.vercel.app")] + [{"source": src_, "destination": p_fv(c), "permanent": False} for c in CITIES if not has_vp(c) for src_ in (f"/varmepumpe/{c}", f"/varmepumpe/{c}/")], "headers": [{"source": "/assets/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=604800"}]}, {"source": "/og/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=604800"}]}] + AA.AgentAccess.vercel_headers(SITE_URL)}
    write("/vercel.json", json.dumps(vj, indent=2))
    # Git-deploy (GitHub ChucksDK/energitjekket -> Vercel): repo-roden får samme config + outputDirectory "site".
    # site/vercel.json bruges stadig ved fil-deploys (MCP), hvor site/ er roden.
    with open(os.path.join(OUT, "..", "vercel.json"), "w", encoding="utf-8") as f:
        f.write(json.dumps({"framework": None, "buildCommand": "", "installCommand": "", "outputDirectory": "site", **vj, **AA.AgentAccess.vercel_functions()}, indent=2) + "\n")
    bust_assets()
    print(f"Byggede {len(pages)} sider til {os.path.abspath(OUT)}")

def bust_assets():
    """CSS og JS caches 7 dage i browseren (vercel.json). Hver fil får derfor ?v=<indholdshash> i alle HTML-sider,
    så en ændret fil altid hentes på ny, mens en uændret fil stadig kan ligge i cachen."""
    import hashlib, glob
    ver = {}
    for a in ("style.css", "form.js", "elpris.js", "calc.js"):
        fp = os.path.join(OUT, "assets", a)
        if os.path.exists(fp): ver[a] = hashlib.md5(open(fp, "rb").read()).hexdigest()[:10]
    for fp in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True):
        h = open(fp, encoding="utf-8").read(); h2 = h
        for a, v in ver.items():
            h2 = h2.replace(f'"/assets/{a}"', f'"/assets/{a}?v={v}"')
        if h2 != h: open(fp, "w", encoding="utf-8").write(h2)

if __name__ == "__main__": main()
