# Elbil vs. benzin og diesel: pris pr. km

URL: https://energitjekket.dk/opladning-af-elbil/elbil-vs-benzin/ · Opdateret: 2026-12-15 · Sprog: dansk (da-DK)

> Energitjekket er en formidlingstjeneste, ikke en installatør. Drevet af ANGU ApS, CVR 40086560. Opdateret 15. december 2026.

Driftsprisen pr. kilometer afhænger af bilens forbrug og energiprisen. Elpris-standarden er dagsgennemsnittet af den anslåede samlede elpris (inkl. nettarif, afgift og moms) fra vores <a href="/elpris/">elprisside</a>, skrevet ind ved hvert build. Ret tallene, så de matcher din bil og din aftale.

## Beregner: pris pr. km – elbil vs. diesel og benzin

Sammenlign energiudgift pr. kørt kilometer. Elpris-standarden er dagsgennemsnittet af den anslåede samlede pris i dag (DK1 2,08 kr./kWh) fra [elprissiden](https://energitjekket.dk/elpris/). Benzin- og dieselpriser udfylder du selv. Kun energi – ikke forsikring, værditab eller service.

## Sådan regner beregneren

- **El:** kr. pr. km = (kWh pr. 100 km ÷ 100) × kr. pr. kWh. Standardforbrug 20 kWh/100 km. (Kilde: [FDM: hvad koster det at lade en elbil op hjemme? (12/11 2025)](https://fdm.dk/vaerd-at-vide/ladeloesninger/hvad-koster-det-at-lade-en-elbil-op-hjemme); [OK: hvad koster en ladeboks? Priser t.o.m. 2/2 2027 (læst 15/12 2026)](https://www.ok.dk/privat/produkter/opladning/hjemme/ladeboks-priser))
- **Benzin/diesel:** kr. pr. km = literpris ÷ km pr. liter.
- **Årlig energiudgift** = kr. pr. km × km pr. år.

FDM viste den 7. december 2026, at rækkevidden for 100 kr. afhænger kraftigt af, om elbilen lader hjemme i billige timer eller kun lynlader. Samlet bilbudget er stadig ofte billigere på el ifølge FDM's 2026-driftsøkonomi – men energiprisen alene kan svinge. (Kilde: [FDM: el, benzin eller diesel – så langt kan du køre for 100 kr. (7/12 2026)](https://fdm.dk/nyheder/nyt-om-trafik-og-biler/braendstofbilerne-indhenter-elbilen-saa-langt-kan-du-koere-for-100-kr); [FDM: hvad koster det at holde bil i 2026 (27/1 2026)](https://fdm.dk/nyheder/nyt-om-trafik-og-biler/hvad-koster-det-at-holde-bil-i-2026-faa-svaret-her))

Beregneren medregner kun energi til kørsel. Forsikring, værditab, ejerafgift og service er ikke med. FDM's fulde km-pris for bilhold er højere, fordi de poster er med. (Kilde: [FDM: hvad koster det at holde bil i 2026 (27/1 2026)](https://fdm.dk/nyheder/nyt-om-trafik-og-biler/hvad-koster-det-at-holde-bil-i-2026-faa-svaret-her))

## Standardværdier og kilder

| Felt | Standard | Kilde |
|---|---|---|
| Elbil forbrug | 20 kWh / 100 km | FDM-tommelfingerregel; OK bruger 5 km/kWh |
| Elpris hjemme | dagsgennemsnit DK1 fra /elpris/ | Anslået samlet pris (spot + nettarif + Energinet + elafgift + moms), skrevet ind ved build fra elpris_data.json |
| Km pr. år | 15.000 | Samme niveau som Energisparer.dk's ladeeksempel |
| Benzin km/l og diesel km/l | udfyld selv | Afhænger af bilen – intet landsgennemsnit påtvunget |
| Benzin- og dieselpris | udfyld selv | Ret til din tankstationspris; FDM opdaterer løbende |

(Kilde: [FDM: hvad koster det at lade en elbil op hjemme? (12/11 2025)](https://fdm.dk/vaerd-at-vide/ladeloesninger/hvad-koster-det-at-lade-en-elbil-op-hjemme); [OK: hvad koster en ladeboks? Priser t.o.m. 2/2 2027 (læst 15/12 2026)](https://www.ok.dk/privat/produkter/opladning/hjemme/ladeboks-priser); [Energisparer.dk: ladeboks og ladestander 2026 (kommerciel kilde, opdateret 9/10 2026)](https://energisparer.dk/ladeboks/); [FDM: el, benzin eller diesel – så langt kan du køre for 100 kr. (7/12 2026)](https://fdm.dk/nyheder/nyt-om-trafik-og-biler/braendstofbilerne-indhenter-elbilen-saa-langt-kan-du-koere-for-100-kr); [Energi Data Service (Energinet): Day-Ahead Prices, DK1 og DK2](https://www.energidataservice.dk/tso-electricity/DayAheadPrices); [Energi Data Service (Energinet): DatahubPricelist, tariffer og elafgift](https://www.energidataservice.dk/tso-electricity/DatahubPricelist); [Skattestyrelsen: midlertidig nedsættelse af elafgiften i 2026 og 2027](https://skat.dk/erhverv/afgifter-paa-varer-og-ydelser-punktafgifter/nyhedsbrev-afgifter/midlertidig-nedsaettelse-af-elafgiften-i-2026-og-2027))

Elpris-standarden opdateres, når siden bygges om med nye data (den daglige elpris-rutine kører build.py). Du kan skifte mellem Vestdanmark (DK1) og Østdanmark (DK2) og vælge natgennemsnit kl. 0–6. Se timepriserne på [elprissiden](https://energitjekket.dk/elpris/), og find ladeboks på [prissiden](https://energitjekket.dk/ladeboks/pris/). (Kilde: [Energi Data Service (Energinet): Day-Ahead Prices, DK1 og DK2](https://www.energidataservice.dk/tso-electricity/DayAheadPrices))

## Ofte stillede spørgsmål

### Hvor meget strøm bruger en elbil?

FDM bruger ca. 20 kWh pr. 100 km som tommelfingerregel. Det faktiske forbrug afhænger af bil, fart og temperatur. (Kilde: [FDM: hvad koster det at lade en elbil op hjemme? (12/11 2025)](https://fdm.dk/vaerd-at-vide/ladeloesninger/hvad-koster-det-at-lade-en-elbil-op-hjemme))

### Er el altid billigst pr. km?

Ikke nødvendigvis i de dyreste lynlade-timer. FDM viste 7. december 2026, at brændstof kunne matche eller slå dyr lynladning målt på km for 100 kr., mens billig hjemmeladning stadig gav flere km. (Kilde: [FDM: el, benzin eller diesel – så langt kan du køre for 100 kr. (7/12 2026)](https://fdm.dk/nyheder/nyt-om-trafik-og-biler/braendstofbilerne-indhenter-elbilen-saa-langt-kan-du-koere-for-100-kr))

Faktatjekket 15. december 2026. Priser er vejledende spænd fra de angivne kilder, ikke tilbud.

## Kilder på siden

- [FDM: hvad koster det at lade en elbil op hjemme? (12/11 2025)](https://fdm.dk/vaerd-at-vide/ladeloesninger/hvad-koster-det-at-lade-en-elbil-op-hjemme)
- [OK: hvad koster en ladeboks? Priser t.o.m. 2/2 2027 (læst 15/12 2026)](https://www.ok.dk/privat/produkter/opladning/hjemme/ladeboks-priser)
- [FDM: el, benzin eller diesel – så langt kan du køre for 100 kr. (7/12 2026)](https://fdm.dk/nyheder/nyt-om-trafik-og-biler/braendstofbilerne-indhenter-elbilen-saa-langt-kan-du-koere-for-100-kr)
- [FDM: hvad koster det at holde bil i 2026 (27/1 2026)](https://fdm.dk/nyheder/nyt-om-trafik-og-biler/hvad-koster-det-at-holde-bil-i-2026-faa-svaret-her)
- [Energisparer.dk: ladeboks og ladestander 2026 (kommerciel kilde, opdateret 9/10 2026)](https://energisparer.dk/ladeboks/)
- [Energi Data Service (Energinet): Day-Ahead Prices, DK1 og DK2](https://www.energidataservice.dk/tso-electricity/DayAheadPrices)
- [Energi Data Service (Energinet): DatahubPricelist, tariffer og elafgift](https://www.energidataservice.dk/tso-electricity/DatahubPricelist)
- [Skattestyrelsen: midlertidig nedsættelse af elafgiften i 2026 og 2027](https://skat.dk/erhverv/afgifter-paa-varer-og-ydelser-punktafgifter/nyhedsbrev-afgifter/midlertidig-nedsaettelse-af-elafgiften-i-2026-og-2027)
