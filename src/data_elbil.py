# -*- coding: utf-8 -*-
"""15. dec. 2026: sektion om opladning af elbil / ladeboks.
Samme blokformat som data_topics.T. Alle tal har en kilde; egne omregninger er markeret.
Importeres fra build.py og overskriver T['/ladeboks/'] fra data_topics."""
UPD = ("15. december 2026", "2026-12-15")

ELBIL_S = {
 "ok_lbpris": ("OK: hvad koster en ladeboks? Priser t.o.m. 2/2 2027 (læst 15/12 2026)", "https://www.ok.dk/privat/produkter/opladning/hjemme/ladeboks-priser"),
 "fdm_pubpris": ("FDM: se prisen for at lade på en offentlig ladestander (7/12 2026, opdateret 9/12 2026)", "https://fdm.dk/guides/elbil/se-prisen-lade-din-elbil-paa-en-offentlig-ladestander"),
 "fdm_hjem": ("FDM: hvad koster det at lade en elbil op hjemme? (12/11 2025)", "https://fdm.dk/vaerd-at-vide/ladeloesninger/hvad-koster-det-at-lade-en-elbil-op-hjemme"),
 "fdm_100kr": ("FDM: el, benzin eller diesel – så langt kan du køre for 100 kr. (7/12 2026)", "https://fdm.dk/nyheder/nyt-om-trafik-og-biler/braendstofbilerne-indhenter-elbilen-saa-langt-kan-du-koere-for-100-kr"),
 "fdm_drift26": ("FDM: hvad koster det at holde bil i 2026 (27/1 2026)", "https://fdm.dk/nyheder/nyt-om-trafik-og-biler/hvad-koster-det-at-holde-bil-i-2026-faa-svaret-her"),
 "fdm_install": ("FDM: sådan får du installeret en ladeboks hjemme", "https://fdm.dk/guides/elbil/saadan-faar-du-installeret-ladeboks-til-elbil-hjemme"),
 "selectra_lb": ("Selectra.dk: ladeboks pris 2026 (kommerciel kilde, 27/11 2026)", "https://selectra.dk/ladeboks/pris"),
 "ff_leje": ("Forbrugerfavorit.dk: ladeboks købe eller leje? (kommerciel kilde, 2/11 2026)", "https://forbrugerfavorit.dk/ladeboks-koeb-eller-leje/"),
 "nrgi_lb": ("NRGi: ladeboks til din elbil (læst 15/12 2026)", "https://nrgi.dk/privat/ladeboks/"),
 "bolig_lade": ("Bolig og Byggeri / Sikkerhedsstyrelsen via Elsikkerhed.dk: ladestandere i boliger", "https://elsikkerhed.dk/ladestandere-i-boliger/"),
}

T = {}

T["/opladning-af-elbil/"] = {
  "svc": "ladeboks", "crumb": "Opladning af elbil", "updated": UPD, "hub": True,
  "eyebrow": "Sektion · Opladning af elbil", "og_sub": "Guide · Opladning af elbil",
  "kw": "opladning af elbil (autocomplete-hub 15/12 2026) + ladeboks (DataForSEO 6.600/md. 31/10 2026)",
  "title": "Opladning af elbil: ladeboks, priser og beregnere",
  "desc": "Find en ladeløsning til elbilen: sammenlign ladebokse, leje eller køb, installation, elafgift og beregn pris pr. km mod benzin og diesel.",
  "h1": "Opladning af elbil: find den rigtige ladeløsning",
  "intro": "De fleste elbiler lader billigst hjemme. Her samler vi priser på ladebokse og abonnementer, forskellen på leje og køb, det du skal være opmærksom på ved installation, og to beregnere: én til at afdække dit behov, og én til pris pr. kørt kilometer med el, benzin og diesel.",
  "sections": [
   ("Hvad dækker sektionen?", [
     ("ul", [("<strong><a href=\"/ladeboks/\">Ladeboks</a>:</strong> overblik over boks, abonnement og uden abonnement.", []),
             ("<strong><a href=\"/ladeboks/pris/\">Ladeboks pris</a>:</strong> prissammenligning af spillere på det danske marked med kilder og dato.", []),
             ("<strong><a href=\"/ladeboks/leje-eller-koeb/\">Leje eller køb</a>:</strong> hvornår leje er billigst, og hvornår køb vinder.", []),
             ("<strong><a href=\"/ladeboks/installation/\">Installation</a>:</strong> autoriseret elinstallatør, lastbalancering, elafgift og refusion.", []),
             ("<strong><a href=\"/opladning-af-elbil/beregner/\">Behovsberegner</a>:</strong> afdæk behov og pejling mod løsningstype.", []),
             ("<strong><a href=\"/opladning-af-elbil/elbil-vs-benzin/\">Elbil vs. benzin/diesel</a>:</strong> pris pr. km med dine egne tal.", [])]),
   ]),
   ("Hjemme eller på farten?", [
     ("p", "FDM skriver, at det som udgangspunkt er dyrere at lade på offentlige ladestandere end hjemme med ladeboks. Offentlige lynladepriser uden abonnement lå ifølge FDM den 7. december 2026 bl.a. på op til 5,99 kr. pr. kWh hos Norlys og 5,29 kr. pr. kWh hos OK, mens Tesla lå på 3,60 kr. pr. kWh for andre mærker end Tesla.", ["fdm_guide", "fdm_pubpris"]),
     ("p", "En typisk elbil bruger ifølge FDM omkring 20 kWh pr. 100 km (ca. 5 km pr. kWh) som tommelfingerregel. OK bruger samme 5 km pr. kWh i sin ladeberegner.", ["fdm_hjem", "ok_lbpris", "fdm_guide"]),
   ]),
   ("Pris på ladeboks i korte træk", [
     ("p", "FDM angiver typisk 7.000-10.000 kr. for en købt boks med standardinstallation. Energisparer.dk angiver ca. 5.000-12.000 kr. for boks plus standardinstallation. OK sælger Domo-boks med standardinstallation fra 4.995 kr. med OK-elaftale (eller 6.995 kr. uden) og leje fra 0 kr. i oprettelse med OK-elaftale; priserne gælder t.o.m. 2. februar 2027.", ["fdm_guide", "es_lbp", "ok_lbpris"]),
     ("p", "Se den fulde sammenligning på <a href=\"/ladeboks/pris/\">ladeboks pris</a>, eller <a href=\"/ladeboks/tilbud/\">få et uforpligtende tilbud</a> formidlet til én installatør.", []),
   ]),
   ("Elafgift og refusion i 2026 og 2027", [
     ("p", "Elafgiften er midlertidigt 0,8 øre pr. kWh ekskl. moms i 2026 og 2027 for almindeligt forbrug. Uden lempelsen ville den være 72,7 øre pr. kWh (2026-priser). Derfor er afgiftsrefusion på hjemmeopladning næsten uden værdi i de to år. Efter gældende lov stiger afgiften igen fra 2028.", ["elafgift", "elafgift_lov", "es_lb"]),
   ]),
  ],
  "faq": [
   ("Hvad koster det at oplade en elbil hjemme?", "Det afhænger af din elpris og bilens forbrug. FDM bruger ca. 20 kWh pr. 100 km som tommelfingerregel. Regn selv i <a href=\"/opladning-af-elbil/elbil-vs-benzin/\">km-beregneren</a>, og se timepriser på <a href=\"/elpris/\">elprissiden</a>.", ["fdm_hjem"]),
   ("Skal jeg have en ladeboks?", "Sikkerhedsstyrelsen fraråder daglig opladning fra en almindelig stikkontakt og anbefaler en vægmonteret ladeboks på den faste installation, sat op af en autoriseret elinstallatør.", ["sik_ev"]),
   ("Kan Energitjekket formidle et tilbud på ladeboks?", "Ja. Du kan sende en forespørgsel via <a href=\"/ladeboks/tilbud/\">tilbud på ladeboks</a>. Vi er en formidlingstjeneste og ikke selv installatør.", []),
  ],
}

