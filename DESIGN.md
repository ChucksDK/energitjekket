# Design: "opgang" på Energitjekket

Sådan ser energitjekket.dk ud, og sådan laver du nye sider i samme design. Godkendt af Casper 9.12.2026 ud fra udkastet i Paper. Det er samme designsprog som administratortjekket.dk (se `DESIGN.md` i det repo), tilpasset sol, varme og elpris. Læs hele filen, før du ændrer layout eller laver en ny sidetype.

## Grundidé

Sitet skal være lige så enkelt at bruge som Skype og de bedste apps: man kan gå i gang med det samme, der er én tydelig handling pr. skærm, og der er ingen pynt, der ikke hjælper.

- Hvid baggrund, sort tekst, mørkegrøn (`--g`) til links, valgte felter og bånd.
- **Orange bruges kun til den primære handling** (`.btn`): "Få tilbud", "Næste", "Send min forespørgsel". Aldrig til pynt, overskrifter eller ikoner.
- **Ét markant element: elmåleren.** Den mørke boks med dagens elpris i stort gult tal og 24 timesøjler (`home_meter()`, `el_panel()`, `el_box()`). Gul (`--y`) bruges kun her: tallet, prikken og den aktuelle time. Mintgrøn (`--mint`) markerer de billigste timer. Resten af siden er rolig.
- Alle tal har en kilde (`src_links()`) og en dato. Vi viser ingen anmeldelser eller kundetal og ikke tilskud, der er udløbet.

## Farver og typografi

Alle tokens står øverst i `src/style_base.css` (`:root`). Brug variablerne, ikke hex-koder.

| Token | Værdi | Bruges til |
|---|---|---|
| `--ink` / `--ink2` | `#1C1C1C` / `#3A3A3A` | tekst / brødtekst i ingresser |
| `--mut` / `--mut2` | `#5C5C5C` / `#8A8A84` | sekundær tekst og kilder / placeholders |
| `--line` / `--inp` | `#E4E4E0` / `#D6D6D0` | streger / feltkanter |
| `--soft` | `#F6F6F3` | bløde sektioner og paneler (`.sec-soft`, kort, noter) |
| `--g` / `--g2` | `#0B4F43` / `#083B32` | grøn: links, valgte felter, bjælker, bånd / hover |
| `--gt` / `--gt2` / `--gl` | `#EEF5F2` / `#E3F0EA` / `#9DB9AE` | lyse grønne flader / lokale værker i bjælker |
| `--gray` | `#C9C9C2` | landstal og andre opvarmningsformer i bjælker |
| `--o` / `--o2` / `--odot` | `#FF6A1A` / `#F25A08` / `#FFE2CF` | kun primær knap / hover / prikken i knappen |
| `--m` / `--m2` | `#121614` / `#1A201C` | elmålerens baggrund / felter i måleren |
| `--y` / `--ya` | `#F5C518` / gul 38 % | elmålerens tal og "nu" / timesøjler |
| `--mint` / `--mmut` | `#7FC8A9` / `#A9B0AB` | billigste timer / sekundær tekst i måleren |

- Skrift: **Figtree** (selvhostet i `src/webfonts/`, kopieres til `site/assets/fonts/` af `build.py`; SIL OFL). Ingen andre skrifttyper, ingen kald til Google.
- Overskrifter: vægt 800, negativ spatiering, `text-wrap: balance`. Brødtekst 17 px / 1.6.
- Tal i kr. og kWh står med `tabular-nums`.
- Radier: kort, måler og paneler 22-28 px, felter 12-14 px, knapper, faner og chips 999 px.
- Skygge kun på flydende kort (formularen, startkortet): `var(--sh)`.

## Skriveregler i designet

- Ingen midterpunkter som skilletegn ("A · B · C"). Brug komma eller punktum. Data med " · " fra kilderne erstattes med komma ved udskrivning.
- Ingen pile efter link- eller knaptekst. Ingen ikoner i knapper.
- Ingen VERSALER og ingen "eyebrow"-etiketter over overskrifter.
- Nummerering kun når indholdet er en rækkefølge (`steps_html()`, tak-sidens liste).
- Knaptekst siger, hvad der sker: "Få tilbud i Silkeborg", "Se timepriser for i dag og i morgen".
- Kort, konkret dansk. Ingen kursiv eller farvet enkeltord i overskrifter.

