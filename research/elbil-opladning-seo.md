# SEO-analyse: elbil og opladning af elbil (Danmark)

*Udarbejdet 15. december 2026 til sektionen om opladning af elbil på energitjekket.dk.*

## Metode og begrænsninger

| Kilde | Hvad den giver | Status i denne analyse |
|---|---|---|
| Google Search Console for `https://energitjekket.dk/` | Reelle impressions, klik og position for forespørgsler og sider | Brugbar: 1. jun. 2025 – 14. dec. 2026 |
| DataForSEO (via tidligere site-arbejde 31/10 2026) | Absolute månedsvolumener | Delvist: kun de volumener, der allerede står i `src/data_topics.py` for ladeboks. **Frisk DataForSEO-kørsel kunne ikke hentes i denne session** (Ryze MCP kræver abonnement). |
| Google Autocomplete (`suggestqueries.google.com`, `hl=da`, `gl=dk`) | Relaterede forespørgsler i rangorden | Hentet 15. dec. 2026 |
| Dansk web-søgning (Apify web-search / DuckDuckGo `kl=dk-da`) | SERP-konkurrence og sideemner | Hentet 15. dec. 2026 |

**Søgevolumener:** Vi opfinder ikke tal. Hvor der står et absolut volumen, stammer det fra DataForSEO 31/10 2026, som allerede er dokumenteret i repoet. Øvrige nøgleord rangeres efter evidensstyrke (GSC-impressions + autocomplete-position + SERP-dækning), ikke efter opfundne volumener.

## Evidens fra Search Console (energitjekket.dk)

Side `https://energitjekket.dk/ladeboks/`: **166 impressions**, 1 klik, gennemsnitsposition ca. 69 (periode 1. jun. 2025 – 14. dec. 2026).

Udvalgte forespørgsler med impressions (samme periode, regex på elbil/ladeboks/opladning m.m.):

| Forespørgsel | Impressions | Position (gns.) |
|---|---:|---:|
| ladeboks | 20 | 82 |
| ladeboks 2026 | 10 | 74 |
| ladeboks sammenlign | 10 | 81 |
| ladeboks pris | 9 | 90 |
| ladeboks uden abonnement | 9 | 87 |
| installation af ladeboks ølstykke | 9 | 51 |
| installation af ladestander givskud | 6 | 58 |
| montering af ladeboks kalundborg | 6 | 59 |
| hvilken ladeboks skal jeg vælge | 3 | 62 |

Konklusion: Siden bliver allerede vist på relevante danske søgninger, men ligger dybt. Der er efterspørgsel på pris, sammenligning, uden abonnement og installation – og lokale “installation i [by]”-varianter, som vi **ikke** bygger bysider til i denne omgang (fokuserer på nationale guides).

## DataForSEO-volumener allerede i repoet (31/10 2026)

Fra `src/data_topics.py` for `/ladeboks/`:

- **ladeboks** – 6.600 søgninger/md.
- **ladeboks uden abonnement** – 2.900 søgninger/md.

Disse er de eneste absolutte volumener, vi behandler som “reelle” i denne analyse. De er ikke genverificeret 15/12 2026.

## Google Autocomplete (15. dec. 2026)

Seed → forslag (rækkefølge = Googles rangering i suggest):

**ladeboks:** ladeboks; ladeboks uden abonnement; ladeboks elbil; ladeboks hjemme; ladeboks ok; ladeboks tilbud; ladeboks norlys; ladeboks køb; ladebokse; ladeboks med installation

**ladeboks pris:** ladeboks pris; ladeboks prissammenligning; pris ladeboks til elbil; pris ladeboks uden abonnement; pris ladeboks ok; pris ladeboks clever; norlys ladeboks pris; easee ladeboks pris; ladeboks installation pris; v2h ladeboks pris

**ladeboks leje:** ladeboks leje; ladeboks leje eller eje; ladeboks lejebolig; leje ladeboks elbil; leje ladeboks norlys; leje ladeboks ok; leje ladeboks clever; …

**ladeboks køb:** ladeboks køb; ladeboks køb selv; ladeboks køb eller leje; køb ladeboks uden abonnement; køb ladeboks med installation; …

**opladning af elbil:** opladning af elbil; … uden abonnement; hjemme; uden abonnement pris; på farten; pris; abonnement; …

**elbil vs diesel:** elbil vs dieselbil beregner; elbil vs dieselbil; elbil vs diesel økonomi; elbil vs diesel kalkulator; …

**installation af ladeboks / elafgift elbil / hjemmeopladning / ladestander pris / pris på opladning:** tilsvarende kommercielle og informations-forslag (pris, udbydere, refusion 2026/2027/2030).