T["/ladeboks/"] = {
  "svc": "ladeboks", "crumb": "Ladeboks", "updated": UPD,
  "eyebrow": "Guide · Ladeboks til elbil", "og_sub": "Guide · Ladeboks til elbil",
  "kw": "ladeboks (6.600/md.) + ladeboks uden abonnement (2.900/md.), DataForSEO 31/10 2026",
  "title": "Ladeboks til elbil: pris, installation og uden abonnement",
  "desc": "Hvad koster en ladeboks inkl. installation? Se priser, leje eller køb, uden abonnement, elafgift i 2026 og smart opladning. Få tilbud via Energitjekket.",
  "h1": "Ladeboks – sammenlign priser og få den installeret",
  "intro": "En ladeboks er en fast installeret lader til elbilen på husmuren eller i carporten. Den skal sættes op af en autoriseret elinstallatør, og den store beslutning er, om du vil eje boksen uden abonnement, eje med serviceaftale eller leje hos en ladeoperatør. Her er priserne, forskellen på løsningerne, og hvorfor ladetidspunktet betyder mere end refusionen i 2026.",
  "sections": [
   ("Hvad koster en ladeboks inkl. installation?", [
     ("table", ["Kilde", "Pris"],
      [["FDM (købt boks, standardinstallation, juni 2025)", "typisk 7.000-10.000 kr."],
       ["Energisparer.dk (boks + standardinstallation)", "ca. 5.000-12.000 kr."],
       ["OK Domo, eje med OK-elaftale (t.o.m. 2/2 2027)", "4.995 kr. + 49 kr./md. service"],
       ["FDM Ladeløsning med elaftale (kræver FDM-medlemskab)", "8.999 kr. + 49 kr./md. service"],
       ["FDM Ladeløsning uden elaftale", "10.999 kr. + 49 kr./md. service"]],
      ["fdm_guide", "es_lbp", "ok_lbpris", "fdm_ll"]),
     ("p", "Selve boksen koster ifølge Energisparer.dk ca. 3.000-8.000 kr., og installationen typisk 2.000-5.000 kr. Lang føringsvej, gravearbejde eller ny eltavle trækker prisen op.", ["es_lbp"]),
     ("p", "Se den fulde markedssammenligning på <a href=\"/ladeboks/pris/\">ladeboks pris</a> og beslutningen mellem leje og køb på <a href=\"/ladeboks/leje-eller-koeb/\">leje eller køb</a>.", []),
   ]),
   ("Ladeboks med eller uden abonnement", [
     ("table", ["Løsning", "Opstart", "Løbende"],
      [["Købt boks uden serviceaftale", "typisk 7.000-10.000 kr.", "kun strømmen via dit eget elselskab"],
       ["Købt eller lejet boks med serviceaftale", "fra ca. 1.000 kr. ved leje (FDM)", "FDM: typisk 70-200 kr. om måneden"],
       ["Abonnement hos ladeoperatør", "0-7.500 kr.", "fx 799 kr. om måneden, ofte inkl. offentlig opladning"]],
      ["fdm_guide"]),
     ("p", "Lejer du boksen, er du bundet til ladeoperatøren og skal typisk betale for nedtagning, hvis du skifter. Ejer du en boks, der er godkendt til refusion, kan du frit skifte operatør.", ["fdm_guide"]),
     ("p", "I 2026 og 2027 er elafgiften kun 0,8 øre pr. kWh uden moms, og Energisparer.dk regner refusionen til højst ca. 14 kr. om året for en bil, der kører 15.000 km. En <strong>ladeboks uden abonnement</strong> er derfor ofte den billigste løsning, så længe den lave afgift gælder – medmindre du har brug for service, app eller meget offentlig opladning.", ["elafgift", "es_lb"]),
   ]),
   ("Hvilke ladebokse og operatører findes?", [
     ("p", "Ladebokse fra fx Zaptec, Easee, Wallbox og Webasto bruger Type 2-stik, som passer til stort set alle elbiler solgt i EU. Clever, OK, Norlys og NRGi er ladeoperatører eller energiselskaber, der tilbyder abonnement, leje eller køb. FDM Ladeløsning leveres via Spirii med en Zaptec Go.", ["es_lb", "fdm_ll", "nrgi_lb"]),
     ("ul", [("<strong>11 kW</strong> er standard i et 3-faset hus. 22 kW kræver særlig installation, og mange biler kan kun tage 11 kW.", ["es_lb"]),
             ("<strong>Lastbalancering</strong> skruer ned for ladningen, når huset bruger meget strøm.", ["es_lb", "elsik_lade"]),
             ("<strong>Fast kabel eller udtag:</strong> fast kabel er nemmest i hverdagen; et udtag er mere fleksibelt, hvis du skifter bil.", ["es_lb"])]),
     ("p", "Sikkerhedsstyrelsen fraråder daglig opladning fra en almindelig stikkontakt. Boksen skal have egen strømkreds med særskilt fejlstrømsafbryder, medmindre der er en godkendt indbygget. Arbejdet skal udføres af en autoriseret elinstallatør.", ["sik_ev", "elsik_lade", "sik_aut"]),
   ]),
   ("Kan ladeboksen styres efter elprisen?", [
     ("p", "Ja, de fleste ladebokse med app kan lægge opladningen i døgnets billigste timer. Det kræver en elaftale med timepris.", ["es_lb"]),
     ("table", ["Ladevane, 2.700 kWh om året (DK1)", "Pris pr. kWh", "Pr. år"],
      [["Kl. 17-21, når du kommer hjem", "ca. 2,18 kr.", "ca. 5.900 kr."],
       ["Kl. 0-6, om natten", "ca. 1,25 kr.", "ca. 3.400 kr."],
       ["Dagens 6 billigste timer (smart styring)", "ca. 0,88 kr.", "ca. 2.400 kr."]], ["es_lb"]),
     ("p", "Tallene er Energisparer.dk's beregning med spotpriser fra oktober 2025 til september 2026 for en bil, der kører 15.000 km om året. Se timepriserne for i dag på <a href=\"/elpris/\">elprisen</a>.", ["es_lb"]),
   ]),
   ("Ladeboks og solceller", [
     ("p", "En elbil, der lader i dagtimerne, øger den andel af solstrømmen, du selv bruger. Nogle ladebokse kan prioritere egen solstrøm.", ["se_sol", "es_sol", "es_lb"]),
     ("p", "Se guiden <a href=\"/solceller/kan-det-betale-sig/\">kan solceller betale sig?</a> eller <a href=\"/solceller/tilbud/\">få tilbud på solceller</a> og sæt kryds ved, at du har eller får elbil.", []),
   ]),
   ("Få et tilbud på ladeboks", [
     ("p", "Energitjekket er en formidlingstjeneste og ikke selv installatør. Når du udfylder formularen på <a href=\"/ladeboks/tilbud/\">tilbud på ladeboks</a>, sender vi din forespørgsel til én udvalgt installatør i dit område. Du får installatørens navn og CVR på e-mail.", ["sik_aut"]),
   ]),
  ],
  "faq": [
   ("Hvad koster en ladeboks inkl. installation?", "FDM angiver typisk 7.000-10.000 kr. Energisparer.dk ca. 5.000-12.000 kr. OK har pakkepriser fra 4.995 kr. med elaftale (t.o.m. 2/2 2027).", ["fdm_guide", "es_lbp", "ok_lbpris"]),
   ("Kan man få en ladeboks uden abonnement?", "Ja. Du kan købe en boks og betale strømmen via dit elselskab. I 2026-2027 er afgiftsrefusionen kun få kroner værd om året.", ["fdm_guide", "es_lb"]),
   ("Er der håndværkerfradrag for en ladeboks?", "Nej. Ladestandere står ikke på Skattestyrelsens liste over arbejde, der giver håndværkerfradrag.", ["hvfradrag", "mm_lade"]),
   ("Må jeg selv sætte en ladeboks op?", "Nej. En fast ladeboks skal installeres af en autoriseret elinstallatør.", ["es_lb", "sik_ev"]),
  ],
}