## Sidetyper og skabeloner (`src/build.py`)

Alle sider bygges af `build.py`. En ny side er en funktion, der returnerer `(path, html)` og tilføjes i `main()`. Brug de eksisterende byggeklodser:

| Funktion | Gør |
|---|---|
| `head(title, desc, path, graph, section=, cta=, focus=)` | `<head>` + header. `section` markerer menupunktet (`solceller`, `varmepumpe`, `elpris`, `guides`). `focus="Krypteret"` giver en header uden menu (logo og lås-note), som på `/…/tilbud/`; `focus=""` kun logoet (tak-siden). |
| `hero2(crumbs, h1, lead, side=, actions=, below=, cls=)` | Toppen af en side: tekst til venstre, `side` til højre (datakort, kort svar). `actions` er knapperne (én `.btn` + evt. én `.tlink`), `below` typisk `trust_line()`. Datakort i `side` bliver en `<aside>`; et `.kort`-kort med byens egen tekst bliver en `<div>`. |
| `sec(id, h2, body, lead=, soft=)` | Standardsektion: overskrift og ingress til venstre (sticky), indhold til højre. `soft=True` giver blød baggrund. Skift mellem hvid og blød, så siden får rytme. |
| `splitify(block)` | Laver en gammel `<section id><h2>…</h2>…</section>` (fra datafilerne) om til `sec()`-layoutet. Bruges til alle indholdsblokke fra `data_*.py`. |
| `hbars(rows, src)` | Vandrette bjælker med tal. `rows = [(label, værdi, kind)]`, `kind` = `vp` (grøn), `loc` (lysegrøn) eller tom (grå). |
| `heat_card(c)` / `heat_rows(c)` | Kortet "Årlig varmeudgift i {by}": varmepumpe, lokale fjernvarmeværker, landsgennemsnit, gas og olie. |
| `sol_price_card()` / `vp_cost_card()` | Priskort på oversigterne og forsiden. |
| `home_meter()` / `el_box(c, svc)` / `el_panel(a, days, stale)` | Elmåleren: forsiden (med DK1/DK2-faner), bysidernes elprisboks (`<aside class="elbox">`) og elprissiden (stor måler + nøgletal + timetabel). `assets/elpris.js` markerer den aktuelle time og viser prisen "lige nu". |
| `ticks(items)` / `checklist(svc)` | Tjekliste, man kan krydse af (gemmes ikke). Kun på oversigterne, ikke på bysider (ens tekst hæver overlap). |
| `srows(items)` | Statusrækker: navn til venstre, tekst til højre (fjernvarmeprojekter). |
| `faq_html(faqs)` | Spørgsmål og svar som foldbare rækker. Husk `ld_faq()` i JSON-LD. |
| `steps_html()` / `how_it_works(svc)` | "Sådan virker det" i 3 trin. |
| `offer_band(svc, c)` / `ctaband(h, p, href, label, extra)` | Grønt CTA-bånd, der afslutter indholdssider. Linker til tilbudssiden med byen valgt (`p_offer(svc, c)` = `/{svc}/tilbud/?by={slug}`). |
| `form(svc)` | Tilbudsformularen (3 trin, store valgfelter, opsummering med "Ret", samtykke). Står kun på `/solceller/tilbud/` og `/varmepumpe/tilbud/`. Feltnavne og værdier må ikke ændres: formularens JS (`JS` i `build.py`) og Supabase-tabellen `leads` afhænger af dem. |
| `link_block(svc, c)` | Interne links til andre byer og sider. Kræves af `verify/check.py`. |
| `footer(mcta)` | Hvid footer med kolonner og foldbare lister over alle bysider. `mcta` giver den faste orange knap nederst på mobil. |
| `simple_page(...)` | Smal tekstside (om os, privatlivspolitik, 404). |

Eksisterende sider at kopiere fra:

- **Forside** `home()`: startkort (vælg solceller eller varmepumpe + postnummer, sender til tilbudssiden med `?pn=`), elmåleren, "Sådan virker det", to kolonner med priskort, grønt "Find din by"-bånd med søgning og "Hvem står bag?".
- **Byside** `city_page(svc, c)`: `hero2` med datakort (produktion eller varmeudgift), indholdsblokke via `splitify`, elprisboks, CTA-bånd og linkblok.
- **Regelside** `reg_page(c)`: kort svar øverst til højre (første sætning af kommunens regler), sektioner, FAQ med faktatjek-dato.
- **Fjernvarmeside** `fv_page(c)`: varmeudgiftskort, status pr. projekt (`srows`), pristabel pr. værk.
- **Elpris** `elpris_page()`: faner for DK1/DK2, stor måler, netselskaber med bjælker, mintgrøn boks om solcellestrøm.
- **Tilbudsside** `national_page("/…/tilbud/")` og tak-siden: fokuseret header, ingen menu.

## Komponenter (CSS-klasser i `src/style_base.css`)

- Knapper: `.btn` (orange pille med prik), `.btn.ghost` (sekundær), `.tlink` (grøn tekstlink-knap), `.btn-lg`.
- Formular: `.lead`, `.lead-top` + `.stepper` ("Trin X af 3: Navn"), `.opts`/`.opt` (store valgfelter med rund markering til højre), `.pills`, `.fld`, `.row2`, `.recap`, `.consent`, `.nav-btns`, `.form-msg`.
- Elmåler: `.meter` (mørk boks), `.meter-xl` (elprissiden), `.meter-s` (bysider), `.seg` (faner), `.meter-big`/`.meter-num`, `.mbars` (`li.cheap`, `li.now`), `.maxis`, `.meter-foot`, `.meter-note`, `.facts4`.
- Data: `.hbars`, `.tbl` + `table` (`td.num`, `td.good`), `.pbar`, `.srows`, `.facts`, `.check`, `.note`, `.notice`, `.kort`.
- Layout: `.wrap` (max 1376 px), `.sec` / `.sec-soft`, `.split` (overskrift 400 px + indhold), `.hero-grid`, `.ctaband`, `.minty`, `.findby`.
- Kilder: `src_links()`. Står altid under tallet eller afsnittet, den hører til.

## Mobil

- Brudpunkt for layout ved 960 px. Under det: én kolonne og mobilmenu (`.menu-btn`). Datakortet i heroen kommer efter knapperne.
- Valgfelter står i én kolonne under 480 px. Knapper er mindst 48 px høje.
- Den faste orange knap nederst (`#mcta`) skjules, når heroens knapper, formularen, startkortet, det grønne bånd eller footeren er synlig.

## Tilgængelighed

- Synligt fokus (`:focus-visible`) på alt, man kan klikke på. Faner kan styres med piletaster.
- `prefers-reduced-motion` slår animationer fra.
- Timesøjler og bjælker er `aria-hidden`; tallene står som tekst (skjult `.vh`-sætning eller tal ved siden af).

## Når du laver en ny side

1. Byg den med funktionerne ovenfor i stedet for ny HTML og nye klasser. Mangler der en komponent, så tilføj den i `style_base.css` med de eksisterende tokens.
2. Kun rigtige tal fra kilder i `src/sources.py`, med `src_links()` ved hvert tal. Skriv tydeligt, når du selv har regnet noget ud.
3. Afslut indholdssider med `offer_band(...)` eller `ctaband(...)`, og giv `footer()` en `mcta`.
4. Nye bysider: hold overlap med andre bysider på højst 50 % (`verify/check.py`). Skabelontekst, der er ens på alle bysider, hæver overlap, så hold den kort eller læg den i fælles inventar (`<aside>`, `.disclose`, `section.links`).
5. Ny klasse, der ikke skal med i markdown-udgaven? Tilføj den til `SKIP_CLASSES` i `src/agent_access.py`.
6. Byg og tjek (Python 3.12+ med Pillow):
   ```
   cd src && python build.py && cd ..
   cd site && python3 -m http.server 8765 --bind 127.0.0.1 &
   python verify/check.py         # links, JSON-LD, sitemap, elpris, overlap. Skal ende med "GATE: OK"
   python verify/check_agent.py   # markdown, llms.txt, MCP
   ```
   Tag skærmbilleder på 1440 px og 390 px bredde, og sammenlign med de eksisterende sider, før du committer.