## Keyword-clusters og sidestruktur

| Prioritet | Keyword / cluster | Evidens | Intent | Målside |
|---|---|---|---|---|
| 1 | ladeboks | DataForSEO 6.600/md (31/10 2026); GSC 20 impr.; autocomplete #1 | Kommerciel / research | `/ladeboks/` |
| 1 | ladeboks uden abonnement | DataForSEO 2.900/md; GSC 9 impr.; autocomplete #2 under ladeboks | Kommerciel | `/ladeboks/` + `/ladeboks/leje-eller-koeb/` |
| 1 | ladeboks pris / prissammenligning | GSC 9 impr.; stærk autocomplete; tung SERP (OK, Selectra, elpriser.dk) | Kommerciel | `/ladeboks/pris/` |
| 2 | opladning af elbil | Autocomplete hub; SERP med FDM, Clever, OK, elberegner | Informations-hub | `/opladning-af-elbil/` |
| 2 | ladeboks leje / køb / leje eller eje | Autocomplete-cluster | Kommerciel beslutning | `/ladeboks/leje-eller-koeb/` |
| 2 | installation af ladeboks (+ pris) | GSC lokale varianter; autocomplete | Kommerciel / info | `/ladeboks/installation/` |
| 2 | elbil vs diesel/benzin + beregner | Autocomplete “beregner/kalkulator/økonomi” | Værktøj | `/opladning-af-elbil/elbil-vs-benzin/` |
| 3 | pris på opladning (hjemme/farten) | Autocomplete; FDM offentlig prisguide i SERP | Info | `/ladeboks/pris/` + hub |
| 3 | elafgift / refusion elbil 2026–2027 | Autocomplete | Info / YMYL-agtigt | `/ladeboks/installation/` |
| 3 | hjemmeopladning | Autocomplete | Info | Hub + `/ladeboks/` |
| 3 | ladestander pris | Autocomplete (ofte synonym til ladeboks i DK) | Kommerciel | `/ladeboks/pris/` |
| 3 | hvilken ladeboks skal jeg vælge | GSC 3 impr. | Decision support | `/opladning-af-elbil/beregner/` |
| – | tilbud ladeboks | Autocomplete | Lead | `/ladeboks/tilbud/` |

## Anbefalet informationsarkitektur

```
/opladning-af-elbil/                 Hub: opladning af elbil
/ladeboks/                           Primær kommerciel side (behold URL pga. GSC + volumen)
/ladeboks/pris/                      Prissammenligning af spillere
/ladeboks/leje-eller-koeb/           Leje vs. køb
/ladeboks/installation/              Opærksomhedspunkter, regler, elafgift
/ladeboks/tilbud/                    Leadformular
/opladning-af-elbil/beregner/        Behovs-/løsningsberegner
/opladning-af-elbil/elbil-vs-benzin/ Km-pris: el vs. benzin/diesel
```

Begrundelse: `/ladeboks/` beholder den URL, der allerede får impressions. Hubben `/opladning-af-elbil/` matcher Caspers ordlyd og autocomplete-clusteret “opladning af elbil …”. Underpages splitter pris, leje/køb og installation, så hver side har én klar intent. Beregnere ligger under hubben, fordi intent er “værktøj”, ikke “produktpris”.

## SERP-observationer (15. dec. 2026)

På “ladeboks pris” og “opladning af elbil” dominerer udbydere (OK, Clever, NRGi), FDM-guides og sammenligningssites (Selectra, elpriser.dk, elberegner.dk, opladeboks.dk). Energitjekket kan differentiere sig med:

1. Kildebelagte prisspænd og datoer (samme stil som solcelle-/varmepumpe-siderne).
2. Ærlig 2026/2027-kontekst for elafgift/refusion (SKM: 0,8 øre/kWh).
3. Egne beregnere uden at påstå partnerskab med udbydere.
4. Leadformular til autoriseret installatør – tydeligt som formidling.

## Hvad vi ikke kunne verificere

- Friske absolutte søgevolumener for alle keywords (DataForSEO utilgængelig i denne session).
- Clever’s egne listepriser direkte på clever.dk i sessionen (produktside returnerede 404 på den afprøvede URL); Clever-tal på siderne skal derfor kun bruges, når de er hentet fra Clever eller klart mærket som gengivet fra en dateret sekundær kilde.
- Om “ladestander” vs “ladeboks” har højere nationalt volumen – autocomplete tyder på, at begge søges, og indholdet bør nævne begge synonymt uden at love et volumenforhold.