T["/ladeboks/pris/"] = {
  "svc": "ladeboks", "crumb": "Ladeboks pris", "updated": UPD,
  "kw": "ladeboks pris / ladeboks prissammenligning / ladestander pris",
  "title": "Ladeboks pris 2026: sammenlign OK, Clever, FDM og NRGi",
  "desc": "Sammenlign pris på ladeboks med installation: OK, Clever, FDM/Spirii og NRGi. Se opstart, månedlig service og offentlig ladepris med kilder.",
  "h1": "Ladeboks pris 2026: sammenlign spillere på markedet",
  "intro": "Prisen på en ladeboks er tre beløb: boksen, installationen og den løbende service eller leje – plus strømmen. Her er listepriser fra udbydere og uafhængige guides, alle med kilde og dato. Tallene er ikke tilbud, og en udvidet installation kan koste ekstra.",
  "sections": [
   ("Køb af ladeboks med standardinstallation", [
     ("table", ["Udbyder / kilde", "Opstart (inkl. std. installation)", "Pr. md.", "Bemærkning"],
      [["OK Domo, eje med OK-elaftale", "4.995 kr.", "49 kr. service", "Priser t.o.m. 2/2 2027"],
       ["OK Domo, eje uden OK-elaftale", "6.995 kr.", "69 kr. service", "Priser t.o.m. 2/2 2027"],
       ["FDM Ladeløsning med elaftale", "8.999 kr.", "49 kr. service", "Kræver FDM-medlemskab; Spirii/Zaptec Go"],
       ["FDM Ladeløsning uden elaftale", "10.999 kr.", "49 kr. service", "Kræver FDM-medlemskab"],
       ["NRGi (Zaptec Go), køb", "fra 3.995 kr.", "Flex fra 29 kr./md.", "Ifølge NRGis egen side, læst 15/12 2026"],
       ["Clever Box med Clever Power (via Selectra)", "8.999 kr.", "49 kr.", "Selectra 27/11 2026; uden Power: 9.999 kr."],
       ["FDM guide, typisk købt boks", "7.000-10.000 kr.", "70-200 kr. hvis service", "FDM 15/6 2025"],
       ["Energisparer.dk, boks + installation", "ca. 5.000-12.000 kr.", "–", "Kommerciel kilde"]],
      ["ok_lbpris", "fdm_ll", "nrgi_lb", "selectra_lb", "fdm_guide", "es_lbp"]),
     ("note", "Energitjekket har ikke partnerskab med nogen af udbyderne. Clever-priserne er gengivet fra Selectra (kommerciel kilde, 27/11 2026), fordi Clevers egne produktsider kan ændre sig. Tjek altid den aktuelle pris hos udbyderen, før du bestiller.", ["selectra_lb"]),
   ]),
   ("Leje af ladeboks", [
     ("table", ["Udbyder / kilde", "Opstart", "Pr. md.", "Bemærkning"],
      [["OK Domo, leje med OK-elaftale", "0 kr.", "169 kr.", "T.o.m. 2/2 2027; 6 mdr. binding"],
       ["OK Domo, leje uden OK-elaftale", "2.000 kr.", "219 kr.", "T.o.m. 2/2 2027"],
       ["NRGi, leje", "fra 1 kr.", "indgår i Flex-abonnement", "NRGi, læst 15/12 2026"],
       ["Clever You med Clever Power (via Forbrugerfavorit)", "2.999 kr.", "240 kr.", "Uden Power: 7.499 kr. + 349 kr./md.; okt. 2026"],
       ["FDM guide, leje generelt", "fra ca. 1.000 kr.", "højere end ved køb", "Du er bundet til operatøren"]],
      ["ok_lbpris", "nrgi_lb", "ff_leje", "fdm_guide"]),
     ("p", "Selectra regner, at OK-køb bliver billigere end OK-leje efter ca. 42 måneder, når man ser på faste udgifter uden strøm (4.995 kr. + 49 kr./md. mod 0 kr. + 169 kr./md. med OK-elaftale).", ["selectra_lb", "ok_lbpris"]),
   ]),
   ("Hvad koster strømmen – hjemme og ude?", [
     ("p", "Strømmen betales via din elaftale, uanset om du lejer eller køber boksen hos OK. Offentlig lynladning uden abonnement kostede ifølge FDM den 7. december 2026 bl.a. op til 5,99 kr./kWh hos Norlys, 5,29 kr./kWh hos OK og 3,60 kr./kWh hos Tesla (ikke-Tesla-biler).", ["ok_lbpris", "fdm_pubpris"]),
     ("p", "Energisparer.dk's eksempel for DK1 med 2.700 kWh om året: ca. 2,18 kr./kWh i spidstimen kl. 17-21, ca. 1,25 kr. om natten og ca. 0,88 kr. i dagens seks billigste timer (oktober 2025–september 2026).", ["es_lb"]),
     ("p", "Se aktuelle timepriser på <a href=\"/elpris/\">elprisen i dag</a>, eller regn pris pr. km i <a href=\"/opladning-af-elbil/elbil-vs-benzin/\">elbil vs. benzin-beregneren</a>.", []),
   ]),
   ("Hvad er ikke med i pakkeprisen?", [
     ("ul", [("Udvidet installation: ekstra kabel, gravning eller ny tavle – pris efter tilbud hos den enkelte udbyder.", ["ok_lbpris", "es_lbp"]),
             ("Elaftalens eget abonnement, hvis du flytter elaftalen for at få den lave pakkepris.", ["ok_lbpris", "selectra_lb"]),
             ("Offentlig opladning, medmindre den indgår i et all-inclusive-abonnement.", ["fdm_guide"]),
             ("Nedtagning ved skift, hvis du lejer boksen.", ["fdm_guide"])]),
   ]),
  ],
  "faq": [
   ("Hvad er den billigste ladeboks lige nu?", "Det afhænger af binding, elaftale og om du lejer eller køber. OK's købspakke med elaftale starter på 4.995 kr. + 49 kr./md. (t.o.m. 2/2 2027). NRGi oplyser køb fra 3.995 kr. Sammenlign totalen over flere år, ikke kun opstarten.", ["ok_lbpris", "nrgi_lb"]),
   ("Hvad koster offentlig opladning?", "FDM's oversigt uden abonnement den 7. december 2026 viser bl.a. op til 5,99 kr./kWh hos Norlys og 3,60 kr./kWh hos Tesla for andre mærker. Priserne ændrer sig.", ["fdm_pubpris"]),
   ("Er Energitjekket partner med OK eller Clever?", "Nej. Vi gengiver offentlige listepriser med kilde og dato og formidler forespørgsler til én installatør, når du beder om tilbud.", []),
  ],
}

T["/ladeboks/leje-eller-koeb/"] = {
  "svc": "ladeboks", "crumb": "Leje eller køb", "updated": UPD,
  "kw": "ladeboks leje / ladeboks køb / ladeboks leje eller eje",
  "title": "Ladeboks: leje eller køb? Se hvornår hvad kan betale sig",
  "desc": "Skal du leje eller købe ladeboks? Se OK-, Clever- og FDM-tal, bindingsperiode, nedtagning og hvornår køb indhenter leje.",
  "h1": "Ladeboks: leje eller køb?",
  "intro": "Leje giver lav opstart og højere månedspris. Køb er det omvendte. Her er forskellen, hvad du bliver bundet til, og et regneeksempel med OK's egne listepriser.",
  "sections": [
   ("Forskellen på leje og køb", [
     ("table", ["", "Leje", "Køb"],
      [["Opstart", "Lav (ofte 0-3.000 kr.)", "Højere (typisk 5.000-11.000 kr. inkl. installation)"],
       ["Pr. måned", "Højere", "Lavere service eller ingen"],
       ["Ejerskab", "Operatøren ejer boksen", "Du ejer boksen"],
       ["Skift af operatør", "Kræver typisk nedtagning", "Muligt, hvis boksen er godkendt til ny operatør"]],
      ["fdm_guide", "ok_lbpris"]),
     ("p", "FDM skriver, at leje kan starte fra ca. 1.000 kr., mens køb med standardinstallation typisk koster 7.000-10.000 kr. Ved leje er du låst til ladeoperatøren og skal betale nedtagningsgebyr, hvis du skifter.", ["fdm_guide"]),
   ]),
   ("Regneeksempel: OK leje vs. køb", [
     ("table", ["OK Domo med OK-elaftale", "Opstart", "Pr. md.", "Efter 42 mdr. (faste udgifter)", "Efter 60 mdr."],
      [["Leje", "0 kr.", "169 kr.", "7.098 kr.", "10.140 kr."],
       ["Køb", "4.995 kr.", "49 kr.", "7.053 kr.", "7.935 kr."]], ["ok_lbpris", "selectra_lb"]),
     ("note", "42- og 60-måneders summerne er vores egen udregning af OK's listepriser (opstart + månedspris × antal måneder), uden strøm og uden elaftalens eget abonnement. Selectra angiver samme crossover på ca. 42 måneder. Priserne gælder t.o.m. 2. februar 2027 ifølge OK.", ["ok_lbpris", "selectra_lb"]),
   ]),
   ("Hvornår giver leje mening?", [
     ("ul", [("Du forventer at flytte inden for få år.", ["selectra_lb"]),
             ("Du vil holde opstarten tæt på 0 kr.", ["ok_lbpris"]),
             ("Du vil have service og support inkluderet i månedsprisen.", ["fdm_guide"])]),
     ("p", "Lejer du, skal du regne nedtagning og eventuel ny oprettelse med, hvis du senere vil skifte. FDM understreger, at du ikke frit kan skifte operatør, så længe du lejer boksen.", ["fdm_guide"]),
   ]),
   ("Hvornår giver køb mening?", [
     ("ul", [("Du bliver boende flere år – hos OK vinder køb typisk efter ca. 3,5 år på de faste udgifter.", ["selectra_lb"]),
             ("Du vil kunne skifte ladeoperatør eller køre uden serviceaftale, mens elafgiften er lav i 2026-2027.", ["fdm_guide", "elafgift"]),
             ("Du vil kombinere boksen med egen timeprisaftale uden at være bundet til operatørens elaftale.", ["fdm_guide"])]),
   ]),
  ],
  "faq": [
   ("Er det billigere at leje en ladeboks?", "De første år ofte ja, over længere tid ofte nej. Med OK's priser med elaftale indhenter køb leje efter ca. 42 måneder på de faste udgifter.", ["ok_lbpris", "selectra_lb"]),
   ("Kan jeg skifte selskab, hvis jeg lejer?", "Som regel nej uden at få boksen taget ned. FDM skriver, at du er låst til den operatør, du lejer af.", ["fdm_guide"]),
   ("Hvad med Clever You vs. Clever Box?", "Ifølge Forbrugerfavorit (oktober 2026) koster Clever You-leje 2.999 kr. + 240 kr./md. med Clever Power, mens Clever Box-køb koster 8.999 kr. + 49 kr./md. Tjek Clevers egne sider for aktuelle tal.", ["ff_leje"]),
  ],
}

T["/ladeboks/installation/"] = {
  "svc": "ladeboks", "crumb": "Installation", "updated": UPD,
  "kw": "installation af ladeboks / installation af ladestander / elafgift elbil",
  "title": "Installation af ladeboks: krav, elafgift og det du skal tjekke",
  "desc": "Det skal du være opmærksom på ved installation af ladeboks: autoriseret elinstallatør, lastbalancering, elafgift/refusion, fradrag og boligformer.",
  "h1": "Installation af ladeboks: det skal du være opmærksom på",
  "intro": "En ladeboks er en del af husets faste elinstallation. Det betyder regler for, hvem der må sætte den op, hvordan tavlen skal se ud, og hvad du kan få i afgiftsrefusion. Her er punkterne, før du skriver under på et tilbud.",
  "sections": [
   ("Autoriseret elinstallatør – ikke gør-det-selv", [
     ("p", "Sikkerhedsstyrelsen fraråder daglig opladning fra en almindelig stikkontakt og anbefaler en vægmonteret ladeboks sluttet direkte til den faste installation. Arbejdet skal udføres af en autoriseret elinstallatør. Du kan slå virksomheden op i Sikkerhedsstyrelsens autorisationsregister.", ["sik_ev", "sik_aut"]),
     ("p", "Ladeboksen skal have sin egen strømkreds med særskilt fejlstrømsafbryder, medmindre boksen har en godkendt indbygget beskyttelse.", ["elsik_lade", "sik_ev"]),
   ]),
   ("Standardinstallation vs. udvidet installation", [
     ("p", "FDM Ladeløsnings standardinstallation omfatter bl.a. op til 15 meter kabel fra eltavlen, 6 mm² installationskabel og kombirelæ med fejlstrømsafbryder. Gruppetavlen skal sidde i stueplan, og boksen skal have 4G eller stærkt wifi.", ["fdm_ll"]),
     ("p", "OK skriver, at der kan komme ekstraomkostninger ved udvidet installation, når kravene til standardinstallationen ikke er opfyldt – fx længere kabelvej eller forhold i tavlen. Prisen aftales i tilbuddet.", ["ok_lbpris"]),
     ("p", "Energisparer.dk angiver typisk 2.000-5.000 kr. for installation, 1.000-4.000 kr. ekstra ved lang føringsvej eller gravearbejde, og 1.500-5.000 kr. for opgradering af tavlen.", ["es_lbp"]),
   ]),
   ("Lastbalancering og sikringer", [
     ("p", "Lastbalancering skruer ned for ladningen, når resten af huset bruger meget strøm, så hovedsikringen ikke springer. Det er særligt relevant i ældre installationer eller, hvis du samtidig har varmepumpe og elbil.", ["es_lb", "elsik_lade"]),
   ]),
   ("Elafgift og refusion af elafgift", [
     ("p", "I 2026 og 2027 er elafgiften 0,8 øre pr. kWh ekskl. moms. Uden den midlertidige lempelse ville den være 72,7 øre pr. kWh (2026-priser). Energisparer.dk regner refusionen til højst ca. 14 kr. om året for 15.000 km. FDM Ladeløsning skriver også, at afgiftsrefusionen midlertidigt er sat i bero i 2026 og 2027.", ["elafgift", "es_lb", "fdm_ll"]),
     ("p", "Efter gældende lov stiger elafgiften igen fra 2028. En boks, der kan måle ladestrømmen separat, gør det lettere at søge refusion igen, når afgiften stiger.", ["elafgift_lov", "es_lb"]),
     ("p", "Har du solceller, elvarme eller anden afgiftsnedsættelse, kan du ifølge FDM typisk ikke få afgiftsrefusion på ladeboksen – så giver en boks uden serviceaftale ofte mere mening.", ["fdm_guide"]),
   ]),
   ("Intet håndværkerfradrag for ladestanderen", [
     ("p", "Installationen af en ladeboks giver ikke håndværkerfradrag. Ladestandere står ikke på Skattestyrelsens liste over grøn istandsættelse. Sætter elektrikeren samtidig solceller op, kan den del af lønnen give fradrag, hvis den står for sig på fakturaen.", ["hvfradrag", "mm_lade", "hvbeting"]),
   ]),
   ("Lejebolig, andels- og ejerforening", [
     ("p", "I lejebolig og i andels- eller ejerforening kræver opsætning af en fast ladeboks som udgangspunkt accept fra udlejer eller forening, fordi installationen ændrer den fælles eller udlejede ejendom. Reglerne og praksis varierer. Få skriftlig accept, før elektrikeren bestilles, og afklar hvem der ejer boksen ved fraflytning.", ["fdm_install", "sik_ev"]),
     ("note", "Vi har ikke fundet én landsdækkende paragraf, der dækker alle boligformer. Brug FDM's installationsguide og tal med administrator eller udlejer i din konkrete sag.", ["fdm_install"]),
   ]),
  ],
  "faq": [
   ("Må jeg selv montere ladeboksen?", "Nej. Det skal være en autoriseret elinstallatør.", ["sik_ev", "sik_aut"]),
   ("Kan jeg få refusion af elafgift i 2026?", "Elafgiften er kun 0,8 øre pr. kWh i 2026-2027, så refusionen er næsten uden værdi. FDM Ladeløsning skriver, at refusionen midlertidigt er sat i bero.", ["elafgift", "fdm_ll"]),
   ("Giver installationen håndværkerfradrag?", "Nej for selve ladestanderen.", ["hvfradrag", "mm_lade"]),
  ],
}

T["/opladning-af-elbil/beregner/"] = {
  "svc": "ladeboks", "crumb": "Behovsberegner", "updated": UPD, "calc": "behov",
  "kw": "hvilken ladeboks skal jeg vælge / ladeløsning beregner",
  "title": "Beregner: find ladeløsning til din elbil",
  "desc": "Afdæk dit ladebehov og få en pejling mod køb, leje eller abonnement. Ret tallene selv. Alle antagelser har en kilde. Intet gemmes.",
  "h1": "Beregner: hvilken ladeløsning passer til dig?",
  "intro": "Svar på kørsel, hvor ofte du lader hjemme, og om du bliver boende. Beregneren pejler dig mod køb uden abonnement, køb/leje med service eller et abonnement med offentlig opladning. Det er vejledning ud fra offentlige kilder – ikke et tilbud.",
  "sections": [
   ("Sådan regner beregneren", [
     ("ul", [("<strong>Årligt forbrug i kWh</strong> = (km pr. år × kWh pr. 100 km) ÷ 100. Standard: 20 kWh/100 km (FDM/OK-tommelfingerregel).", ["fdm_hjem", "ok_lbpris", "fdm_guide"]),
             ("<strong>Hjemmeandel</strong> afgør, om offentlig opladning fylder meget i budgettet. FDM: offentlig ladning er typisk dyrere end hjemme.", ["fdm_guide", "fdm_pubpris"]),
             ("<strong>Elafgift 2026-2027:</strong> 0,8 øre/kWh, så serviceaftale skal kunne betale sig på service og app – ikke på refusion.", ["elafgift", "es_lb"]),
             ("<strong>Leje vs. køb:</strong> pejling ud fra OK's crossover ca. 42 måneder på faste udgifter.", ["selectra_lb", "ok_lbpris"])]),
     ("p", "Du kan også bruge <a href=\"https://fdm.dk/beregnere/ladeloesning\" rel=\"noopener nofollow\" target=\"_blank\">FDM's egen ladeløsningsberegner</a> som uafhængigt tjek.", ["fdm_guide"]),
   ]),
   ("Hvad pejlingen betyder", [
     ("ul", [("<strong>Køb uden abonnement:</strong> mest relevant ved høj hjemmeandel, lavt behov for offentlig ladning og den lave elafgift i 2026-2027.", ["fdm_guide", "es_lb"]),
             ("<strong>Køb eller leje med service:</strong> hvis du vil have support, app og mulighed for refusion igen fra 2028.", ["fdm_guide", "elafgift_lov"]),
             ("<strong>Abonnement med offentlig opladning:</strong> hvis du ofte lader på farten. FDM nævner eksempler omkring 799 kr./md. med opstart 0-7.500 kr.", ["fdm_guide"])]),
   ]),
  ],
  "faq": [
   ("Gemmer I mine tal?", "Nej. Beregneren kører i din browser. Intet sendes, før du selv udfylder en tilbudsformular.", []),
   ("Er pejlingen et tilbud?", "Nej. Den er vejledende. Få et konkret tilbud via <a href=\"/ladeboks/tilbud/\">tilbud på ladeboks</a>.", []),
  ],
}

T["/opladning-af-elbil/elbil-vs-benzin/"] = {
  "svc": "ladeboks", "crumb": "Elbil vs. benzin", "updated": UPD, "calc": "km",
  "kw": "elbil vs diesel bil beregner / elbil vs benzin driftsøkonomi / pris pr km elbil",
  "title": "Elbil vs. benzin og diesel: beregn pris pr. km",
  "desc": "Beregn pris pr. kørt km for elbil med hjemmeopladning kontra benzin og diesel. Ret forbrug og priser selv. Kilder ved standardværdierne.",
  "h1": "Elbil vs. benzin og diesel: pris pr. km",
  "intro": "Driftsprisen pr. kilometer afhænger af bilens forbrug og energiprisen. Elpris-standarden er dagsgennemsnittet af den anslåede samlede elpris (inkl. nettarif, afgift og moms) fra vores <a href=\"/elpris/\">elprisside</a>, skrevet ind ved hvert build. Ret tallene, så de matcher din bil og din aftale.",
  "sections": [
   ("Sådan regner beregneren", [
     ("ul", [("<strong>El:</strong> kr. pr. km = (kWh pr. 100 km ÷ 100) × kr. pr. kWh. Standardforbrug 20 kWh/100 km.", ["fdm_hjem", "ok_lbpris"]),
             ("<strong>Benzin/diesel:</strong> kr. pr. km = literpris ÷ km pr. liter.", []),
             ("<strong>Årlig energiudgift</strong> = kr. pr. km × km pr. år.", [])]),
     ("p", "FDM viste den 7. december 2026, at rækkevidden for 100 kr. afhænger kraftigt af, om elbilen lader hjemme i billige timer eller kun lynlader. Samlet bilbudget er stadig ofte billigere på el ifølge FDM's 2026-driftsøkonomi – men energiprisen alene kan svinge.", ["fdm_100kr", "fdm_drift26"]),
     ("note", "Beregneren medregner kun energi til kørsel. Forsikring, værditab, ejerafgift og service er ikke med. FDM's fulde km-pris for bilhold er højere, fordi de poster er med.", ["fdm_drift26"]),
   ]),
   ("Standardværdier og kilder", [
     ("table", ["Felt", "Standard", "Kilde"],
      [["Elbil forbrug", "20 kWh / 100 km", "FDM-tommelfingerregel; OK bruger 5 km/kWh"],
       ["Elpris hjemme", "dagsgennemsnit DK1 fra /elpris/", "Anslået samlet pris (spot + nettarif + Energinet + elafgift + moms), skrevet ind ved build fra elpris_data.json"],
       ["Km pr. år", "15.000", "Samme niveau som Energisparer.dk's ladeeksempel"],
       ["Benzin km/l og diesel km/l", "udfyld selv", "Afhænger af bilen – intet landsgennemsnit påtvunget"],
       ["Benzin- og dieselpris", "udfyld selv", "Ret til din tankstationspris; FDM opdaterer løbende"]],
      ["fdm_hjem", "ok_lbpris", "es_lb", "fdm_100kr", "eds_dap", "eds_tarif", "elafgift_skat"]),
     ("p", "Elpris-standarden opdateres, når siden bygges om med nye data (den daglige elpris-rutine kører <code>build.py</code>). Du kan skifte mellem Vestdanmark (DK1) og Østdanmark (DK2) og vælge natgennemsnit kl. 0–6. Se timepriserne på <a href=\"/elpris/\">elprissiden</a>, og find ladeboks på <a href=\"/ladeboks/pris/\">prissiden</a>.", ["eds_dap"]),
   ]),
  ],
  "faq": [
   ("Hvor meget strøm bruger en elbil?", "FDM bruger ca. 20 kWh pr. 100 km som tommelfingerregel. Det faktiske forbrug afhænger af bil, fart og temperatur.", ["fdm_hjem"]),
   ("Er el altid billigst pr. km?", "Ikke nødvendigvis i de dyreste lynlade-timer. FDM viste 7. december 2026, at brændstof kunne matche eller slå dyr lynladning målt på km for 100 kr., mens billig hjemmeladning stadig gav flere km.", ["fdm_100kr"]),
  ],
}

T["/ladeboks/tilbud/"] = {
  "svc": "ladeboks", "crumb": "Tilbud", "updated": UPD, "checklist": True,
  "kw": "tilbud ladeboks / installation af ladeboks tilbud",
  "title": "Tilbud på ladeboks: uforpligtende forespørgsel",
  "desc": "Få et uforpligtende tilbud på ladeboks med installation. Vi sender din forespørgsel til én installatør i dit område. Gratis at spørge.",
  "h1": "Få tilbud på ladeboks til elbilen",
  "intro": "Fortæl kort om din bolig og dit behov. Vi sender din forespørgsel til én udvalgt installatør, der dækker dit område. Du får installatørens navn og CVR på e-mail, så snart forespørgslen er sendt. Det er gratis og uforpligtende.",
  "sections": [
   ("Det skal et godt tilbud på ladeboks indeholde", [
     ("ul", [("Type boks (effekt, fast kabel eller udtag) og om lastbalancering indgår.", ["es_lb"]),
             ("Hvad standardinstallationen dækker: kabellængde, tavlearbejde og fejlstrømsafbryder.", ["fdm_ll", "ok_lbpris"]),
             ("Pris på udvidet installation, hvis tavlen eller kabelvejen kræver mere.", ["es_lbp", "ok_lbpris"]),
             ("Om du køber eller lejer, bindingsperiode og pris for nedtagning.", ["fdm_guide"]),
             ("Om serviceaftale og eventuel elaftale er valgfri.", ["fdm_guide", "ok_lbpris"])]),
   ]),
   ("Vigtigt at vide", [
     ("p", "Energitjekket er en formidlingstjeneste og installerer ikke selv. Installationen skal udføres af en autoriseret elinstallatør. Der er ikke håndværkerfradrag for ladestanderen.", ["sik_aut", "hvfradrag", "mm_lade"]),
   ]),
  ],
  "faq": [
   ("Hvad koster det at få et tilbud?", "Ingenting. Formularen er gratis og uforpligtende.", []),
   ("Hvor mange firmaer kontakter mig?", "Én installatør, som vi vælger ud fra din forespørgsel. Du får navn og CVR på e-mail.", []),
  ],
}

# Navigation til elbil-sektionen: (sti, kort titel, teaser, ikon)
NAV_ELBIL = [
 ("/opladning-af-elbil/", "Opladning af elbil", "Overblik, priser og beregnere.", "bolt"),
 ("/ladeboks/", "Ladeboks", "Pris, installation og uden abonnement.", "bolt"),
 ("/ladeboks/pris/", "Ladeboks pris", "Sammenlign OK, Clever, FDM og NRGi.", "coins"),
 ("/ladeboks/leje-eller-koeb/", "Leje eller køb", "Hvornår leje kan betale sig.", "scale"),
 ("/ladeboks/installation/", "Installation", "Krav, elafgift og opmærksomhedspunkter.", "shield"),
 ("/opladning-af-elbil/beregner/", "Behovsberegner", "Find typen af ladeløsning.", "calc"),
 ("/opladning-af-elbil/elbil-vs-benzin/", "Elbil vs. benzin", "Pris pr. km med dine tal.", "calc"),
 ("/ladeboks/tilbud/", "Tilbud på ladeboks", "Uforpligtende forespørgsel.", "doc"),
]

ELBIL_HUB = {
  "path": "/opladning-af-elbil/",
  "name": "Opladning af elbil",
  "name_lc": "opladning af elbil",
}
