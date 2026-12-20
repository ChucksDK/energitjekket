# -*- coding: utf-8 -*-
"""Undersider: lokale guides (regler for solceller, fjernvarme eller varmepumpe) og nationale emnesider.
Hver side har ét søgeord (kw) og dokumentation (evidence) fra Google autocomplete / PAA / relaterede søgninger 23/10 2026.
Blokke: ("p", tekst, kilder) | ("ul", [(tekst, kilder)]) | ("table", [kolonner], [rækker], kilder) | ("note"|"example", tekst, kilder)
"""
FV_AVG = "16.953"
# Forsyningstilsynet, standardhus 130 m², 18,1 MWh, inkl. moms, pr. 31/1 2026: (værk, postnr, årspris, kr/MWh)
FV_PRICES = {
 "kolding": [("TREFOR Varme, Kolding", "6000", "17.496", "811"), ("Christiansfeld Fjernvarmeselskab", "6070", "16.791", "668"), ("Vamdrup Fjernvarme", "6580", "16.066", "662")],
 "vejle":   [("Vejle Fjernvarme", "7100", "14.911", "618"), ("Jelling Varmeværk", "7300", "15.366", "590"), ("Give Fjernvarme", "7323", "20.800", "730"), ("Egtved Varmeværk", "6040", "22.010", "975")],
 "esbjerg": [("DIN Forsyning Varme", "6715", "18.249", "817"), ("Ribe Fjernvarme", "6760", "15.327", "627"), ("Bramming Fjernvarme", "6740", "16.232", "662"), ("Gørding Varmeværk", "6690", "15.323", "612"), ("Hunderup-Sejstrup Fællesvarme", "6740", "30.459", "892")],
 "odense":  [("Fjernvarme Fyn Distribution", "5000", "15.076", "710")],
 "aalborg": [("Aalborg Varme", "9000", "20.348", "956"), ("Nibe Varmeværk", "9240", "14.388", "568"), ("Kongerslev Fjernvarme", "9293", "16.428", "662"), ("Sønderholm Varmeværk", "9240", "18.276", "643")],
 "randers": [("Verdo Varme", "8920", "14.541", "703"), ("Langå Varmeværk", "8870", "18.995", "705"), ("Havndal Fjernvarme", "8970", "17.911", "579"), ("Mellerup Fjernvarme", "8930", "23.766", "913")],
 "horsens": [("Fjernvarme Horsens", "8700", "13.254", "685"), ("Brædstrup Fjernvarme", "8740", "9.855", "300"), ("Østbirk Varmeværk", "8752", "14.643", "437"), ("Hovedgård Fjernvarme", "8732", "16.446", "587")],
 # 26/10 2026: Kredsløb + de 6 mindre værker i Varmeplan Aarhus (aar_mr); Viborg: værker fra kommunens liste over 14 selskaber (vib_strat)
 "aarhus":  [("Kredsløb Fjernvarme", "8220", "16.229", "667"), ("Lystrup Fjernvarme", "8520", "18.751", "825"), ("Løgten-Skødstrup Fjernvarmeværk", "8541", "17.097", "787"), ("Malling Varmeværk", "8340", "17.297", "745"), ("Tranbjerg Varmeværk", "8310", "19.549", "921"), ("Holme-Lundshøj Fjernvarmeværk", "8270", "19.338", "913"), ("Rundhøj Fjernvarme", "8270", "17.028", "761")],
 "viborg":  [("Viborg Varme", "8800", "18.854", "791"), ("Gudenådalens Energiselskab (Bjerringbro)", "8850", "22.102", "700"), ("Stoholm Fjernvarmeværk", "7850", "16.190", "656"), ("Karup Varmeværk", "7470", "13.410", "475"), ("Løgstrup Varmeværk", "8831", "14.668", "437"), ("Ørum Varmeværk", "8830", "14.837", "625"), ("Hammershøj Fjernvarmeværk", "8830", "22.565", "1.031")],
}
FV_COMPARE_ROWS = [
 ("Luft til vand-varmepumpe med gulvvarme", "7.288 kr.", "18.463 kr."),
 ("Luft til vand-varmepumpe med radiatorer", "9.386 kr.", "20.561 kr."),
 ("Fjernvarme (landsgennemsnit)", "16.953 kr.", "20.050 kr."),
 ("Gasfyr", "18.433 kr.", "23.743 kr."),
 ("Oliefyr", "32.388 kr.", "38.153 kr."),
]
SOL_REG = {}
FV_PAGE = {}
NATIONAL = {}

SOL_REG["kolding"] = {
  "kw": "solceller kolding kommune",
  "evidence": "Autocomplete: 'solceller kolding' → 'solceller kolding kommune'; 'kolding kommune solceller'. PAA på 'solceller kolding kommune': 'Skal jeg søge byggetilladelse til solceller?'. Top-resultat er kolding.dk.",
  "intro": "Kolding Kommune lader som regel parcel-, række- og sommerhusejere sætte solceller op på taget uden tilladelse, men der er seks situationer, hvor du skal henvende dig først. Kommunen giver desuden gratis adgang til et uvildigt solcelletjek frem til september 2027.",
  "sections": [
   ("Hvornår skal du kontakte Kolding Kommune?", [
     ("p", "Kommunen skriver, at solceller og solfangere på den eksisterende tagflade af enfamiliehuse, sommerhuse og rækkehuse <strong>ofte kan sættes op uden tilladelse</strong>. Du skal dog henvende dig, og eventuelt søge tilladelse, hvis ét af disse punkter gælder:", ["kol_sol"]),
     ("ul", [("Ejendommen er omfattet af en lokalplan, byplanvedtægt eller tinglyst deklaration med regler om solceller, tagmaterialer eller refleksioner.", ["kol_sol"]),
             ("Bygningen er bevaringsværdig eller fredet, eller ejendommen ligger inden for bygge- og naturbeskyttelseslinjer.", ["kol_sol"]),
             ("Panelerne skal sidde på stativer eller beslag, der vinkler dem væk fra tagfladen.", ["kol_sol"]),
             ("Anlægget skal stå på stativer på jorden.", ["kol_sol"]),
             ("Anlægget overholder ikke bygningsreglementets højde- og afstandskrav. Ved et parcelhus er kravet bl.a. mindst 2,5 m til skel mod nabo, sti og vej.", ["kol_sol", "br18_179"]),
             ("Anlægget skal på andre bygninger end boliger og tilhørende garager og udhuse, fx driftsbygninger på en landbrugsejendom. Så skal der altid søges byggetilladelse, og der kræves også miljøscreening.", ["kol_sol"])]),
   ]),
   ("Landzone omkring Kolding", [
     ("p", "Bor du i landzone, fx uden for Christiansfeld, Vamdrup eller Lunderskov, gælder de samme punkter. Kræver anlægget byggetilladelse, skal du <strong>også have landzonetilladelse</strong> efter planlovens § 35. Anlægget skal som hovedregel stå i tilknytning til eksisterende bebyggelse, og byggesagen behandles først, når landzonetilladelsen er givet, og offentlighedsfasen er udløbet.", ["kol_sol"]),
   ]),
   ("Sådan gør du i praksis", [
     ("ul", [("<strong>Regn først:</strong> Kolding Kommune samarbejder med SolarSim og giver alle borgere gratis adgang til et uvildigt solcelletjek frem til <strong>15. september 2027</strong>. Værktøjet regner på tagets hældning, skygge, dit elforbrug og elpriser.", ["kol_sol"]),
             ("<strong>Tjek planerne:</strong> Slå ejendommen op i lokalplan, byplanvedtægt og kommuneplanramme, før du indhenter tilbud.", ["kol_sol"]),
             ("<strong>Kræver det tilladelse:</strong> Søg via Byg & Miljø med en projektbeskrivelse, en tegning af placering og størrelse og ansøgningsskemaet.", ["kol_sol"]),
             ("<strong>Kræver det ikke tilladelse:</strong> Send anlæggets areal og ydelse til byggesag@kolding.dk, når det er sat op, så det kan komme i BBR.", ["kol_sol"]),
             ("<strong>Taget:</strong> Kommunen gør opmærksom på, at ikke alle tagkonstruktioner kan bære anlæggene, og anbefaler en vurdering af en bygningssagkyndig. Anlægget må heller ikke give generende reflekser.", ["kol_sol"])]),
   ]),
  ],
  "faq": [
   ("Skal jeg søge byggetilladelse til solceller på mit hus i Kolding?", "Som regel ikke, når panelerne ligger på den eksisterende tagflade af et enfamiliehus, rækkehus eller sommerhus. Du skal henvende dig til kommunen ved lokalplan- eller deklarationskrav, bevaringsværdi, stativer, anlæg på jorden eller hvis bygningsreglementets højde- og afstandskrav ikke overholdes.", ["kol_sol"]),
   ("Hvad er SolarSim i Kolding?", "Et uvildigt digitalt solcelletjek, som Kolding Kommune giver alle borgere gratis adgang til frem til 15. september 2027. Det beregner potentialet for dit tag ud fra hældning, skygge, elforbrug og elpriser.", ["kol_sol"]),
   ("Hvem kontakter jeg i Kolding Kommune om solceller?", "Byggesag på 79 79 60 40 eller byggesag@kolding.dk, Nytorv 11, 6000 Kolding.", ["kol_sol"]),
   ("Gælder reglerne også for solceller på en landbrugsejendom?", "Ikke for driftsbygninger. Kommunen skriver, at anlæg på fx driftsbygninger altid kræver byggetilladelse og miljøscreening, og i landzone også landzonetilladelse.", ["kol_sol"]),
  ],
}
SOL_REG["vejle"] = {
  "kw": "solceller vejle kommune",
  "evidence": "Autocomplete: 'solceller vejle' → 'solceller vejle kommune'; 'vejle kommune solceller'; 'solcelleanlæg vejle'.",
  "intro": "Vejle Kommunes egne retningslinjer for solenergi handler mest om store solcelleparker. For dit parcelhus gælder de nationale regler, men kommunen tilbyder en gratis forhåndsdialog, hvis du er i tvivl. Her er, hvad du skal vide.",
  "sections": [
   ("Solceller på taget af et parcelhus i Vejle", [
     ("p", "Vejle Kommune har ikke en særskilt side om solceller på parcelhustage, så de generelle regler gælder. Kommunen skal godkende placeringen, hvis lokalplaner, fredninger eller servitutter regulerer den, og anlæg på jorden skal altid godkendes.", ["se_sol", "vej_sol"]),
     ("p", "Bygningsreglementet kræver, at solcelleanlæg ved fritliggende enfamiliehuse, tofamiliehuse, dobbelthuse og rækkehuse holder <strong>mindst 2,5 m til skel</strong> mod nabo, sti og vej. Ved sommerhuse er kravet 5 m.", ["br18_179"]),
     ("p", "Tjek derfor lokalplanen for dit område først. Vejle Kommunes byggeside henviser til de gældende lokalplaner og kommuneplanen.", ["vej_byg"]),
   ]),
   ("Gratis forhåndsdialog og gebyrer i 2026", [
     ("ul", [("Vejle Kommune tilbyder en <strong>gratis forhåndsdialog på 30 minutter</strong> med en byggesagsbehandler. Her får du at vide, hvilke krav og tilladelser der gælder for dit projekt.", ["vej_byg"]),
             ("Kræver dit anlæg byggetilladelse, betaler du for sagsbehandlingen efter tid: <strong>826 kr. pr. time</strong> fra 1. januar 2026. Enkle konstruktioner har en fast pris på 1.230 kr.", ["vej_byg"]),
             ("Alle ansøgninger skal sendes via Byg & Miljø. BBR opdateres automatisk, når sagen afsluttes.", ["vej_byg"])]),
   ]),
   ("Solceller på jorden og i landzone", [
     ("p", "Et mindre solcelleanlæg i landzonen kræver landzonetilladelse efter planlovens § 35 og kan efter almindelig praksis kun tillades i tilknytning til eksisterende bebyggelse. Store anlæg, der producerer mere end til eget forbrug, er som udgangspunkt lokalplanpligtige. Skillelinjen er typisk 1 ha.", ["vej_sol"]),
     ("p", "Til store anlæg stiller kommunen bl.a. krav om højst 4 m høje paneler. Det er ikke et krav til dit tag, men det viser, hvad kommunen lægger vægt på.", ["vej_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller på mit hus i Vejle byggetilladelse?", "Typisk ikke, hvis de ligger på taget og overholder bygningsreglementet og lokalplanen. Er du i tvivl, kan du bruge Vejle Kommunes gratis forhåndsdialog på 30 minutter.", ["vej_byg", "se_sol"]),
   ("Hvad koster en byggetilladelse til solceller i Vejle?", "Vejle Kommune afregner byggesager efter tid med 826 kr. pr. time fra 1. januar 2026. Enkle konstruktioner har en fast pris på 1.230 kr., og forhåndsdialogen på 30 minutter er gratis.", ["vej_byg"]),
   ("Må jeg sætte solceller op på jorden ved mit hus i landzone?", "Kun med landzonetilladelse, og normalt kun i tilknytning til eksisterende bebyggelse.", ["vej_sol"]),
   ("Hvor tæt på skel må solceller sidde?", "Ved parcel-, række- og dobbelthuse mindst 2,5 m fra skel mod nabo, sti og vej. Ved sommerhuse 5 m.", ["br18_179"]),
  ],
}
SOL_REG["esbjerg"] = {
  "kw": "solceller esbjerg kommune",
  "evidence": "Autocomplete: 'solceller esbjerg' → 'solceller esbjerg kommune'; 'solcelleanlæg esbjerg kommune'; 'esbjerg kommune solceller'.",
  "intro": "Esbjerg Kommune har nogle af de mest konkrete regler i landet for, hvordan et solcelleanlæg skal se ud på taget. De står i kommuneplanens retningslinjer for vedvarende energi. Her er de oversat til almindeligt dansk.",
  "sections": [
   ("Sådan skal anlægget se ud på taget", [
     ("ul", [("Anlægget skal samles i <strong>én rektangulær eller kvadratisk form</strong> og følge tagets hældning.", ["esb_sol"]),
             ("På flade tage skal det skjules bag murkronen.", ["esb_sol"]),
             ("På <strong>tegl- og skifertage</strong> bør to rækker tagsten ved top og bund og tre rækker langs siderne holdes fri. På andre tage bør der være mindst 50 cm til top, bund og sider.", ["esb_sol"]),
             ("Stråtage, kviste og valme skal holdes fri.", ["esb_sol"])]),
   ]),
   ("Bevaringsværdige huse og kulturmiljøer", [
     ("p", "Bygninger med <strong>SAVE 1-3</strong> inden for et udpeget kulturmiljø kan som udgangspunkt ikke få solceller. Det samme gælder ejendomme med en bevarende lokalplan.", ["esb_sol"]),
     ("p", "Det er særligt relevant i Ribe og andre ældre bymiljøer i kommunen. Tjek din bygnings SAVE-værdi, før du beder om tilbud.", ["esb_sol"]),
   ]),
   ("Genskin og lufthavnen", [
     ("p", "Kommunen kræver antirefleksbehandling, hvor der er risiko for genskin for naboer og trafikanter. Det kan også være relevant tæt på <strong>Esbjerg Lufthavn</strong>.", ["esb_sol"]),
   ]),
   ("Solceller på jorden", [
     ("p", "Små anlæg på terræn under 1 ha kræver ofte landzonetilladelse, mens anlæg over 1 ha kræver lokalplan. Esbjerg Kommune foretrækker generelt, at anlæg placeres på tage frem for på jorden. Kommunens eneste kollektive solvarmeanlæg ligger ved Gørding Varmeværk.", ["esb_sol"]),
   ]),
  ],
  "faq": [
   ("Hvor meget af taget skal holdes fri for solceller i Esbjerg?", "På tegl og skifer to rækker sten ved top og bund og tre rækker langs siderne. På andre tage mindst 50 cm til top, bund og sider.", ["esb_sol"]),
   ("Må jeg få solceller på stråtag i Esbjerg Kommune?", "Nej. Kommuneplanen siger, at stråtage, kviste og valme skal holdes fri.", ["esb_sol"]),
   ("Kan jeg få solceller på et bevaringsværdigt hus i Ribe?", "Er huset SAVE 1-3 i et udpeget kulturmiljø, eller er der en bevarende lokalplan, kan der som udgangspunkt ikke gives tilladelse.", ["esb_sol"]),
   ("Hvem kontakter jeg i Esbjerg Kommune?", "Teknik & Miljø på 76 16 16 16, Torvegade 74. Åbent mandag-onsdag kl. 10-15, torsdag kl. 10-17 og fredag kl. 10-12.30.", ["esb_sol"]),
  ],
}

SOL_REG["odense"] = {
  "kw": "solceller odense kommune",
  "evidence": "Autocomplete: 'solceller odense' → 'solceller odense kommune' (første forslag); 'odense kommune solceller'; 'solcelleanlæg odense'.",
  "intro": "Odense Kommune har en af de klareste tommelfingerregler: ligger solcellerne plant på taget af et enfamilie- eller rækkehus uden stativ, skal du ikke søge byggetilladelse. Men der er tre spørgsmål, du skal kunne svare nej til først.",
  "sections": [
   ("De tre spørgsmål, du skal svare nej til", [
     ("ul", [("Er din ejendom omfattet af en lokalplan eller byplanvedtægt, der siger noget om solceller eller tagets udseende?", ["ode_sol"]),
             ("Er der en tinglyst servitut, der siger noget om solceller eller tagets udseende?", ["ode_sol"]),
             ("Er din ejendom udpeget som bevaringsværdig i kategori 4 eller lavere?", ["ode_sol"])]),
     ("p", "Svarer du ja til ét af dem, skal du søge byggetilladelse eller dispensation. Odense Kommunes undtagelse gælder kun solceller, der ligger <strong>plant på taget uden stativ</strong>.", ["ode_sol"]),
   ]),
   ("Naboer og genskin", [
     ("p", "Kommunen anbefaler, at du orienterer de naboer, der kan blive generet af genskin. Overvej derfor placeringen og antirefleksbehandlede paneler, hvis taget vender ud mod naboernes vinduer.", ["ode_sol"]),
   ]),
   ("BBR, afstand til skel og kontakt", [
     ("ul", [("Anlægget skal registreres i BBR.", ["ode_sol"]),
             ("Bygningsreglementets afstandskrav gælder altid: mindst 2,5 m til skel ved parcel-, række- og dobbelthuse.", ["br18_179"]),
             ("Byggesag har telefontid mandag-torsdag kl. 10-12 på 65 51 24 62. Brug Digital Post til personfølsomme oplysninger. Personligt fremmøde sker efter aftale.", ["ode_sol"])]),
   ]),
  ],
  "faq": [
   ("Skal jeg søge byggetilladelse til solceller i Odense?", "Ikke hvis du bor i enfamilie- eller rækkehus, panelerne ligger plant på taget uden stativ, og hverken lokalplan, byplanvedtægt, servitut eller bevaringsværdi (kategori 4 eller lavere) regulerer det.", ["ode_sol"]),
   ("Må jeg bruge stativ på et fladt tag i Odense?", "Undtagelsen gælder kun paneler, der ligger plant uden stativ. Med stativ bør du kontakte Byggesag, før du går i gang.", ["ode_sol"]),
   ("Skal jeg fortælle naboerne, at jeg får solceller?", "Odense Kommune anbefaler, at du orienterer de naboer, der kan blive generet af genskin.", ["ode_sol"]),
   ("Hvornår kan jeg ringe til Odense Kommune om solceller?", "Byggesag har telefontid mandag-torsdag kl. 10-12 på 65 51 24 62.", ["ode_sol"]),
  ],
}
SOL_REG["aalborg"] = {
  "kw": "solceller aalborg kommune",
  "evidence": "Autocomplete: 'solceller aalborg' → 'solceller aalborg kommune'; 'aalborg kommune solceller'; 'solcelleanlæg aalborg'.",
  "intro": "Aalborg Kommune har ikke en særskilt side om solceller på parcelhuse. Til gengæld har kommunen en hurtig STRAKS-ansøgning, hvis dit anlæg kræver tilladelse, og klare regler for anlæg på jorden. Her er overblikket.",
  "sections": [
   ("Start med lokalplanen", [
     ("p", "Aalborg Kommune beder dig først finde ud af, hvad der gælder på din ejendom: lokalplan eller byplanvedtægt, ellers kommuneplanen og bygningsreglementet. Du skal også tjekke tinglyste servitutter.", ["aal_byg"]),
     ("p", "Kommunen understreger, at alt byggeri skal overholde bygningsreglementet, lokalplanen og servitutterne, også når det ikke kræver tilladelse. For solceller ved et parcelhus betyder bygningsreglementet bl.a. mindst 2,5 m til skel.", ["aal_byg", "br18_179"]),
   ]),
   ("Når det kræver tilladelse: STRAKS-ansøgning og dispensation", [
     ("ul", [("Med en <strong>STRAKS-ansøgning</strong> for enfamiliehuse og sommerhuse giver kommunen tilladelse <strong>senest 3 uger</strong> efter, at sagen er oprettet, hvis ansøgningen er fyldestgørende og lovlig.", ["aal_byg"]),
             ("Skal du afvige fra lokalplanen, skal du søge dispensation. Det kan kræve, at kommunen hører naboerne først, så det tager længere tid.", ["aal_byg"]),
             ("Du har selv ansvaret for, at BBR har de rigtige oplysninger om din ejendom.", ["aal_byg"])]),
   ]),
   ("Solceller på jorden og nye energiparker", [
     ("p", "Solenergianlæg <strong>under 2 hektar</strong> behandles som landzonesager. Anlæg over 2 hektar kræver kommuneplantillæg, lokalplan og miljøvurdering.", ["aal_ve"]),
     ("p", "Stae og Nørrekær Enge er udpeget som statslige energiparker ved bekendtgørelse af 7. juli 2026. For Storvorde og Gåser har der været høring fra 29. september 2026 i 8 uger. Bor du i nærheden, kan der komme store anlæg i dit område.", ["aal_ve"]),
   ]),
  ],
  "faq": [
   ("Hvor hurtigt kan jeg få tilladelse til solceller i Aalborg?", "Med en fyldestgørende STRAKS-ansøgning giver Aalborg Kommune tilladelse senest 3 uger efter, at sagen er oprettet.", ["aal_byg"]),
   ("Kræver solceller på jorden tilladelse i Aalborg Kommune?", "Ja. Anlæg under 2 hektar behandles som landzonesager, og anlæg over 2 hektar kræver lokalplan og miljøvurdering.", ["aal_ve"]),
   ("Hvor kan jeg ringe til Aalborg Kommune om byggeri?", "Byggeri på 99 82 82 00, mandag-fredag kl. 10-14. Adressen er Stigsborg Brygge 105, 9400 Nørresundby.", ["aal_byg"]),
   ("Kommer der solcelleparker ved Storvorde?", "Storvorde og Gåser er foreslået som statslige energiparker, og forslaget har været i høring fra 29. september 2026 i 8 uger.", ["aal_ve"]),
  ],
}
SOL_REG["randers"] = {
  "kw": "solceller randers kommune",
  "evidence": "Autocomplete: 'solceller randers' → 'solceller randers kommune'; 'randers kommune solceller'.",
  "intro": "Randers Kommune skriver, at solceller stort set altid kræver byggetilladelse. I praksis er de fleste anlæg på parcelhuse undtaget, men kun hvis du kender de præcise grænser. Her er de.",
  "sections": [
   ("Hvornår kræver solceller byggetilladelse i Randers?", [
     ("ul", [("Anlægget kommer <strong>tættere på skel end 2,50 m</strong>.", ["ran_sol"]),
             ("Anlægget står på terræn og er højere end 1,80 m og/eller større end 35 m².", ["ran_sol"]),
             ("Anlægget sidder på erhvervsbygninger o.l., og lasten øges mere end 5 %.", ["ran_sol"]),
             ("Anlægget sidder på et parcelhus, dobbelthus, rækkehus, sommerhus eller en sekundær bygning, og byggeretten i bygningsreglementets kapitel 8 overskrides.", ["ran_sol"])]),
     ("p", "Omvendt kræver anlæg på parcelhuse <strong>ikke</strong> byggetilladelse, når byggeretten i kapitel 8 overholdes, og terrænanlæg under 1,80 m og 35 m² er også undtaget.", ["ran_sol"]),
   ]),
   ("Lokalplaner: fire bestemmelser du skal kigge efter", [
     ("ul", [("Forbud mod blanke og reflekterende overflader.", ["ran_sol"]), ("Krav om bestemte tagmaterialer, fx tegl eller skifer.", ["ran_sol"]),
             ("Særlige bevaringsbestemmelser.", ["ran_sol"]), ("Krav om, at anlægget skal bygges ind i taget.", ["ran_sol"])]),
     ("p", "Kan du ikke overholde lokalplanen, skal du søge dispensation. Det tager længere tid, fordi naboerne kan blive orienteret først.", ["ran_sol"]),
   ]),
   ("Ansøgning, fredede huse og natur", [
     ("ul", [("En ansøgning skal mindst indeholde en kort beskrivelse af anlæggets størrelse, effekt og antal celler, en tegning af placeringen og en fuldmagt, hvis du ikke selv ejer huset.", ["ran_sol"]),
             ("På <strong>fredede bygninger</strong> tillades solceller ikke. På bygninger med bevaringsværdi 1-3 i kulturmiljøer gives der som udgangspunkt ikke tilladelse. Andre huse med bevaringsværdi 1-3 vurderes konkret. Spørgsmål sendes til plan@randers.dk.", ["ran_sol"]),
             ("Nær beskyttet natur kan det kræve dispensation. Spørgsmål sendes til naturbeskyttelse@randers.dk. I fredskov afgør Styrelsen for Grøn Arealomlægning og Vandmiljø sagen.", ["ran_sol"]),
             ("Randers Kommune har telefon 89 15 15 15, Laksetorvet 1.", ["ran_sol"])]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Randers?", "Kommunen skriver, at det stort set altid gør. Anlæg på parcel-, række- og dobbelthuse er dog undtaget, når byggeretten i BR18 kapitel 8 overholdes, og anlægget holder mindst 2,50 m til skel.", ["ran_sol"]),
   ("Hvor stort må et solcelleanlæg på jorden være uden tilladelse i Randers?", "Under 1,80 m højt og under 35 m². Er det højere eller større, kræver det byggetilladelse.", ["ran_sol"]),
   ("Kan jeg få solceller på et fredet hus i Randers Kommune?", "Nej. Randers Kommune tillader ikke solceller på fredede bygninger. Ved bevaringsværdi 1-3 i kulturmiljøer gives der som udgangspunkt heller ikke tilladelse.", ["ran_sol"]),
   ("Hvad skal en ansøgning om solceller i Randers indeholde?", "En kort beskrivelse af størrelse, effekt og antal celler, en tegning af placeringen og en fuldmagt, hvis du ikke selv ejer huset.", ["ran_sol"]),
  ],
}
SOL_REG["horsens"] = {
  "kw": "solceller horsens kommune",
  "evidence": "Autocomplete: 'solceller horsens' → 'solceller horsens kommune'; 'horsens kommune solceller'. PAA på 'solceller horsens kommune': 'Kan det betale sig at få solceller i 2026?', 'Hvad koster solceller inkl. montering?'.",
  "intro": "Horsens Kommune giver gratis adgang til et uvildigt beregningsværktøj frem til februar 2027 og forklarer reglerne mere teknisk end de fleste kommuner. Her får du begge dele samlet.",
  "sections": [
   ("Gratis beregning med SolarSim til 15. februar 2027", [
     ("p", "Horsens Kommune giver gratis adgang til SolarSim frem til <strong>15. februar 2027</strong>. Det tager under 5 minutter i fire trin: indtast adresse, oplys elforbrug, tegn tagfladerne, og få anlægsstørrelse, pris, tilbagebetalingstid og en vurdering af, om et batteri kan betale sig.", ["hor_sol"]),
     ("p", "Værktøjet spørger ikke efter kontaktoplysninger. Brug resultatet som pejlemærke, når du sammenligner tilbud.", ["hor_sol"]),
   ]),
   ("Hvornår kræver solceller byggetilladelse?", [
     ("ul", [("Hvis anlægget <strong>øger lasten på taget med mere end 5 %</strong> (BR18 § 5, pkt. 4).", ["hor_sol"]),
             ("På andre bygningstyper kræver det ikke tilladelse, hvis anlægget holdes inden for tagets vandrette udbredelse, og den samlede højde ikke overstiger 8,5 m (BR18 § 176).", ["hor_sol"]),
             ("På flade tage kræver anlæg, der står <strong>mere end 1 m over tagfladen</strong>, tilladelse.", ["hor_sol"])]),
     ("note", "For parcel-, række-, dobbelt- og sommerhuse gælder byggeretten i bygningsreglementets kapitel 8, bl.a. mindst 2,5 m til skel.", ["br18_179"]),
   ]),
   ("Bevaringsværdi, fredning og BBR", [
     ("ul", [("Er ejendommen optaget i kommuneplanen med <strong>bevaringsværdi 1-4</strong>, kan du ikke forvente tilladelse.", ["hor_sol"]),
             ("Ændringer på fredede bygninger skal godkendes af Slots- og Kulturstyrelsen.", ["hor_sol"]),
             ("Du skal altid anmelde anlægget til BBR med adresse, areal og samlet effekt i kW. Ansøgninger sendes via Byg og Miljø.", ["hor_sol"]),
             ("Har du et stort tag på over 250 m², nævner kommunen en screening af store tage via Klimapartnerskabet. På sologvind.dk kan du se kortlag med solindstråling.", ["hor_sol"])]),
   ]),
  ],
  "faq": [
   ("Er SolarSim gratis i Horsens?", "Ja. Horsens Kommune giver gratis adgang frem til 15. februar 2027, og værktøjet beder ikke om kontaktoplysninger.", ["hor_sol"]),
   ("Må solceller stå mere end 1 m over et fladt tag?", "Ifølge Horsens Kommune kræver anlæg mere end 1 m over tagfladen byggetilladelse.", ["hor_sol"]),
   ("Kan jeg få solceller på et bevaringsværdigt hus i Horsens?", "Har ejendommen bevaringsværdi 1-4 i kommuneplanen, kan du ifølge kommunen ikke forvente tilladelse.", ["hor_sol"]),
   ("Hvornår har Horsens Kommune telefontid?", "Mandag-onsdag kl. 9-15, torsdag kl. 9-17 og fredag kl. 9-13 på 76 29 29 29.", ["hor_sol"]),
  ],
}

FV_PAGE["kolding"] = {
  "kw": "fjernvarme kolding / varmepumpe eller fjernvarme",
  "evidence": "Autocomplete 'fjernvarme kolding': 10 forslag (bl.a. 'fjernvarme kolding pris', 'fjernvarme kolding kommune', 'trefor fjernvarme kolding'). 'fjernvarme christiansfeld' → 'christiansfeld fjernvarme pris'; 'fjernvarme vamdrup' → 'vamdrup fjernvarme priser'. National: 'fjernvarme eller varmepumpe' (PAA: 'Hvad kan bedst betale sig, fjernvarme eller varmepumpe?').",
  "intro": "I Kolding by leverer TREFOR Varme fjernvarmen, og Christiansfeld og Vamdrup har egne værker. Uden for nettet er en varmepumpe typisk løsningen. Her er de lokale priser, status for udbygningen og reglerne for, hvornår du må vælge en varmepumpe.",
  "status": [
   ("Kolding Kommunes kort viser, om din ejendom ligger i et fjernvarme- eller naturgasområde, har <strong>tilslutningspligt</strong> eller er omfattet af forbud mod elvarme.", ["kol_fv"]),
   ("Forbuddet mod elvarme gælder elvarme som primær opvarmning i fjernvarmeområder. Kommunen oplyser, at der er undtagelser og mulighed for dispensation, bl.a. for eldrevne varmepumper.", ["kol_fv"]),
   ("Tilslutningspligt betyder, at du skal betale tilslutningsafgift og en årlig afgift, men ikke at du skal aftage varmen. I nye områder pålægges der ikke længere tilslutningspligt.", ["kol_fv"]),
   ("I <strong>Christiansfeld</strong> er udvidelsen af fjernvarmen til naturgaskunderne opgivet, fordi der ved fristen i december 2025 var langt fra nok bindende tilsagn.", ["kol_chr"]),
  ],
  "local_take": "TREFOR Varme i Kolding ligger lidt over landsgennemsnittet for et standardhus, mens Christiansfeld og Vamdrup ligger lidt under. Har du gasfyr i Christiansfeld, er en varmepumpe det realistiske alternativ, nu hvor udvidelsen er opgivet.",
  "contact": ("Kolding Kommune, Team Energi", "79 79 79 79 · energi@kolding.dk", "kol_fv"),
  "faq": [
   ("Hvad koster fjernvarme i Kolding?", "Ifølge Forsyningstilsynets prisstatistik pr. 31. januar 2026 koster det 17.496 kr. om året inkl. moms for et standardhus på 130 m² hos TREFOR Varme, Kolding. Landsgennemsnittet er 16.953 kr.", ["ft_pris", "wg_pris"]),
   ("Kommer der fjernvarme til gaskunderne i Christiansfeld?", "Nej, ikke foreløbig. Udvidelsen blev opgivet, fordi der ved fristen i december 2025 var langt fra nok bindende tilsagn.", ["kol_chr"]),
   ("Må jeg få varmepumpe i et område med forbud mod elvarme i Kolding?", "Kolding Kommune oplyser, at der er undtagelser og mulighed for dispensation, bl.a. for eldrevne varmepumper. Kontakt Team Energi, før du bestiller.", ["kol_fv"]),
  ],
}
FV_PAGE["vejle"] = {
  "kw": "fjernvarme vejle / varmepumpe eller fjernvarme vejle",
  "evidence": "Autocomplete 'fjernvarme vejle': 10 forslag (bl.a. 'fjernvarme vejle kommune', 'fjernvarme vejle pris', 'vejle fjernvarme priser'). 'fjernvarme give' → 'give fjernvarme priser'; 'fjernvarme jelling' → 'jelling fjernvarme priser'; 'fjernvarme egtved'. 'luft til vand varmepumpe vejle' findes også som forslag.",
  "intro": "Vejle Kommune er midt i en stor udrulning af fjernvarme med frist i 2028, og kommunen beder dig selv overveje at vente, hvis dit område er på kortet. Her er status, de lokale priser og hvornår en varmepumpe alligevel er det rigtige valg.",
  "status": [
   ("Kommunens fjernvarmekort har tre farver: <strong>gul</strong> = fjernvarme i dag, <strong>blå</strong> = udrulning i gang eller forventet ved nok tilmeldte, <strong>grøn</strong> = potentiale, der regnes på.", ["vej_fv"]),
   ("Kommunen har skrevet til alle med olie- eller gasfyr i BBR. Selskaberne har <strong>frem til 2028</strong> til at udrulle. Et projektforslag tager 3-6 måneder at godkende, og selve udrulningen op til 18 måneder.", ["vej_fv"]),
   ("Er der et godkendt projektforslag i dit område, kan du ikke få tilskud fra Varmepumpepuljen. Står dit område ikke på kortet, er der ingen umiddelbare planer om fjernvarme.", ["vej_fv"]),
   ("Størstedelen af fjernvarmen i Vejle Kommune er overskudsvarme leveret af TVIS.", ["vej_fv"]),
  ],
  "local_take": "Vejle Fjernvarme og Jelling Varmeværk ligger under landsgennemsnittet, mens Give og Egtved ligger over. Bor du i et gult eller blåt område i Vejle by, taler meget for at vente på fjernvarmen. I Give eller Egtved, eller uden for kortet, bør du regne på en varmepumpe.",
  "contact": ("Vejle Kommune, Team Varme", "51 68 60 95 · jordogvarme@vejle.dk", "vej_fv"),
  "faq": [
   ("Hvad koster fjernvarme i Vejle?", "Hos Vejle Fjernvarme koster et standardhus på 130 m² 14.911 kr. om året inkl. moms ifølge Forsyningstilsynets statistik pr. 31. januar 2026. Give Fjernvarme ligger på 20.800 kr. og Egtved Varmeværk på 22.010 kr.", ["ft_pris", "wg_pris"]),
   ("Skal jeg vente på fjernvarme eller købe varmepumpe nu i Vejle?", "Tjek din adresse på kommunens kort. Er området gult, blåt eller grønt, anbefaler kommunen, at du overvejer nøje, om det er værd at vente. Står det ikke på kortet, er der ingen umiddelbare planer.", ["vej_fv"]),
   ("Hvor kommer fjernvarmen i Vejle fra?", "Størstedelen er overskudsvarme leveret af TVIS ifølge Vejle Kommune.", ["vej_fv"]),
  ],
}
FV_PAGE["esbjerg"] = {
  "kw": "fjernvarme esbjerg / esbjerg fjernvarme varmepumpe",
  "evidence": "Autocomplete 'fjernvarme esbjerg': 10 forslag (bl.a. 'fjernvarme esbjerg pris', 'esbjerg fjernvarme varmepumpe', 'fjernvarme pris esbjerg 2026'). PAA: 'Hvor får Esbjerg fjernvarme fra?'. Også 'fjernvarme ribe' og 'fjernvarme bramming' med prisforslag.",
  "intro": "I Esbjerg kommer fjernvarmen fra DIN Forsyning, som selv kører store havvandsvarmepumper på havnen. Prisen er dog over landsgennemsnittet, og i kommunen spænder værkerne fra ca. 15.000 til over 30.000 kr. om året. Her er tallene.",
  "status": [
   ("DIN Forsyning leverer fjernvarme til Esbjerg by, bl.a. Sædding, Hjerting, Tarp og Tjæreborg, samt til Varde, Alslev og Nordby på Fanø. Det er <strong>ca. 25.500 husstande</strong>.", ["esb_fv"]),
   ("Det kulfyrede Esbjergværk blev taget ud af drift i sommeren 2024. Siden december 2024 har to <strong>havvandsvarmepumper</strong> på op til 70 MW leveret grundlast sammen med en elkedel og en fliskedel.", ["esb_fv"]),
   ("Uden for DIN Forsynings net har bl.a. Ribe, Bramming og Gørding egne værker med egne priser.", ["ft_pris", "wg_pris"]),
  ],
  "local_take": "DIN Forsyning ligger ca. 1.300 kr. over landsgennemsnittet for et standardhus. Hunderup-Sejstrup Fællesvarme (postnr. 6740) er et af de dyreste værker i statistikken. Står du uden for nettet med olie, gas eller elvarme, er en luft til vand-varmepumpe det oplagte valg, og så kan du søge tilskud.",
  "contact": ("DIN Forsyning (fjernvarme)", "74 74 74 74 · post@dinforsyning.dk", "esb_fv"),
  "faq": [
   ("Hvad koster fjernvarme i Esbjerg?", "Hos DIN Forsyning Varme koster et standardhus på 130 m² 18.249 kr. om året inkl. moms ifølge Forsyningstilsynets statistik pr. 31. januar 2026. Landsgennemsnittet er 16.953 kr.", ["ft_pris", "wg_pris"]),
   ("Hvor får Esbjerg sin fjernvarme fra?", "Siden december 2024 fra bl.a. to havvandsvarmepumper på op til 70 MW på Esbjerg Havn samt en elkedel og en fliskedel. Esbjergværket lukkede i sommeren 2024.", ["esb_fv"]),
   ("Kan jeg få tilskud til varmepumpe i Esbjerg Kommune?", "Kun hvis boligen ligger uden for fjernvarme og planlagt fjernvarme, og du skifter olie, gas, el eller biokedel ud. Tjek din adresse hos DIN Forsyning og på Plandata.dk.", ["se_vpp", "plandata"]),
  ],
}
FV_PAGE["odense"] = {
  "kw": "fjernvarme odense / varmepumpe odense",
  "evidence": "Autocomplete 'fjernvarme odense': 10 forslag (bl.a. 'fjernvarme odense kommune', 'odense fjernvarme prisstigninger'). 'fjernvarme årslev' → 'fjernvarme fyn årslev'. 'varmepumpe odense' → 'varmepumpe service odense'.",
  "intro": "I Odense er fjernvarmen så udbredt, at en luft til vand-varmepumpe især er relevant for huse uden for nettet i landsbyerne og i landzone. Her er Fjernvarme Fyns pris, området, der stadig udbygges, og hvad det koster at forlade fjernvarmen.",
  "status": [
   ("Fjernvarme Fyn skriver, at de fleste store bebyggede områder er ved at være forbundne, og at antallet af nye områder og kunder derfor er stabilt.", ["ode_fv"]),
   ("Pr. oktober 2026 står <strong>Lundsmarken i Årslev</strong> som det område, der er åbent for tilmelding.", ["ode_fv"]),
   ("Varmepumpepuljen giver kun tilskud uden for fjernvarmeområder og områder med planlagt fjernvarme. Tjek din adresse hos Fjernvarme Fyn og på Plandata.dk.", ["se_vpp", "plandata", "ode_fv"]),
  ],
  "local_take": "Fjernvarme Fyn ligger under landsgennemsnittet. Har du allerede fjernvarme i Odense, er det sjældent økonomisk oplagt at skifte. Står du uden for nettet med olie, gas eller elvarme, er luft til vand det typiske valg.",
  "contact": ("Fjernvarme Fyn", "65 47 30 00 · kontakt@fjernvarmefyn.dk", "ode_fv"),
  "faq": [
   ("Hvad koster fjernvarme i Odense?", "Hos Fjernvarme Fyn Distribution koster et standardhus på 130 m² 15.076 kr. om året inkl. moms ifølge Forsyningstilsynets statistik pr. 31. januar 2026. Landsgennemsnittet er 16.953 kr.", ["ft_pris", "wg_pris"]),
   ("Kan jeg få fjernvarme i Årslev?", "Fjernvarme Fyn har pr. oktober 2026 Lundsmarken i Årslev åben for tilmelding.", ["ode_fv"]),
   ("Kan det betale sig at skifte fjernvarme ud med varmepumpe i Odense?", "Sjældent, når fjernvarmeprisen er under landsgennemsnittet. Værket kan også kræve udtrædelsesgodtgørelse, som ifølge Energiankenævnet erfaringsmæssigt ligger på 10.000-100.000 kr.", ["ft_pris", "ean_udtr"]),
  ],
}
FV_PAGE["aalborg"] = {
  "kw": "varmepumpe aalborg fjernvarme / fjernvarme aalborg pris",
  "evidence": "Autocomplete 'varmepumpe aalborg' → 'varmepumpe aalborg fjernvarme', 'varmepumpe aalborg kommune'. 'fjernvarme aalborg': 10 forslag (bl.a. 'fjernvarme aalborg pris', 'aalborg fjernvarme pris 2026'). PAA på 'varmepumpe aalborg fjernvarme': 'Må man installere en varmepumpe, når man har fjernvarme?'. Relaterede: 'Havvandsvarmepumpe Aalborg', 'Norbis Park'.",
  "intro": "Aalborg Kommune har meldt klart ud: der kommer ikke mere fjernvarme ud over Ajstrup foreløbig. Samtidig er Aalborg Varmes pris blandt de højere i landet, og fjernvarmen er midt i et skifte væk fra kul. Her er, hvad det betyder for dit valg.",
  "status": [
   ("I varmeplanen fra 2022 blev <strong>21 områder</strong> screenet. Fire havde potentiale (Ajstrup, Hostrup, St. Restrup og Nr. Kongerslev), men ved udgangen af 2025 gennemføres kun konverteringen af Ajstrup.", ["aal_fv"]),
   ("Kommunen skriver, at der lige nu ikke er mulighed for yderligere udbygning, og at borgere i områderne bør overveje andre grønne opvarmningsformer, fx varmepumper.", ["aal_fv"]),
   ("Nordjyllandsværket skal udfases som kulfyret værk <strong>senest i 2028</strong>. Aalborg Forsyning bygger derfor i Norbis Park en havvandsvarmepumpe, tre elkedler og et varmelager på 200.000 m³.", ["aal_ve", "aal_forsyning"]),
  ],
  "local_take": "Aalborg Varme ligger ca. 3.400 kr. over landsgennemsnittet for et standardhus, mens fx Nibe Varmeværk ligger under. Bor du uden for fjernvarmen, peger kommunen selv på varmepumper. Har du fjernvarme, så tjek tilslutningspligt og udtrædelsesvilkår, før du regner på et skifte.",
  "contact": ("Aalborg Forsyning", "99 82 82 99", "aal_forsyning"),
  "faq": [
   ("Hvad koster fjernvarme fra Aalborg Varme?", "Et standardhus på 130 m² koster 20.348 kr. om året inkl. moms ifølge Forsyningstilsynets statistik pr. 31. januar 2026. Landsgennemsnittet er 16.953 kr.", ["ft_pris", "wg_pris"]),
   ("Må man installere en varmepumpe, når man har fjernvarme i Aalborg?", "Tjek først, om din ejendom har tilslutningspligt. I så fald skal de faste bidrag betales, selv om du ikke bruger varmen. Melder du dig helt ud, kan værket kræve udtrædelsesgodtgørelse.", ["ean_fast", "ean_udtr"]),
   ("Kommer der fjernvarme til Hostrup, St. Restrup eller Nr. Kongerslev?", "Ikke efter den nuværende varmeplan. Kun Ajstrup konverteres, og kommunen ser ikke mulighed for yderligere udbygning lige nu.", ["aal_fv"]),
  ],
}
FV_PAGE["randers"] = {
  "kw": "fjernvarme randers / fjernvarme spentrup / varmepumpe randers",
  "evidence": "Autocomplete 'fjernvarme randers': 9 forslag (bl.a. 'verdo fjernvarme randers', 'tilslutning fjernvarme randers'). 'fjernvarme spentrup' → 'tilmelding fjernvarme spentrup'. 'fjernvarme assentoft' → 'fjernvarme assentoft pris'. PAA på 'fjernvarme spentrup': 'Kan man blive tvunget til fjernvarme?'. Relaterede: 'Verdo fjernvarme Assentoft', 'Fjernvarme Stevnstrup', 'Fjernvarme Harridslev'.",
  "intro": "Verdo udbygger fjernvarmen i fire byer i Randers Kommune lige nu. Bor du i en af dem, bør du tjekke fjernvarmen, før du køber varmepumpe, også fordi du ikke kan få tilskud i planlagte fjernvarmeområder. Her er status og priserne.",
  "status": [
   ("Verdo har pr. oktober 2026 <strong>Assentoft, Harridslev, Stevnstrup og Spentrup</strong> åbne for tilmelding.", ["verdo_omr"]),
   ("I <strong>Spentrup</strong> er gravearbejdet i gang. Over 580 husstande, ca. 60 % af byen, har tilmeldt sig. De første boliger ventes tilsluttet i november, og transmissionsledningen ventes færdig i efteråret 2027.", ["ran_fv"]),
   ("Verdo anbefaler, at du ikke opsiger din gasaftale, før du har en fast dato for tilslutningen. Der går typisk et par måneder fra bindende tilmelding, og selve omlægningen i huset tager 1-2 dage.", ["verdo_omr"]),
  ],
  "local_take": "Verdo Varme i Randers ligger under landsgennemsnittet, mens fx Langå og Mellerup ligger over. I Verdos udbygningsbyer taler prisen for fjernvarme. Uden for dem er luft til vand det typiske valg, og så kan du søge tilskud.",
  "contact": ("Verdo", "70 10 02 30", "verdo_omr"),
  "faq": [
   ("Hvad koster fjernvarme hos Verdo i Randers?", "Hos Verdo Varme koster et standardhus på 130 m² 14.541 kr. om året inkl. moms ifølge Forsyningstilsynets statistik pr. 31. januar 2026. Landsgennemsnittet er 16.953 kr.", ["ft_pris", "wg_pris"]),
   ("Kan man blive tvunget til fjernvarme?", "Tilslutningspligt betyder, at du skal betale de faste bidrag, ikke at du skal bruge varmen. I nye områder pålægges der ifølge bl.a. Kolding Kommune ikke længere tilslutningspligt.", ["ean_fast", "kol_fv"]),
   ("Kan jeg få varmepumpetilskud i Spentrup?", "Næppe. Varmepumpepuljen giver ikke tilskud i områder med fjernvarme eller planlagt fjernvarme, og Spentrup er under udbygning.", ["se_vpp", "ran_fv"]),
  ],
}
FV_PAGE["horsens"] = {
  "kw": "fjernvarme horsens / varmepumpe horsens",
  "evidence": "Autocomplete 'fjernvarme horsens': 9 forslag. 'fjernvarme brædstrup' → 'brædstrup fjernvarme priser'; 'fjernvarme østbirk'. 'luft til vand varmepumpe horsens' og 'varmepumpe installation horsens' findes som forslag.",
  "intro": "Horsens-området har noget af landets billigste fjernvarme. Brædstrup Fjernvarme er blandt de ti billigste værker i Danmark, og Fjernvarme Horsens ligger også under gennemsnittet. Det gør regnestykket for en varmepumpe anderledes her end mange andre steder.",
  "status": [
   ("Fjernvarme Horsens er gået fra <strong>8.200 til 22.400 kunder</strong> fra 2015 til 2025 og har lagt 470 km nye ledninger. De sidste kunder i det store udbygningsprojekt kunne tilslutte sig i 2023.", ["hor_fv"]),
   ("Selskabet forventer at nå 25.000 kunder i 2030, heriblandt flere erhvervskunder.", ["hor_fv"]),
   ("Brædstrup Fjernvarme er blandt de ti billigste værker i Forsyningstilsynets statistik med 9.855 kr. for et standardhus.", ["wg_pris"]),
  ],
  "local_take": "Har du fjernvarme i Horsens eller Brædstrup, er der sjældent penge at hente ved at skifte til varmepumpe. Bor du uden for nettet med olie, gas eller elvarme, er luft til vand det typiske valg, og så kan du søge tilskud.",
  "contact": ("Horsens Kommune", "76 29 29 29", "hor_sol"),
  "faq": [
   ("Hvad koster fjernvarme i Horsens?", "Hos Fjernvarme Horsens koster et standardhus på 130 m² 13.254 kr. om året inkl. moms ifølge Forsyningstilsynets statistik pr. 31. januar 2026. Landsgennemsnittet er 16.953 kr.", ["ft_pris", "wg_pris"]),
   ("Er fjernvarme billig i Brædstrup?", "Ja. Brædstrup Fjernvarme er blandt de ti billigste værker i statistikken med 9.855 kr. om året for et standardhus.", ["wg_pris"]),
   ("Kan jeg stadig få fjernvarme i Horsens?", "Fjernvarme Horsens forventer at nå 25.000 kunder i 2030. Kontakt selskabet eller tjek Plandata.dk for at se, om din adresse ligger i et fjernvarmeområde.", ["hor_fv", "plandata"]),
  ],
}

# ---------- daglig by-rutine 26. okt. 2026 ----------
SOL_REG["aarhus"] = {
  "kw": "solceller aarhus kommune",
  "evidence": "Autocomplete 26/10 2026: 'solceller aarhus' → 'solceller aarhus kommune' (første forslag); 'aarhus kommune solceller'. Top-resultat er aarhus.dk.",
  "intro": "Aarhus Kommune skriver sine regler for solceller ud med tal: 2,5 meter til skel, 1 meter over et fladt tag, 1,8 meter for anlæg på jorden i byzone og 20 meter fra stuehuset i landzone. Her er de samlet, så du kan se, om dit anlæg kræver tilladelse.",
  "sections": [
   ("Hus, garage og carport: afstand og højde", [
     ("ul", [("Solcelleanlæg må ikke placeres på bygninger, der står <strong>tættere end 2,5 meter på skel</strong>, eller 5 meter ved nabo- og stiskel i sommerhusområder (BR18 § 179). Vil du tættere på, skal du søge byggetilladelse.", ["aar_sol", "br18_179"]),
             ("Anlægget skal også overholde bygningsreglementets maksimale højder: §§ 176-178 for selve huset og §§ 181-183 for garager, carporte, udhuse, drivhuse og overdækkede terrasser.", ["aar_sol"]),
             ("Står panelerne <strong>mere end 1 meter over et fladt tag</strong>, er anlægget en bygningslignende konstruktion, der kræver byggetilladelse.", ["aar_sol"]),
             ("Du har selv ansvaret for, at tagkonstruktionen kan bære vægten, og at anlægget er fastgjort forsvarligt. Er du i tvivl, anbefaler kommunen en professionel rådgiver.", ["aar_sol"])]),
   ]),
   ("Lokalplaner: solceller tæller ikke som reflekterende", [
     ("p", "Mange lokalplaner forbyder reflekterende materialer. I Aarhus Kommune betragtes solceller <strong>ikke</strong> som reflekterende materialer, så de bestemmelser rammer dem ikke.", ["aar_sol"]),
     ("p", "Står der i lokalplanen, at anlæg til solenergi skal indgå som en del af tagfladen, betyder det i Aarhus, at panelerne på et eksisterende hus skal sidde parallelt med tagfladen og <strong>højst 15 cm over den</strong>. Ved nybyggeri skal de integreres i tagdækningen.", ["aar_sol"]),
     ("p", "Kommunen henviser til sin digitale planportal for lokalplaner og byplanvedtægter og til tinglysning.dk for servitutter. Vil du afvige fra en plan eller servitut, kræver det tilladelse.", ["aar_sol"]),
   ]),
   ("Solceller i haven og i landzone", [
     ("ul", [("Et anlæg på terræn er en selvstændig konstruktion og kræver som udgangspunkt byggetilladelse.", ["aar_sol"]),
             ("Undtaget er anlæg i byzone og sommerhuszone, der er <strong>højst 1,8 meter høje</strong>. De skal stadig holde 2,5 meter til skel.", ["aar_sol"]),
             ("I landzone kræver et anlæg på jorden både byggetilladelse og landzonetilladelse. Kommunen giver ofte tilladelse, når anlægget står inden for ca. <strong>20 meter fra stuehuset</strong>, men sjældent i det åbne land.", ["aar_sol"])]),
   ]),
   ("Bevaringsværdi, BBR og gebyr", [
     ("ul", [("Har huset bevaringsværdi 1-4 i kommuneplanen, kan du ikke forvente tilladelse. På fredede bygninger må der som udgangspunkt ikke sættes solceller op, og ændringer skal godkendes af Slots- og Kulturstyrelsen.", ["aar_sol"]),
             ("Ligger ejendommen i et fredet område eller inden for en beskyttelseslinje ved sø, å, skov eller strand, kan det kræve dispensation.", ["aar_sol"]),
             ("Anlægget skal altid anmeldes til BBR med adresse, areal og samlet effekt i kW. Ansøgninger sendes via Byg og Miljø.", ["aar_sol"]),
             ("Søger du til et eksisterende hus eller et anlæg på terræn, opkræver kommunen et selvstændigt gebyr. Søger du sammen med byggetilladelsen til et nyt hus, gør den ikke.", ["aar_sol"])]),
   ]),
  ],
  "faq": [
   ("Skal jeg søge byggetilladelse til solceller på mit hus i Aarhus?", "Normalt ikke, når huset står mindst 2,5 meter fra skel og højdekravene overholdes. Du skal søge, hvis anlægget står mere end 1 meter over et fladt tag, eller hvis du vil afvige fra lokalplan, byplanvedtægt eller servitut.", ["aar_sol"]),
   ("Hvad betyder det, at solceller skal indgå i tagfladen?", "Aarhus Kommune læser kravet sådan, at panelerne på et eksisterende hus skal monteres parallelt med tagfladen og højst 15 cm over den. Ved nybyggeri skal de integreres direkte i tagdækningen.", ["aar_sol"]),
   ("Må jeg sætte solceller på jorden i min have i Aarhus?", "I byzone og sommerhuszone ja, uden byggetilladelse, hvis anlægget er højst 1,8 meter højt og står mindst 2,5 meter fra skel. I landzone kræver det både byggetilladelse og landzonetilladelse.", ["aar_sol"]),
   ("Hvem kontakter jeg i Aarhus Kommune om solceller?", "Byggeri, Karen Blixens Boulevard 7, 8220 Brabrand, på 89 40 22 13 (mandag-fredag kl. 9.30-11.30) eller byggesag@mtm.aarhus.dk. Møder med en sagsbehandler kræver forudgående aftale.", ["aar_sol"]),
  ],
}
SOL_REG["viborg"] = {
  "kw": "solceller viborg kommune",
  "evidence": "Autocomplete 26/10 2026: 'solceller viborg' → 'solceller viborg', 'solceller viborg kommune'. Top-resultat er viborg.dk.",
  "intro": "Viborg Kommune har én hovedregel: følger panelerne tagbeklædningen, og overholder huset bygningsreglementets højde- og afstandskrav, skal du ikke søge. Stativer og anlæg på jorden kræver altid tilladelse. Her er resten af reglerne.",
  "sections": [
   ("Hovedreglen for solceller på taget", [
     ("p", "Kan bygningen med solcelleanlægget placeret <strong>parallelt med tagbeklædningen</strong> overholde højde- og afstandskravene i bygningsreglementet eller lokalplanen, kræver det ingen byggetilladelse.", ["vib_sol"]),
     ("p", "Afviger bygningen fra kravene, når anlægget kommer op, eller skal panelerne sidde på <strong>stativ</strong>, skal du have byggetilladelse, før anlægget sættes op. For parcel-, række- og dobbelthuse er afstandskravet bl.a. mindst 2,5 meter til skel.", ["vib_sol", "br18_179"]),
     ("note", "Viborg Kommune skriver, at anlægget ikke må være reflekterende, og at placeringen bør tilpasses, så den ikke generer naboerne. Kan anlægget ikke overholde reglerne, vurderer kommunen sagen konkret, og det kan føre til en høring i området.", ["vib_sol"]),
   ]),
   ("Landbrug, erhverv og anlæg på jorden", [
     ("p", "Anlæg på erhvervsvirksomheder, avls- og driftsbygninger, industribygninger og på terræn kræver <strong>altid byggetilladelse</strong>. Står anlægget på jorden eller på en driftsbygning i landzone, kan det også kræve landzonetilladelse.", ["vib_sol"]),
   ]),
   ("Lokalplan, deklarationer og fredning", [
     ("ul", [("Er ejendommen omfattet af en lokalplan eller byplanvedtægt, skal du tjekke, om planen forhindrer solceller. I så fald skal du søge dispensation, og det kan føre til en høring.", ["vib_sol"]),
             ("Deklarationer og servitutter på ejendommen kan du se på tinglysning.dk. Naturbeskyttelsesloven og planloven kan også begrænse, hvor anlægget må stå.", ["vib_sol"]),
             ("Er huset fredet eller registreret som bevaringsværdigt, skal du kontakte kommunen, før du går i gang.", ["vib_sol"])]),
   ]),
   ("Forhåndsdialog, ansøgning og BBR", [
     ("ul", [("Viborg Kommune tilbyder en <strong>forhåndsdialog</strong>, før du søger, så du kan undgå typiske fejl i ansøgningen.", ["vib_byg"]),
             ("Ansøgningen sendes via Byg og Miljø. Den skal bl.a. indeholde en fuldmagt fra ejeren og oplysning om, hvorvidt projektet kræver dispensation fra lokalplanen. Kommunen screener ansøgningen, før sagsbehandlingen begynder.", ["vib_ans"]),
             ("Når anlægget er færdigt, skal det registreres i BBR via kommunens selvbetjening for tekniske anlæg.", ["vib_sol"])]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Viborg Kommune?", "Ikke når panelerne ligger parallelt med tagbeklædningen, og huset overholder højde- og afstandskravene. Stativer, anlæg på jorden og anlæg på landbrugs- og erhvervsbygninger kræver altid tilladelse.", ["vib_sol"]),
   ("Må jeg sætte solceller op på stativ i Viborg?", "Ja, men det kræver byggetilladelse, før anlægget sættes op. Det gælder også, hvis bygningen ellers ville afvige fra bygningsreglementets højde- og afstandskrav.", ["vib_sol"]),
   ("Kræver solceller på en driftsbygning tilladelse i Viborg?", "Ja. Anlæg på avls- og driftsbygninger kræver altid byggetilladelse, og i landzone kan der også kræves landzonetilladelse.", ["vib_sol"]),
   ("Hvornår kan jeg ringe til Viborg Kommune om solceller?", "Teknik & Miljø, Byggeri, på 87 87 52 52: mandag-onsdag kl. 9-14, torsdag kl. 9-17 og fredag kl. 9-13. Du kan også skrive til byggeri@viborg.dk.", ["vib_sol"]),
  ],
}
FV_PAGE["aarhus"] = {
  "kw": "fjernvarme aarhus / fjernvarme aarhus pris / varmepumpe aarhus",
  "evidence": "Autocomplete 26/10 2026 'fjernvarme aarhus': 10 forslag (bl.a. 'fjernvarme aarhus pris', 'fjernvarme aarhus kommune', 'kredsløb fjernvarme aarhus', 'fremtidens fjernvarme aarhus'). 'varmepumpe aarhus' → 'varmepumpe pris aarhus'. 'luft til vand varmepumpe aarhus' gav INGEN forslag, så Aarhus har ingen selvstændig varmepumpe-byside (93 % fjernvarme).",
  "intro": "I Aarhus Kommune har ni ud af ti huse fjernvarme, de fleste fra Kredsløb, og seks mindre værker er med i Varmeplan Aarhus. En luft til vand-varmepumpe er derfor kun aktuel for huse uden for nettet. Her er de lokale priser, planerne for fjernvarmen og tilskudsreglerne.",
  "status": [
   ("Kredsløbs planforslag <strong>Fremtidens Fjernvarme</strong> skal erstatte varmen fra Studstrupværket og indebærer nye investeringer for 2,8 mia. kr. Forslaget blev opdateret i marts 2026 og var i høring.", ["aar_ff", "aar_geo"]),
   ("Det opdaterede forslag lægger op til <strong>nye transmissionsledninger til og fra Sabro og Harlev</strong>, mens varmeforsyningen af Odder og Hørning fra Aarhus udgår senest i 2030.", ["aar_ff"]),
   ("Luft til vand-varmepumperne i planen øges fra 100 til 130 MW, geotermien samles på 3 lokaliteter med ca. 110 MW, og overskudsvarme fra et CO₂-fangstanlæg udskydes fra 2030 til 2035.", ["aar_ff"]),
   ("Kommunens forslag til Energiplan 2025-2045 regner med ca. 45.000 nye boliger i kommunen over de næste 20 år.", ["aar_mr"]),
  ],
  "local_take": "Kredsløb ligger ca. 700 kr. under landsgennemsnittet for et standardhus, mens alle seks mindre værker ligger over. Har du fjernvarme i Aarhus, er der sjældent penge i at skifte til varmepumpe. Varmepumpen er relevant for de få huse uden for nettet, fx i landsbyer som Lillering, Hørret og Fårup.",
  "contact": ("Kredsløb, kundeservice fjernvarme", "77 88 10 10 (hverdage kl. 9-14)", "kredslob"),
  "faq": [
   ("Hvad koster fjernvarme i Aarhus?", "Hos Kredsløb Fjernvarme koster et standardhus på 130 m² 16.229 kr. om året inkl. moms ifølge Forsyningstilsynets statistik pr. 31. januar 2026. Lystrup Fjernvarme ligger på 18.751 kr. og Tranbjerg Varmeværk på 19.549 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris", "wg_pris"]),
   ("Hvor kommer fjernvarmen i Aarhus fra?", "I dag bl.a. fra Studstrupværket, Kredsløbs eget halmfyrede kraftvarmeværk og affaldsforbrænding. Aftalen om træpillevarme fra Studstrupværket udløber i 2030, og siden oktober 2025 har Kredsløb fået 20 MW geotermisk varme fra Innargi i Skejby, som skal øges til 111 MW frem mod 2030.", ["aar_geo"]),
   ("Hvem kontakter jeg om fjernvarme på min adresse i Aarhus?", "Kredsløbs kundeservice for fjernvarme på 77 88 10 10 på hverdage kl. 9-14. Bor du i Lystrup, Løgten, Malling, Tranbjerg eller et andet område med eget værk, så kontakt værket direkte.", ["kredslob", "ft_pris"]),
  ],
}
FV_PAGE["viborg"] = {
  "kw": "fjernvarme viborg / fjernvarme viborg pris / varmepumpe viborg",
  "evidence": "Autocomplete 26/10 2026 'fjernvarme viborg': 10 forslag (bl.a. 'fjernvarme viborg kommune', 'fjernvarme viborg pris', 'viborg fjernvarme tilslutning'). 'fjernvarme bjerringbro' → 'bjerringbro fjernvarme priser'; 'fjernvarme stoholm' → 'stoholm fjernvarme priser'. 'luft til vand varmepumpe viborg' findes som forslag.",
  "intro": "I Viborg Kommune leverer 14 fjernvarmeselskaber varme, og priserne spænder fra ca. 13.400 til over 22.000 kr. om året. Samtidig har hvert sjette hus stadig naturgas, og Viborg Varme konverterer gasområder i byen et kvarter ad gangen. Her er status og tallene.",
  "status": [
   ("Kommunens varmeplan er et kort over <strong>potentielle nye fjernvarmeområder</strong> på Minimap. Den bliver til virkelighed gennem konkrete projektforslag.", ["vib_vp"]),
   ("Viborg Varme er i gang i <strong>Planetkvarteret</strong> (Merkurvej, Neptunvej og Saturnvej i Overlund) fra marts 2026 til februar 2027. <strong>Liseborgvej etape 1</strong> med op til 138 forbrugere starter i november 2026, og Gråmejsevej og Sortmejsevej følger i februar 2027.", ["vib_slip", "vib_lise"]),
   ("Senere er Engbakkevej/Nørresøvej Nord (oktober 2027), Engelsborg og Lupinmarken (2028) og Engelsborg etape B (2030) planlagt. Bor du i et af områderne, kan du ikke få tilskud fra Varmepumpepuljen.", ["vib_slip", "se_vpp"]),
   ("Byrådets mål er, at alle olie- og naturgasfyr er omstillet til vedvarende energi i 2030. Kommunen skriver til boligejere med olie- og gasfyr i områder, der ikke forventes at få fjernvarme, og som kan få tilskud.", ["vib_strat"]),
  ],
  "local_take": "Viborg Varme ligger ca. 1.900 kr. over landsgennemsnittet i Forsyningstilsynets standardhus, mens Karup og Løgstrup ligger langt under. Har du gasfyr i et af Viborg Varmes konverteringsområder, taler meget for at vente på fjernvarmen. Ligger du uden for kortet, fx i en landsby med oliefyr, er en luft til vand-varmepumpe med tilskud det oplagte valg.",
  "contact": ("Viborg Varme", "87 27 58 00 · post@viborgvarme.dk", "vib_slip"),
  "faq": [
   ("Hvad koster fjernvarme i Viborg?", "Hos Viborg Varme koster et standardhus på 130 m² med 18,1 MWh 18.854 kr. om året inkl. moms ifølge Forsyningstilsynets statistik pr. 31. januar 2026. Viborg Varme oplyser selv 15.855 kr. i 2026 for et parcelhus på 140 m² med et forbrug på 14.000 kWh.", ["ft_pris", "wg_pris", "vib_budget"]),
   ("Hvornår kommer overskudsvarmen fra Apple til Viborg?", "Ifølge Dansk Fjernvarme begynder Viborg Varme at modtage overskudsvarme fra Apples datacenter og Energinets transformerstation i Tjele i andet halvår 2027, først 12 MW og forhåbentlig 24,5 MW inden 2030.", ["vib_df"]),
   ("Kan jeg få varmepumpetilskud, hvis mit gasområde får fjernvarme?", "Nej. Varmepumpepuljen giver ikke tilskud i områder med fjernvarme eller planlagt fjernvarme. Tjek Viborg Varmes projektliste og kommunens varmeplan, før du søger.", ["se_vpp", "vib_slip", "vib_vp"]),
  ],
}

NATIONAL["/solceller/pris/"] = {
  "svc": "solceller", "crumb": "Pris",
  "kw": "solceller pris / solceller pris inkl montering",
  "evidence": "Autocomplete 'solceller pris': 'inkl montering', 'pr m2', 'med batteri', '2026', 'pr kwh'. PAA: 'Hvad koster solceller inkl. montering?', 'Kan det betale sig at få solceller i 2026?', 'Hvad koster 10m2 solceller?', 'Kan private solceller betale sig?'. Bylokale varianter ('solceller pris kolding' osv.) gav INGEN forslag i nogen af de 7 byer, så der er ingen pris-side pr. by.",
  "title": "Solceller pris 2026: hvad koster et anlæg inkl. montering?",
  "desc": "Solceller pris 2026: typisk 50.000-135.000 kr. inkl. montering. Pris pr. kWp og m², ekstraposter, tilbagebetaling og elafgift med kilder.",
  "h1": "Solceller pris 2026: hvad koster et anlæg inkl. montering?",
  "intro": "Der findes ingen officiel pris på solceller, og vi har ikke fundet kilder, der viser, at prisen afhænger af, om du bor i Kolding eller Aalborg. Det er tag, anlægsstørrelse og installatør, der flytter prisen. Her er de typiske priser for 2026 med kilder, og hvad du skal tjekke i et tilbud.",
  "sections": [
   ("Typiske priser inkl. montering", [
     ("table", ["Anlæg", "Pris inkl. montering", "Produktion pr. år", "Pris pr. kWp"],
      [["4 kWp (ca. 9-10 paneler)", "ca. 50.000-55.000 kr.", "ca. 3.800-4.200 kWh", "ca. 12.500-14.000 kr."],
       ["6 kWp (typisk parcelhus)", "ca. 90.000-95.000 kr.", "ca. 5.700-6.300 kWh", "ca. 15.000-16.000 kr."],
       ["10 kWp (stort forbrug/elbil)", "ca. 125.000-135.000 kr.", "ca. 9.500-10.500 kWh", "ca. 12.500-13.500 kr."]], ["es_sol"]),
     ("p", "Pr. m² panel svarer det til ca. 2.150-3.300 kr., fordi et anlæg fylder ca. 4,7-6 m² pr. kWp. SparEnergi skriver, at et solcelleanlæg typisk fylder 15-40 m².", ["es_sol", "se_sol"]),
     ("p", "Energisparer.dk ser typisk 20-40 % forskel mellem tilbud på det samme anlæg og anbefaler at få mindst tre tilbud.", ["es_sol"]),
   ]),
   ("Poster, der kan komme oveni", [
     ("ul", [("Stillads: typisk 4.000-12.000 kr.", ["es_sol"]), ("Ny eltavle: typisk 5.000-15.000 kr., hvis tavlen skal opgraderes.", ["es_sol"]),
             ("Inverter: typisk 8.000-18.000 kr. SparEnergi skriver, at den normalt skal udskiftes efter ca. 10 år, mens panelerne holder ca. 25 år.", ["es_sol", "se_sol"]),
             ("Løbende udgifter: omkring 500 kr. om året til netselskabet.", ["se_sol"])]),
   ]),
   ("Kan det betale sig i 2026?", [
     ("p", "Det afhænger mest af, hvor meget af strømmen du selv bruger. SparEnergi angiver en samlet besparelse på typisk 2.500-7.000 kr. om året. Salg af overskudsstrøm op til 7.000 kr. om året er skattefrit pr. ejer.", ["se_sol"]),
     ("table", ["Anlæg ved 4.000 kWh årligt forbrug", "Simpel tilbagebetalingstid"], [["2 kWp", "12 år"], ["4 kWp", "15 år"], ["6 kWp", "17 år"]], ["se_sol"]),
     ("p", "SparEnergis tabel viser, at et for stort anlæg i forhold til forbruget tjener sig langsommere hjem. Energisparer.dk regner med ca. 16 års tilbagebetaling for et 6 kWp-anlæg og en pris på ca. 0,77 kr. pr. produceret kWh over levetiden.", ["se_sol", "es_sol"]),
     ("note", "Elafgiften er nede på 0,8 øre pr. kWh (ekskl. moms) i 2026 og 2027, så den strøm, du selv bruger, sparer dig mindre i de to år. Efter gældende lov stiger afgiften igen fra 2028.", ["elafgift", "elafgift_lov"]),
   ]),
   ("Fradrag og afgifter", [
     ("ul", [("Håndværkerfradrag: op til 9.000 kr. pr. person i 2026 for arbejdslønnen, hvis betingelserne er opfyldt.", ["hvfradrag", "hvbeting"]),
             ("Har du både solceller og elbil, kan du fra 1. januar 2026 søge refusion af elafgift.", ["se_sol"]),
             ("Anlægget skal installeres af en VE-godkendt installatør og registreres hos netselskabet.", ["se_sol"])]),
   ]),
  ],
  "faq": [
   ("Hvad koster solceller inkl. montering?", "Ifølge Energisparer.dk (oktober 2026) typisk ca. 50.000-55.000 kr. for 4 kWp, 90.000-95.000 kr. for 6 kWp og 125.000-135.000 kr. for 10 kWp.", ["es_sol"]),
   ("Hvad koster 10 m² solceller?", "Med ca. 2.150-3.300 kr. pr. m² er det omkring 21.500-33.000 kr. for 10 m² panel. 10 m² svarer dog kun til ca. 2 kWp, og små anlæg er dyrere pr. kWp. Det er vores omregning, ikke en pris fra en installatør.", ["es_sol"]),
   ("Kan private solceller betale sig?", "Ofte, hvis du bruger en stor del af strømmen selv. SparEnergi angiver en samlet besparelse på typisk 2.500-7.000 kr. om året og en simpel tilbagebetalingstid på 12-17 år afhængigt af anlæggets størrelse.", ["se_sol"]),
   ("Er prisen anderledes i Jylland end på Fyn?", "Vi har ikke fundet kilder, der viser regionale prisforskelle. Prisen afhænger af tag, adgangsforhold, anlæg og installatør, så sammenlign flere tilbud.", []),
  ],
}
NATIONAL["/solceller/med-batteri/"] = {
  "svc": "solceller", "crumb": "Med batteri",
  "kw": "solceller med batteri / solceller med batteri pris",
  "evidence": "Autocomplete 'solceller med batteri': 'pris', 'inkl montering', '10 kwh', 'tilbud'. 'solceller pris' → 'solceller pris med batteri'. PAA: 'Kan det betale sig at købe solceller med batteri?', 'Hvad koster et 5 kW solcelleanlæg med batteri?', 'Hvad koster det at få solceller og batteri?', 'Hvilke solceller med batteri er bedst?'. Bylokale varianter gav ingen forslag.",
  "title": "Solceller med batteri: pris og om det kan betale sig (2026)",
  "desc": "Et batteri til solceller koster typisk 35.000-80.000 kr. ekstra. Se hvornår det kan betale sig, hvad det gør for selvforsyningen, og hvad tilbuddet skal vise.",
  "h1": "Solceller med batteri: pris og om det kan betale sig",
  "intro": "Et batteri gemmer dagens solstrøm til aftenen. Det hæver din selvforsyning markant, men det koster mange penge og holder kortere end panelerne. Her er tallene for 2026, og hvornår et batteri giver mening.",
  "sections": [
   ("Hvad koster et batteri til solceller?", [
     ("table", ["Opsætning (6 kWp)", "Typisk samlet pris", "Selvforsyning", "Tilbagebetaling"],
      [["Uden batteri", "ca. 90.000-95.000 kr.", "ca. 30-40 %", "ca. 16 år"],
       ["Med batteri (ca. 10 kWh)", "ca. 137.000-152.000 kr.", "ca. 60-80 %", "ca. 15-16 år, men batteriet holder 10-15 år"]], ["es_sol"]),
     ("p", "Energisparer.dk angiver, at et batteri typisk lægger 35.000-80.000 kr. oven i prisen, afhængigt af kapaciteten, som oftest er 5-15 kWh.", ["es_sol"]),
   ]),
   ("Kan det betale sig?", [
     ("p", "SparEnergi skriver, at et batteri ofte er en god idé, men at batterier kan være dyre, og at du bør spørge installatøren, om det kan betale sig for dig.", ["se_sol"]),
     ("p", "Med Energisparer.dk's tal er tilbagebetalingstiden omtrent den samme med og uden batteri. Men batteriet skal typisk skiftes efter 10-15 år, mens panelerne holder ca. 25 år. Det trækker regnestykket i retning af anlægget uden batteri.", ["es_sol", "se_sol"]),
     ("ul", [("<strong>Taler for et batteri:</strong> stort forbrug om aftenen og natten, fx elbil, der lader om aftenen, eller ønsket om højere selvforsyning.", ["es_sol"]),
             ("<strong>Taler imod:</strong> lavt aftenforbrug, eller at du kan flytte forbruget til dagtimerne, fx opvask og tøjvask. Det bedste for økonomien er at bruge så meget solstrøm som muligt selv.", ["se_sol"])]),
   ]),
   ("Regn på dit eget hus gratis", [
     ("p", "I to af vores byer kan du få en gratis, uvildig beregning med SolarSim: <strong>Horsens Kommune</strong> frem til 15. februar 2027 og <strong>Kolding Kommune</strong> frem til 15. september 2027. Horsens Kommune skriver, at værktøjet også vurderer, om et batteri kan betale sig.", ["hor_sol", "kol_sol"]),
   ]),
   ("Det skal tilbuddet vise", [
     ("ul", [("Batteriets brugbare kapacitet i kWh og garantien.", []),
             ("Om inverteren kan styre et batteri (hybridinverter), eller om der skal mere udstyr til.", []),
             ("Hvor stor en del af din produktion batteriet forventes at flytte fra salg til eget forbrug.", ["es_sol"]),
             ("Prisen på batteriet for sig, så du kan sammenligne med og uden.", [])]),
     ("note", "Punkterne uden kildehenvisning er vores egne anbefalinger til, hvordan tilbud kan sammenlignes.", []),
   ]),
  ],
  "faq": [
   ("Kan det betale sig at købe solceller med batteri?", "Det afhænger af dit aftenforbrug. Med Energisparer.dk's tal er tilbagebetalingen omtrent den samme med og uden batteri, men batteriet holder kun 10-15 år, så anlæg uden batteri er ofte den bedste forretning samlet set.", ["es_sol"]),
   ("Hvad koster det at få solceller og batteri?", "For et 6 kWp-anlæg med ca. 10 kWh batteri angiver Energisparer.dk typisk 137.000-152.000 kr.", ["es_sol"]),
   ("Hvad koster et 5 kW solcelleanlæg med batteri?", "Vi har ikke fundet en kilde med netop 5 kWp. Energisparer.dk angiver ca. 50.000-55.000 kr. for 4 kWp og 90.000-95.000 kr. for 6 kWp, plus typisk 35.000-80.000 kr. for et batteri. Få et konkret tilbud.", ["es_sol"]),
   ("Hvilke solceller med batteri er bedst?", "Vi rangerer ikke mærker. Sammenlign kapacitet, garanti, inverter og forventet effekt på dit eget forbrug, og bed flere installatører om tilbud på samme grundlag.", []),
  ],
}

NATIONAL["/varmepumpe/pris/"] = {
  "svc": "varmepumpe", "crumb": "Pris", "updated": ("19. november 2026", "2026-11-19"),
  "kw": "luft til vand varmepumpe pris / luft til vand varmepumpe pris inkl montering / pris inkl montering",
  "evidence": "Autocomplete 'luft til vand varmepumpe pris': 10 forslag (bl.a. 'inkl montering', 'inkl montering jylland', '200m2', '250 m2', '300 m2'). PAA: 'Hvad koster en varmepumpe til et hus på 150 m2?', 'Kan det betale sig at få en luft til vand varmepumpe?', 'Hvad koster en luft til vand varmepumpe om året?'. Bylokale varianter ('luft til vand varmepumpe pris odense' osv.) gav INGEN forslag i de 7 byer, så der er ingen pris-side pr. by.",
  "title": "Luft til vand-varmepumpe pris 2026 inkl. montering",
  "desc": "En luft til vand-varmepumpe koster typisk 90.000-150.000 kr. inkl. montering. Se driftsudgift, tilskud, ekstraposter og hvad tilbuddet skal vise.",
  "h1": "Luft til vand-varmepumpe pris inkl. montering 2026",
  "intro": "Prisen på en luft til vand-varmepumpe afhænger af husets varmebehov, dit varmesystem og hvor meget ekstra arbejde der skal til. Vi har ikke fundet kilder, der viser regionale prisforskelle i Nordjylland, resten af Jylland, på Fyn eller på Sjælland. Her er prisspændene fra to kilder, hvad varmen koster om året, og hvordan tilskuddet påvirker regnestykket.",
  "sections": [
   ("Luft til vand-varmepumpe: pris inkl. montering før og efter tilskud", [
     ("table", ["Type", "Pris inkl. montering", "Kilde"],
      [["Luft til vand", "typisk 100.000-130.000 kr.", "SparEnergi"], ["Luft til vand", "ca. 90.000-150.000 kr.", "Energisparer.dk"], ["Jordvarme", "ca. 120.000-180.000 kr.", "Energisparer.dk"], ["Luft til luft (supplement)", "ca. 12.000-25.000 kr.", "Energisparer.dk"]], ["se_vp", "es_vp"]),
     ("p", "Energisparer.dk omregner til ca. 9.000-15.000 kr. pr. kW, fra ca. 90.000 kr. for 6 kW til ca. 150.000 kr. for 16 kW. Hvor mange kW dit hus skal bruge, afhænger af varmetabet, ikke kun af antallet af kvadratmeter. Derfor bør installatøren dimensionere anlægget. Se typiske priser for et hus på 150 og 200 m² i guiden til <a href=\"/varmepumpe/luft-til-vand/\">luft til vand varmepumpe</a>.", ["es_vp", "es_l2v"]),
     ("p", "<strong>Med 2026-tilskuddet:</strong> Energisparer.dk regnede en luft til vand-varmepumpe til ca. 63.000-123.000 kr. inkl. montering, når de 27.000 kr. fra Varmepumpepuljen var trukket fra, og jordvarme til ca. 93.000-153.000 kr. Puljen er lukket nu, og tilskuddet i 2027 er ikke fastsat endnu. Prisspændene gælder <em>standardmontering</em>. Rørføring og gennemføringer over lange afstande, buffertank eller ny varmtvandsbeholder, fundament og opgradering af eltavlen er ikke altid med i grundprisen – bed om en specificeret pris, der viser, hvad der er inkluderet.", ["es_vp", "vpp_faq"]),
   ]),
   ("Pris inkl. montering på Sjælland og i Nordjylland", [
     ("p", "Prisspændene ovenfor er landsdækkende. Vi har ikke fundet offentlige kilder, der viser, at montering koster mere eller mindre i Nordjylland eller på Sjælland. Forskellen ligger i driften: Energisparer.dk regner med ca. 7.500 kr. om året i Vestdanmark og ca. 8.000 kr. i Østdanmark ved en SCOP på 3,5, fordi elprisen er forskellig i de to prisområder.", ["es_vp"]),
     ("p", "Et sjællandsk eksempel: Vordingborg Kommunes strategiske energiplan anslår, at et skift til luft til vand-varmepumpe eller jordvarme koster mellem 80.000 og 150.000 kr. inkl. installation afhængigt af husets størrelse og valg af teknologi – samme niveau som de landsdækkende prisspænd ovenfor. Planen regner med en levetid på ca. 16-20 år.", ["vor_ep"]),
     ("p", "Lokale regler, fjernvarme og tilskud i Nordjylland: <a href=\"/varmepumpe/aalborg/\">Aalborg</a> og <a href=\"/varmepumpe/hjoerring/\">Hjørring</a>. På Sjælland: <a href=\"/varmepumpe/roskilde/\">Roskilde</a>, <a href=\"/varmepumpe/koege/\">Køge</a>, <a href=\"/varmepumpe/holbaek/\">Holbæk</a>, <a href=\"/varmepumpe/slagelse/\">Slagelse</a>, <a href=\"/varmepumpe/naestved/\">Næstved</a> og <a href=\"/varmepumpe/vordingborg/\">Vordingborg</a>.", []),
   ]),
   ("Poster, du skal spørge ind til", [
     ("ul", [("Opgradering af eltavlen.", ["es_vp"]), ("Buffertank.", ["es_vp"]), ("Fundament til udedelen.", ["es_vp"]),
             ("Bortskaffelse af det gamle olie- eller gasfyr.", ["es_vp"]),
             ("Afkobling fra gasnettet, hvis du har gas. Gebyret kan dækkes af Evidas afkoblingspulje i 2026.", ["evida_afk"])]),
   ]),
   ("Hvad koster varmen om året?", [
     ("table", ["Opvarmning af 130 m² hus", "Årlig udgift til varme", "Inkl. afskrivning, service og rente"],
      [["Luft til vand med gulvvarme", "7.288 kr.", "18.463 kr."], ["Luft til vand med radiatorer", "9.386 kr.", "20.561 kr."], ["Fjernvarme (landsgennemsnit)", "16.953 kr.", "20.050 kr."], ["Gasfyr", "18.433 kr.", "23.743 kr."], ["Oliefyr", "32.388 kr.", "38.153 kr."], ["Elradiatorer", "30.974 kr.", "31.991 kr."]], ["bolius_varme"]),
     ("p", "Bolius' tal bygger på et hus på 130 m² med et forbrug på 18.100 kWh og gennemsnitspriser for de seneste 12 måneder. Energisparer.dk regner med en driftsudgift på ca. 7.500 kr. om året i Vestdanmark og ca. 8.000 kr. i Østdanmark ved en SCOP på 3,5.", ["bolius_varme", "es_vp"]),
   ]),
   ("Tilskud eller håndværkerfradrag", [
     ("p", "Varmepumpepuljen gav <strong>27.000 kr.</strong> i 2026, når en helårsbolig uden for fjernvarme skiftede olie, gas, el eller biokedel ud. Puljen er lukket, fordi alle midler er givet som tilsagn, og den forlænges i 2027 med knap 267,5 mio. kr. Får du tilskud, kan du <strong>ikke</strong> også få håndværkerfradrag for samme varmepumpe.", ["vpp_faq", "se_vpp_luk", "kefm_vpp27"]),
     ("example", "<strong>Regneeksempel (vores illustration, ikke et tilbud):</strong> En luft til vand-varmepumpe til 115.000 kr. (midt i SparEnergis spænd) minus 27.000 kr. i tilskud giver 88.000 kr. Det forudsætter, at puljen er åben med samme tilskud, at boligen opfylder kravene, og at du har tilsagn, før du skriver under. Håndværkerfradrag kan ikke lægges oveni.", ["se_vp", "vpp_faq"]),
   ]),
  ],
  "faq": [
   ("Hvad koster en luft til vand-varmepumpe inkl. montering?", "SparEnergi angiver typisk 100.000-130.000 kr., og Energisparer.dk ca. 90.000-150.000 kr. Prisen afhænger af husets varmebehov og hvor meget ekstra arbejde der skal til.", ["se_vp", "es_vp"]),
   ("Hvad er med i prisen inkl. montering?", "Prisspændene dækker typisk anlægget og standardmontering. Energisparer.dk nævner opgradering af eltavlen, lange rørføringer og gennemføringer, buffertank eller ny varmtvandsbeholder, fundament eller konsol til udedelen og bortskaffelse af det gamle fyr som de poster, der oftest kommer oveni. Få dem skrevet ind i tilbuddet.", ["es_vp"]),
   ("Hvad koster en varmepumpe til et hus på 150 m²?", "Energisparer.dk angiver som tommelfingerregel 110.000-135.000 kr. inkl. installation for et hus på 130-180 m² (8-12 kW). Effekten skal passe til husets varmetab, så bed installatøren om en beregning af varmebehovet.", ["es_l2v"]),
   ("Hvad koster en luft til vand-varmepumpe om året?", "Bolius regner med 9.386 kr. om året i varmeudgift for et 130 m² hus med radiatorer og 7.288 kr. med gulvvarme.", ["bolius_varme"]),
   ("Kan jeg få både tilskud og håndværkerfradrag?", "Nej, ikke for samme varmepumpe. SparEnergi skriver, at du ikke må få støtte fra andre offentlige ordninger, herunder det grønne håndværkerfradrag, når du får tilskud fra Varmepumpepuljen.", ["vpp_faq"]),
  ],
}
NATIONAL["/varmepumpe/tilskud/"] = {
  "svc": "varmepumpe", "crumb": "Tilskud", "updated": ("9. december 2026", "2026-12-09"),
  "kw": "varmepumpepuljen 2026 / varmepumpe tilskud",
  "evidence": "Autocomplete 'varmepumpepuljen': '2026', '2027', 'status', 'opbrugt', 'ansøgning', 'udbetaling'. 'varmepumpe tilskud': '2026', '2027', 'og håndværkerfradrag'. PAA: 'Er varmepumpepuljen 2026 opbrugt?', 'Hvornår kan man søge varmepumpepuljen?', 'Er varmepumpepuljen stadig åben?', 'Er der stadig midler i varmepumpepuljen?'. Også 'udfasning af gasfyr' og 'gasfyr til varmepumpe'.",
  "title": "Varmepumpepuljen 2026 er lukket: status og pulje i 2027",
  "desc": "Varmepumpepuljen 2026 er lukket, fordi alle midler er givet som tilsagn. Den forlænges i 2027 med knap 267,5 mio. kr. Se status, krav og hvad du gør nu.",
  "h1": "Varmepumpepuljen: lukket i 2026, forlænges i 2027",
  "intro": "Varmepumpepuljen gav 27.000 kr. til at skifte olie, gas, el eller biokedel ud med en luft til vand-varmepumpe eller jordvarme. Puljen for 2026 er lukket, fordi der er givet tilsagn for alle midlerne, og den forlænges i 2027. Her er status, de krav der gjaldt i 2026, og hvad det betyder for dig.",
  "sections": [
   ("Status pr. 9. december 2026", [
     ("note", "<strong>Puljen er lukket for ansøgninger.</strong> SparEnergi skriver, at der er givet tilsagn om tilskud for alle midler i puljen. Siden er sidst opdateret 30. november 2026.", ["se_vpp_luk"]),
     ("ul", [("Varmepumpepuljen forlænges i 2027 med knap 267,5 mio. kr., inklusive administration og afledt afgiftstab. Det skriver Klima-, Energi- og Forsyningsministeriet 14. november 2026. Hvornår puljen åbner, og hvor stort tilskuddet bliver pr. bolig, er ikke oplyst endnu.", ["kefm_vpp27"]),
             ("Der var afsat 116,9 mio. kr. i 2026, og puljen fik tilført 200 mio. kr. ekstra. Ansøgningsvinduerne i 2026 var 5. februar-11. maj og 2. juli-30. november.", ["vpp_puljer"]),
             ("TEKNIQ skrev 13. oktober 2026, at over 19.000 havde fået tilsagn for i alt 460 mio. kr.", ["vpp_tekniq"])]),
     ("p", "Har du allerede tilsagn, gælder det stadig. Tilskuddet udbetales, når projektet er afsluttet, og du har søgt om udbetaling med den rigtige dokumentation inden for fristen. Vi har senest tjekket kilderne 9. december 2026.", ["se_vpp_luk"]),
   ]),
   ("De 5 krav i 2026-puljen", [
     ("ul", [("Huset er en helårsbolig, og du ejer det selv.", ["se_vpp"]), ("Det opvarmes i dag med oliefyr, gasfyr, elvarme eller biokedel.", ["se_vpp"]),
             ("Det ligger <strong>ikke</strong> i et område med fjernvarme eller planlagt fjernvarme.", ["se_vpp"]),
             ("Du er ikke allerede i gang. Du må fx ikke have indgået en bindende aftale.", ["se_vpp"]), ("Du skifter til luft til vand eller jordvarme.", ["se_vpp"])]),
     ("p", "Tilskuddet var 27.000 kr. Var du momsregistreret og trak momsen fra, var det 21.600 kr. Tilskuddet er skattefrit for private boligejere. Vi har ikke fundet kravene til 2027-puljen endnu.", ["vpp_faq", "vpp_puljer", "kefm_vpp27"]),
     ("p", "En hyppig grund til afslag er forkerte oplysninger i BBR eller Plandata.dk. Plandata kan kun rettes af kommunen, så tjek dine oplysninger, før du søger.", ["vpp_faq"]),
   ]),
   ("Fra ansøgning til udbetaling i 2026", [
     ("ul", [("Du må gerne indhente tilbud før ansøgningen, men ikke indgå en bindende aftale eller gå i gang, før du har tilsagn.", ["vpp_ens", "vpp_faq"]),
             ("De fleste ansøgninger forventes at få svar inden for en uge. Sager, der behandles manuelt, kan tage op til 3 måneder.", ["vpp_puljer"]),
             ("Du skal søge om udbetaling senest 1 år efter tilsagnet og senest 30 dage efter, at varmepumpen er installeret. Behandlingen af udbetalingen kan tage op til 4 måneder.", ["vpp_faq"]),
             ("Du kan ikke få håndværkerfradrag for den samme varmepumpe, når du får tilskud.", ["vpp_faq"])]),
   ]),
   ("Hvor gælder puljen? Fjernvarmen i vores byer", [
     ("p", "Det afgørende krav i 2026 var, at boligen lå uden for fjernvarme og planlagt fjernvarme. Status er meget forskellig fra by til by, fx udbygger Vejle frem til 2028 og Verdo i fire byer ved Randers, mens Aalborg Kommune ikke ser mulighed for mere fjernvarme ud over Ajstrup. Se din by under <em>Fjernvarme eller varmepumpe</em> nedenfor.", ["vej_fv", "verdo_omr", "aal_fv"]),
   ]),
   ("Skifter du fra gas? Afkoblingspuljen 2026", [
     ("p", "Afkoblingspuljen dækker Evidas gebyr for at blive koblet af gasnettet, hvis du har et årligt gasforbrug på 100-6.000 m³. 2026-puljen er den sidste. Det er datoen for din opsigelse, der tæller, og midlerne fordeles efter først til mølle.", ["evida_afk"]),
   ]),
  ],
  "faq": [
   ("Er Varmepumpepuljen 2026 opbrugt?", "Ja. SparEnergi skriver, at puljen er lukket for ansøgninger, fordi der er givet tilsagn om tilskud for alle midler i puljen.", ["se_vpp_luk"]),
   ("Hvornår lukkede Varmepumpepuljen?", "Fristen var senest 30. november 2026. SparEnergis side om puljen er sidst opdateret 30. november 2026 og skriver, at den er lukket.", ["vpp_faq", "se_vpp_luk"]),
   ("Kommer der en varmepumpepulje i 2027?", "Ja. Klima-, Energi- og Forsyningsministeriet skriver 14. november 2026, at Varmepumpepuljen forlænges i 2027 med knap 267,5 mio. kr. Hvornår den åbner, og hvor stort tilskuddet bliver pr. bolig, er ikke oplyst endnu.", ["kefm_vpp27"]),
   ("Jeg har allerede tilsagn. Gælder det stadig?", "Ja. Tilskuddet udbetales, når projektet er afsluttet, og du har søgt om udbetaling med den rigtige dokumentation inden for fristen. I 2026 skulle du søge senest 1 år efter tilsagnet og senest 30 dage efter, at varmepumpen var installeret.", ["se_vpp_luk", "vpp_faq"]),
   ("Kunne man få tilskud, hvis der kommer fjernvarme i området?", "Nej. I 2026 måtte boligen hverken ligge i et område med fjernvarme eller planlagt fjernvarme.", ["se_vpp"]),
  ],
}

# ---------- daglig by-rutine 27. okt. 2026: Næstved og Silkeborg ----------
# Forsyningstilsynet, prisstatistik januar 2026 (CSV), alle værker i de to kommuner, der indgår i statistikken
FV_PRICES["naestved"] = [("Næstved Fjernvarme", "4700", "16.745", "699"), ("Fensmark Fjernvarmeværk", "4684", "18.287", "750"), ("Fuglebjerg Fjernvarmeværk", "4250", "19.125", "625"), ("Sandved-Tornemark Kraftvarmeværk", "4262", "24.124", "962")]
FV_PRICES["silkeborg"] = [("Silkeborg Varme", "8600", "18.000", "800"), ("Kjellerup Fjernvarme", "8620", "16.615", "676"), ("Ans Fjernvarmeværk", "8643", "24.643", "1.090")]
SOL_REG["naestved"] = {
  "kw": "solceller næstved kommune / solceller byggetilladelse næstved",
  "evidence": "Næstved Kommunes byggeside har et selvstændigt afsnit 'Krav til opsætning af solcelleanlæg' (tjekket 27/10 2026), og to klagesager ved Planklagenævnet om solceller i Næstved (lokalplan 101 og 102) er offentliggjort.",
  "intro": "Næstved Kommune lader dig sætte solceller op uden ansøgning på enfamilie-, sommer- og dobbelthuse, så længe panelerne følger tagets hældning. Undtagelserne er få, men klare: fredning og bevaringsværdi, krav til tagets udseende i lokalplanen og fortidsminder. Her er reglerne og to klagesager fra kommunen.",
  "sections": [
   ("Uden ansøgning: fire betingelser", [
     ("ul", [("Anlægget <strong>følger tagets hældning</strong>, enten lagt oven på det eksisterende tag eller nedfældet i taget.", ["nae_byg"]),
             ("Du har selv tjekket tinglyste servitutter, lokalplaner og andre tinglyste dokumenter for forbud mod anlægget.", ["nae_byg"]),
             ("Du har selv tjekket, at de konstruktionsmæssige regler kan overholdes.", ["nae_byg"]),
             ("Du anmelder anlægget til BBR med oplysning om effekt og størrelse.", ["nae_byg"])]),
     ("note", "Reglen gælder for enfamiliehuse, sommerhuse og dobbelthuse. Andet byggeri kræver altid ansøgning om byggetilladelse.", ["nae_byg"]),
   ]),
   ("Her kræves altid byggetilladelse", [
     ("p", "Fredede og bevaringsværdige bygninger, ejendomme hvor plangrundlaget stiller <strong>krav til tagets udseende eller farve</strong>, og arealer eller bygninger inden for <strong>fortidsmindebeskyttelseslinjen</strong>. Fritstående anlæg, fx på jorden i haven, kræver også altid tilladelse.", ["nae_byg"]),
   ]),
   ("Det skal ansøgningen indeholde", [
     ("ul", [("En beskrivelse af anlægget: fabrikat og type, effekt i kW, antal paneler og areal i m².", ["nae_byg"]),
             ("En situationsplan med anlæggets afstand til skel og en facadetegning med højde over terræn og panelernes hældning.", ["nae_byg"]),
             ("Hvis anlægget står på stativ: en redegørelse for placeringen på tag eller jord. Desuden produktdatablad.", ["nae_byg"]),
             ("Ansøgningen sendes via Byg & Miljø. I 2024 var den gennemsnitlige sagsbehandlingstid for enfamiliehuse 41 kalenderdage.", ["nae_byg"])]),
   ]),
   ("To klagesager om solceller i Næstved", [
     ("p", "<strong>Lokalplan nr. 101:</strong> Næstved Kommune gav i marts 2024 afslag på dispensation til solceller, der lå 8-10 cm over betontagstenene, fordi kommunen læste lokalplanen som et krav om nedfældning. Planklagenævnet ophævede afslaget: solcellerne flugtede med tagets geometri og stod ikke på stativ, så der krævedes ingen dispensation.", ["nae_pkn101"]),
     ("p", "<strong>Lokalplan nr. 102 (Appenæs):</strong> Lokalplanen forbyder solcellepaneler og kræver røde vingetegl. Planklagenævnet stadfæstede i februar 2026 kommunens afslag på solcelletagsten i stedet for et stråtag, fordi solcelletagsten også er omfattet af forbuddet.", ["nae_pkn102"]),
     ("note", "Læs din lokalplans præcise ordlyd, før du bestiller. Det er ordlyden, der afgør, om du skal søge.", ["nae_pkn101"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Næstved Kommune?", "Ikke på enfamilie-, sommer- og dobbelthuse, når anlægget følger tagets hældning, og servitutter og lokalplan tillader det. Fredede og bevaringsværdige bygninger, tage med krav til udseende eller farve og arealer ved fortidsminder kræver altid tilladelse.", ["nae_byg"]),
   ("Må jeg sætte solceller på jorden i haven i Næstved?", "Kun med byggetilladelse. Næstved Kommune skriver, at fritstående anlæg altid kræver ansøgning. Ansøgningen skal bl.a. have en situationsplan med afstand til skel og en redegørelse for stativet.", ["nae_byg"]),
   ("Må solcellerne ligge oven på tagstenene, hvis lokalplanen siger, de skal flugte taget?", "I en klagesag om lokalplan nr. 101 i Næstved fandt Planklagenævnet, at solceller 8-10 cm over betontagstenene flugtede med tagets geometri, fordi de ikke stod på stativ. Det afhænger dog af ordlyden i netop din lokalplan.", ["nae_pkn101"]),
   ("Hvem kontakter jeg om solceller i Næstved Kommune?", "Center for Teknik og Miljø på 55 88 61 10 eller byggesag@naestved.dk. Du kan også bestille tid til et møde med Byggesag via kommunens hjemmeside.", ["nae_byg"]),
  ],
}
SOL_REG["silkeborg"] = {
  "kw": "solceller silkeborg kommune / byggetilladelse solceller silkeborg",
  "evidence": "Silkeborg Kommunes side 'Ansøg om byggetilladelse' har et selvstændigt afsnit 'Skal jeg ansøge om opsætning af solceller?' med regler, gebyr og BBR (tjekket 27/10 2026).",
  "intro": "Silkeborg Kommune lister præcis, hvornår solceller kræver byggetilladelse, og tager 700 kr. i timen for at behandle sagen. For de fleste parcelhuse er det lokalplanen, der afgør det. Her er de fire tilfælde, gebyret, sagsbehandlingstiden og et eksempel fra Planklagenævnet.",
  "sections": [
   ("De fire tilfælde, der kræver byggetilladelse", [
     ("ul", [("Anlægget sættes op på <strong>terræn</strong>.", ["sil_byg"]),
             ("Anlægget sættes på bygninger som erhvervsbygninger, skoler, ridehaller og etageboliger, der ikke er undtaget i bygningsreglementet.", ["sil_byg"]),
             ("Anlægget er placeret <strong>for højt i forhold til afstanden til naboskel</strong>. For parcel-, række- og dobbelthuse gælder bl.a. 2,5 meter til skel.", ["sil_byg", "br18_179"]),
             ("Opsætningen kræver en <strong>ændring af tagkonstruktionen</strong>, fx fordi lasten øges. Det bør en rådgiver vurdere.", ["sil_byg"])]),
   ]),
   ("Lokalplan, byplanvedtægt og servitutter", [
     ("p", "Silkeborg Kommune beder dig undersøge, om ejendommen er omfattet af en lokalplan, byplanvedtægt eller tinglyste servitutter med bestemmelser om materialer og udseende af tagbeklædningen. Er den det, skal du søge dispensation. Planerne finder du på Silkeborglokalplaner.dk.", ["sil_byg"]),
     ("example", "Eksempel: Lokalplan nr. 132.20 for boligområdet ved Øster Bordingvej siger, at solceller kun må sættes op med tilladelse i hvert enkelt tilfælde, og at de ikke må give blændingsgener. Kommunen gav dispensation til et anlæg i 2022, og Planklagenævnet gav ikke naboen medhold i klagen.", ["sil_pkn"]),
   ]),
   ("Gebyr og sagsbehandlingstid i 2026", [
     ("ul", [("Fra 1. januar 2026 er gebyret <strong>700 kr. pr. time</strong>. Det gælder også forespørgsler, forhåndsdialoger og telefonopkald om konkrete sager. Søger du solceller sammen med et nyt hus, er der intet særskilt gebyr.", ["sil_byg"]),
             ("Kommunen oplyser en forøget sagsbehandlingstid på ca. <strong>12-14 uger</strong> for enfamiliehuse, sommerhuse og rækkehuse på grund af ekstraordinært mange ansøgninger. Servicemålet er 40 dage.", ["sil_byg"]),
             ("Du søger via Byg og Miljø og kan booke en samtale på 20 minutter med en byggesagsbehandler, før du sender.", ["sil_byg"])]),
   ]),
   ("BBR", [
     ("p", "Silkeborg Kommune skriver, at <strong>solfangere</strong> (vandbaserede anlæg) altid skal anmeldes til BBR med adresse og areal. Du retter selv BBR-oplysningerne på bbr.dk.", ["sil_byg"]),
   ]),
  ],
  "faq": [
   ("Skal jeg søge byggetilladelse til solceller på mit hus i Silkeborg?", "Kun hvis anlægget står på terræn, står for højt i forhold til naboskel eller kræver ændring af tagkonstruktionen. Anlæg på bygninger som skoler, erhverv og etageboliger kræver også tilladelse. Tjek desuden lokalplan og servitutter på Silkeborglokalplaner.dk.", ["sil_byg"]),
   ("Hvad koster det at søge om solceller i Silkeborg Kommune?", "Fra 1. januar 2026 opkræver Silkeborg Kommune 700 kr. pr. time for byggesagsbehandling, også for solceller på et eksisterende hus og for anlæg på terræn. Gebyret opkræves i to rater. Søger du sammen med et nyt hus, er der intet særskilt gebyr for solcellerne.", ["sil_byg"]),
   ("Hvor lang tid tager en byggetilladelse til solceller i Silkeborg?", "Kommunen oplyser lige nu ca. 12-14 uger for enfamiliehuse og lignende på grund af mange ansøgninger. Det nationale servicemål er 40 dage. Mangler ansøgningen oplysninger, bliver det længere.", ["sil_byg"]),
   ("Hvem kontakter jeg om solceller i Silkeborg Kommune?", "Team Byg i Teknik- og Miljøafdelingen på 89 70 14 14 eller byg@silkeborg.dk.", ["sil_byg"]),
  ],
}
FV_PAGE["naestved"] = {
  "kw": "fjernvarme næstved / næstved fjernvarme pris / varmepumpe næstved",
  "evidence": "Næstved Kommune har en egen spørgsmål og svar-side om fjernvarme, og Næstved Fjernvarme offentliggør ugentligt tilslutningsprocenten for Holsted Nord (tjekket 27/10 2026).",
  "intro": "I Næstved Kommune har under en tredjedel af husene fjernvarme, og knap lige så mange har naturgas. Flere udbygninger i Næstved by er faldet, fordi for få tilmeldte sig, og Holsted Nord har frist 30. november 2026. Her er status, de fire værkers priser og regnestykket mod en varmepumpe.",
  "status": [
   ("Næstved Kommunes status for Varmeplan 2022-2030: fjernvarme er godkendt i <strong>Næstved by, Glumsø og Karrebæk</strong>. I Fensmark er den godkendt i den sydlige del, mens to gasområder er under afklaring. I <strong>Mogenstrup</strong> kan det ikke lade sig gøre.", ["nae_fv"]),
   ("<strong>Holsted Vest</strong> (ca. 1.300 ejendomme) nåede 51 % tilmelding og <strong>Holsted Syd</strong> (ca. 270 ejendomsejere) 13 %. Begge projekter er droppet, fordi kravet er 60 % målt pr. kvadratmeter.", ["nae_vest", "nae_syd"]),
   ("I <strong>Holsted Nord</strong> (område 50), det sidste område i Næstved Fjernvarmes masterplan, var tilslutningen 8 % den 21. oktober 2026. Fristen er 30. november 2026.", ["nae_nord", "nae_syd"]),
   ("I Lille Næstved Nord nåede de to områder 35 % og 43 % og fik ikke fjernvarme. Kun Fodbygårdsvej, Marie Bregendahls Vej og Leif Panduros Vej (95 ejendomme) i den vestlige del af Lille Næstved nåede 60 %.", ["nae_lnn"]),
  ],
  "local_take": "Næstved Fjernvarme ligger lige under landsgennemsnittet, mens Sandved-Tornemark hører til de 10 % dyreste værker i landet. Har du fjernvarme, er der sjældent penge i at skifte. Har du gasfyr i et af de opgivne Holsted-områder eller i Mogenstrup, kommer fjernvarmen ikke foreløbig, og en luft til vand-varmepumpe med tilskud er det oplagte alternativ. Bor du i Holsted Nord, så vent på udfaldet efter 30. november.",
  "contact": ("Næstved Fjernvarme", "55 72 56 65 · info@naestvedfjernvarme.dk (man-tors kl. 9-15, fre kl. 9-13)", "nae_nord"),
  "faq": [
   ("Hvad koster fjernvarme i Næstved?", "Hos Næstved Fjernvarme koster et standardhus på 130 m² med 18,1 MWh 16.745 kr. om året inkl. moms ifølge Forsyningstilsynets statistik pr. 31. januar 2026. Fensmark ligger på 18.287 kr., Fuglebjerg på 19.125 kr. og Sandved-Tornemark på 24.124 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvor kommer fjernvarmen i Næstved fra?", "Næstved Fjernvarme oplyser, at ca. 87 % af varmen kommer fra affaldsforbrænding, og at planen er 99,5 % fra vedvarende energikilder i 2028. Affaldsvarmen har værket fået fra det fælleskommunale anlæg, i dag AffaldPlus, siden 1983.", ["nae_om"]),
   ("Hvor lang tid går der, fra fjernvarme er godkendt, til jeg kan blive tilsluttet?", "Næstved Kommune skriver, at fjernvarmeselskabet har 5 år fra godkendelsen til at nå frem til den sidste ejendom i området. Du skal selv tilmelde dig hos selskabet.", ["nae_fv"]),
  ],
}
FV_PAGE["silkeborg"] = {
  "kw": "fjernvarme silkeborg / silkeborg forsyning fjernvarme / varmepumpe silkeborg",
  "evidence": "Silkeborg Forsyning har projektsider for Silkeborg Syd, Voel og andre nye områder samt en spørgsmål og svar-side om fjernvarme (tjekket 27/10 2026).",
  "intro": "Silkeborg Forsyning er i gang med at lægge fjernvarme ud til Virklund, Sejs-Svejbæk, Them, Salten og Voel, og et nyt varmepumpe- og biomasseanlæg blev indviet i september 2026. Hvert femte hus i kommunen har stadig naturgas. Her er status, priserne og hvornår en varmepumpe giver mening.",
  "status": [
   ("<strong>Silkeborg Syd</strong> (Virklund, Sejs-Svejbæk, Them og Salten): projektet blev sendt i EU-udbud med frist til slutningen af august 2026. Gravearbejdet i byerne forventes at begynde i slutningen af 2026, og alt ventes færdigt i første halvår af 2029. Omkring 2.500 husstande har tilmeldt sig.", ["sil_syd", "sil_voel"]),
   ("<strong>Voel</strong> nåede 59 % tilslutning i februar 2026 (målet var 55 %). Gravearbejdet forventes at begynde i andet halvår af 2026 og vare ca. to år.", ["sil_voel"]),
   ("<strong>Resenbro og Skærbæk</strong> sagde ja med 68 % i august 2024 og er under etablering. I Høje Kejlstrup kørte der tilmeldingskampagne i 2025/2026. Knudlund er udgået af Silkeborg Syd på grund af lav tilmelding.", ["sil_faq"]),
   ("Bor du i et projektområde, kan du ikke få tilskud fra Varmepumpepuljen, fordi fjernvarmen er planlagt.", ["se_vpp"]),
  ],
  "local_take": "Silkeborg Varme ligger lidt over landsgennemsnittet, Kjellerup lidt under, og Ans hører til de 10 % dyreste værker i landet. Har du gasfyr i Silkeborg Syd eller Voel, er fjernvarmen på vej, og kampagneprisen gælder kun, til gravemaskinerne er forbi din adresse. Ligger du uden for projekterne, fx i en landsby med oliefyr, er en luft til vand-varmepumpe med tilskud det oplagte valg.",
  "contact": ("Silkeborg Forsyning", "89 20 64 00 · Tietgensvej 3, 8600 Silkeborg", "sil_kontakt"),
  "faq": [
   ("Hvad koster fjernvarme i Silkeborg?", "Hos Silkeborg Varme koster et standardhus på 130 m² med 18,1 MWh 18.000 kr. om året inkl. moms ifølge Forsyningstilsynets statistik pr. 31. januar 2026. Kjellerup Fjernvarme ligger på 16.615 kr. og Ans Fjernvarmeværk på 24.643 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvor kommer fjernvarmen i Silkeborg fra?", "Fra bl.a. biomasse, solvarme, varmepumper og kraftvarme. Solvarmeanlægget på Sejling Hede, der kom i drift i slutningen af 2016, dækker ca. 20 % af varmebehovet i Silkeborg, og i september 2026 blev et nyt varmepumpeanlæg og et biomasseanlæg til have- og parkaffald indviet.", ["sil_faq", "sil_df"]),
   ("Hvad sparer jeg ved at tilmelde mig fjernvarme i Voel til kampagnepris?", "Silkeborg Forsyning skriver, at kampagneprisen i Voel sparer 19.800 kr., og at tilbuddet bortfalder, når gravemaskinerne har gravet forbi ejendommen.", ["sil_voel"]),
  ],
}

# ---------- daglig by-rutine 28. okt. 2026: Holbæk og Slagelse ----------
# Forsyningstilsynet, prisstatistik januar 2026 (CSV): værker i de to kommuner (navne og postnr. som i statistikken)
FV_PRICES["holbaek"] = [("Mørkøv Varmeværk", "4440", "17.411", "533"), ("FORS Varme Holbæk, Jyderup", "4300", "20.181", "793"), ("FORS Varme Holbæk St. Merløse", "4370", "22.751", "935"), ("Fors Varme Holbæk Have", "4300", "23.070", "952")]
FV_PRICES["slagelse"] = [("Hashøj Kraftvarmeforsyning", "4261", "14.505", "437"), ("SK Varme", "4200", "18.283", "671")]
SOL_REG["holbaek"] = {
  "kw": "solceller holbæk kommune / byggetilladelse solceller holbæk",
  "evidence": "Holbæk Kommune har en selvstændig side om solcelle- og solfangeranlæg (opdateret 5/7 2026) og vedtog i 2011 retningslinjer for dispensation til solceller fra lokalplaner. En klagesag ved Planklagenævnet om solceller i Holbæk er offentliggjort.",
  "intro": "Holbæk Kommune skelner skarpt: solceller, der følger tagets hældning, kræver som udgangspunkt ikke byggetilladelse, mens anlæg på stativ eller på jorden altid gør. Lokalplaner om tagets udseende kan kræve dispensation. Her er reglerne, kommunens retningslinjer og en klagesag fra Holbæk.",
  "sections": [
   ("Uden byggetilladelse: panelerne følger taget", [
     ("ul", [("Anlægget sidder på taget af en <strong>privat bolig eller sekundær bygning</strong> og følger tagets hældning.", ["hol_sol"]),
             ("Du har tjekket byplanvedtægt, lokalplan, tinglyste deklarationer, grundejerforeningens vedtægter, fredning, bevaringsværdi og beskyttelseslinjer efter naturbeskyttelsesloven.", ["hol_sol"]),
             ("Panelerne giver ikke generende refleksioner hos naboerne.", ["hol_sol"]),
             ("Du sender antal paneler, areal i m² og ydelse i kW til byggesag@holb.dk til registrering i BBR.", ["hol_sol"])]),
   ]),
   ("Her kræves altid byggetilladelse", [
     ("p", "Anlæg på <strong>stativ på taget</strong> og anlæg <strong>på jorden</strong>, som kommunen regner for tekniske anlæg. I landzone skal et jordanlæg også have landzonetilladelse. På driftsbygninger kan det kræve tilladelse, selv om anlægget flugter med taget, afhængigt af størrelsen og om produktionen væsentligt overstiger eget forbrug. På visse bygninger kræves også tilladelse, hvis lasten på konstruktionen stiger mere end 5 %.", ["hol_sol"]),
   ]),
   ("Dispensation fra lokalplanen", [
     ("p", "Mange lokalplaner i Holbæk kræver matte tegl eller forbyder blanke og reflekterende materialer. Udvalget for Klima og Miljø besluttede i 2011, at kommunen kan dispensere fra den slags krav og fra arealgrænser efter en konkret vurdering og naboorientering, evt. på betingelse af antirefleksbehandlede paneler.", ["hol_disp"]),
     ("example", "Eksempel: Holbæk Kommune afslog i november 2022 27 m² solceller integreret i taget på et bevaringsværdigt hus i lokalplan nr. 3.14, der kræver røde tegltagsten. Planklagenævnet ophævede afslaget, fordi kommunen fejlagtigt mente, at den slet ikke kunne dispensere, og sendte sagen tilbage til ny behandling.", ["hol_pkn"]),
   ]),
   ("Solceller på jorden i landzone", [
     ("p", "Holbæk Kommune giver normalt landzonetilladelse til mindre solcelleanlæg til privat brug, når de står i tilknytning til de eksisterende bygninger på egen ejendom og ikke er skæmmende eller til gene for naboer. Kommunen kan stille krav om afskærmende beplantning.", ["hol_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Holbæk Kommune?", "Ikke som udgangspunkt, hvis de følger tagets hældning på en privat bolig eller sekundær bygning. Anlæg på stativ på taget og anlæg på jorden kræver altid byggetilladelse, som du søger via Byg og Miljø.", ["hol_sol"]),
   ("Må jeg sætte solceller op, hvis lokalplanen kræver matte tegl?", "Det kræver dispensation. Holbæk Kommune kan efter retningslinjer fra 2011 dispensere fra krav om matte eller ikke-reflekterende tagmaterialer efter en konkret vurdering og naboorientering, evt. mod at panelerne er antirefleksbehandlede.", ["hol_disp"]),
   ("Kan jeg få solceller på et bevaringsværdigt hus i Holbæk?", "Det kræver en konkret vurdering. I en sag om lokalplan nr. 3.14 fandt Planklagenævnet, at kommunen godt kunne dispensere fra kravet om røde tegltagsten, og sendte et afslag tilbage til ny behandling.", ["hol_pkn"]),
   ("Hvem kontakter jeg om solceller i Holbæk Kommune?", "Byggesag på byggesag@holb.dk eller kommunens hovednummer 72 36 36 36. Ansøgninger og dispensationer søges via Byg og Miljø.", ["hol_sol"]),
  ],
}
SOL_REG["slagelse"] = {
  "kw": "solceller slagelse kommune / byggetilladelse solceller slagelse",
  "evidence": "Slagelse Kommune har en side om solcelleanlæg og et administrationsgrundlag for solfangere og solcelleanlæg (rev. 19/9 2022) med regler for lokalplaner, bevarende lokalplaner og landzone (tjekket 28/10 2026).",
  "intro": "Slagelse Kommune har sit eget administrationsgrundlag for solceller. Uden lokalplan er det byggeretten i bygningsreglementet, der afgør, om du skal søge. Med lokalplan eller i de bevarende bykerner kræver det ofte dispensation. Her er reglerne, SAVE-vurderingerne og hvordan du søger.",
  "sections": [
   ("Uden lokalplan: byggeretten afgør det", [
     ("ul", [("På et tag i by- eller landzone uden lokalplan skal du ikke søge, hvis anlægget <strong>overholder byggeretten</strong> i BR18 kap. 8, bl.a. kravet om mindst 2,5 meter til skel.", ["slg_adm", "br18_179"]),
             ("Du skal selv sikre, at ingen tinglyst deklaration forhindrer anlægget, og at de konstruktive krav overholdes.", ["slg_adm"]),
             ("I sommerhusområder gælder samme princip, men skelafstanden er mindst 5 meter.", ["slg_adm"]),
             ("Anlægget skal indberettes til BBR, når det er sat op. Har det krævet byggetilladelse, sker det automatisk.", ["slg_adm", "slg_sol"])]),
   ]),
   ("Lokalplaner med krav til taget", [
     ("p", "Står der kun, at <strong>blanke eller reflekterende tagmaterialer</strong> ikke må bruges, vurderer kommunen ikke, at solceller i sig selv strider mod det, men ser på størrelse, omfang og taghældning i forhold til naboerne, normalt efter naboorientering. Kræver lokalplanen en <strong>bestemt tagdækning</strong>, fx røde teglsten, skal du søge dispensation.", ["slg_adm"]),
     ("note", "Kommunen vil have anlægget placeret symmetrisk, så tagmaterialet kan ses hele vejen rundt om det. Flere mindre felter vurderes normalt pænere end én stor flade.", ["slg_adm"]),
   ]),
   ("Bevarende lokalplaner og SAVE-værdier", [
     ("ul", [("<strong>SAVE 1-2:</strong> bygningen er fredet eller særligt bevaringsværdig, og dispensation kan normalt ikke komme på tale.", ["slg_adm"]),
             ("<strong>SAVE 3-4:</strong> kræver en helt særskilt konkret vurdering, og anlægget skal gribe mindst muligt ind i arkitekturen.", ["slg_adm"]),
             ("<strong>SAVE 5-10:</strong> der skal tages hensyn til bevaringsområdet, og der kan evt. dispenseres på visse betingelser, fx placering mod gårdrummet.", ["slg_adm"])]),
   ]),
   ("Terræn, strand og skov", [
     ("ul", [("Anlæg på terræn i <strong>landzone</strong> kræver altid landzonetilladelse.", ["slg_adm"]),
             ("Inden for <strong>strandbeskyttelseslinjen</strong> kræver det tilladelse eller dispensation efter naturbeskyttelsesloven.", ["slg_adm"]),
             ("Inden for <strong>skovbyggelinjen</strong> afgøres det konkret, om der skal dispenseres.", ["slg_adm"])]),
   ]),
   ("Sådan søger du", [
     ("p", "Byggetilladelse søges på Byg og Miljø med målfast situationsplan med afstand til skel, plan og snit med målsatte højder og en beskrivelse af anlægget. Dispensation fra en lokalplan søges på teknik@slagelse.dk. Regn med mindst 6 ugers sagsbehandling.", ["slg_adm"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Slagelse Kommune?", "Ikke på et tag uden lokalplan, hvis anlægget overholder byggeretten i bygningsreglementet og ingen deklaration forbyder det. Kræver lokalplanen en bestemt tagdækning, eller overholdes byggeretten ikke, skal du søge.", ["slg_adm"]),
   ("Kan jeg få solceller på et hus i Skælskørs eller Korsørs gamle bydel?", "Det afhænger af bygningens SAVE-værdi og den bevarende lokalplan. Ved SAVE 1-2 kan der normalt ikke dispenseres, ved SAVE 3-10 vurderer kommunen hver sag konkret.", ["slg_adm"]),
   ("Må jeg sætte solceller på jorden i haven i Slagelse?", "I byzone uden lokalplan ja, hvis byggeretten er overholdt, herunder 2,5 meter til skel. I landzone kræver alle anlæg på terræn landzonetilladelse.", ["slg_adm"]),
   ("Hvem kontakter jeg om solceller i Slagelse Kommune?", "Byggeri i Slagelse Kommune på 58 57 37 37 eller teknik@slagelse.dk. Spørgsmål om dispensation fra lokalplaner sendes også til teknik@slagelse.dk.", ["slg_byg", "slg_adm"]),
  ],
}
FV_PAGE["holbaek"] = {
  "kw": "fjernvarme holbæk / fors fjernvarme holbæk / varmepumpe holbæk",
  "evidence": "Holbæk Kommune har en side om fjernvarmeplaner (opdateret 25/3 2026), og Fors offentliggør tilslutningsprocenten for etape 1 i Holbæk by (senest 4/8 2026).",
  "intro": "I Holbæk Kommune har under hvert tiende hus fjernvarme, en af de laveste andele på dette site. Fjernvarmen til Holbæk by venter på flere tilmeldinger frem til 1. maj 2027, og der er ingen planer om nye områder. Her er status, de fire værkers priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Holbæk by, etape 1</strong> blev godkendt i marts 2024, men gennemføres kun, hvis mindst 70 % af varmegrundlaget (m²) tilmelder sig. Tilslutningen var 12,09 % den 4. august 2026.", ["hol_fv", "fors_hol"]),
   ("Kommunalbestyrelsen besluttede 17. juni 2026 at forlænge arbejdet til <strong>1. maj 2027</strong> med fokus på boligselskaber, Holbæk Sygehus og andre store varmeforbrugere.", ["hol_ext", "fors_hol"]),
   ("I <strong>Jyderup</strong> godkendte kommunen i november 2023 et anlæg med eldreven varmepumpe og solpaneler. I <strong>Mørkøv</strong> er der fjernvarme, og ledningsnettet udvides. I <strong>St. Merløse</strong> er der fjernvarme i dele af byen.", ["hol_fv"]),
   ("Holbæk Kommune skriver, at der ikke er planer om flere muligheder for fjernvarme i kommunen.", ["hol_fv"]),
  ],
  "local_take": "Mørkøv Varmeværk ligger lidt over landsgennemsnittet, mens Fors Varme Holbæk Have hører til de 10 % dyreste værker i landet. Har du gasfyr uden for de fire fjernvarmebyer, kommer fjernvarmen ikke, og en luft til vand-varmepumpe med tilskud er det oplagte valg. Bor du i etape 1 i Holbæk by, afgøres projektet senest 1. maj 2027.",
  "contact": ("Holbæk Kommune", "72 36 36 36 · Kanalstræde 2, 4300 Holbæk", "hol_fv"),
  "faq": [
   ("Hvad koster fjernvarme i Holbæk?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 23.070 kr. om året inkl. moms hos Fors Varme Holbæk Have, 20.181 kr. hos Fors i Jyderup, 22.751 kr. i St. Merløse og 17.411 kr. hos Mørkøv Varmeværk. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvor kommer fjernvarmen i Holbæk Kommune fra?", "Holbæk Kommune skriver, at fjernvarmen primært kommer fra eldrevne varmepumper. Fjernvarmen til Holbæk by skal komme fra et stort varmepumpeanlæg ved Omfartsvejen, kaldet Energibyen.", ["hol_fv"]),
   ("Hvad koster det at blive tilsluttet fjernvarme i Holbæk by?", "Fors skriver, at tilslutning koster 25.000 kr. til kampagnepris, indtil gravemaskinerne har været forbi huset, og derefter 50.000 kr. Projektet gennemføres kun, hvis 70 % af varmegrundlaget tilmelder sig.", ["fors_hol"]),
  ],
}
FV_PAGE["slagelse"] = {
  "kw": "fjernvarme slagelse / envafors fjernvarme / varmepumpe slagelse",
  "evidence": "Slagelse Kommune har en statusside om fjernvarme for hvert lokalområde, og Envafors beskriver varmeproduktionen i Slagelse og Korsør (tjekket 28/10 2026).",
  "intro": "I Slagelse Kommune bliver fjernvarmen udbygget i Slagelse by, mens projekterne i Skælskør, Vemmelev og Forlev er annulleret. Knap hvert tredje hus har fjernvarme, og næsten lige så mange har naturgas. Her er status by for by, priserne og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Slagelse NV</strong> er udrullet i 2025, og nye kunder kan stadig koble sig på. <strong>Slagelse SV</strong> nåede 61 % tilslutning og bliver realiseret.", ["slg_fv"]),
   ("<strong>Slagelse Øst</strong> (øst for Klosterbanken) er planlagt til 2027 og kræver 60 % tilslutning. De gasforsynede områder i den nordøstlige del af byen kan først få fjernvarme omkring 2029/30.", ["slg_fv"]),
   ("På <strong>Halsskov</strong> er fjernvarmen udrullet. For <strong>Svenstrup</strong> ventes en endelig afgørelse i 2029/30, dog ikke for husene langs Stibjergvej.", ["slg_fv"]),
   ("Projekterne i det centrale <strong>Skælskør</strong> (maj 2025) og i <strong>Vemmelev og Forlev</strong> (august 2025) er annulleret. I Slots Bjergby afventer udrulningen, fordi prisen fortsat er høj.", ["slg_fv"]),
  ],
  "local_take": "Hashøj Kraftvarmeforsyning i Dalmose hører til de 20 % billigste værker i landet, mens SK Varme ligger ca. 1.300 kr. over landsgennemsnittet for et standardhus. Bor du i Slagelse SV eller Øst, er fjernvarmen tæt på. I Skælskør, Vemmelev, Forlev og Sørbymagle er projekterne droppet, og en luft til vand-varmepumpe med tilskud er det oplagte valg.",
  "contact": ("Envafors", "58 36 25 00 · kontakt@envafors.dk (man-tors kl. 8-17, fre kl. 8-13)", "env_ve"),
  "faq": [
   ("Hvad koster fjernvarme i Slagelse?", "Hos SK Varme koster et standardhus på 130 m² med 18,1 MWh 18.283 kr. om året inkl. moms ifølge Forsyningstilsynets statistik pr. 31. januar 2026. Hashøj Kraftvarmeforsyning i Dalmose ligger på 14.505 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvor kommer fjernvarmen i Slagelse og Korsør fra?", "Envafors skriver, at fjernvarmen primært produceres på halm og flis samt solvarme, og at flere store varmepumper i Slagelse og Korsør leverer en voksende del. Omkring 95 % af varmen er baseret på vedvarende energi.", ["env_ve"]),
   ("Hvornår kommer der fjernvarme i det nordøstlige Slagelse?", "Ifølge Slagelse Kommune oplyser Envafors, at de gasforsynede områder i den nordøstlige del af Slagelse by først kan få fjernvarme omkring 2029/30, fordi det kræver et større forsyningsrør.", ["slg_fv"]),
  ],
}

# ---------- daglig by-rutine 29. okt. 2026: Roskilde og Sønderborg ----------
# Forsyningstilsynet, prisstatistik januar 2026 (CSV): værker i de to kommuner (navne og postnr. som i statistikken)
FV_PRICES["roskilde"] = [("Svogerslev Fjernvarmecentral", "4000", "14.575", "735"), ("Fors Varme Roskilde A/S", "4000", "18.367", "704")]
FV_PRICES["soenderborg"] = [("Sønderborg Varme A/S", "6400", "14.760", "580"), ("SONFOR Varme A/S", "6400", "23.694", "845")]
SOL_REG["roskilde"] = {
  "kw": "solceller roskilde kommune / byggetilladelse solceller roskilde",
  "evidence": "Roskilde Kommune beskriver reglerne for solceller og solfangere på enfamiliehuse på sin byggeside, solcelleanlæg på terræn i Landzonestrategien (2021) og større anlæg på en særskilt side (opdateret 26/5 2026).",
  "intro": "Roskilde Kommune kræver som udgangspunkt ingen tilladelse til solceller på det eksisterende tag på et enfamiliehus. Det er bygningsreglementets højde- og afstandsregler, lokalplanen og bevaringshensyn, der sætter grænserne. Her er reglerne, kravene til anlæg på jorden i landzone og hvordan du søger.",
  "sections": [
   ("På taget af et enfamiliehus", [
     ("ul", [("Solceller og solfangere på det <strong>eksisterende bygningstag</strong> kræver som udgangspunkt ikke tilladelse efter byggeloven.", ["ros_byg"]),
             ("Anlægget skal overholde bygningsreglementets regler om <strong>højde og afstand</strong>, bl.a. til skel.", ["ros_byg", "br18_179"]),
             ("Solceller og solfangere behandles ens: de samme regler gælder for begge.", ["ros_byg"]),
             ("Anlæg på <strong>erhvervsbygninger</strong> kræver altid byggetilladelse.", ["ros_byg"])]),
   ]),
   ("Tjek dette, før du bestiller", [
     ("p", "Roskilde Kommune beder dig gennemgå fire ting: bestemmelser i en eventuel <strong>lokalplan</strong>, <strong>tinglyste deklarationer</strong>, regler om <strong>fredning eller bevaring</strong> af bygningen og regler om <strong>naturbeskyttelse</strong>. Rammer en af dem dit hus, kan anlægget kræve tilladelse eller dispensation efter anden lovgivning.", ["ros_byg"]),
   ]),
   ("Solceller på terræn i landzone", [
     ("p", "Et mindre solcelleanlæg på jorden i landzone kræver landzonetilladelse, og større anlæg kan udløse lokalplanpligt. Kommunen lægger især vægt på, at anlægget ikke påvirker landskab, udsigter, natur eller kulturmiljøer negativt, ikke er til gene for naboer, er visuelt afskærmet og ligger i tilknytning til ejendommens øvrige bebyggelse.", ["ros_lz"]),
     ("note", "Anlæg på over 1 hektar kræver lokalplan, kommuneplantillæg og miljøvurdering, og ansøgningerne behandles i to runder om året med frist 1. marts og 1. september. Det er for solcelleparker, ikke for et anlæg i haven.", ["ros_ve"]),
   ]),
   ("Sådan søger du", [
     ("p", "Kræver anlægget tilladelse, søger du via Byg & Miljø. Skal du have dispensation fra en lokalplan, vedlægger du en dispensationsansøgning med begrundelse og ejers underskrift, og facadetegningerne skal vise eventuelle solcelleanlæg.", ["ros_tjek"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Roskilde Kommune?", "Ikke som udgangspunkt på det eksisterende tag på et enfamiliehus, hvis højde- og afstandsreglerne i bygningsreglementet overholdes. På erhvervsbygninger kræver det altid byggetilladelse, og lokalplan, deklarationer og bevaring kan kræve dispensation.", ["ros_byg"]),
   ("Hvad lægger Roskilde Kommune vægt på ved solceller på jorden i landzone?", "At anlægget ikke påvirker landskab, udsigter, natur eller kulturmiljøer negativt, ikke generer naboerne, er visuelt afskærmet og ligger i tilknytning til ejendommens øvrige bebyggelse. Det fremgår af kommunens landzonestrategi.", ["ros_lz"]),
   ("Hvad skal jeg vedlægge, hvis jeg skal have dispensation til solceller i Roskilde?", "En dispensationsansøgning med begrundelse og ejers underskrift, som sendes sammen med ansøgningen i Byg & Miljø. Facadetegningerne skal vise solcelleanlægget.", ["ros_tjek"]),
   ("Hvem kontakter jeg om solceller i Roskilde Kommune?", "Byggesag i Roskilde Kommune på byggesag@roskilde.dk eller kommunens hovednummer 46 31 30 00.", ["ros_varme"]),
  ],
}
SOL_REG["soenderborg"] = {
  "kw": "solceller sønderborg kommune / tilladelse solceller sønderborg",
  "evidence": "Sønderborg Kommune beskriver på sin side om varmekilder og energi, hvornår solceller kræver tilladelse, hvilke korttemaer man skal tjekke, og hvad en ansøgning skal indeholde (tjekket 29/10 2026).",
  "intro": "Sønderborg Kommune skelner mellem solceller direkte på tagfladen, som ikke kræver byggetilladelse, og anlæg på stativ, som altid kræver tilladelse. Om dit hus er berørt af lokalplan, bevaring, fredning, beskyttelseslinjer eller kirkelandskab, kan du se på kommunens kort. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Direkte på tagfladen: ingen byggetilladelse", [
     ("ul", [("Solceller og solfangere direkte på tagfladen af et hus kræver <strong>ikke byggetilladelse</strong>.", ["sk_sol"]),
             ("Undtaget er <strong>erhvervsbygninger, landbrugsbygninger og etageejendomme</strong>, hvor det altid kræver kommunens tilladelse.", ["sk_sol"]),
             ("Anlægget skal stadig overholde bygningsreglementet, lokalplaner og tinglyste deklarationer.", ["sk_sol"]),
             ("Er ejendommen ikke berørt af kommunens korttemaer, skal du ikke søge, men anlægget skal indberettes til BBR.", ["sk_sol"])]),
   ]),
   ("På stativ: altid tilladelse", [
     ("p", "Placerer du solcellerne eller solfangerne på <strong>stativ</strong>, fritstående eller på taget, kræver det altid kommunens tilladelse. I landzone er det en landzonetilladelse, i byzone en byggetilladelse.", ["sk_sol"]),
   ]),
   ("Tjek kortet: fem forhold kræver tilladelse", [
     ("ul", [("<strong>Fredet bygning:</strong> kræver tilladelse fra Kulturstyrelsen, og normalt kan der ikke sættes solceller op.", ["sk_sol"]),
             ("<strong>Bevaringsværdig bygning:</strong> kontakt kommunen, så bevaringsværdien ikke ødelægges.", ["sk_sol"]),
             ("<strong>Lokalplan eller byplanvedtægt:</strong> der kan være forbud, og så skal du søge dispensation. Ukomplicerede sager forsøger kommunen at svare på inden for 2 uger.", ["sk_sol"]),
             ("<strong>Arealfredning eller beskyttelseslinje:</strong> kræver en konkret ansøgning.", ["sk_sol"]),
             ("<strong>Kirkelandskab:</strong> kræver tilladelse fra Haderslev Stift. Skal sagen også have kommunens tilladelse, tilbyder kommunen at sende den videre til stiftet.", ["sk_sol"])]),
   ]),
   ("Sådan søger du", [
     ("p", "Ansøgningen skal indeholde adresse, anlæggets størrelse i m², effekt, en begrundelse for placeringen og en tegning af placeringen med angivelse af højde. Tegningen kan laves på kommunens digitale kort og sendes som pdf til byg-bolig@sonderborg.dk.", ["sk_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Sønderborg Kommune?", "Ikke når de sidder direkte på tagfladen af et hus. På stativ kræver det altid tilladelse, og på erhvervsbygninger, landbrugsbygninger og etageejendomme kræver det også kommunens tilladelse.", ["sk_sol"]),
   ("Må jeg sætte solceller op, hvis mit hus ligger i et kirkelandskab?", "Det kræver tilladelse fra Haderslev Stift. Kræver anlægget også tilladelse eller dispensation fra Sønderborg Kommune, tilbyder kommunen at sende sagen videre til stiftet.", ["sk_sol"]),
   ("Hvor hurtigt får jeg dispensation fra en lokalplan til solceller i Sønderborg?", "Ved ukomplicerede sager forsøger kommunen at give svar inden for 2 uger.", ["sk_sol"]),
   ("Hvem kontakter jeg om solceller i Sønderborg Kommune?", "Byg i Sønderborg Kommune (Kvik-Caféen) på 88 72 40 82. Ansøgninger kan sendes til byg-bolig@sonderborg.dk.", ["sk_sol"]),
  ],
}
FV_PAGE["roskilde"] = {
  "kw": "fjernvarme roskilde / fors fjernvarme roskilde / varmepumpe roskilde",
  "evidence": "Roskilde Kommune har en side om varmeforsyning (opdateret 28/9 2026) med status for Himmelev, Veddelev, Vindinge og de fire aflyste projekter, og Fors offentliggør projektstatus for Veddelev (senest 23/10 2026).",
  "intro": "I Roskilde Kommune har 44 % af husene fjernvarme, og nettet bliver udbygget i Veddelev, Himmelev og Vindinge. I Jyllinge, Viby-Dåstrup, Gadstrup-Snoldelev og Store Valby-Ågerup er projekterne aflyst. Her er status, de to værkers priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Himmelev:</strong> udrulningen er i sin afsluttende fase og ventes færdig i løbet af 2026.", ["ros_varme"]),
   ("<strong>Veddelev:</strong> gravearbejdet er i gang. Fors forventer at koble etape 1 på i varmesæsonen 2026/27 og etape 4 i foråret 2027.", ["fors_ved", "ros_varme"]),
   ("<strong>Vindinge:</strong> projektet fortsætter efter skift af entreprenør, og arbejdet genoptages, når den nye entreprenør er på plads.", ["ros_varme"]),
   ("<strong>Jyllinge, Viby-Dåstrup, Gadstrup-Snoldelev og Store Valby-Ågerup:</strong> projektgodkendelserne er bortfaldet, og områderne er tilbage på naturgas.", ["ros_varme", "ros_jyl"]),
  ],
  "local_take": "Svogerslev Fjernvarmecentral hører til de 20 % billigste værker i landet, mens Fors Varme Roskilde ligger ca. 1.400 kr. over landsgennemsnittet for et standardhus. Bor du i Jyllinge, Viby, Gadstrup eller Store Valby, kommer fjernvarmen ikke foreløbig, og en luft til vand-varmepumpe med tilskud er det oplagte valg. I Veddelev er fjernvarmen på vej.",
  "contact": ("Fors", "70 20 20 66 · fors@fors.dk", "fors_ved"),
  "faq": [
   ("Hvad koster fjernvarme i Roskilde?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 18.367 kr. om året inkl. moms hos Fors Varme Roskilde og 14.575 kr. hos Svogerslev Fjernvarmecentral. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvor kommer fjernvarmen i Roskilde fra?", "Ifølge Fors Varme Roskildes årsrapport for 2025 leveres varmen fra VEKS, primært som overskudsvarme fra kraftvarmeværket i Avedøre og fra affaldsforbrændingen hos ARGO i Roskilde. Fors producerer selv varme med en varmepumpe, der udnytter spildevand fra Bjergmarken Renseanlæg.", ["fors_aar"]),
   ("Hvad koster det at få fjernvarme i Veddelev?", "Fors skriver, at tilslutning koster 25.000 kr. til kampagnepris, hvis du tilmelder dig, før der graves på din vej, og 50.000 kr. bagefter.", ["fors_ved"]),
  ],
}
FV_PAGE["soenderborg"] = {
  "kw": "fjernvarme sønderborg / sønderborg varme / varmepumpe sønderborg",
  "evidence": "ProjectZero viser varmekilde og forsyningsselskab for hver by i Sønderborg Kommune, og Sønderborg Varme og SONFOR beskriver udbygningen mod vest og på Nordals (tjekket 29/10 2026).",
  "intro": "I Sønderborg Kommune har tre ud af fem huse fjernvarme, og Sønderborg Varme udbygger mod vest til Nybøl, Vester Sottrup, Avnbøl, Ullerup og Blans. På Nordals leverer SONFOR varmen. Her er status by for by, de to selskabers priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Nybøl og Vester Sottrup:</strong> fjernvarmen lægges ud i etaper, og de sidste etaper er planlagt til 2026.", ["sv_nyb"]),
   ("<strong>Avnbøl, Ullerup og Blans:</strong> Sønderborg Varme ventes at levere varme i Avnbøl og Ullerup i 2027 og i Blans i 2028. I Blans blev tilslutningskravet sænket fra 75 til 65 %, og 67 % er tilmeldt.", ["df_blans", "sn_blans"]),
   ("<strong>Skodsbøl:</strong> Sønderborg Varme arbejder på et projektforslag, men det afhænger af lokal opbakning.", ["pz_varme"]),
   ("<strong>Nordals:</strong> SONFOR forsyner fra Nordborg til Guderup. Projektet i Dyndved blev ikke gennemført, og i Oksbøl, Broballe, Mjels og Elstrup var tilslutningen for lav.", ["sonfor_na", "sonfor_halm"]),
  ],
  "local_take": "Sønderborg Varme hører til den billigste fjerdedel af landets værker, mens SONFOR Varme på Nordals er blandt de 10 % dyreste. Bor du i Sønderborg Varmes område eller i en af de nye byer mod vest, er fjernvarmen svær at slå. Bor du i en landsby uden fjernvarmeplaner, fx Oksbøl, Broballe eller Elstrup, er en luft til vand-varmepumpe med tilskud det oplagte valg.",
  "contact": ("Sønderborg Varme", "73 43 50 00 · post@sfjv.dk", "pz_varme"),
  "faq": [
   ("Hvad koster fjernvarme i Sønderborg?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 14.760 kr. om året inkl. moms hos Sønderborg Varme og 23.694 kr. hos SONFOR Varme. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvor kommer fjernvarmen i Sønderborg fra?", "Sønderborg Varme bygger et system med tre ben: elbaseret varme, biomasse og affaldsenergi. En elkedel på 25 MW ved kraftvarmeværket i Sønderborg ventes i drift i 2026, og værket i Gråsten får en luft-vand-varmepumpe på 13 MW i 2027. Selskabet stræber efter at være CO2-neutralt i 2029.", ["df_sv29"]),
   ("Hvor kommer fjernvarmen på Nordals fra?", "Sønderborg Forsyning (SONFOR) skrev i 2023, at fjernvarmeanlægget i Nordborg udelukkende fyrer med halm. Nettet løber fra Nordborg til Guderup.", ["sonfor_halm", "sonfor_na"]),
  ],
}

# ---------- daglig by-rutine 30. okt. 2026: Køge og Svendborg ----------
# Forsyningstilsynet, prisstatistik januar 2026 (CSV): værker i de to kommuner (navne og postnr. som i statistikken). Køge Fjernvarme (VEKS) indgår ikke i statistikken.
FV_PRICES["koege"] = [("Borup Varmeværk", "4140", "13.892", "510"), ("Køge Varme A/S", "4600", "23.912", "678")]
FV_PRICES["svendborg"] = [("Svendborg Fjernvarme", "5700", "16.486", "735"), ("Stenstrup Fjernvarme", "5771", "14.097", "570"), ("Skårup Fjernvarme", "5881", "26.627", "1.150")]
SOL_REG["koege"] = {
  "kw": "solceller køge kommune / tilladelse solceller køge",
  "evidence": "Køge Kommune beskriver reglerne for solceller og solfangere på enfamiliehuse på siden om energikilder og opvarmning, og dispensation og landzone på særskilte sider (tjekket 30/10 2026).",
  "intro": "Køge Kommune kræver som udgangspunkt ingen tilladelse til solceller eller solfangere på taget af et enfamiliehus. Det er lokalplanen og bygningsreglementet, der sætter grænserne, og ligger huset i landzone, kan det kræve landzonetilladelse. Her er reglerne og hvordan du søger.",
  "sections": [
   ("På taget af et enfamiliehus", [
     ("ul", [("Solcelle- og solfangeranlæg på taget af et <strong>enfamiliehus</strong> kræver som udgangspunkt ikke tilladelse fra kommunen.", ["koe_energi"]),
             ("Anlægget skal overholde bestemmelserne i <strong>lokalplanen</strong> og bygningsreglementet, bl.a. om højde og afstand.", ["koe_energi", "br18_179"]),
             ("Solfangere (varme) og solceller (strøm) er omfattet af de samme regler.", ["koe_energi"])]),
   ]),
   ("Når lokalplanen siger nej", [
     ("p", "Kommunalbestyrelsen kan kun <strong>i mindre grad</strong> dispensere fra en lokalplan, og der kan ikke dispenseres fra planens principper, som typisk står under formål og anvendelse. Du kan søge dispensation sammen med en ansøgning om byggetilladelse eller sende en begrundet ansøgning til tmf@koege.dk.", ["koe_disp"]),
   ]),
   ("Huse i landzone", [
     ("p", "Ligger ejendommen i landzone, kan anlægget kræve <strong>landzonetilladelse</strong>. Du kan slå op på kommunens kort, om din ejendom ligger i landzone. En ansøgning skal bl.a. indeholde en beskrivelse, et luftfoto med placering og en situationsplan.", ["koe_lz", "koe_energi"]),
     ("note", "Skal projektet kun anmeldes, har Køge Kommune 14 dage til at vurdere, om det er undtaget fra kravet om landzonetilladelse. Fristen løber først, når kommunen har alle oplysninger.", ["koe_lz"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Køge Kommune?", "Som udgangspunkt ikke på taget af et enfamiliehus. Anlægget skal dog overholde lokalplanen og bygningsreglementet, og særlige forhold kan kræve dispensation eller landzonetilladelse.", ["koe_energi"]),
   ("Kan Køge Kommune dispensere fra en lokalplan, der forbyder solceller?", "Kun i mindre grad. Der kan ikke dispenseres fra lokalplanens principper. Du søger sammen med byggeansøgningen eller med en begrundet ansøgning til tmf@koege.dk.", ["koe_disp"]),
   ("Hvad skal en ansøgning om landzonetilladelse i Køge indeholde?", "En beskrivelse af projektet, et luftfoto med placering, en situationsplan, tegninger før og efter og eventuelt fotos. Søger du for en anden, skal du vedlægge fuldmagt.", ["koe_lz"]),
   ("Hvem kontakter jeg om solceller i Køge Kommune?", "Byggesag på byg@koege.dk eller 56 67 24 55. Spørgsmål om lokalplaner går til Plan på plan@koege.dk eller 56 67 21 11.", ["koe_energi"]),
  ],
}
SOL_REG["svendborg"] = {
  "kw": "solceller svendborg kommune / byggetilladelse solceller svendborg",
  "evidence": "Svendborg Kommune beskriver på siden 'Overvejer du solceller?', hvornår anlæg på tag, landbrugsbygninger og terræn kræver bygge- eller landzonetilladelse (tjekket 30/10 2026).",
  "intro": "Svendborg Kommune kræver umiddelbart hverken byggetilladelse eller landzonetilladelse til solceller på et almindeligt parcelhus. Anlæg på terræn og på landbrugsbygninger har egne regler med grænser for areal, højde og last. Her er reglerne og hvordan du søger.",
  "sections": [
   ("På et almindeligt parcelhus", [
     ("ul", [("Solceller på et almindeligt parcelhus kræver <strong>umiddelbart ikke byggetilladelse eller landzonetilladelse</strong>.", ["svb_sol"]),
             ("Tjek om ejendommen har en <strong>lokalplan, byplanvedtægt eller tinglyste deklarationer</strong> med særlige regler for tagmateriale eller solceller.", ["svb_sol"]),
             ("På tag af andre bygninger end driftsbygninger kræver det ikke landzonetilladelse, så længe panelerne følger tagets hældning og ikke står på stativ.", ["svb_sol"])]),
   ]),
   ("Solceller i haven: grænsen går ved 40 m²", [
     ("ul", [("Et anlæg på terræn kræver ikke byggetilladelse, hvis det er <strong>under 40 m²</strong> og højst <strong>1,8 m</strong> højt på stativ.", ["svb_sol"]),
             ("Det må ikke stride mod deklarationer eller lokalplan og skal overholde naturbeskyttelseslovens afstandslinjer.", ["svb_sol"]),
             ("For at undgå landzonetilladelse skal det også ligge i nær tilknytning til bebyggelsen, højst 20 m fra hovedbygningen.", ["svb_sol"])]),
   ]),
   ("Landbrugs- og erhvervsbygninger", [
     ("p", "På eksisterende erhvervs- og landbrugsbygninger kræver solceller ikke byggetilladelse, hvis de bærende konstruktioner ikke belastes med mere end <strong>5 %</strong> ekstra, brandforholdene er uændrede, og lokalplan, deklarationer og fredning ikke er til hinder. Kommunen skriver, at de fleste anlæg på landbrugsbygninger øger lasten med mere end 5 % og derfor kræver byggetilladelse.", ["svb_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Svendborg Kommune?", "Umiddelbart ikke på et almindeligt parcelhus. Lokalplan, byplanvedtægt og tinglyste deklarationer kan dog have særlige regler for tagmateriale eller solceller.", ["svb_sol"]),
   ("Hvor store solceller må jeg sætte op i haven uden tilladelse i Svendborg?", "Under 40 m² og højst 1,8 m høje på stativ, uden at stride mod deklarationer, lokalplan og naturbeskyttelseslovens afstandslinjer. I landzone skal anlægget også ligge højst 20 m fra hovedbygningen.", ["svb_sol"]),
   ("Kræver solceller på en landbrugsbygning tilladelse i Svendborg?", "Ofte. Øger anlægget lasten på de bærende konstruktioner med mere end 5 %, kræver det byggetilladelse, og det gør de fleste anlæg på landbrugsbygninger ifølge kommunen.", ["svb_sol"]),
   ("Hvem kontakter jeg om solceller i Svendborg Kommune?", "Byg og BBR i Svendborg Kommune på 62 23 33 33.", ["svb_sol"]),
  ],
}
FV_PAGE["koege"] = {
  "kw": "fjernvarme køge / køge fjernvarme / varmepumpe køge",
  "evidence": "Køge Fjernvarme meldte 5/10 2026 ud, at projektforslaget for K05, K06 og K08 skal annulleres (FAQ opdateret 26/10 2026), og Dansk Fjernvarme beskrev 1/10 2026 det nye værk i Bjæverskov.",
  "intro": "Kun 14 % af husene i Køge Kommune har fjernvarme, og halvdelen har naturgas. Omkring Nylandsvej bliver nettet udbygget, mens projektet for kvartererne omkring midtbyen skal regnes om. I Bjæverskov er et helt nyt værk åbnet. Her er status, værkernes priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Omkring Nylandsvej (K02):</strong> gravearbejdet ved Ølsemaglevej Øst og Strandlodsvej er i gang. Forsythiavej, Tranholmsvej og Stevnsbovej er sendt i nyt udbud.", ["kfv_grav", "kfv_nyl"]),
   ("<strong>Kvartererne omkring midtbyen (K05, K06 og K08):</strong> Køge Fjernvarme vil have projektforslaget annulleret på grund af stigende renter og omkostninger og venter et nyt forslag i løbet af 2027.", ["kfv_pm"]),
   ("<strong>Bjæverskov:</strong> byens første varmeværk blev indviet 19. september 2026. 850 husstande er tilmeldt, ca. 80 % af byen, og de sidste ventes koblet på i begyndelsen af 2027.", ["df_bjae"]),
   ("<strong>Borup:</strong> Køge Kommune har VVM-screenet en ny elkedel ved Borup Varmeværk på Bækgårdsvej og vurderet, at den ikke kræver miljøvurdering.", ["koe_borup"]),
  ],
  "local_take": "Borup Varmeværk hører til de 15 % billigste værker i landet, mens Køge Varme A/S, der forsyner et mindre område i Køge, er blandt de 10 % dyreste. Køge Fjernvarme indgår ikke i Forsyningstilsynets statistik. Bor du i K05, K06 eller K08, er du fortsat i et fjernvarmeområde uden adgang til Varmepumpepuljen, så vent på det nye projektforslag, før du vælger. Uden for fjernvarmeplanerne er en luft til vand-varmepumpe det oplagte alternativ til gasfyret.",
  "contact": ("Køge Fjernvarme", "43 64 44 00 · koegefjernvarme@veks.dk", "kfv_pm"),
  "faq": [
   ("Hvad koster fjernvarme i Køge?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 13.892 kr. om året inkl. moms hos Borup Varmeværk og 23.912 kr. hos Køge Varme A/S. Landsgennemsnittet er 16.953 kr. Køge Fjernvarme indgår ikke i statistikken.", ["ft_pris"]),
   ("Hvad koster det at blive tilsluttet fjernvarme omkring Nylandsvej?", "Køge Fjernvarme skriver, at tilmeldte er omfattet af kampagneprisen på 10.000 kr. inkl. moms for 20 meter stikledning (normalpris 56.000 kr.) og sparer 50 % på effektbidraget de første 5 år.", ["kfv_nyl"]),
   ("Hvor kommer fjernvarmen i Bjæverskov fra?", "Fra Energinets transformerstation lige vest for byen. Værket henter ca. 40 °C varmt vand fra stationens køling, og to varmepumper løfter det til ca. 70 °C. En gaskedel på 6 MW er backup.", ["df_bjae"]),
  ],
}
FV_PAGE["svendborg"] = {
  "kw": "fjernvarme svendborg / svendborg fjernvarme / varmepumpe svendborg",
  "evidence": "Svendborg Kommune beskriver fjernvarmen og Varmeplan 2030 på sin side om fjernvarme, og Svendborg Fjernvarme viser planen for nye områder (tjekket 30/10 2026). Dansk Fjernvarme beskrev 8/5 2026 selskabets nye produktion.",
  "intro": "I Svendborg Kommune har kun hvert fjerde hus fjernvarme, som produceres på værkerne i Svendborg, Skårup og Stenstrup. Svendborg Fjernvarme vil udbygge i flere bydele, men først skal en ny stor varmepumpe i drift. Her er status, de tre værkers priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Ny produktion på Bodøvej:</strong> en 25 MW varmepumpe, en 25 MW elkedel og en ny akkumuleringstank ventes i fuld drift fra midten af 2028. Svendborg Fjernvarme skriver, at det er en forudsætning for at udbrede fjernvarmen.", ["df_svb"]),
   ("<strong>Svendborg by:</strong> planen omfatter boliger i Nordøst (ca. 576), Sydøst (ca. 432), Tved (ca. 411), Øst og Christiansminde (ca. 445) samt Ryttermarken, Frederiksø og Kogtved. Selskabet regner med omkring fem år i alt.", ["sfv_ud"]),
   ("<strong>Ollerup, Vester Skerninge og Ulbølle:</strong> ikke længere udlagt til fjernvarme, fordi projektet blev langt dyrere end ventet. Området er nu individuel varmeforsyning.", ["svb_oll"]),
   ("<strong>Lundeborg:</strong> fjernvarmeprojektet fra maj 2024 blev annulleret i november 2025, og området er udlagt til individuel varmeforsyning.", ["svb_lund"]),
  ],
  "local_take": "Stenstrup Fjernvarme hører til de 20 % billigste værker i landet, og Svendborg Fjernvarme ligger under landsgennemsnittet, mens Skårup Fjernvarme er blandt de 5 % dyreste. Bor du i en af de bydele, Svendborg Fjernvarme vil udbygge til, kan det betale sig at vente på tilbuddet. Bor du i Ollerup, Vester Skerninge, Ulbølle eller Lundeborg, er en luft til vand-varmepumpe med tilskud det oplagte valg.",
  "contact": ("Svendborg Fjernvarme", "62 21 33 21 · info@svendborgfjernvarme.dk", "sfv_ud"),
  "faq": [
   ("Hvad koster fjernvarme i Svendborg?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 16.486 kr. om året inkl. moms hos Svendborg Fjernvarme, 14.097 kr. hos Stenstrup Fjernvarme og 26.627 kr. hos Skårup Fjernvarme. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvor kommer fjernvarmen i Svendborg fra?", "Svendborg Fjernvarme har i dag en 16 MW ammoniak-varmepumpe, en 25 MW elkedel, tre gasmotorer og gaskedler. Cirka en tredjedel af varmen kommer fra gas, og selskabet vil nedbringe gasandelen fra ca. 35 til ca. 5 %.", ["df_svb"]),
   ("Hvorfor kan Svendborg Fjernvarme ikke bare udvide nu?", "Selskabet forklarer, at projektbekendtgørelsen hidtil har stået i vejen, fordi fossile brændsler har udgjort for stor en del af produktionen. De nye elektriske anlæg er en forudsætning for at udbrede fjernvarmen til nye områder.", ["df_svb"]),
  ],
}

# ---------- daglig by-rutine 31. okt. 2026: Faaborg og Aabenraa ----------
# Forsyningstilsynet, prisstatistik januar 2026 (CSV): værker i de to kommuner (navne og postnr. som i statistikken).
FV_PRICES["faaborg"] = [("Kværndrup Fjernvarme", "5772", "9.256", "468"), ("Midtfyns Fjernvarme (Ringe)", "5750", "15.766", "731"), ("FFV Varme A/S", "5750", "18.548", "862")]
FV_PRICES["aabenraa"] = [("Aabenraa - Rødekro Fjernvarme", "6200", "11.624", "511"), ("Hjordkær Fjernvarmeværk", "6230", "15.881", "660"), ("Padborg Fjernvarme", "6330", "16.318", "687"), ("Løjt Kirkeby Fjernvarmeselskab", "6200", "18.119", "766"), ("Genner, Hellevad og Hovslund Forenede Kraftvarmeværker", "6230", "19.129", "695")]
SOL_REG["faaborg"] = {
  "kw": "solceller faaborg-midtfyn kommune / byggetilladelse solceller faaborg",
  "evidence": "Faaborg-Midtfyn Kommune beskriver på siden 'El og varme', hvilke solcelleanlæg der kræver byggetilladelse, hvornår en lokalplan kræver dispensation, og hvad der skal meldes til BBR (tjekket 31/10 2026).",
  "intro": "Faaborg-Midtfyn Kommune kræver ikke byggetilladelse til solceller på den eksisterende tagkonstruktion af et parcelhus, dobbelthus, rækkehus eller sommerhus, når byggeretten er overholdt. Anlæg på terræn kræver altid tilladelse, og en lokalplan kan kræve dispensation. Her er reglerne og hvordan du søger.",
  "sections": [
   ("På taget af dit hus: ingen byggetilladelse", [
     ("ul", [("Solceller på den <strong>eksisterende tagkonstruktion</strong> af et enfamiliehus, dobbelthus, rækkehus eller sommerhus kræver ikke byggetilladelse.", ["fmk_elv"]),
             ("På <strong>flade tage</strong> på boliger må anlægget være op til 1,5 m højt uden byggetilladelse.", ["fmk_elv"]),
             ("Anlægget skal overholde byggeretten, fx det skrå højdegrænseplan og mindst 2,5 m til skel ved enfamiliehuse. Kan det ikke overholdes, kræver det byggetilladelse.", ["fmk_elv", "br18_179"])]),
   ]),
   ("Det kræver altid byggetilladelse", [
     ("ul", [("Solceller på <strong>terræn</strong>, fx i haven.", ["fmk_elv"]),
             ("Solceller på taget af <strong>erhvervsbygninger, etageboliger og landbrugsbygninger</strong>.", ["fmk_elv"]),
             ("I landzone kræver et anlæg på terræn også <strong>landzonetilladelse</strong>, og det skal normalt placeres i tilknytning til ejendommens bebyggelse.", ["fmk_elv"])]),
   ]),
   ("Lokalplan: dispensation ved mere end 75 % af tagfladen", [
     ("p", "Lokalplaner og byplanvedtægter har ofte regler om tagets materiale, farve og refleksioner. Du skal søge dispensation, hvis planen er bevarende, skal sikre et ensartet arkitektonisk udtryk, eller kræver bestemte tagmaterialer eller farver og anlægget fylder <strong>mere end 75 % af den enkelte tagflade</strong>. Ansøgningen sendes via Byg og Miljø med en begrundelse, oplysninger om anlægget og en tegning af placeringen.", ["fmk_elv"]),
   ]),
   ("Servitutter, fredning og kysten", [
     ("ul", [("Tjek at der ikke er <strong>tinglyste servitutter</strong>, som forhindrer solceller. Ved servitutter kontakter du den påtaleberettigede.", ["fmk_elv"]),
             ("En <strong>fredet bygning</strong> kræver tilladelse fra Kulturstyrelsen, og en bevaringsværdig bygning kræver en konkret vurdering hos BYG.", ["fmk_elv"]),
             ("Inden for <strong>strandbeskyttelseslinjen</strong> kræver solceller altid tilladelse fra Kystdirektoratet.", ["fmk_elv"])]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Faaborg-Midtfyn Kommune?", "Ikke på den eksisterende tagkonstruktion af et enfamiliehus, dobbelthus, rækkehus eller sommerhus, når byggeretten er overholdt. Solceller på terræn og på erhverv, etageboliger og landbrugsbygninger kræver byggetilladelse.", ["fmk_elv"]),
   ("Hvornår skal jeg søge dispensation fra lokalplanen til solceller i Faaborg-Midtfyn?", "Bl.a. hvis lokalplanen er bevarende, skal sikre et ensartet udtryk, eller kræver bestemte tagmaterialer eller farver og anlægget fylder mere end 75 % af tagfladen. Du søger via Byg og Miljø.", ["fmk_elv"]),
   ("Må jeg sætte solceller op på et hus tæt ved kysten i Faaborg?", "Ligger ejendommen inden for strandbeskyttelseslinjen, kræver det altid tilladelse fra Kystdirektoratet, før du sætter solceller op.", ["fmk_elv"]),
   ("Hvem kontakter jeg om solceller i Faaborg-Midtfyn Kommune?", "BYG i Faaborg-Midtfyn Kommune på byg@fmk.dk eller 72 53 21 04.", ["fmk_byg"]),
  ],
}
SOL_REG["aabenraa"] = {
  "kw": "solceller aabenraa kommune / tilladelse solceller aabenraa",
  "evidence": "Aabenraa Kommune beskriver på siden om solenergianlæg og siden om byggetilladelse, hvordan man undersøger reglerne og søger via Byg og Miljø (tjekket 31/10 2026). Kommunens vejledning til Byg og Miljø viser, hvilke forhold på grunden portalen tjekker.",
  "intro": "Aabenraa Kommune beder husejere undersøge byggelovgivningen og en eventuel lokalplan, før de sætter solceller op, og henviser til vejledningen 'Gode råd inden du opsætter solenergianlæg'. Kræver anlægget tilladelse, søger du i Byg og Miljø, som også viser bindinger på din grund. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Tjek byggelovgivning og lokalplan først", [
     ("ul", [("Når du vil sætte et solenergianlæg op, skal du være opmærksom på de forhold i <strong>byggelovgivningen og en eventuel lokalplan</strong>, som skal overholdes.", ["abr_sol"]),
             ("Kommunens vejledning <strong>'Gode råd inden du opsætter solenergianlæg'</strong> samler de generelle retningslinjer, byggeloven og lokalplanforhold.", ["abr_sol"]),
             ("Bygningsreglementet kræver, at solceller ved parcel-, række- og dobbelthuse holder <strong>mindst 2,5 m til skel</strong> mod nabo, sti og vej.", ["br18_179"])]),
   ]),
   ("Byg og Miljø viser bindinger på din grund", [
     ("p", "Under <strong>Forhold på projektstedet</strong> i Byg og Miljø kan du klikke dig gennem fire faner: lokal- og kommuneplaner, bygge- og beskyttelseslinjer, fredning og forurening. Her ser du fx, om projektet kræver dispensation fra en lokalplan, og kommunen skriver, at det kan have stor betydning for både sagsbehandlingstiden og afgørelsen.", ["abr_bom"]),
   ]),
   ("Når anlægget kræver tilladelse", [
     ("ul", [("Ansøgningen sendes digitalt via <strong>Byg og Miljø</strong>, hvor du også får oplyst, hvilke bilag der skal med.", ["abr_byg"]),
             ("Alle bilag skal være i pdf-format, gemt enkeltvis og navngivet efter indholdet, fx situationsplan eller facade.", ["abr_byg"]),
             ("Søger en installatør for dig, giver du fuldmagt i Byg og Miljø. Kommunen opkræver et <strong>byggesagsgebyr efter tidsforbrug</strong>.", ["abr_byg"])]),
   ]),
   ("Sikkerhed og installation", [
     ("p", "Elinstallationen skal altid udføres af en <strong>autoriseret elinstallatør</strong>. Kommunen gør desuden opmærksom på Sikkerhedsstyrelsens advarsel fra 2013 om brandfare ved solcellesystemet Scheuten Solar Multisol (typerne P6-48, P6-54, P6-60 og P6-66).", ["abr_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Aabenraa Kommune?", "Det afhænger af byggelovgivningen og en eventuel lokalplan for ejendommen. Kommunen henviser til vejledningen 'Gode råd inden du opsætter solenergianlæg', og i Byg og Miljø kan du se, om der er en lokalplan eller andre bindinger.", ["abr_sol", "abr_byg"]),
   ("Hvordan ser jeg, om min grund i Aabenraa har en lokalplan eller fredning?", "Start en ansøgning i Byg og Miljø og vælg adressen. Under 'Forhold på projektstedet' viser portalen lokal- og kommuneplaner, bygge- og beskyttelseslinjer, fredning og forurening.", ["abr_bom"]),
   ("Hvad koster det at søge om tilladelse til solceller i Aabenraa?", "Kommunen opkræver et byggesagsgebyr efter den tid, der bliver brugt på sagen. Taksterne står i kommunens gebyrvedtægt.", ["abr_byg"]),
   ("Hvem kontakter jeg om solceller i Aabenraa Kommune?", "Team Byg i Aabenraa Kommune på 73 76 73 47 eller byg@aabenraa.dk.", ["abr_sol"]),
  ],
}
FV_PAGE["faaborg"] = {
  "kw": "fjernvarme faaborg / ffv varme faaborg / varmepumpe faaborg",
  "evidence": "FFV Varme beskriver status for Faaborg nordvest, landsbyerne og Korinth på sin side om fjernvarmeprojekter (tjekket 31/10 2026), og Faaborg-Midtfyn Kommune godkendte 10/12 2025 aflysningen af projektet i Korinth.",
  "intro": "Kun hvert tredje hus i Faaborg-Midtfyn Kommune har fjernvarme, som leveres af FFV Varme, Midtfyns Fjernvarme, Kværndrup Fjernvarme og Fjernvarme Fyn. Flere udvidelser er sat på pause eller aflyst, fordi for få har tilmeldt sig. Her er status, værkernes priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Faaborg by:</strong> FFV Varme lægger en ny fjernvarmeledning på Rugagervej fra Råmosevej til området ved Røde Kro som led i moderniseringen af nettet. Arbejdet ventes færdigt i slutningen af november 2026.", ["ffv_rug"]),
   ("<strong>Faaborg nordvest</strong> (bl.a. Saugstedgårdsvej, Bjernevej, Kildevej og Frydensbergvej): udvidelsen er sat midlertidigt på pause, fordi de lave gaspriser gør det svært at nå den nødvendige tilslutning.", ["ffv_proj"]),
   ("<strong>Brobyværk, Vester Åby, Horne, Falsled og Millinge/Svanninge:</strong> projekterne er sat på pause i ca. et år. I <strong>Espe</strong> nåede FFV omkring 86 % af de nødvendige tilslutninger, og projektet er afsluttet.", ["ffv_pause", "ffv_proj"]),
   ("<strong>Korinth:</strong> kun 126 forhåndstilmeldinger mod de 348, projektet krævede. Kommunen godkendte 10. december 2025, at projektet aflyses.", ["fmk_kor"]),
  ],
  "local_take": "Kværndrup Fjernvarme hører til de 2 % billigste værker i landet, og Midtfyns Fjernvarme i Ringe ligger under landsgennemsnittet, mens FFV Varme, der forsyner Faaborg, ligger over. Bor du i Korinth eller Espe, er en luft til vand-varmepumpe med tilskud det oplagte valg. Bor du i en af de landsbyer, hvor projektet er sat på pause, så følg FFV's udmeldinger: tilskuddet til en varmepumpe bortfalder først, hvis et fjernvarmeprojekt bliver godkendt og sat i gang.",
  "contact": ("FFV Varme A/S", "62 61 16 66 · ffv@ffv.dk", "ffv_proj"),
  "faq": [
   ("Hvad koster fjernvarme i Faaborg-Midtfyn?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 18.548 kr. om året inkl. moms hos FFV Varme, 15.766 kr. hos Midtfyns Fjernvarme og 9.256 kr. hos Kværndrup Fjernvarme. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvorfor blev fjernvarmen i Korinth aflyst?", "Projektet krævede mindst 348 tilslutninger ud af 487 bygninger, men i sensommeren 2025 havde kun 126 meldt sig. En ny beregning viste et samfundsøkonomisk underskud på ca. 40 mio. kr. i forhold til luft til vand-varmepumper over 20 år.", ["fmk_kor"]),
   ("Hvad tilbød Midtfyns Energi i Ringe i 2026?", "Boligejere i Ringe, Ryslinge, Fjellerup og Gislev, der tilmeldte sig senest 1. juni 2026, fik 10.000 kr. i rabat, så tilslutningen kostede 21.250 kr.", ["df_mfe"]),
  ],
}
FV_PAGE["aabenraa"] = {
  "kw": "fjernvarme aabenraa / aabenraa fjernvarme / varmepumpe aabenraa",
  "evidence": "Aabenraa Fjernvarme viser tidsplaner for Bolderslev (opdateret 21/10 2026) og Varnæs (20/8 2026) og priser og konverteringsbidrag for 2026 på sin hjemmeside (tjekket 31/10 2026).",
  "intro": "Halvdelen af husene i Aabenraa Kommune har fjernvarme, og Aabenraa Fjernvarme er blandt de billigste værker i landet. Nettet bliver lige nu udbygget til Bolderslev og Varnæs, men i de nye områder kommer et årligt konverteringsbidrag oven i prisen. Her er status, værkernes priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Bolderslev:</strong> første spadestik på transmissionsledningen blev taget 4. maj 2026, og ledningen ventes færdig i december 2026. De første forbrugere ventes at få fjernvarme i 1. kvartal 2027, og en ny fjernvarmecentral er under opførelse.", ["afv_bol", "afv_bol_op"]),
   ("<strong>Varnæs:</strong> den sydlige del er færdig, og arbejdet i den nordlige del begyndte 6. juli 2026. Kommende kunder får en sms, når de kan koble på.", ["afv_var"]),
   ("<strong>Varnæs, Bovrup og Bolderslev</strong> betaler et konverteringsbidrag på 3.700 kr. om året, og <strong>Tinglev</strong> et transmissionsbidrag på 22,50 kr. pr. opvarmet m². Hvornår bidragene udfases, kan værket ikke love på forhånd.", ["afv_pris"]),
   ("<strong>Tumbøl og Felsted:</strong> overskudsvarme fra gasmotorerne på en biogasgård i Tumbøl bliver nu sendt ud i fjernvarmenettet.", ["afv_gylle"]),
  ],
  "local_take": "Aabenraa - Rødekro Fjernvarme er nr. 15 af 374 værker i Forsyningstilsynets statistik regnet fra det billigste, og Hjordkær og Padborg ligger under landsgennemsnittet, mens Løjt Kirkeby og Genner, Hellevad og Hovslund ligger over. I Varnæs, Bovrup og Bolderslev skal konverteringsbidraget med i regnestykket. Uden for fjernvarmeområderne er en luft til vand-varmepumpe det oplagte alternativ til gasfyret, men vælg en støjsvag model og placér udedelen med omtanke.",
  "contact": ("Aabenraa Fjernvarme", "74 62 40 98 · info@aabenraa-fjernvarme.dk", "afv_pris"),
  "faq": [
   ("Hvad koster fjernvarme i Aabenraa?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 11.624 kr. om året inkl. moms hos Aabenraa - Rødekro Fjernvarme, 15.881 kr. hos Hjordkær, 16.318 kr. hos Padborg og 18.119 kr. hos Løjt Kirkeby. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvad betaler et hus på 125 m² hos Aabenraa Fjernvarme?", "Værkets eget eksempel for 2026: 13,4 MWh til 511 kr. pr. MWh (6.847 kr.), fastbidrag 12,50 kr. pr. m² (1.563 kr.) og abonnement 750 kr., i alt 9.160 kr. om året inkl. moms. I konverteringsområderne kommer konverteringsbidraget oveni.", ["afv_pris"]),
   ("Hvornår får Bolderslev fjernvarme?", "Aabenraa Fjernvarme venter, at de første forbrugere i Bolderslev får fjernvarme i 1. kvartal 2027. Tidsplanen for gravearbejdet i byen opdateres løbende.", ["afv_bol"]),
  ],
}

# ---------- daglig by-rutine 1. nov. 2026: Herning og Greve ----------
# Forsyningstilsynet, prisstatistik januar 2026 (CSV): værker i de to kommuner (navne og postnr. som i statistikken).
FV_PRICES["herning"] = [("Vildbjerg Varme A/S", "7480", "9.255", "300"), ("Verdo Varme Herning", "8920", "13.045", "462"), ("Kibæk Varmeværk", "6933", "13.096", "368"), ("Sunds Vand- og Varmeværk", "7451", "13.996", "593"), ("Aulum Fjernvarme", "7490", "15.312", "375"), ("Ørnhøj-Grønbjerg Kraftvarmeværk", "6973", "20.377", "718")]
FV_PRICES["greve"] = [("Greve Fjernvarme A.m.b.a.", "2670", "14.432", "522"), ("Mosede Fjernvarmeværk a.m.b.a.", "2670", "21.594", "1028")]
SOL_REG["herning"] = {
  "kw": "solceller herning kommune / byggetilladelse solceller herning",
  "evidence": "Herning Kommune beskriver på siden 'Solceller, jordvarme og vindmøller', hvornår solceller kræver tilladelse, hvad der gælder for anlæg på terræn og i landzone, og hvordan man søger (tjekket 1/11 2026).",
  "intro": "Herning Kommune kræver ikke tilladelse efter byggeloven til solceller, der monteres fladt på den eksisterende tagkonstruktion, hvis anlægget højst øger lasten med 5 %. Anlæg på jorden kræver altid tilladelse, og i landzone også landzonetilladelse. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Fladt på taget: højst 5 % ekstra last", [
     ("ul", [("Paneler, der monteres <strong>fladt på en eksisterende tagkonstruktion</strong>, kræver ikke tilladelse efter byggeloven, hvis anlæggets samlede vægt højst er 5 % af tagkonstruktionens nuværende last.", ["her_sol"]),
             ("Kan det eftervises, hører projektet ikke under en konstruktionsklasse, og så er byggetilladelse ikke nødvendig.", ["her_sol"]),
             ("Kommunen anbefaler altid at sende <strong>skitser og en beregning</strong> af påvirkningen via Byg og Miljø, så den kan vurdere, om anlægget kræver tilladelse.", ["her_sol"])]),
   ]),
   ("Regler, du stadig skal overholde", [
     ("ul", [("Anlægget må ikke stride mod <strong>bygningsreglementet, lokalplaner eller byplanvedtægter</strong>.", ["her_sol"]),
             ("Tjek også <strong>tinglyste deklarationer</strong>, fredede bygninger og lokale grundejervedtægter.", ["her_sol"]),
             ("Kræver et byggearbejde ikke tilladelse, er det ejerens eget ansvar, at det overholder bygningsreglementet og anden lovgivning.", ["her_br18"]),
             ("Bygningsreglementet kræver, at solceller ved parcel-, række- og dobbelthuse holder <strong>mindst 2,5 m til skel</strong> mod nabo, sti og vej.", ["br18_179"])]),
   ]),
   ("Solceller på jorden og i landzone", [
     ("p", "Et anlæg på terræn kræver tilladelse fra kommunen og må højst stå <strong>20 m fra ejendommens samlede bygninger</strong>. Det gælder kun mindre anlæg til eget forbrug. I landzone skal anlæg til eget forbrug som udgangspunkt placeres på tagflader, og et mindre anlæg på terræn kræver <strong>landzonetilladelse</strong>. Du søger i Byg og Miljø under ansøgningstypen 'Planmæssig forespørgsel'.", ["her_sol"]),
   ]),
   ("Genskin og naboer", [
     ("p", "Solen kan reflekteres fra blanke flader på panelerne og genere naboerne. Herning Kommune anbefaler, at du lader <strong>leverandøren vurdere risikoen for genskin</strong>. Er du i tvivl, om et anlæg må sættes op, kan du ringe til kommunen på 96 28 80 15.", ["her_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Herning Kommune?", "Ikke når panelerne monteres fladt på den eksisterende tagkonstruktion og højst øger lasten med 5 %. Solceller på terræn kræver tilladelse, og i landzone også landzonetilladelse.", ["her_sol"]),
   ("Hvordan søger jeg om solceller på jorden i Herning?", "I Byg og Miljø under 'Planmæssig forespørgsel'. Anlægget må højst stå 20 m fra bygningerne og kun levere strøm til eget forbrug.", ["her_sol"]),
   ("Hvad skal en ansøgning om solceller i Herning indeholde?", "Relevant tegningsmateriale i pdf-format, der viser anlæggets størrelse og placering. Søger du for en anden, skal ejeren give fuldmagt i Byg og Miljø.", ["her_sol", "her_soeg"]),
   ("Hvem kontakter jeg om solceller i Herning Kommune?", "Byggesag i Herning Kommune på 96 28 80 15 eller byggesag@herning.dk.", ["her_sol"]),
  ],
}
SOL_REG["greve"] = {
  "kw": "solceller greve kommune / byggetilladelse solceller greve",
  "evidence": "Greve Kommunes 'Tjekliste før opsætning af solceller' (rev. 21.11.2019) og siden 'Skal du søge byggetilladelse?' beskriver, hvornår solceller kræver tilladelse, hvad lokalplanen betyder, og hvad der skal meldes til BBR (tjekket 1/11 2026).",
  "intro": "Greve Kommune kræver ikke byggetilladelse til solceller på et skråt tag eller en facade af et enfamilie- eller rækkehus, når bygningsreglementets højder og afstande holdes. Anlæg på terræn og på erhverv kræver altid tilladelse, og over ca. 75 % af en tagflade skal sagen behandles efter lokalplanen. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Skråt tag på parcel- og rækkehuse: ingen byggetilladelse", [
     ("ul", [("Anlæg på <strong>facaden eller et tag, der ikke er fladt</strong>, på et enfamilie- eller rækkehus kræver ikke tilladelse eller anmeldelse efter byggeloven.", ["gre_tjek"]),
             ("Anlægget skal holde sig inden for <strong>BR18 § 177</strong> om højder og afstande.", ["gre_tjek"]),
             ("Anlæg på <strong>terræn</strong> og på erhvervsbyggeri kræver altid byggetilladelse.", ["gre_tjek"])]),
   ]),
   ("Lokalplan: over 75 % af en tagflade skal behandles", [
     ("p", "Greve Kommune vurderer, at solceller på op til ca. 75 % af en enkelt tagflade ikke er et nyt tag. Fylder anlægget mere, skal sagen som udgangspunkt behandles efter lokalplanen, og du sender en underskrevet ansøgning til byg@greve.dk med en <strong>målfast facadetegning</strong> og anlæggets størrelse i m². Afgørelsen træffes <strong>uden gebyr</strong>, fordi sagen behandles efter planloven.", ["gre_tjek"]),
   ]),
   ("Antirefleks, bevarende lokalplaner og fredning", [
     ("ul", [("Kommunen anbefaler <strong>antirefleksbehandlede</strong> paneler. Forbyder lokalplanen blanke og reflekterende tagmaterialer, er antirefleks et krav.", ["gre_tjek"]),
             ("Er du omfattet af en <strong>bevarende lokalplan</strong>, skal du sende en ansøgning til byg@greve.dk, og kommunen vurderer den konkret.", ["gre_tjek"]),
             ("Er bygningen <strong>bevaringsværdig eller fredet</strong>, eller ændrer anlægget bygningens udseende væsentligt, kræver det tilladelse.", ["gre_byg"])]),
   ]),
   ("Meld anlægget til BBR", [
     ("p", "Solceller og solfangere skal meldes til Bygnings- og Boligregistret på <strong>bbrteam@greve.dk</strong>. Mailen skal indeholde anlæggets størrelse (antal paneler og m²) og ydelsen i kWp.", ["gre_tjek"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Greve Kommune?", "Ikke på et skråt tag eller en facade af et enfamilie- eller rækkehus, når BR18's højder og afstande holdes. Solceller på terræn og på erhvervsbyggeri kræver altid byggetilladelse.", ["gre_tjek"]),
   ("Hvad hvis solcellerne dækker næsten hele taget i Greve?", "Over ca. 75 % af en enkelt tagflade skal sagen som udgangspunkt behandles efter lokalplanen. Send ansøgning, facadetegning og anlæggets størrelse til byg@greve.dk. Afgørelsen er uden gebyr.", ["gre_tjek"]),
   ("Skal mine solceller være antirefleks i Greve?", "Kommunen anbefaler det altid for at undgå gener for naboerne, og det er et krav, hvis lokalplanen forbyder blanke og reflekterende tagmaterialer.", ["gre_tjek"]),
   ("Hvem kontakter jeg om solceller i Greve Kommune?", "Byggesagsbehandlingen i Greve Kommune på 43 97 91 96. Spørgsmål om lokalplaner og ansøgninger kan sendes til byg@greve.dk.", ["gre_byg", "gre_tjek"]),
  ],
}
FV_PAGE["herning"] = {
  "kw": "fjernvarme herning / verdo herning / varmepumpe herning",
  "evidence": "Verdo oplyser priser pr. 1/4 2026, prisen fra 1/1 2027 og tilslutningsbidrag i Herning på sin hjemmeside, og Herning Kommune beskriver puljen til fælles varmeløsninger (tjekket 1/11 2026).",
  "intro": "Næsten fire ud af fem huse i Herning Kommune har fjernvarme, og Verdo Varme Herning hører til de 10 % billigste fjernvarmeværker i landet. I landsbyer uden fjernvarme støtter kommunen i stedet fælles varmeløsninger med rådgivning. Her er status, værkernes priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Herning by:</strong> Verdo leverer fjernvarme til 35.000 adresser i Herning og omegn, og 90 % af varmen produceres på biomasse.", ["verdo_her"]),
   ("<strong>Pris fra 1. januar 2027:</strong> varmeregningen for et standardhus i Herning stiger med 215 kr. om året. Prisen bliver 46,12 øre pr. kWh, og et standardhus på 125 m² med 13.400 kWh kommer til at betale 9.989 kr. om året.", ["verdo_her_pris"]),
   ("<strong>Tilslutning:</strong> et almindeligt enfamiliehus betaler 25.000 kr. inkl. 20 m stikledning, når stikket blev ført ind ved byggemodningen, ellers 40.000 kr. Ekstra stikledning koster 675 kr. pr. meter.", ["verdo_her_pris"]),
   ("<strong>Landsbyer uden fjernvarme:</strong> kommunen øremærkede 600.000 kr. i 2024 og 2025 til rådgivning om fælles varmeløsninger for mindst 10 boliger, hvor mindst halvdelen har olie- eller gasfyr.", ["her_faelles"]),
  ],
  "local_take": "Vildbjerg Varme er nr. 6 af 374 værker i Forsyningstilsynets statistik regnet fra det billigste, og Verdo Varme Herning, Kibæk, Sunds og Aulum ligger alle under landsgennemsnittet, mens Ørnhøj-Grønbjerg ligger over. Har du fjernvarme fra et af de billige værker, er der sjældent penge i at skifte til varmepumpe. Bor du i en landsby uden fjernvarme, er en luft til vand-varmepumpe eller en fælles varmeløsning med naboerne de oplagte alternativer til olie- og gasfyret.",
  "contact": ("Verdo, fjernvarme Herning", "70 10 02 30 · varmeherning@verdo.com", "verdo_her"),
  "faq": [
   ("Hvad koster fjernvarme i Herning?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 13.045 kr. om året inkl. moms hos Verdo Varme Herning, 9.255 kr. hos Vildbjerg Varme, 13.996 kr. hos Sunds Vand- og Varmeværk og 20.377 kr. hos Ørnhøj-Grønbjerg Kraftvarmeværk. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvad koster det at blive tilsluttet fjernvarme i Herning?", "Hos Verdo koster et almindeligt enfamiliehus 25.000 kr. inkl. 20 m stikledning, hvis stikket blev ført ind ved byggemodningen, og ellers 40.000 kr. Hertil kommer en fjernvarmeunit og VVS-arbejde.", ["verdo_her_pris"]),
   ("Stiger fjernvarmen i Herning i 2027?", "Ja, lidt. Fra 1. januar 2027 stiger regningen for et standardhus på 125 m² med 13.400 kWh med 215 kr. til 9.989 kr. om året, og kWh-prisen bliver 46,12 øre inkl. moms.", ["verdo_her_pris"]),
  ],
}
FV_PAGE["greve"] = {
  "kw": "fjernvarme greve / greve fjernvarme / varmepumpe greve",
  "evidence": "Greve Fjernvarme viser udbygningsfaser og tilmeldingsstatus på siden 'Kan du få fjernvarme?' og priser på siden 'Hvad koster det at få fjernvarme?' (tjekket 1/11 2026), og Greve Kommune meldte aflysningen i Tune ud i 2026.",
  "intro": "Kun hvert fjerde hus i Greve Kommune har fjernvarme, og over halvdelen har stadig naturgas. Greve Fjernvarme udbygger nettet øst for motorvejen i fem faser frem mod 2038, mens Tune ikke får fjernvarme. Her er status, værkernes priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Udbygningsfaser:</strong> Greve Fjernvarme udbygger i fem faser: fase 1 (2023-2026), fase 2 (2025-2030) og fase 3-5 (2028-2038), hvor projektforslagene endnu afventer.", ["gfv_kan"]),
   ("<strong>Åsager, Firhøj, Rugager, Græsager, Egedal, Hørager og Hirseager:</strong> 63 % har tilmeldt sig, så kravet på 60 % er nået. Gravearbejdet ventes at begynde i starten af 2027, og alle boliger ventes tilsluttet i løbet af 2027. Fugleparken er endnu ikke nået op på 60 %.", ["gfv_kan"]),
   ("<strong>Eriksmindekvarteret:</strong> Greve Fjernvarme forbereder projektet, og boligejerne kan forvente information i løbet af november 2026.", ["gfv_kan"]),
   ("<strong>Tune:</strong> Høje Taastrup Fjernvarme har aflyst projektet, fordi tilslutningen faldt fra 60 % til 46 %. Husejerne kan igen søge tilskud til en varmepumpe.", ["gre_tune"]),
  ],
  "local_take": "Greve Fjernvarme ligger under landsgennemsnittet i Forsyningstilsynets statistik, mens Mosede Fjernvarmeværk ligger et godt stykke over. Greve Fjernvarmes projektforslag for fase 1 fra 2022 regnede med en årlig besparelse på knap 6.000 kr. for en gennemsnitlig villakunde ved fjernvarme frem for en luft til vand-varmepumpe. Bor du i Tune, Greve Landsby, Kildebrønde eller Karlslunde Landsby, er der ingen fjernvarme på vej fra Greve Fjernvarme, og så er en luft til vand-varmepumpe det oplagte alternativ til gasfyret.",
  "contact": ("Greve Fjernvarme", "35 29 41 35 · projekt@grevefjernvarme.dk", "gfv_kan"),
  "faq": [
   ("Hvad koster fjernvarme i Greve?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 14.432 kr. om året inkl. moms hos Greve Fjernvarme og 21.594 kr. hos Mosede Fjernvarmeværk. Landsgennemsnittet er 16.953 kr. Tranegilde Fjernvarme indgår ikke i statistikken.", ["ft_pris"]),
   ("Hvad koster det at blive tilsluttet Greve Fjernvarme?", "Skifter du fra olie, naturgas, varmepumpe eller elvarme, er kampagneprisen 34.995 kr., så længe kampagnen i dit område løber. Derefter er prisen 116.250 kr. Hertil kommer et etableringsbidrag på 30 kr. pr. m² om året i 30 år.", ["gfv_pris"]),
   ("Hvad koster fjernvarme om året for et hus i Greve?", "Greve Fjernvarmes eget eksempel med et hus på 136 m² og et forbrug på 14,7 MWh giver 17.992 kr. om året inkl. etableringsbidrag.", ["gfv_pris"]),
  ],
}

# ---------- daglig by-rutine 2. nov. 2026: Hjørring og Holte (Rudersdal) ----------
# Forsyningstilsynet, prisstatistik januar 2026 (CSV): værker i de to kommuner (Hjørring: de 11 værker, som Hjørring Kommune selv lister; Rudersdal: Norfors, som ejer og driver Holte Fjernvarme).
FV_PRICES["hjoerring"] = [("Hjørring Varmeforsyning", "9800", "12.876", "506"), ("Løkken Varmeværk", "9480", "13.450", "443"), ("Tversted Kraftvarmeværk a.m.b.a.", "9881", "13.956", "500"), ("Hirtshals Fjernvarme", "9850", "14.358", "410"), ("Bindslev Fjernvarme a.m.b.a.", "9881", "15.966", "543"), ("Vrå Varmeværk AMBA", "9760", "16.249", "618"), ("Sindal Varmeforsyning Amba", "9870", "18.365", "781"), ("Tårs Varmeværk", "9830", "18.522", "725"), ("Lønstrup Varmeforsyning AMBA", "9800", "21.523", "830"), ("Løkkensvejens Kraftvarmeværk Amba", "9480", "23.962", "875"), ("Lørslev Fjernvarmeforsyning Amba", "9800", "28.072", "698")]
FV_PRICES["holte"] = [("I/S Norfors - Norfors Fjernvarme", "2970", "25.084", "937")]
SOL_REG["hjoerring"] = {
  "kw": "solceller hjørring kommune / byggetilladelse solceller hjørring",
  "evidence": "Hjørring Kommunes side 'Solceller (individuelle anlæg)' beskriver, hvornår solceller på tag, facade og terræn kræver tilladelse, hvordan man søger dispensation, og hvad der gælder for batterier (tjekket 2/11 2026).",
  "intro": "Hjørring Kommune kræver ikke byggetilladelse til private solceller, der følger tagets hældning eller sidder parallelt med facaden. Lokalplan, servitutter og kommuneplanens rammer for solenergi skal dog overholdes, og anlæg på terræn kræver både byggetilladelse og landzonetilladelse. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Tag og facade: ingen byggetilladelse", [
     ("ul", [("Private anlæg, der <strong>følger tagets hældning</strong> eller opsættes parallelt med facaden, kræver ikke byggetilladelse.", ["hjo_sol"]),
             ("På <strong>flade tage</strong> kan solenergianlæg eventuelt stå på stativer eller bærebeslag, der vinkler panelerne.", ["hjo_sol"]),
             ("Anlægget skal <strong>indberettes til BBR</strong>, når det er sat op (log på med MitID).", ["hjo_sol"])]),
   ]),
   ("Lokalplan, servitutter og kommuneplanens rammer", [
     ("p", "Anlægget skal overholde byggeretten i bygningsreglementet, den gældende lokalplan og tinglyste servitutter, og det skal udformes og placeres efter <strong>kommuneplanens generelle rammer for solenergianlæg</strong>. Strider det mod lokalplan eller servitut, sender du en begrundet ansøgning om dispensation via en <strong>planmæssig forespørgsel i Byg og Miljø</strong> eller på byggeri@hjoerring.dk.", ["hjo_sol"]),
     ("p", "Bygningsreglementet kræver, at solceller ved parcel-, række- og dobbelthuse holder <strong>mindst 2,5 m til skel</strong> mod nabo, sti og vej.", ["br18_179"]),
   ]),
   ("Solceller på terræn", [
     ("ul", [("Anlæg på jorden kræver <strong>byggetilladelse og landzonetilladelse</strong>.", ["hjo_sol"]),
             ("Det skal stå inden for ejendommens bebyggelsesareal, dvs. <strong>op til ca. 20 m</strong> fra den eksisterende hovedbygning, og tage hensyn til naboerne.", ["hjo_sol"]),
             ("Panelerne skal være <strong>antirefleksbehandlede</strong> og må ikke virke skæmmende i landskabet. Ansøgningen skal have kort med afstande til skel, tegninger med areal og totalhøjde og et datablad.", ["hjo_sol"])]),
   ]),
   ("Batteri over 20 kWh", [
     ("p", "Er der koblet et <strong>batterianlæg på over 20 kWh</strong> til solcellerne, kan det være omfattet af beredskabslovens § 34, stk. 2, og skal i høring hos Nordjyllands Beredskab. Hjørring Kommune står for høringen, så kontakt Team Byggeri eller skriv tydeligt i ansøgningen, at der er et batteri.", ["hjo_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Hjørring Kommune?", "Ikke på et privat hus, når panelerne følger tagets hældning eller sidder parallelt med facaden. Solceller på terræn kræver både byggetilladelse og landzonetilladelse.", ["hjo_sol"]),
   ("Hvordan søger jeg dispensation fra lokalplanen til solceller i Hjørring?", "Send en begrundet ansøgning via en planmæssig forespørgsel i Byg og Miljø eller en mail til byggeri@hjoerring.dk. Kommunen tager stilling til, om der kan dispenseres.", ["hjo_sol"]),
   ("Må jeg sætte solcellerne på stativ på et fladt tag i Hjørring?", "Ja, ifølge kommunen kan solenergianlæg på flade tage eventuelt stå på stativer eller bærebeslag, der vinkler anlægget. Lokalplanen og bygningsreglementets højder og afstande gælder stadig.", ["hjo_sol"]),
   ("Hvem kontakter jeg om solceller i Hjørring Kommune?", "Team Byggeri i Hjørring Kommune på 72 33 65 70 eller byggeri@hjoerring.dk.", ["hjo_sol"]),
  ],
}
SOL_REG["holte"] = {
  "kw": "solceller rudersdal kommune / solceller holte tilladelse",
  "evidence": "Rudersdal Kommunes side 'Hvis du vil have solceller eller varmepumpe' beskriver, hvornår solceller kræver tilladelse fra Byplan, hvilke ældre lokalplaner der kan regulere solanlæg, og hvad en ansøgning skal indeholde (tjekket 2/11 2026).",
  "intro": "I Rudersdal Kommune, som Holte hører under, kræver solceller ikke tilladelse fra Byplan, når huset ikke er fredet eller bevaringsværdigt med værdi 1-3, og anlægget overholder lokalplan, servitutter og bygningsreglementet. Ældre lokalplaner fra før 2000 kan dog regulere solanlæg. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Hvornår kræver solceller ikke tilladelse?", [
     ("ul", [("Bygningen er <strong>ikke fredet eller bevaringsværdig</strong> med værdien 1-3 og ligger ikke inden for en fredning.", ["rud_solvp"]),
             ("Anlægget overholder <strong>lokalplan eller byplanvedtægt</strong>, deklarationer og servitutter.", ["rud_solvp"]),
             ("Anlægget overholder bygningsreglementet, bl.a. <strong>BR18 § 177 og § 179</strong> om højder og afstande til vej- og naboskel.", ["rud_solvp", "br18_179"])]),
   ]),
   ("Ældre lokalplaner fra Søllerød og Birkerød", [
     ("p", "Kommunen gør opmærksom på ældre lokalplaner fra før 2000, fx <strong>nr. 10, 31 og 49 fra tidligere Søllerød</strong> og nr. 81 fra tidligere Birkerød. Flere af dem regulerer bygningernes ydre, fx tagbelægning eller solanlæg, og så skal du søge dispensation på byplan@rudersdal.dk. Er ejendommen omfattet af en bevarende lokalplan, en ensartet bebyggelse eller en bebyggelse med værdifuld karakter, så skriv til Byplan først.", ["rud_solvp"]),
   ]),
   ("Det skal en ansøgning om dispensation indeholde", [
     ("ul", [("En <strong>situationsplan</strong>, der viser tagfladen, hvor meget anlægget fylder, og panelernes afstand til skel med mål.", ["rud_solvp"]),
             ("<strong>Facadetegninger</strong> med eksisterende og fremtidige forhold, samlet højde over terræn og det skrå højdegrænseplan.", ["rud_solvp"]),
             ("Om panelerne ligger oven på, er indfældet i taget eller står på stativ, samt <strong>datablad</strong>, farver og om panelerne giver generende reflekser.", ["rud_solvp"])]),
   ]),
   ("Bevaringsværdige huse og BBR", [
     ("p", "Har huset <strong>bevaringsværdi 1-3</strong> eller er det fredet, skal du søge Byplan om tilladelse. Kommunens Arkitektur- og Byplanudvalg vedtog i august 2024 principper for solceller på bevaringsværdige bygninger, ensartede bebyggelser og bygninger i landzone. Huse opført efter 31.12.2011 registreres ikke med bevaringsværdi. Når anlægget er sat op, anmelder du det til BBR på BBR@rudersdal.dk.", ["rud_solvp"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller tilladelse i Rudersdal Kommune?", "Ikke fra Byplan, når huset ikke er fredet eller bevaringsværdigt med værdi 1-3, ikke ligger i en fredning, og anlægget overholder lokalplan, servitutter og bygningsreglementet.", ["rud_solvp"]),
   ("Hvordan finder jeg ud af, om mit hus i Holte er bevaringsværdigt?", "Slå adressen op via kommunens side. Oplysninger om fredning ligger under Rudersdal SAVE. Bevaringsværdien -1 betyder, at ejendommen ikke er registreret.", ["rud_solvp"]),
   ("Hvor søger jeg dispensation til solceller i Rudersdal?", "Send en mail til byplan@rudersdal.dk med begrundelse, lokalplanens nummer og paragraf, situationsplan, facadetegninger og datablad på panelerne.", ["rud_solvp"]),
   ("Hvem kontakter jeg om solceller i Holte?", "Byplan i Rudersdal Kommune, Øverødvej 2 i Holte, på 46 11 25 00 (via Kontaktcenter) eller byplan@rudersdal.dk.", ["rud_solvp"]),
  ],
}
FV_PAGE["hjoerring"] = {
  "kw": "fjernvarme hjørring / hjørring varmeforsyning / varmepumpe hjørring",
  "evidence": "Hjørring Varmeforsyning oplyser varmepris 2026, tilslutningsafgift og status for fjernvarme til landsbyerne på sin hjemmeside, og Hjørring Kommune lister de lokale varmeværker på siden om varmeplan og varmebreve (tjekket 2/11 2026).",
  "intro": "Næsten to ud af tre huse i Hjørring Kommune har fjernvarme, og Hjørring Varmeforsyning hører til de billigste værker i landet. Til landsbyerne omkring Hjørring kommer der ikke fjernvarme foreløbig, fordi værket vurderer, at en varmepumpe er billigere for husejeren. Her er status, værkernes priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Hjørring by:</strong> forbrugsprisen hos Hjørring Varmeforsyning er 506,25 kr. pr. MWh inkl. moms i 2026 mod 461,25 kr. i 2025.", ["hjv_pris"]),
   ("<strong>Tilslutning:</strong> et standardhus på op til ca. 125 m² betaler normalt 14.562,50 kr. inkl. moms plus 1.056,25 kr. pr. meter stikledning. I udstykninger fra før 1.1.2009 er prisen højere.", ["hjv_tilslut"]),
   ("<strong>Hjørring Syd:</strong> en stor varmepumpe ved renseanlægget i Hæstrup skal levere overskudsvarme til 2.500 husstande fra fyringssæsonen 2027-28.", ["df_haestrup"]),
   ("<strong>Landsbyerne:</strong> arbejdet med fjernvarme til Skibsby, Vidstrup, Harken/Hæstrup Mølleby, Bjergby, Tornby, Horne og Ilbro er indstillet.", ["hjv_status"]),
  ],
  "local_take": "Hjørring Varmeforsyning er nr. 26 af 374 værker i Forsyningstilsynets statistik regnet fra det billigste, og Løkken, Tversted og Hirtshals ligger også i den billige ende. Har du fjernvarme fra et af dem, er der sjældent penge i at skifte til varmepumpe. Lønstrup, Løkkensvejens Kraftvarmeværk og Lørslev ligger derimod blandt de dyreste i landet. Bor du i en af landsbyerne, hvor Hjørring Varmeforsyning har opgivet fjernvarmen, peger værket selv på varmepumpen som den billigste løsning.",
  "contact": ("Hjørring Varmeforsyning", "96 24 15 00 · hv@hjvarme.dk", "hjv_tilslut"),
  "faq": [
   ("Hvad koster fjernvarme i Hjørring?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 12.876 kr. om året inkl. moms hos Hjørring Varmeforsyning, 14.358 kr. hos Hirtshals Fjernvarme, 16.249 kr. hos Vrå Varmeværk og 18.365 kr. hos Sindal Varmeforsyning. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvad koster det at blive tilsluttet fjernvarme i Hjørring?", "Hos Hjørring Varmeforsyning er tilslutningsafgiften for et standardhus på op til ca. 125 m² normalt 14.562,50 kr. inkl. moms plus 1.056,25 kr. pr. meter stikledning. Værket skal bruge tegninger eller en opmåling for at give en præcis pris.", ["hjv_tilslut"]),
   ("Hvorfor steg fjernvarmen i Hjørring i 2026?", "Hjørring Varmeforsyning forklarede stigningen på ca. 9,7 % med, at affaldsvarmen fra Nordværk Affaldsenergi var blevet markant dyrere. Værkets eget standardhus steg fra 12.137 til 13.303 kr. om året.", ["df_hjv2026"]),
  ],
}
FV_PAGE["holte"] = {
  "kw": "fjernvarme holte / fjernvarme rudersdal / varmepumpe holte",
  "evidence": "Rudersdal Kommunes side 'Status på fjernvarme i Rudersdal' beskriver aflysningen af projekterne i Holte, Øverød, Gl. Holte, Nærum, Søllerød, Trørød og Skodsborg og status i Birkerød og Vedbæk, og Norfors oplyser takster for 2026 (tjekket 2/11 2026).",
  "intro": "Kun 15 % af husene i Rudersdal Kommune har fjernvarme, og seks ud af ti har naturgas. I juni 2026 blev fjernvarmeprojekterne for Holte, Øverød, Gl. Holte, Nærum, Søllerød, Trørød og Skodsborg aflyst, mens Birkerød, Bistrup og Vedbæk stadig er i spil. Her er status, Norfors' priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Holte og Øverød:</strong> projektforslaget er trukket tilbage, fordi der ikke er fundet placeringer til nye lokale varmepumpeanlæg.", ["rud_fjv"]),
   ("<strong>Gl. Holte, Trørød, Nærum, Søllerød og Skodsborg:</strong> projektforslaget er også trukket tilbage og formelt aflyst efter kommunalbestyrelsens møde 24. juni 2026.", ["rud_fjv"]),
   ("<strong>Birkerød og Bistrup:</strong> Norfors fortsætter med et projekt for ca. 4.700 kunder og en luft-til-vand-varmepumpe på Blokken. Lokalplanen behandles efteråret 2026 og forår 2027.", ["rud_fjv"]),
   ("<strong>Vedbæk:</strong> E.ON's projekt med overskudsvarme fra spildevandet for ca. 530 kunder er forsinket, og E.ON vil præsentere en mere detaljeret tidsplan inden udgangen af 2026.", ["rud_fjv"]),
  ],
  "local_take": "Norfors ligger med 25.084 kr. for et standardhus i Forsyningstilsynets statistik blandt de dyreste værker i landet, nr. 361 af 374 regnet fra det billigste. For de mange gasfyr i Holte, Øverød, Nærum og Trørød er fjernvarme ikke længere på vej, og kommunen peger selv på varmepumpe og jordvarme som alternativer. Bor du i Birkerød, Bistrup eller Vedbæk, kan det betale sig at vente på tidsplanen og et konkret tilbud, før du vælger.",
  "contact": ("Norfors", "45 16 05 00 · norfors@norfors.dk", "rud_fjv"),
  "faq": [
   ("Hvad koster fjernvarme i Rudersdal?", "Norfors, der ejer og driver Holte Fjernvarme, opkræver 937,58 kr. pr. MWh inkl. moms i 2026 plus en fast målerafgift på 1.269,35 kr. og en arealafgift på 52,66 kr. pr. m². Norfors' eget standardhus på 125 m² med 13,4 MWh betaler 20.414,96 kr. om året, 1.839,02 kr. mere end i 2025.", ["nf_takst26", "nf_just26"]),
   ("Hvem leverer fjernvarme i Holte?", "Holte Fjernvarme overdrog 1. juli 2023 alle aktiver og aktiviteter til I/S Norfors. Afdelingen hedder stadig Holte Fjernvarme, men det er Norfors, der ejer, driver og opkræver betaling.", ["nf_holte"]),
   ("Skal jeg søge dispensation fra tilslutningspligten for at få varmepumpe i Rudersdal?", "Ikke hvis du kun skifter olie- eller gasfyret ud med en varmepumpe. Dispensation skal kun søges ved nybyggeri, væsentlige ombygninger samtidig med nyt varmeanlæg eller lavenergibyggeri i områder med fjernvarme. Husk at få BBR rettet på bbr@rudersdal.dk bagefter.", ["rud_fjv"]),
  ],
}

# ---------- daglig by-rutine 3. nov. 2026: Nykøbing Falster (Guldborgsund) og Haderslev ----------
# Forsyningstilsynet, prisstatistik januar 2026 (CSV): værker med postnumre i Guldborgsund og Haderslev kommuner (standardhus 130 m², 18,1 MWh, inkl. moms; MWh-pris).
FV_PRICES["nykoebing-falster"] = [("Sakskøbing Fjernvarmeselskab", "4990", "13.256", "521"), ("Sydfalster Varmeværk", "4873", "14.660", "466"), ("Øster Toreby, Sundby og Nagelsti Varmeværk", "4800", "15.518", "521"), ("Guldborgsund Varme", "4800", "15.774", "639"), ("Nysted Varmeværk", "4880", "16.240", "493"), ("Nr. Alslev Fjernvarmeværk", "4840", "17.061", "535"), ("REFA Stubbekøbing Fjernvarme", "4800", "18.867", "503"), ("REFA Horbelev Varmeværk", "4871", "20.082", "643"), ("REFA Gedser Fjernvarme", "4874", "21.314", "740")]
FV_PRICES["haderslev"] = [("Haderslev Fjernvarme", "6100", "15.187", "665"), ("Vojens Fjernvarme", "6500", "19.063", "846"), ("Gram Fjernvarme", "6510", "21.010", "850")]
SOL_REG["nykoebing-falster"] = {
  "kw": "solceller guldborgsund kommune / byggetilladelse solceller nykøbing falster",
  "evidence": "Guldborgsund Kommunes side med ofte stillede spørgsmål om byggetilladelse beskriver, hvornår solceller kræver byggetilladelse og landzonetilladelse, og hvilke betingelser der gælder for parcel-, række-, dobbelt- og sommerhuse (tjekket 3/11 2026).",
  "intro": "Guldborgsund Kommune, som Nykøbing Falster hører under, kræver ikke byggetilladelse til solceller på et parcel-, række-, dobbelt- eller sommerhus, når panelerne følger tagets hældning og lasten holdes under 5 %. Fladt tag, terræn og landzone kræver derimod tilladelse. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Tre betingelser for at slippe for byggetilladelse", [
     ("ul", [("Solcellerne <strong>følger tagets hældning</strong>.", ["gul_faq"]),
             ("<strong>Lastvirkningen</strong> fra solcellerne holdes under 5 % i forhold til husets eksisterende dokumentation.", ["gul_faq"]),
             ("Anlægget overholder bygningsreglementets krav til <strong>afstand og højde</strong> samt lokalplaner og tinglyste servitutter.", ["gul_faq", "br18_179"])]),
   ]),
   ("Her kræver solceller byggetilladelse", [
     ("ul", [("Solceller på <strong>fladt tag</strong>, også på et parcelhus.", ["gul_faq"]),
             ("Solceller på <strong>terræn</strong>, altså på jorden.", ["gul_faq"]),
             ("Solceller på erhvervs-, etage-, kontor- og lagerbygninger, og anlæg, der <strong>ikke overholder bygningsreglementets</strong> krav til højde og afstand.", ["gul_faq"])]),
   ]),
   ("Landzone: også landzonetilladelse", [
     ("p", "Ligger ejendommen i <strong>landzone</strong>, kræver solcelleanlægget også en landzonetilladelse. Kommunen skriver, at sagsbehandlingen så tager længere tid: sagen skal i høring, tilladelsen annonceres på guldborgsund.dk, og først når den <strong>4 uger lange klagefrist</strong> er udløbet, kan der gives byggetilladelse.", ["gul_faq", "gul_lz"]),
   ]),
   ("BBR og hvem du kontakter", [
     ("p", "Kræver anlægget ikke byggetilladelse, skal du <strong>selv sørge for at registrere det i BBR</strong>. Er du i tvivl, om dit anlæg kræver tilladelse, kan du ringe til Bolig & Byggesag på 54 73 20 95. Ansøgninger sendes digitalt via Byg og Miljø med MitID.", ["gul_faq"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Guldborgsund Kommune?", "Ikke på et enfamilie-, række-, dobbelt- eller sommerhus, når panelerne følger tagets hældning, lasten holdes under 5 %, og bygningsreglementet, lokalplanen og servitutterne overholdes. På fladt tag og på terræn kræver det byggetilladelse.", ["gul_faq"]),
   ("Må jeg sætte solceller på mit flade tag i Nykøbing Falster uden tilladelse?", "Nej. Guldborgsund Kommune kræver byggetilladelse til solceller på fladt tag.", ["gul_faq"]),
   ("Skal jeg have landzonetilladelse til solceller på taget?", "Ja, hvis ejendommen ligger i landzone. Så kræver solcelleanlægget også en landzonetilladelse, og der er 4 ugers klagefrist, før der kan gives byggetilladelse.", ["gul_faq", "gul_lz"]),
   ("Hvem kontakter jeg om solceller i Guldborgsund Kommune?", "Bolig & Byggesag i Center for Teknik & Miljø på 54 73 20 95, mandag-onsdag kl. 9-11, torsdag kl. 14-16 og fredag kl. 9-11.", ["gul_faq"]),
  ],
}
SOL_REG["haderslev"] = {
  "kw": "solceller haderslev kommune / byggetilladelse solceller haderslev",
  "evidence": "Haderslev Kommunes side 'Solceller' beskriver, hvornår solceller kræver byggetilladelse eller landzonetilladelse, krav til BBR, konstruktion og brand og hvornår et anlæg skal VVM-screenes (tjekket 3/11 2026).",
  "intro": "Haderslev Kommune kræver ikke byggetilladelse til private solceller på et enfamilie-, tofamilie-, række- eller sommerhus, når panelerne følger tagets hældning, står mindst 2,5 m fra skel og holder sig inden for bygningshøjden. Fredede og bevaringsværdige huse og anlæg på terræn kræver tilladelse. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Uden byggetilladelse: tag på dit eget hus", [
     ("ul", [("Gælder private anlæg på <strong>enfamilie-, tofamilie-, række- og sommerhuse</strong> og småbygninger som carport og garage ved dem.", ["had_sol"]),
             ("Panelerne skal <strong>følge tagets hældning</strong> og stå mindst 2,5 m fra skel.", ["had_sol", "br18_179"]),
             ("Solcellerne <strong>tæller med i bygningshøjden</strong>, som stadig skal overholdes.", ["had_sol"])]),
   ]),
   ("Her kræver det byggetilladelse", [
     ("ul", [("Huset er <strong>fredet eller bevaringsværdigt</strong>.", ["had_sol"]),
             ("Anlægget står på <strong>terræn</strong> eller ændrer husets brand- eller konstruktionsforhold, fx på arealer, der skal holdes fri til redningsberedskabet.", ["had_sol"]),
             ("Anlægget sidder på erhvervsbygninger, etageejendomme, kontor- eller lagerbygninger.", ["had_sol"])]),
     ("p", "Står anlægget på stativ på jorden i <strong>landzone</strong>, kræver det landzonetilladelse uanset størrelse.", ["had_sol"]),
   ]),
   ("Tag, vægt og placering", [
     ("p", "Kommunen anbefaler, at en <strong>professionel rådgiver</strong> gennemgår, om tagkonstruktionen kan bære den ekstra vægt. Hører taget til konstruktionsklasse 2 eller højere, skal en certificeret rådgiver tilknyttes. Placér panelerne harmonisk i forhold til kviste, tagvinduer og skorstene, og tjek lokalplanen, som fx kan bestemme tagets farve og materiale.", ["had_sol"]),
   ]),
   ("Husk BBR", [
     ("p", "Opsætningen skal <strong>altid registreres i BBR</strong> på bbr@haderslev.dk, uanset om anlægget kræver byggetilladelse eller ej. Tinglyste servitutter for din grund finder du på Tinglysning.dk.", ["had_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Haderslev Kommune?", "Ikke på et privat enfamilie-, tofamilie-, række- eller sommerhus, når panelerne følger tagets hældning, står mindst 2,5 m fra skel og bygningshøjden overholdes. Lokalplaner og deklarationer kan dog forbyde solceller.", ["had_sol"]),
   ("Skal mit bevaringsværdige hus i Haderslev have tilladelse til solceller?", "Ja. Er ejendommen fredet eller bevaringsværdig, kræver solceller byggetilladelse i Haderslev Kommune.", ["had_sol"]),
   ("Skal solceller på jorden have landzonetilladelse i Haderslev?", "Ja. Et solcelleanlæg på stativ på jorden i landzone kræver landzonetilladelse uanset størrelse, og det kræver også byggetilladelse.", ["had_sol"]),
   ("Hvem kontakter jeg om solceller i Haderslev Kommune?", "Teknik og Klima i Haderslev Kommune, Christian X's Vej 39, på 74 34 34 34. BBR-registreringen sendes til bbr@haderslev.dk.", ["had_sol"]),
  ],
}
FV_PAGE["nykoebing-falster"] = {
  "kw": "fjernvarme nykøbing falster / guldborgsund varme / varmepumpe nykøbing falster",
  "evidence": "Guldborgsund Forsyning oplyser forsyningsområde, takster for 2026 og fjernvarmedeklaration for 2025, og Guldborgsund Kommune beskriver forslaget til Varmeplan 2025 på sin høringsside (tjekket 3/11 2026).",
  "intro": "57 % af husene i Guldborgsund Kommune har fjernvarme, og der er ingen naturgas i husene. Til gengæld har flere end hvert tiende hus elvarme, og næsten lige så mange har oliefyr. Her er status for fjernvarmen, de ni værkers priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Nykøbing F. og omegn:</strong> Guldborgsund Varme forsyner ca. 7.000 kunder i Nykøbing F., Ønslev, Eskilstrup, Ovstrup, Gundslevmagle og Systofte.", ["gfo_varme"]),
   ("<strong>Pris 2026:</strong> 0,562 kr. pr. kWh inkl. moms plus fast målerbidrag (260,67 kr. for de fleste huse) og arealbidrag på 30,27 kr. pr. m² efter BBR.", ["gfo_takst26"]),
   ("<strong>Tilslutning:</strong> investeringsbidraget for et enfamilie-, kæde- eller rækkehus er 24.940,54 kr. inkl. moms plus 853,99 kr. pr. meter stikledning (PEX op til 40 mm).", ["gfo_takst26"]),
   ("<strong>Varmeplan 2025:</strong> fjernvarmen i de fleste byer og større landsbyer skal bevares og udbygges, mens oliefyrene uden for fjernvarmen skal udfases.", ["gul_vpl"]),
  ],
  "local_take": "Sakskøbing Fjernvarmeselskab er nr. 35 af 374 værker i Forsyningstilsynets statistik regnet fra det billigste, og Guldborgsund Varme ligger som nr. 116 under landsgennemsnittet. REFA's værker i Stubbekøbing, Horbelev og Gedser ligger derimod over gennemsnittet. Har du fjernvarme i Nykøbing F., er der sjældent penge i at skifte. Har du oliefyr eller elvarme i en landsby uden fjernvarme, er en varmepumpe den løsning, kommunen selv peger på, hvis der ikke kommer en fælles løsning.",
  "contact": ("Guldborgsund Forsyning", "72 44 12 12 · forbrug@guldborgsundforsyning.dk", "gfo_varme"),
  "faq": [
   ("Hvad koster fjernvarme i Nykøbing Falster?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 15.774 kr. om året inkl. moms hos Guldborgsund Varme, 13.256 kr. hos Sakskøbing Fjernvarmeselskab og 18.867 kr. hos REFA Stubbekøbing Fjernvarme. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvad koster det at blive tilsluttet fjernvarme i Nykøbing Falster?", "Guldborgsund Varmes investeringsbidrag for et enfamilie-, kæde- eller rækkehus er 24.940,54 kr. inkl. moms i 2026. Dertil kommer stikledningen, der koster 853,99 kr. pr. meter for de almindelige PEX-rør.", ["gfo_takst26"]),
   ("Hvad laves fjernvarmen i Nykøbing Falster af?", "I 2025 kom 47,5 % af Guldborgsund Varmes brændsel fra overskudsvarme, 47,4 % fra træ og 5,1 % fra bioolie. Ifølge fjernvarmedeklarationen er andelen af vedvarende energi inkl. el 100 %.", ["gfo_dekl25"]),
  ],
}
FV_PAGE["haderslev"] = {
  "kw": "fjernvarme haderslev / haderslev fjernvarme udvidelse / varmepumpe haderslev",
  "evidence": "Haderslev Kommune beskriver fjernvarmeudrulningen og lokalbyerne på sin side om fjernvarme og i Varmeplan for gasområder 2022, og Haderslev Fjernvarme oplyser kampagnepriser og status for udvidelsen (tjekket 3/11 2026).",
  "intro": "Fire ud af ti huse i Haderslev Kommune har fjernvarme, og hvert fjerde har naturgas. Haderslev Fjernvarme har gravet færdigt i sine udvidelsesområder, Vojens Fjernvarme skulle efter planen være færdig i 2026, mens lokalbyerne med naturgas ikke får fjernvarme. Her er status, værkernes priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Haderslev by:</strong> Haderslev Fjernvarme skriver, at gravearbejdet er afsluttet i alle udvidelsesområder. Ved udgangen af 2024 var 2.537 nye kunder tilsluttet, og tilslutningen lå på 83,4 %.", ["hfv_tid", "hfv_gf25"]),
   ("<strong>Vojens:</strong> projektet for ca. 867 forbrugere i 9 delområder forventes udrullet inden udgangen af 2026.", ["had_fjv", "had_vpl"]),
   ("<strong>Gram:</strong> fjernvarmen forventedes udrullet inden udgangen af 2023.", ["had_fjv"]),
   ("<strong>Lokalbyer med naturgas:</strong> fjernvarmeselskaberne ser ikke mulighed for at tilbyde fjernvarme. Undtagelsen er Marstrup, hvor 85 % skulle tilslutte sig frivilligt.", ["had_fjv"]),
  ],
  "local_take": "Haderslev Fjernvarme er nr. 93 af 374 værker i Forsyningstilsynets statistik regnet fra det billigste og ligger under landsgennemsnittet, mens Vojens Fjernvarme og Gram Fjernvarme ligger over. Bor du i Haderslev by og har fået tilbudt fjernvarme, er det sjældent en varmepumpe kan konkurrere. Har du gasfyr i en af lokalbyerne, peger kommunens varmeplan på varmepumpe, jordvarme eller biomasse, medmindre I selv går sammen om en fælles løsning.",
  "contact": ("Haderslev Fjernvarme", "74 52 21 88 · info@haderslev-fjernvarme.dk", "hfv_tid"),
  "faq": [
   ("Hvad koster fjernvarme i Haderslev?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 15.187 kr. om året inkl. moms hos Haderslev Fjernvarme, 19.063 kr. hos Vojens Fjernvarme og 21.010 kr. hos Gram Fjernvarme. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvad koster det at komme på fjernvarme i Haderslevs udvidelsesområder?", "Haderslev Fjernvarmes kampagnepris er et engangsbeløb på 20.000 kr. og 267 kr. om måneden med Komplet-abonnement, eller 55.000 kr. kontant. Da gravearbejdet er afsluttet, kommer et genopgravningsgebyr på 10.000 kr. oveni, og kampagnen gælder kun indtil et år efter, at gravearbejdet startede på din vej.", ["hfv_tid"]),
   ("Hvorfor får lokalbyerne i Haderslev Kommune ikke fjernvarme?", "Fjernvarmeselskaberne i Haderslev, Vojens og Gram har vurderet, at områderne ligger for langt fra et eksisterende net eller har for få ejendomme med olie eller gas. Kommunen anbefaler i stedet individuelle varmepumper, jordvarme, biomasse eller lokale fælles løsninger som termonet.", ["had_fjv", "had_vpl"]),
  ],
}

# ---------- daglig by-rutine 4. nov. 2026: Frederikshavn og Hedensted ----------
# Forsyningstilsynet, prisstatistik januar 2026 (CSV): Frederikshavn = de 9 værker, kommunens varmescreening 2022 nævner (postnr. 9900/9300/9990/9970/9750/9352).
# Hedensted = de 5 selskaber på kommunens fjernvarmeside + Tørring-Ølholm og Daugård Fællesvarme (postnr. 8721). Annasminde Varmeforsyning (7160) udeladt: kommunetilhør ikke verificeret.
FV_PRICES["frederikshavn"] = [("Skagen Varmeværk", "9990", "12.635", "450"), ("Sæby Varmeværk", "9300", "14.032", "520"), ("Østervrå Varmeværk", "9750", "18.381", "687"), ("Frederikshavn Varme", "9900", "18.419", "798"), ("Strandby Varmeværk", "9970", "18.887", "750"), ("Voerså Kraftvarmeværk", "9300", "20.212", "875"), ("Thorshøj Kraftvarmeværk", "9750", "21.111", "793"), ("Hørby Varmeværk", "9300", "21.600", "812"), ("Dybvad Varmeværk", "9352", "23.350", "1.000")]
FV_PRICES["hedensted"] = [("RMU Forsyning (Rask Mølle, Uldum)", "7171", "18.121", "775"), ("Hornsyld Klimavarme", "8783", "20.178", "718"), ("Hedensted Fjernvarme", "8722", "20.397", "850"), ("Daugård Fællesvarme", "8721", "21.607", "627"), ("Tørring Kraftvarmeværk", "7160", "22.086", "247"), ("Løsning Fjernvarme", "8723", "22.581", "812"), ("Tørring Kraftvarmeværk, Ølholm", "7160", "27.242", "247")]
SOL_REG["frederikshavn"] = {
  "kw": "solceller frederikshavn kommune / byggetilladelse solceller frederikshavn",
  "evidence": "Frederikshavn Kommunes side 'Grøn energi' beskriver, hvornår solcelle- og solfangeranlæg kræver byggetilladelse eller dispensation, krav om BBR-registrering og ansøgningstyper i Byg og Miljø (tjekket 4/11 2026).",
  "intro": "Frederikshavn Kommune kræver som udgangspunkt ikke byggetilladelse til solceller på taget af dit hus, når anlægget overholder bygningsreglementets højde- og afstandskrav. Stativer på jorden, bevaringsværdige og fredede huse og ejendomme inden for bygge- og naturbeskyttelseslinjer kræver tilladelse. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Her kræver solceller byggetilladelse", [
     ("ul", [("Anlæg på <strong>stativer på jorden</strong>.", ["fre_sol"]),
             ("Anlæg, der ikke overholder bygningsreglementets <strong>højde- og afstandskrav</strong>, fx fordi stativer eller bærebeslag vinkler panelerne op fra tagfladen.", ["fre_sol", "br18_179"]),
             ("Anlæg på etageboliger, erhvervsbygninger og landbrugets avls- og driftsbygninger med dyrehold.", ["fre_sol"]),
             ("Anlæg på en <strong>bevaringsværdig eller fredet</strong> ejendom eller på ejendomme omfattet af bygge- og naturbeskyttelseslinjer.", ["fre_sol"])]),
   ]),
   ("Lokalplan og deklaration: måske dispensation", [
     ("p", "Er dit hus omfattet af en lokalplan, byplanvedtægt eller tinglyst deklaration med regler om solceller, <strong>tagmaterialer eller refleksioner</strong>, kan det kræve dispensation eller byggetilladelse. Kommunen skriver, at nogle bestemmelser gør det helt umuligt at sætte solceller op. Du spørger via Byg og Miljø med ansøgningstypen 'Planmæssig forespørgsel'.", ["fre_sol"]),
   ]),
   ("Blænding og naboer", [
     ("p", "Som ejer har du ansvaret for, at anlægget ikke skærmer for eller generer naboer eller trafikanter, fx ved <strong>spejling eller blænding</strong>, og for at følge leverandørens forskrifter.", ["fre_sol"]),
   ]),
   ("BBR og hvem du kontakter", [
     ("p", "Kræver anlægget ikke tilladelse, skal du sende <strong>areal og ydelse til BBR</strong>, når det er sat op. Skal du søge, vælger du 'Faste konstruktioner, som ikke er en bygning' i Byg og Miljø. Byg i Center for Teknik og Miljø har telefon 98 45 63 98.", ["fre_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Frederikshavn Kommune?", "Som udgangspunkt ikke på taget af dit hus, når anlægget overholder bygningsreglementets højde- og afstandskrav. Stativer på jorden, etageboliger, erhverv, bevaringsværdige og fredede ejendomme og ejendomme inden for bygge- og naturbeskyttelseslinjer kræver byggetilladelse.", ["fre_sol"]),
   ("Må jeg vinkle solcellerne op fra taget i Frederikshavn?", "Det kan kræve byggetilladelse. Kommunen nævner netop stativer og bærebeslag, der vinkler solcellerne fra tagfladen, som et eksempel på anlæg, der ikke overholder højde- og afstandskravene.", ["fre_sol"]),
   ("Skal mine solceller registreres i BBR?", "Ja. Også når anlægget ikke kræver tilladelse, skal du sende oplysninger om areal og ydelse til BBR, når det er sat op.", ["fre_sol"]),
   ("Hvem kontakter jeg om solceller i Frederikshavn Kommune?", "Byg i Center for Teknik og Miljø på 98 45 63 98.", ["fre_sol"]),
  ],
}
SOL_REG["hedensted"] = {
  "kw": "solceller hedensted kommune / byggetilladelse solceller hedensted",
  "evidence": "Hedensted Kommunes side 'Solceller' beskriver reglerne for solceller på tag og på stativ/terræn i by- og landzone, hvad ansøgningen skal indeholde og hvem man kontakter (tjekket 4/11 2026).",
  "intro": "Hedensted Kommune kræver hverken byggetilladelse eller landzonetilladelse til solceller på taget af dit hus, når de følger tagets hældning uden stativ, ikke reflekterer, overholder byggeretten og kun forsyner din egen ejendom. Anlæg på stativ på jorden kræver tilladelse. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Fem betingelser for solceller på taget uden tilladelse", [
     ("ul", [("Solcellerne <strong>følger tagets hældning</strong> og monteres ikke på stativ.", ["hed_sol"]),
             ("Panelerne er <strong>ikke af reflekterende materiale</strong>.", ["hed_sol"]),
             ("Anlægget overholder <strong>byggeretten</strong>.", ["hed_sol", "br18_179"]),
             ("Anlægget forsyner <strong>kun din egen ejendom</strong>.", ["hed_sol"]),
             ("Servitutter og lokalplan siger ikke noget andet. Er bygningen bevaringsværdig eller fredet, så kontakt plan@hedensted.dk.", ["hed_sol"])]),
   ]),
   ("Solceller på stativ eller terræn", [
     ("p", "Et anlæg på <strong>stativ på jorden</strong> kræver byggetilladelse og i landzone også landzonetilladelse. I landzone skal anlægget placeres i tilknytning til boligen, dvs. <strong>højst 20 meter</strong> fra den og i samme terrænhøjde, det må ikke ligge i områder med særlige landskabelige udpegninger, og det må kun forsyne din egen ejendom.", ["hed_sol"]),
   ]),
   ("Det skal stå i ansøgningen", [
     ("p", "Søger du i Byg og Miljø, skal du krydse af ved landzone og begrunde ansøgningen med <strong>farve, højde, længde og bredde</strong>, afstande til skel og byggelinjer og, for anlæg på terræn, afstanden til husets øvrige bygninger. På kommunens webkort kan du se, om ejendommen er omfattet af fredning, naturbeskyttelse eller landskabelige udpegninger.", ["hed_sol"]),
   ]),
   ("BBR og hvem du kontakter", [
     ("p", "Når anlægget er sat op, sender du areal og ydeevne til <strong>BBR@Hedensted.dk</strong>. Spørgsmål om byggetilladelse: byg@hedensted.dk eller 79 75 56 05. Landzone: landskab@hedensted.dk. Lokalplan: plan@hedensted.dk eller 79 75 56 06.", ["hed_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Hedensted Kommune?", "Ikke på taget, når panelerne følger tagets hældning uden stativ, ikke reflekterer, overholder byggeretten og kun forsyner din egen ejendom, og servitutter og lokalplan ikke siger andet.", ["hed_sol"]),
   ("Skal jeg have landzonetilladelse til solceller på taget i Hedensted?", "Nej, ikke når betingelserne for solceller på taget er opfyldt. Står anlægget på stativ på jorden i landzone, kræver det både byggetilladelse og landzonetilladelse.", ["hed_sol"]),
   ("Hvor langt fra huset må et jordanlæg stå i landzone?", "Højst 20 meter fra boligen og i samme terrænhøjde, ifølge Hedensted Kommune.", ["hed_sol"]),
   ("Hvem kontakter jeg om solceller i Hedensted Kommune?", "Byggesager: byg@hedensted.dk eller 79 75 56 05. Lokalplaner og bevaringsværdige huse: plan@hedensted.dk.", ["hed_sol"]),
  ],
}
FV_PAGE["frederikshavn"] = {
  "kw": "fjernvarme frederikshavn / frederikshavn forsyning varme pris / varmepumpe frederikshavn",
  "evidence": "Frederikshavn Forsyning oplyser priser for 2026, tilslutningspris og varmekilder, Frederikshavn Varmes årsrapport 2025 beskriver ringledningen, og kommunens varmescreening fra 2022 gennemgår værkerne og naturgas-byerne (tjekket 4/11 2026).",
  "intro": "Næsten to ud af tre huse i Frederikshavn Kommune har fjernvarme fra ni varmeværker fra Skagen til Dybvad. Prisforskellen er stor: et standardhus betaler 12.635 kr. om året i Skagen og 23.350 kr. i Dybvad. Her er status for fjernvarmen, værkernes priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Pris 2026 i Frederikshavn by:</strong> 873,75 kr. pr. MWh inkl. moms plus arealbidrag på 23,75 kr. pr. m² i BBR og et målerabonnement fra 875 kr. om året.", ["ffv_pris"]),
   ("<strong>Tilslutning:</strong> 27.500 kr. inkl. moms for private med op til 15 meter stikledning. Forsyningen oplyser erfaringsmæssigt ca. 30.000 kr. for de indvendige installationer.", ["ffv_faa"]),
   ("<strong>Ringledning:</strong> Frederikshavn Varmes 4,8 km ringledning, der også kan forsyne Gærum, ventes sat i drift ultimo 2026.", ["ffv_aar25"]),
   ("<strong>Naturgas-byerne:</strong> Ålbæk, Jerup, Kvissel, Ravnshøj og Haldbjerg/Vangen havde ingen fjernvarmeplaner i screeningen fra 2022, og her skal ejendommene senest i 2035 have en anden varmeforsyning.", ["fre_scr"]),
  ],
  "local_take": "Skagen Varmeværk er nr. 23 og Sæby Varmeværk nr. 54 af 374 værker i Forsyningstilsynets statistik regnet fra det billigste, mens Frederikshavn Varme som nr. 224 ligger over landsgennemsnittet, og Dybvad Varmeværk er nr. 346. Har du fjernvarme i Skagen eller Sæby, er der sjældent penge i at skifte. Har du gasfyr i en af naturgas-byerne, peger kommunens egen screening på individuel opvarmning eller en fælles løsning, og så er en varmepumpe det oplagte alternativ.",
  "contact": ("Frederikshavn Forsyning, Varme", "98 29 90 00 · varme@forsyningen.dk", "ffv_faa"),
  "faq": [
   ("Hvad koster fjernvarme i Frederikshavn?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 18.419 kr. om året inkl. moms hos Frederikshavn Varme, 12.635 kr. hos Skagen Varmeværk og 14.032 kr. hos Sæby Varmeværk. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvad koster det at blive tilsluttet fjernvarme i Frederikshavn?", "Frederikshavn Forsyning tager 27.500 kr. inkl. moms for private med op til 15 meter stikledning. Graver du selv renden, får du 318,75 kr. i rabat pr. meter. Dertil kommer den indvendige installation, som forsyningen erfaringsmæssigt anslår til ca. 30.000 kr.", ["ffv_faa"]),
   ("Hvorfor får Ålbæk ikke fjernvarme?", "Ålbæk ligger ca. 20 km fra både Skagen Varmeværk og Frederikshavn Varme, og kommunens screening fra 2022 vurderede, at det ikke er økonomisk fordelagtigt at føre en ledning dertil. Med 497 ejendomme med naturgas og 68 med oliefyr bør det ifølge screeningen afklares, om der er interesse for en fælles løsning.", ["fre_scr"]),
  ],
}
FV_PAGE["hedensted"] = {
  "kw": "fjernvarme hedensted / hedensted fjernvarme pris 2026 / varmepumpe hedensted",
  "evidence": "Hedensted Fjernvarme oplyser priser og prisstigningen pr. 1/11 2026 og planerne for en spildevandsvarmepumpe, Dansk Fjernvarme beskriver Daugård-projektet, og Hedensted Kommune beskriver fjernvarmeselskaberne og status for varmeplanen (tjekket 4/11 2026).",
  "intro": "36 % af husene i Hedensted Kommune har fjernvarme, og hvert femte har naturgas. Fjernvarmen er dyr her: alle de værker i kommunen, vi har fundet i Forsyningstilsynets statistik, ligger over landsgennemsnittet, og Hedensted Fjernvarme har hævet prisen fra 1. november 2026. Her er status, værkernes priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Pris fra 1/11 2026:</strong> Hedensted Fjernvarme hæver det variable bidrag fra 850 til 931,25 kr. pr. MWh og det faste bidrag fra 32,50 til 33,75 kr. pr. m² inkl. moms. Priserne gælder også pr. 1. januar 2027.", ["hfj_pris"]),
   ("<strong>Daugård:</strong> 330 nye forbrugere kobles på fra Hedensted. Med over 100 % tilmeldte blev tilslutningen gratis, og projektet ventedes færdigt i 2. kvartal 2026.", ["df_daug"]),
   ("<strong>Spildevandsvarmepumpe:</strong> en 4 MW varmepumpe ved Hedensted Spildevand i Daugård skal fra efteråret 2027 levere ca. 20.000 MWh om året og skære naturgassens andel af produktionen fra 20 til 4 %.", ["hfj_spild"]),
   ("<strong>Varmeplanen:</strong> tre af de fire byområder, som varmeplanen fra 2022 pegede på til fjernvarme, er taget ud igen.", ["hed_red"]),
  ],
  "local_take": "RMU Forsyning i Rask Mølle og Uldum er det billigste af værkerne i kommunen i Forsyningstilsynets statistik, men som nr. 203 af 374 ligger det stadig over landsgennemsnittet, og Hedensted Fjernvarme var nr. 295 allerede før prisstigningen i november. Har du gasfyr uden for fjernvarmeområderne, er en luft til vand-varmepumpe det oplagte valg. Bor du i et fjernvarmeområde, så regn begge løsninger igennem, og husk at et tilbud om fjernvarme altid er frivilligt.",
  "contact": ("Hedensted Fjernvarme", "75 89 10 12 · admin@hedensted-fjernvarme.dk", "hfj_pris"),
  "faq": [
   ("Hvad koster fjernvarme i Hedensted?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 20.397 kr. om året inkl. moms hos Hedensted Fjernvarme, 18.121 kr. hos RMU Forsyning og 22.581 kr. hos Løsning Fjernvarme. Landsgennemsnittet er 16.953 kr. Hedensted Fjernvarme har siden hævet prisen pr. 1. november 2026.", ["ft_pris", "hfj_pris"]),
   ("Hvor meget naturgas bruger Hedensted Fjernvarme?", "Hedensted Fjernvarme forventer, at den nye spildevandsvarmepumpe fra 2027 kan reducere naturgassens andel af fjernvarmeproduktionen fra 20 til 4 %. Projektet koster knap 41 mio. kr.", ["hfj_spild"]),
   ("Kan jeg blive tvunget på fjernvarme i Hedensted Kommune?", "Nej. Kommunen skriver, at et tilbud om fjernvarme altid er frivilligt. Ligger din bolig i et område, der er udlagt eller planlagt til fjernvarme, har fjernvarmeselskabet til gengæld ret og pligt til at forsyne dig, hvis du ønsker det.", ["hed_fjv"]),
  ],
}

# ---------- daglig by-rutine 5. nov. 2026: Ringkøbing og Helsingør ----------
# Forsyningstilsynet, prisstatistik januar 2026 (CSV): Ringkøbing-Skjern = værkerne med postnumre i kommunen (6880/6893/6900/6920/6940/6950/6960/6971/6980).
# Kibæk (6933, Herning), Ørnhøj (6973, Herning) og værkerne på 6990 (Holstebro) er udeladt. Helsingør = Forsyning Helsingør Varme (3000) og Hornbæk Fjernvarme (3100).
FV_PRICES["ringkoebing"] = [("Hvide Sande Fjernvarme", "6960", "3.478", "56"), ("Tim Kraftvarmeværk", "6980", "12.093", "437"), ("Skjern Fjernvarme", "6900", "12.390", "531"), ("Videbæk Varme", "6920", "12.754", "543"), ("Lem Varmeværk", "6940", "14.106", "650"), ("Ringkøbing Fjernvarmeværk", "6950", "14.415", "562"), ("Tarm Varmeværk", "6880", "16.855", "707"), ("Troldhede Kraftvarmeværk", "6920", "20.292", "925"), ("Hemmet Varmeværk", "6893", "20.604", "793"), ("Spjald Fjernvarme- og Vandværk", "6971", "24.736", "993")]
FV_PRICES["helsingoer"] = [("Forsyning Helsingør Varme", "3000", "16.628", "567"), ("Hornbæk Fjernvarme", "3100", "18.310", "728")]
SOL_REG["ringkoebing"] = {
  "kw": "solceller ringkøbing-skjern kommune / tilladelse solceller ringkøbing",
  "evidence": "Ringkøbing-Skjern Kommunes gældende retningslinjer for mindre solcelleanlæg i Kommuneplan 2021-2033 (gengivet uændret i forslaget til tillæg nr. 46 fra 2024) og kommunens side om byggetilladelse (tjekket 5/11 2026).",
  "intro": "Ringkøbing-Skjern Kommune kræver som udgangspunkt ikke tilladelse til mindre solcelleanlæg på taget, men kommuneplanen stiller krav om, at panelerne har samme hældning som taget. I områder med bevarende lokalplan, fx Ringkøbings indre by og Vedersø Klit, kan solceller på bygningen være udelukket. Her er reglerne og hvem du kontakter.",
  "sections": [
   ("Solceller på taget: kommuneplanens krav", [
     ("ul", [("Mindre anlæg på <strong>tagflader</strong> kræver som udgangspunkt ikke tilladelse hos kommunen.", ["rks_kp"]),
             ("Solceller og solfangere skal have <strong>samme hældning som taget</strong> og nedfældes i tagfladen.", ["rks_kp"]),
             ("Er panelets højde <strong>under 100 cm</strong>, må det dog anbringes oven på tagfladen.", ["rks_kp"]),
             ("Panelerne kan også bygges ind i facade og tag som en del af arkitekturen.", ["rks_kp"])]),
   ]),
   ("Bevarende lokalplaner: indre by og Vedersø Klit", [
     ("p", "Nogle bygninger er omfattet af en <strong>bevarende lokalplan</strong> eller lignende, hvor solceller på bygningen ikke er en mulighed. Kommunen nævner selv bygninger i den indre by i Ringkøbing og ved Vedersø Klit. Find lokalplanen for din ejendom, før du bestiller.", ["rks_kp"]),
   ]),
   ("Solceller på jorden og i sommerhusområder", [
     ("p", "Det kræver tilladelse at sætte solceller op på <strong>terræn</strong>. I sommerhusområder gives der som udgangspunkt ikke tilladelse til anlæg på terræn, og i landzone skal anlægget helst ligge i tilknytning til de eksisterende bygninger og haven.", ["rks_kp"]),
   ]),
   ("Hvem du kontakter", [
     ("p", "Land, By og Kultur, Smed Sørensens Vej 1 i Ringkøbing, på 99 74 15 15 eller land.by.kultur@rksk.dk. På byggesags- og landzoneområdet har kommunen midlertidigt telefontid om mandagen kl. 10-17.", ["rks_byg"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller tilladelse i Ringkøbing-Skjern Kommune?", "Ikke som udgangspunkt for mindre anlæg på taget. Anlæg på terræn kræver tilladelse, og bevarende lokalplaner kan udelukke solceller på bygningen.", ["rks_kp"]),
   ("Må solcellerne stå på stativ på mit tag i Ringkøbing?", "Kommuneplanen siger, at panelerne skal have samme hældning som taget og nedfældes i tagfladen. Kun paneler under 100 cm i højden må anbringes oven på tagfladen. Vil du vinkle panelerne op, så spørg kommunen først.", ["rks_kp"]),
   ("Kan jeg få solceller på jorden ved mit sommerhus ved Vestkysten?", "Som udgangspunkt ikke. Ringkøbing-Skjern Kommune giver ifølge kommuneplanen som udgangspunkt ikke tilladelse til solcelleanlæg på terræn i sommerhusområder.", ["rks_kp"]),
   ("Hvem kontakter jeg om solceller i Ringkøbing-Skjern Kommune?", "Land, By og Kultur på 99 74 15 15 eller land.by.kultur@rksk.dk.", ["rks_byg"]),
  ],
}
SOL_REG["helsingoer"] = {
  "kw": "solceller helsingør kommune / byggetilladelse solceller helsingør",
  "evidence": "Helsingør Kommunes vejledning 'Energiløsninger' beskriver reglerne for solceller på enfamiliehuse, etageboliger og erhverv i by- og landzone samt solcelleparker på jorden (tjekket 5/11 2026).",
  "intro": "Helsingør Kommune skriver, at solceller på enfamiliehuse, dobbelthuse, rækkehuse og sommerhuse er undtaget for byggetilladelse efter BR18, når byggerettens højde- og afstandsbestemmelser og de brandmæssige løsninger er overholdt. En lokalplan kan kræve ikke-reflekterende paneler, og anlæg på jorden kræver altid tilladelse. Her er reglerne og hvem du kontakter.",
  "sections": [
   ("Huse: undtaget for byggetilladelse på betingelser", [
     ("ul", [("Gælder <strong>enfamiliehuse</strong>, herunder stuehuse i landzone, dobbelthuse, rækkehuse og sommerhuse.", ["hel_sol"]),
             ("Anlægget skal overholde byggerettens <strong>højde- og afstandsbestemmelser</strong> i BR18 §§ 166-195.", ["hel_sol", "br18_179"]),
             ("Anlægget skal følge de brandmæssige <strong>præ-accepterede løsninger</strong>.", ["hel_sol"])]),
   ]),
   ("Lokalplan: ikke-reflekterende paneler", [
     ("p", "En lokalplan kan regulere, om der må sættes <strong>reflekterende materialer</strong> på husene. Så kan du kun bruge solceller, der ikke reflekterer. Kommunens lokalplanportal viser de gældende lokalplaner og byplanvedtægter.", ["hel_sol"]),
   ]),
   ("Etageboliger, erhverv og anlæg på jorden", [
     ("p", "På etageboliger og erhverv i byzone er solceller undtaget for byggetilladelse, hvis anlægget ikke øger lasten på tagkonstruktionen med <strong>mere end 5 %</strong>, dokumenteret ved en beregning. I landzone kræver de landzonetilladelse. Solcelleanlæg på jorden kræver altid byggetilladelse, og fritstående anlæg i landzone kan som udgangspunkt ikke forvente landzonetilladelse.", ["hel_sol"]),
   ]),
   ("Hvem du kontakter", [
     ("p", "Center for By, Land og Vand, Stengade 59 i Helsingør, på 49 28 28 28 eller blv@helsingor.dk. Kommunens vejledning dækker kun bygge- og planloven, ikke afregningen af strømmen.", ["hel_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Helsingør Kommune?", "Ikke på et enfamiliehus, dobbelthus, rækkehus eller sommerhus, når anlægget overholder byggerettens højde- og afstandsbestemmelser og de brandmæssige løsninger. Anlæg på jorden kræver altid byggetilladelse.", ["hel_sol"]),
   ("Må jeg bruge almindelige solcellepaneler, hvis min lokalplan forbyder reflekterende materialer?", "Nej. Regulerer lokalplanen reflekterende materialer, skal du bruge solceller, der ikke reflekterer, ifølge Helsingør Kommune.", ["hel_sol"]),
   ("Gælder reglerne også for sommerhuse i Hornbæk og Dronningmølle?", "Ja, kommunens undtagelse gælder også sommerhuse, når højde-, afstands- og brandkravene er overholdt. Tjek lokalplanen for dit område.", ["hel_sol"]),
   ("Hvem kontakter jeg om solceller i Helsingør Kommune?", "Center for By, Land og Vand på 49 28 28 28 eller blv@helsingor.dk.", ["hel_sol"]),
  ],
}
FV_PAGE["ringkoebing"] = {
  "kw": "fjernvarme ringkøbing / fjernvarme ringkøbing-skjern pris / varmepumpe ringkøbing",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026 for de ti værker i kommunen, Dansk Fjernvarmes artikler om Ringkøbing Fjernvarmes flisværk og Hvide Sande Fjernvarmes priser, og kommunens strategiske varmeplan og varmeinfo (tjekket 5/11 2026).",
  "intro": "Tre ud af fem huse i Ringkøbing-Skjern Kommune har fjernvarme, og prisforskellen mellem værkerne er enorm: i Forsyningstilsynets statistik fra januar 2026 betalte et standardhus 3.478 kr. om året i Hvide Sande og 24.736 kr. i Spjald. Her er status for fjernvarmen, de ti værkers priser og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Hvide Sande:</strong> fra 1. april 2026 er varmeprisen 12,50 kr. pr. MWh, og det faste bidrag er nul resten af året. Et standardhus på 125 m² med 13,4 MWh betaler dermed 1.284 kr. for 2026.", ["hsfv_ned", "df_hsfv"]),
   ("<strong>Ringkøbing:</strong> Ringkøbing Fjernvarme har bygget en 10,5 MW fliskedel og en absorptionsvarmepumpe, der skal fjerne mindst 3 mio. m³ naturgas om året. Naturgas udgjorde 41 % af energimixet før.", ["df_rfv"]),
   ("<strong>Strategisk varmeplan:</strong> kommunen er delt i områder med fjernvarme, godkendt udrulning, potentiale for fjernvarme og områder med individuelle løsninger. I det åbne land kommer der ikke fjernvarme.", ["rks_varme", "rks_svp"]),
   ("<strong>Fjelstervang:</strong> taget ud som muligt fjernvarmeområde i juni 2026 efter for lidt tilslutning.", ["rks_fjel"]),
  ],
  "local_take": "Hvide Sande Fjernvarme er nr. 1 af 374 værker i Forsyningstilsynets statistik, og Tim, Skjern og Videbæk ligger alle i top 25. Har du fjernvarme fra et af dem, er der sjældent penge i en varmepumpe. Spjald Fjernvarme er derimod nr. 360, og Troldhede og Hemmet ligger også et godt stykke over landsgennemsnittet. Har du oliefyr i en landsby eller i det åbne land, peger kommunens egen varmeplan på individuelle løsninger, og så er en luft til vand-varmepumpe det oplagte valg.",
  "contact": ("Ringkøbing-Skjern Kommune, varmeplan", "varme@rksk.dk", "rks_varme"),
  "faq": [
   ("Hvad koster fjernvarme i Ringkøbing-Skjern Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 14.415 kr. om året inkl. moms hos Ringkøbing Fjernvarmeværk, 12.390 kr. hos Skjern Fjernvarme og 16.855 kr. hos Tarm Varmeværk. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvorfor er fjernvarmen så billig i Hvide Sande?", "Hvide Sande Fjernvarme ejer tre vindmøller på havnen og laver i dag 95 % af varmen med solvarme, elkedler og varmepumper. Indtægter fra elmarkedet og systemydelser gjorde det muligt at sætte prisen ned til 12,50 kr. pr. MWh fra 1. april 2026, hvilket værket selv kalder under produktionsprisen.", ["df_hsfv", "hsfv_ned"]),
   ("Hvad gør jeg, hvis min landsby ikke får fjernvarme?", "Kommunen henviser til individuelle løsninger som varmepumper eller mindre fællesanlæg. Anlæg under 250 kW indfyret effekt er ikke omfattet af varmeforsyningsloven og er derfor lettere at etablere, og borger- og sogneforeninger kan søge kommunens pulje til borgermøder om fælles varme.", ["rks_varme"]),
  ],
}
FV_PAGE["helsingoer"] = {
  "kw": "fjernvarme helsingør / forsyning helsingør fjernvarme pris / varmepumpe helsingør",
  "evidence": "Forsyning Helsingør oplyser de godkendte og kommende fjernvarmeområder, status for udbygningen i september 2026, tilslutningspris og priseksempel, og Forsyningstilsynets prisstatistik januar 2026 viser prisen hos Forsyning Helsingør og Hornbæk Fjernvarme (tjekket 5/11 2026).",
  "intro": "Kun 36 % af husene i Helsingør Kommune har fjernvarme, og næsten lige så mange har naturgas. Forsyning Helsingør udbygger i fem godkendte områder frem til 2028, så for mange gasfyr-ejere er spørgsmålet, om fjernvarmen kommer i tide. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Godkendte områder:</strong> Søhelte-kvarteret (færdigt), Marienlyst-kvarteret (under afslutning), Helsingør Bykerne og Yderområde 1 og 2 (i gang), Yderområde 3 (projekteres efteråret 2026), Yderområde 4 (tilbud i 2026) og Espergærde C (2023-2028).", ["fh_status", "fh_esp"]),
   ("<strong>Efter 2028:</strong> yderligere dele af Helsingør, Espergærde og Snekkersten er med i de kommende planer, hvis økonomien er sund og tilslutningen stor nok.", ["fh_nye", "fh_status"]),
   ("<strong>Tilslutning:</strong> 33.750 kr. for et enfamiliehus inkl. gravearbejde og stikledning, eller 687,50 kr. om måneden i fem år. Fjernvarmeenheden koster typisk 40.000-45.000 kr. eller 350 kr. om måneden i abonnement.", ["fh_pris"]),
   ("<strong>Espergærde C:</strong> udbygningen kræver, at mindst 60 % i området tilslutter sig.", ["fh_esp"]),
  ],
  "local_take": "Forsyning Helsingør er nr. 153 af 374 værker i Forsyningstilsynets statistik og ligger lidt under landsgennemsnittet, mens Hornbæk Fjernvarme som nr. 215 ligger over. Har du gasfyr i et af de fem godkendte områder, er fjernvarme det oplagte første tjek. Ligger dit hus uden for både de godkendte og de kommende områder, har Forsyning Helsingør ikke meldt nogen plan ud for dig, og så er en luft til vand-varmepumpe det realistiske alternativ, når gasfyret skal skiftes.",
  "contact": ("Forsyning Helsingør", "48 40 50 50", "fh_nye"),
  "faq": [
   ("Hvad koster fjernvarme i Helsingør?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 16.628 kr. om året inkl. moms hos Forsyning Helsingør og 18.310 kr. hos Hornbæk Fjernvarme. Landsgennemsnittet er 16.953 kr. Forsyning Helsingør oplyser selv 13.623,18 kr. om året for en gennemsnitsfamilie i et standardparcelhus.", ["ft_pris", "fh_pris"]),
   ("Hvor mange har fået fjernvarme i Helsingør siden 2022?", "Forsyning Helsingør havde ved udgangen af juli 2026 registreret 1.146 nye fjernvarmestik siden 2022. Ét stik kan dække mange husstande, fx en boligforening med 50-200 boliger.", ["fh_status"]),
   ("Hvor meget sparer jeg ved at skifte fra gas til fjernvarme i Helsingør?", "Forsyning Helsingør skriver, at de fleste huse kan spare 5-25 % på varmeregningen ved at skifte fra naturgas til fjernvarme. Regn også en varmepumpe igennem, hvis dit område ikke står på planen.", ["fh_nye"]),
  ],
}

# ---------- daglig by-rutine 6. nov. 2026: Stenløse og Frederikssund ----------
# Forsyningstilsynet jan. 2026: Egedal = Maglevad (3660), Slagslunde Fjernvarme (3660), Smørum Kraftvarme (2765).
# Frederikssund = Jægerspris Kraftvarme (3630) og Skuldelev Energiselskab (4050). Vestforbrændings nye net i byen indgår endnu ikke som separat værk.
FV_PRICES["stenloese"] = [("Smørum Kraftvarme", "2765", "7.226", "3"), ("Slagslunde Fjernvarme", "3660", "14.444", "64"), ("Maglevad (Egedal Fjernvarme)", "3660", "15.314", "99")]
FV_PRICES["frederikssund"] = [("Jægerspris Kraftvarme", "3630", "9.525", "8"), ("Skuldelev Energiselskab", "4050", "20.220", "290")]
SOL_REG["stenloese"] = {
  "kw": "solceller stenløse / solceller egedal kommune / byggetilladelse solceller ølstykke",
  "evidence": "Egedal Kommunes side om solceller og solfangere (tjekket 6/11 2026).",
  "intro": "Egedal Kommune skriver, at du selv skal sikre, at solcelleanlægget følger bygningsreglementet, lokalplanen og eventuelle deklarationer. Kræver lokalplanen eller en deklaration ikke-reflekterende tag, skal du søge dispensation. Anlæg på terræn kræver byggetilladelse via Byg og Miljø. Her er reglerne og hvem du kontakter.",
  "sections": [
   ("Dit ansvar før du går i gang", [
     ("ul", [("Anlægget skal følge <strong>bygningsreglementet</strong>, gældende lokalplan og tinglyste deklarationer – også når der ikke kræves tilladelse.", ["ege_sol"]),
             ("Kræver lokalplanen eller en deklaration en bestemt <strong>tagbelægning</strong> eller forbyder reflekterende materialer, skal du søge dispensation.", ["ege_sol"]),
             ("Anlæg på <strong>terræn</strong> kræver byggetilladelse.", ["ege_sol"])]),
   ]),
   ("Hvis du skal søge", [
     ("p", "Ansøg digitalt via Byg og Miljø under kategorien «Faste konstruktioner, som ikke er bygning». Kommunen beder typisk om begrundelse, facade- og tagplan, m² og kWh, farve/glans og datablad. Ansøgningen sendes normalt i nabohøring.", ["ege_sol"]),
   ]),
   ("Hvem du kontakter", [
     ("p", "Byggesag, Dronning Dagmars Vej 200 i Ølstykke, telefon 72 59 72 60, eller via digital post til Egedal Kommune.", ["ege_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller tilladelse i Egedal Kommune?", "Ikke nødvendigvis på taget, hvis anlægget overholder bygningsreglementet og lokalplanen. Dispensation kræves, hvis lokalplan eller deklaration regulerer tag eller refleksion. Anlæg på terræn kræver byggetilladelse.", ["ege_sol"]),
   ("Hvad skal ansøgningen indeholde?", "Begrundelse, evt. fuldmagt, facade- og tagplan med anlægget indtegnet, m² og kWh, størrelse/placering, glans/refleksion, farve på rammer og datablad for solcellerne.", ["ege_sol"]),
   ("Hvem kontakter jeg om solceller i Stenløse eller Ølstykke?", "Byggesag på 72 59 72 60 eller via digital post til Egedal Kommune.", ["ege_sol"]),
  ],
}
SOL_REG["frederikssund"] = {
  "kw": "solceller frederikssund / byggetilladelse solceller frederikssund / solceller slangerup",
  "evidence": "Frederikssund Kommunes side om solfangere og solcelleanlæg (tjekket 6/11 2026).",
  "intro": "Frederikssund Kommune skriver, at solenergianlæg på hustage er omfattet af bygningsreglementet. Du skal søge, hvis anlægget ikke overholder højde- og afstandskravene, eller hvis lokalplan, byplanvedtægt eller servitut kræver dispensation. Anlæg på terræn kræver byggetilladelse. Her er reglerne og hvem du kontakter.",
  "sections": [
   ("Hustage: BR18 og lokalplan", [
     ("ul", [("Anlægget skal følge <strong>bygningsreglementets</strong> højde- og afstandskrav, ellers skal du søge.", ["frs_sol"]),
             ("Tjek <strong>lokalplan</strong>, byplanvedtægt og tinglyste servitutter for tagmateriale og refleksion.", ["frs_sol"]),
             ("Når anlægget er sat op, skal du give kommunen besked, så det kan registreres i <strong>BBR</strong>.", ["frs_sol"])]),
   ]),
   ("Beskyttelseslinjer, fredning og anlæg på jorden", [
     ("p", "Anlæg inden for fredning eller bygge- og beskyttelseslinjer kræver dispensation (strandbeskyttelse søges hos Kystdirektoratet). Fritstående anlæg på terræn, erhverv, etagebolig eller landbrug kræver byggetilladelse via Byg &amp; Miljø; i landzone kan der også kræves landzonetilladelse.", ["frs_sol"]),
   ]),
   ("Hvem du kontakter", [
     ("p", "Frederikssund Kommune, Torvet 2, telefon 47 35 10 00. Ansvarlig for siden er Line Garp Harnæs (kommunens bygningsområde).", ["frs_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Frederikssund Kommune?", "Du skal søge, hvis anlægget ikke overholder BR18's højde- og afstandskrav, eller hvis lokalplan/servitut kræver dispensation. Anlæg på terræn kræver altid byggetilladelse.", ["frs_sol"]),
   ("Skal jeg tjekke lokalplanen for mit hus i Slangerup eller Skibby?", "Ja. Kommunens digitale kort viser lokalplaner og byplanvedtægter for hele kommunen, også Slangerup, Skibby og Jægerspris.", ["frs_sol"]),
   ("Hvem kontakter jeg om solceller i Frederikssund?", "Kommunen på 47 35 10 00. Søg via Byg &amp; Miljø, hvis der kræves tilladelse.", ["frs_sol"]),
  ],
}
FV_PAGE["stenloese"] = {
  "kw": "fjernvarme stenløse / egedal fjernvarme pris / varmepumpe ølstykke",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026 for Maglevad, Slagslunde og Smørum, og Egedal Fjernvarmes side om udbygning i Ølstykke og Stenløse (tjekket 6/11 2026).",
  "intro": "Kun 35 % af husene i Egedal Kommune har fjernvarme, mens næsten fire ud af ti har naturgas. Egedal Fjernvarme udbygger i Ølstykke og Stenløse i etape 11-20 med kampagnepris på tilslutning. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Etape 11-20:</strong> udbygning i Ølstykke og Stenløse. Flere delområder har afsluttet gravearbejde; andre er i gang eller holder informationsmøde ca. seks måneder før gravestart.", ["ege_fv"]),
   ("<strong>Kampagnepris 2027:</strong> 15.000 kr. ved tilmelding før gravearbejde, ellers 45.000 kr. Unit på abonnement ca. 310 kr./md.", ["ege_fv"]),
   ("<strong>Takster:</strong> Egedal Fjernvarme har offentliggjort takstblad gældende fra 1. august 2026 og takstblad for 2027.", ["ege_pris"]),
   ("<strong>Smørumnedre:</strong> Smørum Kraftvarme er blandt landets billigste værker i Forsyningstilsynets statistik.", ["ft_pris"]),
  ],
  "local_take": "Maglevad (Egedal Fjernvarme) er nr. 99 af 374 værker i Forsyningstilsynets statistik og ligger under landsgennemsnittet. Slagslunde er nr. 64, og Smørum Kraftvarme er nr. 3. Har du gasfyr i et udvidelsesområde i Ølstykke eller Stenløse, er fjernvarme til kampagnepris det første tjek. Ligger huset uden for udbygningen, er en luft til vand-varmepumpe det realistiske alternativ.",
  "contact": ("Egedal Fjernvarme", "30 20 10 19 · adm@egedalfjernvarme.dk", "ege_fv"),
  "faq": [
   ("Hvad koster fjernvarme i Egedal Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 15.314 kr. om året inkl. moms hos Maglevad (Egedal Fjernvarme), 14.444 kr. hos Slagslunde Fjernvarme og 7.226 kr. hos Smørum Kraftvarme. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvornår kan jeg få fjernvarme i Stenløse?", "Det afhænger af din etape. Se tidsplanen på egedalfjernvarme.dk. Tilmeld dig tidligt for at få kampagneprisen.", ["ege_fv"]),
   ("Kan jeg få unit på abonnement?", "Ja. A-modellen inkluderer opsætning, service og udskiftning for ca. 310 kr. om måneden i 2027. Alternativt ejer du selv anlægget (E-model).", ["ege_fv"]),
  ],
}
FV_PAGE["frederikssund"] = {
  "kw": "fjernvarme frederikssund / vestforbrænding frederikssund / varmepumpe slangerup",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026 for Jægerspris og Skuldelev, kommunens klimastatus juli 2026 og Vestforbrændings nyhed om energicentralen (tjekket 6/11 2026).",
  "intro": "Kun 24 % af husene i Frederikssund Kommune har fjernvarme, mens næsten fire ud af ti har naturgas. Vestforbrænding udruller i byen, Græse Bakkeby, Vinge og St. Rørbæk frem mod 2030 og bygger en ny energicentral. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Frem mod 2030:</strong> Frederikssund by, Græse Bakkeby, Vinge og St. Rørbæk forventes at få fjernvarme inden udgangen af 2030.", ["frs_klima"]),
   ("<strong>Skibby og Slangerup:</strong> usikre; tidligst 2032, hvis genberegning og scenariearbejde viser positiv sag.", ["frs_klima"]),
   ("<strong>Energicentral:</strong> 19 MW elkedel og 8.500 m³ akkumuleringstank. Anlæg efterår 2026, drift forår 2028, kapacitet 2.000-2.700 standardhuse; forsyner også dele af Egedal.", ["vf_energi"]),
   ("<strong>Eksisterende værker:</strong> Jægerspris Kraftvarme og Skuldelev Energiselskab står i Forsyningstilsynets statistik; begge har allerede sat elkedler/varmepumper ind for at mindske gasforbruget.", ["frs_klima", "ft_pris"]),
  ],
  "local_take": "Jægerspris Kraftvarme er nr. 8 af 374 værker og meget billig, mens Skuldelev som nr. 290 ligger over landsgennemsnittet. Har du gasfyr i Frederikssund by, Græse Bakkeby, Vinge eller St. Rørbæk, så følg Vestforbrændings udrulning. Bor du i Skibby, Slangerup eller uden for planerne, er en luft til vand-varmepumpe det realistiske valg, når gasfyret skal skiftes – kommunen opfordrer selv til det.",
  "contact": ("Frederikssund Kommune, varme", "47 35 10 00", "frs_varme"),
  "faq": [
   ("Hvad koster fjernvarme i Frederikssund Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 9.525 kr. om året inkl. moms hos Jægerspris Kraftvarme og 20.220 kr. hos Skuldelev Energiselskab. Landsgennemsnittet er 16.953 kr. Vestforbrændings nye net i byen er endnu ikke med som separat værk i statistikken.", ["ft_pris"]),
   ("Hvornår kommer fjernvarmen til Frederikssund by?", "Kommunen forventer udgangen af 2030 for byen, Græse Bakkeby, Vinge og St. Rørbæk. Energicentralen skal efter planen være i drift forår 2028.", ["frs_klima", "vf_energi"]),
   ("Hvad gør jeg, hvis jeg bor i Skibby eller Slangerup?", "Projekterne er usikre. Skibby genberegnes, Slangerup får scenarier i sommeren 2026. Kommunen opfordrer til individuelle varmepumper eller mindre fællesløsninger, hvor fjernvarmen ikke kommer.", ["frs_klima", "frs_faq"]),
  ],
}

# ---------- daglig by-rutine 9. nov. 2026: Skanderborg og Vordingborg ----------
# Forsyningstilsynet jan. 2026 (research-archive/energitjekket/2026-11-01/ft_prisstatistik_jan2026.csv): Skanderborg = Rye Varmeværk (8680), Skanderborg-Hørning (8660), Galten (8464).
# Ry Varmeværk og Kredsløbs net i Skovby/Galten nord indgår ikke som separate værker med postnr. i kommunen. Vordingborg = Stege (4780), Vordingborg Fjernvarme (4760), Præstø (4720); Lendemarke (E.ON) ikke separat.
FV_PRICES["skanderborg"] = [("Rye Varmeværk (Gl. Rye)", "8680", "13.404", "40"), ("Skanderborg-Hørning Fjernvarme", "8660", "13.493", "44"), ("Galten Varmeværk", "8464", "13.613", "45")]
FV_PRICES["vordingborg"] = [("Stege Fjernvarme", "4780", "16.408", "143"), ("Vordingborg Fjernvarme", "4760", "19.591", "268"), ("Præstø Fjernvarme", "4720", "19.882", "280")]
SOL_REG["skanderborg"] = {
  "kw": "solceller skanderborg / byggetilladelse solceller skanderborg / solceller ry galten hørning",
  "evidence": "Skanderborg Kommunes side om solcelleanlæg (tjekket 9/11 2026).",
  "intro": "Skanderborg Kommune skriver, at du ofte kan sætte solceller op uden godkendelse. På enfamiliehuse, dobbelthuse og sommerhuse skal anlægget følge tagets hældning, højst hæves 1 m over et fladt tag og overholde lokalplan, byplanvedtægt og deklarationer. Her er reglerne, afstandskravene og hvem du kontakter.",
  "sections": [
   ("Uden ansøgning: de fem vilkår", [
     ("ul", [("Anlægget <strong>følger tagets hældning</strong>; på flade tage højst 1 m over tagfladen.", ["skb_sol"]),
             ("Det overholder <strong>lokalplan, byplanvedtægt og tinglyste deklarationer</strong>, som kan regulere størrelse, udseende eller tagfarve.", ["skb_sol"]),
             ("Det overholder bygningsreglementets <strong>afstands- og højdebestemmelser</strong> og reglerne om konstruktion – kan taget klare vægten og snelasten?", ["skb_sol"])]),
   ]),
   ("Når du skal søge", [
     ("p", "Byggetilladelse kræves, hvis anlægget står frit på terræn og er over 1,8 m højt, ikke følger taghældningen, hæves mere end 1 m over et fladt tag eller overskrider byggeretten. Dispensation kræves, hvis lokalplanen forbyder blanke og reflekterende overflader, har bevaringsbestemmelser eller kræver, at anlægget bygges ind i taget. På terræn skal anlægget holde 2,5 m til skel, i sommerhusområder 5 m.", ["skb_sol"]),
   ]),
   ("Hvem du kontakter", [
     ("p", "Byggesag på byggesag@skanderborg.dk eller 87 94 77 03. Ligger huset nær skov, sø, å eller i et fredet område, kontakt Åben Land på aabenland@skanderborg.dk.", ["skb_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Skanderborg Kommune?", "Ikke på enfamiliehuse, dobbelthuse og sommerhuse, når anlægget følger tagets hældning, højst hæves 1 m over et fladt tag og overholder lokalplan og bygningsreglement. Fritstående anlæg over 1,8 m kræver byggetilladelse.", ["skb_sol"]),
   ("Hvor tæt på skel må solceller på jorden stå?", "Som udgangspunkt 2,5 m fra skel, i sommerhusområder 5 m. Vil du tættere på, skal du søge byggetilladelse.", ["skb_sol"]),
   ("Kan jeg beregne økonomien i solceller i Skanderborg?", "Kommunen henviser til et gratis beregningsværktøj, som er åbent til og med november 2026. Se kommunens side om solceller på tage.", ["skb_solsim"]),
  ],
}
SOL_REG["vordingborg"] = {
  "kw": "solceller vordingborg / byggetilladelse solceller vordingborg / solceller præstø stege",
  "evidence": "Vordingborg Kommunes side om solceller og side om byggetilladelse (tjekket 9/11 2026).",
  "intro": "Vordingborg Kommune skriver, at solceller på huse, sommerhuse, garager, carporte og udhuse kan sættes op uden ansøgning, når anlægget følger tagets hældning. Du skal selv tjekke servitutter og lokalplaner og anmelde anlægget til BBR. Fredede og bevaringsværdige bygninger og anlæg på stativ kræver altid byggetilladelse. Her er reglerne og hvem du kontakter.",
  "sections": [
   ("Uden ansøgning – men med dit ansvar", [
     ("ul", [("Anlægget skal <strong>følge tagets hældning</strong>, lagt oven på eller nedfældet i taget.", ["vor_sol"]),
             ("Du skal selv undersøge <strong>servitutter og lokalplaner</strong>; mange lokalplaner har vilkår om solceller.", ["vor_sol"]),
             ("Anlægget skal <strong>anmeldes til BBR</strong> og overholde bygningsreglementets krav til højde, afstand og konstruktion.", ["vor_sol"])]),
   ]),
   ("Altid byggetilladelse", [
     ("p", "Fredede og bevaringsværdige bygninger og anlæg på stativ på fladt tag eller terræn kræver altid byggetilladelse; i landzone evt. også landzonetilladelse. Bor du i en fredet bygning, skal du først have tilladelse fra Slots- og Kulturstyrelsen. Lokalplaner, bygge- og beskyttelseslinjer og Facaderådets retningslinjer kan tjekkes på KortVordingborg.", ["vor_sol", "vor_byg"]),
   ]),
   ("Hvem du kontakter", [
     ("p", "Byggeri på telefon 55 36 24 50 (hverdage kl. 9-12) eller byg@vordingborg.dk. Ansøgninger sendes via Byg og Miljø.", ["vor_byg"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller tilladelse i Vordingborg Kommune?", "Ikke på almindelige huse, sommerhuse og udhuse, når anlægget følger tagets hældning. Fredede og bevaringsværdige bygninger og anlæg på stativ eller terræn kræver altid byggetilladelse.", ["vor_sol"]),
   ("Skal jeg give kommunen besked om mine solceller?", "Ja. Anlægget skal anmeldes til BBR, også når det ikke kræver tilladelse.", ["vor_sol"]),
   ("Hvem kontakter jeg om solceller i Præstø, Stege eller Vordingborg?", "Vordingborg Kommune, Byggeri, på 55 36 24 50 eller byg@vordingborg.dk.", ["vor_byg"]),
  ],
}
FV_PAGE["skanderborg"] = {
  "kw": "fjernvarme skanderborg / skanderborg-hørning fjernvarme pris / varmepumpe herskind låsby",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026 for Rye, Skanderborg-Hørning og Galten, Skanderborg Kommunes side om varme og strategisk varmeplan, udvalgssagen om Mesing 4/11 2026 (tjekket 9/11 2026).",
  "intro": "To ud af tre huse i Skanderborg Kommune har fjernvarme, og de tre værker i Forsyningstilsynets statistik ligger alle blandt landets billigste. Men i flere landsbyer er fjernvarmen stoppet. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Fået fjernvarme:</strong> Galten nord samt Skovby, Storring og Stjær (Kredsløb).", ["skb_varme"]),
   ("<strong>Stoppet:</strong> Herskind, Låsby, Galten syd og Skovby syd – for få tilmeldinger.", ["skb_varme"]),
   ("<strong>Ikke potentielle:</strong> Dørup, Sjelle og Skjørring. Voerladegård er for langt fra de eksisterende værker; en lokal gruppe arbejder for en fælles løsning.", ["skb_varme"]),
   ("<strong>Mesing:</strong> varmeprojekt for 112 ejendomme med tilslutningsbidrag på 26.000 kr. Det kræver en vindmølle og tilskud fra fjernvarmepuljen; udvalget udsatte sagen 4/11 2026.", ["skb_mesing"]),
  ],
  "local_take": "Rye Varmeværk, Skanderborg-Hørning Fjernvarme og Galten Varmeværk er nr. 40, 44 og 45 af 374 værker i Forsyningstilsynets statistik og ligger alle et godt stykke under landsgennemsnittet. Har du fjernvarme i Skanderborg, Hørning, Galten eller Gl. Rye, er der sjældent penge i at skifte til varmepumpe. Bor du i en af landsbyerne, hvor fjernvarmen er stoppet eller ikke kommer, er en luft til vand-varmepumpe eller en fælles løsning med naboerne det realistiske valg.",
  "contact": ("Skanderborg-Hørning Fjernvarme", "87 93 29 29 · cafe@skfj.dk", "skb_varme"),
  "faq": [
   ("Hvad koster fjernvarme i Skanderborg Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 13.404 kr. om året inkl. moms hos Rye Varmeværk, 13.493 kr. hos Skanderborg-Hørning Fjernvarme og 13.613 kr. hos Galten Varmeværk. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Får Mesing fjernvarme?", "Det er ikke afgjort. Projektet forudsætter en vindmølle ved Mesing og tilskud fra fjernvarmepuljen. Klima-, Miljø- og Planudvalget udsatte sagen 4. november 2026. Tilslutning vil være frivillig.", ["skb_mesing"]),
   ("Har jeg tilslutningspligt til fjernvarme i Skanderborg?", "Det kan du have. Se kommunens kort over tilslutningspligt. Tilslutningspligt til naturgas gælder ikke længere, og nye lavenergihuse efter BR18 kan få dispensation fra fjernvarme-pligten.", ["skb_varme"]),
  ],
}
FV_PAGE["vordingborg"] = {
  "kw": "fjernvarme vordingborg / vordingborg forsyning fjernvarme nyråd / varmepumpe præstø stege",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026 for Stege, Vordingborg og Præstø, Vordingborg Kommunes side om varmeforsyning og Strategisk Energiplan 2023, Vordingborg Forsynings sider om Nyråd og Ørslev (tjekket 9/11 2026).",
  "intro": "Kun hvert tredje hus i Vordingborg Kommune har fjernvarme. Vordingborg Forsyning er ved at afslutte udbygningen i Nyråd, og varmeplanen peger på Stensved og dele af Præstø frem mod 2028. Resten af kommunen forventes at få individuel opvarmning. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Nyråd:</strong> 908 tilmeldte ejendomme; projektperioden løber til november 2026, og en stor del af byen forventes at få fjernvarme omkring efteråret 2026. Samlet løsning med stik, installation og unit koster 10.000 kr. inkl. moms.", ["vf_nyraad", "vf_nyraad_faq"]),
   ("<strong>Ørslev:</strong> udbygningen 2021-2024 er stort set gennemført; 462 af 511 tilmeldte var tilsluttet i maj 2024.", ["vf_oerslev"]),
   ("<strong>Frem mod 2028:</strong> forventet udbygning til Stensved og dele af Præstø. Kun få andre naturgasområder har potentiale.", ["vor_varme", "vor_ep"]),
   ("<strong>Værkerne:</strong> Ifølge energiplanen 2023 producerer Stege Fjernvarme på halm, solvarme og olie, Vordingborg Fjernvarme på halm, flis, elkedel og naturgas, og Præstø Fjernvarme bl.a. på varmepumpe, træpiller og solvarme.", ["vor_ep"]),
  ],
  "local_take": "Stege Fjernvarme er nr. 143 af 374 værker i Forsyningstilsynets statistik og ligger under landsgennemsnittet, mens Vordingborg Fjernvarme (nr. 268) og Præstø Fjernvarme (nr. 280) ligger over. Bor du i Nyråd eller Ørslev, er fjernvarme det oplagte første tjek – og i Nyråd kan du ikke få varmepumpetilskud. I de mange landsbyer med olie, gas eller elvarme uden fjernvarmeplaner peger kommunen selv på varmepumper.",
  "contact": ("Vordingborg Forsyning", "55 35 37 00 · kontakt@vordingborgforsyning.dk", "vf_nyraad"),
  "faq": [
   ("Hvad koster fjernvarme i Vordingborg Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 16.408 kr. om året inkl. moms hos Stege Fjernvarme, 19.591 kr. hos Vordingborg Fjernvarme og 19.882 kr. hos Præstø Fjernvarme. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvad koster det at få fjernvarme i Nyråd?", "Vordingborg Forsyning tilbyder stik, installation og unit for 10.000 kr. inkl. moms, evt. som afdrag over op til tre år. Der er ingen binding og ingen tilslutningspligt.", ["vf_nyraad_faq"]),
   ("Kommer der fjernvarme til Jungshoved eller Lundby?", "Ikke som besluttet projekt. Energiplanen vil i første omgang analysere potentialet for lokal fælles varme i Jungshoved by, den østlige del af Præstø og Lundby. Den forventede fjernvarmeudbygning frem mod 2028 gælder Stensved og dele af Præstø; de fleste andre områder forventes at få individuel opvarmning, fx varmepumper.", ["vor_varme", "vor_ep"]),
  ],
}

# ---------- 10. nov. 2026: rettelse af 'Pr. MWh'-kolonnen (rang var sat ind i stedet for MWh-pris) ----------
# Forsyningstilsynet jan. 2026, kolonne MWhPrisInklMoms (research-archive/energitjekket/2026-11-01/ft_prisstatistik_jan2026.csv)
def _fix_mwh(c, fix):
    FV_PRICES[c] = [(v, pn, p, fix.get(v, m)) for v, pn, p, m in FV_PRICES[c]]
_fix_mwh("stenloese", {"Smørum Kraftvarme": "273", "Slagslunde Fjernvarme": "543", "Maglevad (Egedal Fjernvarme)": "479"})
_fix_mwh("frederikssund", {"Jægerspris Kraftvarme": "250", "Skuldelev Energiselskab": "752"})
_fix_mwh("skanderborg", {"Rye Varmeværk (Gl. Rye)": "455", "Skanderborg-Hørning Fjernvarme": "582", "Galten Varmeværk": "450"})
_fix_mwh("vordingborg", {"Stege Fjernvarme": "531", "Vordingborg Fjernvarme": "960", "Præstø Fjernvarme": "746"})

# ---------- daglig by-rutine 10. nov. 2026: København og Vejen ----------
# Forsyningstilsynet jan. 2026: København = HOFOR Fjernvarme P/S (2300; nr. 223 af 374). Frederiksberg Fjernvarme ligger i Frederiksberg Kommune og er ikke med.
# Vejen = Brørup Fjernvarme (6650, nr. 27), Vejen Varmeværk/Varmega (6600, nr. 80), Rødding Fjernvarme (6630, nr. 86), Holsted Varmeværk (6670, nr. 345).
FV_PRICES["koebenhavn"] = [("HOFOR Fjernvarme", "2300", "18.417", "785")]
FV_PRICES["vejen"] = [("Brørup Fjernvarme", "6650", "12.940", "400"), ("Vejen Varmeværk (Varmega)", "6600", "14.792", "675"), ("Rødding Fjernvarme", "6630", "14.961", "612"), ("Holsted Varmeværk", "6670", "23.267", "1.050")]
SOL_REG["koebenhavn"] = {
  "kw": "solceller københavn / byggetilladelse solceller københavns kommune / solceller villa servitut københavn",
  "evidence": "Københavns Kommunes sider om solceller og byggetilladelse og om servitutter samt kommunens arkitektoniske retningslinjer for solceller (PDF, juli 2026) (tjekket 10/11 2026).",
  "intro": "Københavns Kommune skriver, at solceller relativt enkelt kan sættes op på eksisterende tage, fx på enfamiliehuse, carporte, garager og udhuse. Men byggetilladelse kræves i flere tilfælde, blandt andet når grunden er omfattet af lokalplan eller servitutter. Her er reglerne, kommunens arkitektoniske krav og hvem du kontakter.",
  "sections": [
   ("Hvornår du skal have byggetilladelse", [
     ("ul", [("Anlægget overholder ikke bygningsreglementets <strong>højde- og afstandskrav</strong>.", ["kbh_sol"]),
             ("Det påvirker <strong>brand- eller konstruktionsforhold</strong> eller udløser en fornyet helhedsvurdering.", ["kbh_sol"]),
             ("Grunden er omfattet af <strong>lokalplan eller servitutter</strong>, eller ejendommen er fredet eller bevaringsværdig.", ["kbh_sol"])]),
   ]),
   ("Kommunens arkitektoniske retningslinjer", [
     ("p", "Panelerne skal så vidt muligt have samme farve som tagmaterialet, passe til tagets form og rytme, være refleksfrie og holde afstand til tagkip, tagkant og gesims. Rør og kabler må ikke være synlige. Af hensyn til arkitekturen kan solceller i nogle tilfælde kun sidde mod gård- eller bagsiden, og i områder med høje bevaringsværdier som Indre By kan det være svært at indpasse dem.", ["kbh_solret"]),
     ("p", "Mange villaområder er omfattet af servitutter, der blev tinglyst i starten af 1900-tallet. Tjek tingbogen og lokalplanen for din adresse.", ["kbh_serv"]),
   ]),
   ("Registrering og hvem du kontakter", [
     ("p", "Elinstallatøren registrerer anlægget hos netselskabet. Når anlægget er sat op, skal du kontakte kommunen, så det registreres i BBR. Område for Bygninger, Njalsgade 13, telefon 33 66 52 00 (hverdage kl. 9-16).", ["kbh_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Københavns Kommune?", "Kun i visse tilfælde: hvis anlægget bryder bygningsreglementets højde- og afstandskrav, påvirker brand- eller konstruktionsforhold, udløser en helhedsvurdering, hvis grunden er omfattet af lokalplan eller servitutter, eller hvis ejendommen er fredet eller bevaringsværdig.", ["kbh_sol"]),
   ("Må solcellerne være sorte på et rødt tegltag i København?", "Kommunens retningslinjer siger, at solcellerne så vidt muligt skal have samme farve som det eksisterende tagmateriale og være refleksfrie, og at inddækninger skal have samme farve som solcellerne.", ["kbh_solret"]),
   ("Skal kommunen have besked, når solcellerne er sat op?", "Ja. Københavns Kommune skal registrere anlægget i BBR, og elinstallatøren skal registrere det hos netselskabet.", ["kbh_sol"]),
  ],
}
SOL_REG["vejen"] = {
  "kw": "solceller vejen / byggetilladelse solceller vejen kommune / solceller brørup holsted rødding",
  "evidence": "Vejen Kommunes side om byggetilladelse, afsnittet om tekniske anlæg og solenergi (tjekket 10/11 2026).",
  "intro": "Vejen Kommune skriver, at et solanlæg til brug for én familie på det eksisterende tag af en bolig som udgangspunkt hverken kræver byggetilladelse eller landzonetilladelse. Lokalplaner, fredninger og naturbeskyttelsesloven kan dog kræve dispensation, og anlæg på terræn kræver altid tilladelse. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Uden ansøgning", [
     ("ul", [("Anlægget er til <strong>én familie</strong> og sidder på <strong>det eksisterende tag af en bolig</strong>.", ["vjn_byg"]),
             ("Hverken lokalplan, fredning eller naturbeskyttelsesloven kræver dispensation på din grund.", ["vjn_byg"]),
             ("Anlægget skal <strong>altid registreres i BBR</strong>.", ["vjn_byg"])]),
   ]),
   ("Når du skal søge", [
     ("p", "Et fritstående anlæg på terræn eller et anlæg på en erhvervs- eller landbrugsbygning kræver byggetilladelse, og kommunen kan stille vilkår om anlæggets udseende, herunder farve og refleksion. Ligger grunden i landzone eller nær beskyttet natur, kan der også være brug for landzonetilladelse eller dispensation fra bygge- og beskyttelseslinjer.", ["vjn_byg"]),
   ]),
   ("Sådan søger du", [
     ("p", "Ansøgningen sendes via Byg & Miljø, hvor du også kan undersøge de regler og særlige forhold, der gælder for din adresse. Vejen Kommune har telefon 79 96 50 00.", ["vjn_byg", "vjn_fv"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Vejen Kommune?", "Ikke på det eksisterende tag af en bolig, når anlægget er til én familie, medmindre lokalplan, fredning eller naturbeskyttelsesloven kræver dispensation. Anlæg på terræn og på erhvervs- eller landbrugsbygninger kræver byggetilladelse.", ["vjn_byg"]),
   ("Kan kommunen stille krav til solcellernes udseende?", "Ja, når anlægget kræver byggetilladelse, kan Vejen Kommune stille vilkår om farve og refleksion.", ["vjn_byg"]),
   ("Skal mine solceller registreres i BBR?", "Ja. Vejen Kommune skriver, at solanlæg altid skal registreres i BBR.", ["vjn_byg"]),
  ],
}
FV_PAGE["koebenhavn"] = {
  "kw": "fjernvarme københavn / hofor fjernvarme pris / varmepumpe københavn tilslutningspligt",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026 for HOFOR Fjernvarme, Københavns Kommunes side om tilslutningspligt, HOFORs sider om fremtidens fjernvarme og varmepumpen i Sundkrogsgade (tjekket 10/11 2026).",
  "intro": "94 % af parcel- og rækkehusene i Københavns Kommune har fjernvarme, og HOFOR er i gang med at sænke temperaturen i nettet, så store varmepumper kan overtage mere af varmen. Enfamiliehuse må frit vælge en varmepumpe, men effektbidraget følger matriklen. Her er status, prisen og regnestykket.",
  "status": [
   ("<strong>Tilslutningspligt:</strong> gælder i København. Enfamiliehuse og ejendomme under 250 kW må vælge fx en varmepumpe, men betaler fortsat effektbidrag til HOFOR, hvis matriklen har tinglyst tilslutningspligt.", ["kbh_tilsl"]),
   ("<strong>Lavere temperatur:</strong> HOFOR tester fremtidens fjernvarme fra 2026 og sænker gradvist temperaturen bydel for bydel fra 2027. Hele byen forventes omstillet i 2033.", ["hofor_vk"]),
   ("<strong>Dit anlæg:</strong> ca. 70 % af de ca. 32.000 anlæg fungerer fint efter en mindre justering, ca. 25 % ligger i en gråzone, og ca. 5 % – især i ejendomme fra før 1950 – kan kræve større opgraderinger. Ejeren betaler selv.", ["hofor_vk"]),
   ("<strong>Nordhavn:</strong> en 24 MW havvandsvarmepumpe installeres fra efteråret 2026 og skal i drift i løbet af vinteren 2027/2028.", ["hofor_sk"]),
  ],
  "local_take": "HOFOR Fjernvarme er nr. 223 af 374 værker i Forsyningstilsynets statistik og ligger lidt over landsgennemsnittet. Fordi effektbidraget skal betales, selvom du skifter til varmepumpe, er der sjældent penge i at forlade fjernvarmen i København. Varmepumpen er mest relevant for de få huse med olie, elvarme eller anden opvarmning – og for at få det fulde udbytte af fjernvarmen bør du først tjekke, om dit anlæg er klar til lavere temperatur.",
  "contact": ("HOFOR, kundeservice", "33 95 33 95 (hverdage kl. 8.30-14.30) · kundeservice@hofor.dk", "hofor_vk"),
  "faq": [
   ("Hvad koster fjernvarme i København?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 18.417 kr. om året inkl. moms hos HOFOR Fjernvarme. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Slipper jeg for effektbidraget, hvis jeg skifter til varmepumpe?", "Nej, ikke hvis matriklen har tinglyst tilslutningspligt. Københavns Kommune kan i få tilfælde give dispensation, fx til et nyt enfamiliehus med lavenergistatus.", ["kbh_tilsl"]),
   ("Hvordan ved jeg, om mit fjernvarmeanlæg er klar til lavere temperatur?", "HOFOR skriver, at det tegner godt, hvis anlægget kan varme boligen op med 55 graders fremløb, når det er 0 grader udenfor. Se også på årsregningen, om du får bonus eller betaler merpris for afkøling. HOFORs energirådgivere kan kontaktes på spareraad@hofor.dk.", ["hofor_vk"]),
  ],
}
FV_PAGE["vejen"] = {
  "kw": "fjernvarme vejen / brørup fjernvarme pris / varmepumpe jels",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026 for Brørup, Vejen, Rødding og Holsted, Vejen Kommunes side om fjernvarmeforsyning, Økonomiudvalgets sag om Jels Varme 2/12 2025 og lokale nyheder om Jels og landsbyerne (tjekket 10/11 2026).",
  "intro": "Kun 45 % af husene i Vejen Kommune har fjernvarme, og prisen afhænger meget af, hvor du bor: Brørup Fjernvarme er blandt landets billigste, Holsted Varmeværk blandt de dyreste. I Jels er planerne om fjernvarme opgivet. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Fire værker:</strong> Varmega (tidl. Vejen Varmeværk), Holsted Varmeværk, Brørup Fjernvarme og Rødding Varmecentral.", ["vjn_fv"]),
   ("<strong>Jels:</strong> Jels Varme søgte om en kommunegaranti på op til 128,8 mio. kr.; projektet havde 793 bygninger i området og 448 tilkendegivelser. Økonomiudvalget anbefalede 2/12 2025 at afvise. En ny ansøgning blev ikke sendt videre, og selskabet indkaldte til generalforsamling 23/9 2026 for at nedlægge det.", ["vjn_jels", "vjn_jels2"]),
   ("<strong>Landsbyerne:</strong> 13 landsbyer med primært naturgas skal ifølge kommunen (2022) selv finde en løsning; ni har mulighed for en fælles løsning, resten er for små.", ["vjn_lands"]),
   ("<strong>Rødding:</strong> hele forsyningsområdet var tilkoblet og fuldt udbygget i 2022, mens Brørup, Holsted og Vejen konverterede i deres eksisterende områder.", ["vjn_2035"]),
  ],
  "local_take": "Brørup Fjernvarme er nr. 27 af 374 værker i Forsyningstilsynets statistik, Vejen Varmeværk (Varmega) nr. 80 og Rødding nr. 86 – alle under landsgennemsnittet. Holsted Varmeværk er nr. 345 og ligger over 6.000 kr. over gennemsnittet for et standardhus. Har du fjernvarme i Brørup, Vejen eller Rødding, er der sjældent penge i at skifte. I Jels og de små gasbyer er en luft til vand-varmepumpe det realistiske valg.",
  "contact": ("Varmega (tidl. Vejen Varmeværk)", "69 15 39 00", "vjn_fv"),
  "faq": [
   ("Hvad koster fjernvarme i Vejen Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 12.940 kr. om året inkl. moms hos Brørup Fjernvarme, 14.792 kr. hos Vejen Varmeværk, 14.961 kr. hos Rødding Fjernvarme og 23.267 kr. hos Holsted Varmeværk. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Får Jels fjernvarme?", "Ikke som det ser ud nu. Kommunegarantien blev ikke givet, en ny ansøgning blev ikke sendt til politisk behandling, og Jels Varme indkaldte i september 2026 til generalforsamling for at nedlægge selskabet.", ["vjn_jels", "vjn_jels2"]),
   ("Hvem kontakter jeg om fjernvarme i Holsted, Brørup eller Rødding?", "Holsted Varmeværk på 75 39 26 60, Brørup Fjernvarme på 75 38 13 20 og Rødding Varmecentral på 74 84 16 70. I Vejen by er det Varmega på 69 15 39 00.", ["vjn_fv"]),
  ],
}

# ---------- daglig by-rutine 11. nov. 2026: Varde og Faxe ----------
# Forsyningstilsynet jan. 2026 (research-archive/energitjekket/2026-11-01/ft_prisstatistik_jan2026.csv), rang af 374 efter enfamiliehus-pris:
# Varde Kommunes 9 værker (varmeplanen 2023-2030): Ølgod 65, Outrup 75, Ansager 92, Oksbøl 109, DIN Forsyning (Varde by + Alslev, fælles med Esbjerg) 208, Sig 307, Skovlund 328, Tistrup 353, Nørre Nebel 363.
# Faxe Kommune: Faxe Fjernvarmeselskab 108, Haslev Fjernvarme 311.
FV_PRICES["varde"] = [("Ølgod Fjernvarmeselskab", "6870", "14.502", "545"), ("Outrup Varmeværk", "6855", "14.718", "687"), ("Ansager Varmeværk", "6823", "15.162", "375"),
                      ("Oksbøl Varmeværk", "6840", "15.583", "632"), ("DIN Forsyning Varme (Varde by og Alslev)", "6715", "18.249", "817"), ("Sig Varmeværk", "6800", "21.074", "888"),
                      ("Skovlund Varmeværk", "6823", "22.112", "875"), ("Tistrup Varmeværk", "6862", "24.021", "843"), ("Nørre Nebel Fjernvarme", "6830", "25.205", "1.102")]
FV_PRICES["faxe"] = [("Faxe Fjernvarmeselskab", "4640", "15.566", "858"), ("Haslev Fjernvarme", "4690", "21.199", "861")]
SOL_REG["varde"] = {
  "kw": "solceller varde / byggetilladelse solceller varde kommune / solceller ølgod oksbøl",
  "evidence": "Varde Kommunes side om byggeri, afsnittet om solceller og solfangere (tjekket 11/11 2026).",
  "intro": "Varde Kommune skriver, at solceller på enfamilie-, tofamilie-, række- og sommerhuse og tilhørende småbygninger kan sættes op uden byggetilladelse og uden anmeldelse, når byggeloven er overholdt. Anlægget tæller dog med i bygningshøjden, og lokalplaner og deklarationer kan forbyde det. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Uden byggetilladelse", [
     ("ul", [("Anlægget sidder på et <strong>enfamilie-, tofamilie-, række- eller sommerhus</strong> eller en tilhørende småbygning.", ["var_byg"]),
             ("<strong>Bygningshøjden</strong> overholdes, også med solcellerne medregnet.", ["var_byg"]),
             ("Hverken lokalplan, byplanvedtægt eller tinglyst deklaration regulerer eller forbyder solceller på grunden.", ["var_byg"])]),
   ]),
   ("Anlæg på terræn og andre bygninger", [
     ("p", "Solceller på terræn kan kræve byggetilladelse, hvis anlægget er væsentligt i forhold til omfang, højde og afstand. Det er kommunen, der afgør det, så du skal altid sende projektmateriale til vurdering. Solceller på alle andre typer bygninger kræver altid byggetilladelse.", ["var_byg"]),
   ]),
   ("Kommunens råd om placering", [
     ("p", "Panelerne bør have samme hældning som taget og placeres harmonisk i forhold til kviste, tagvinduer og skorstene. Kommunen råder dig til at få en professionel rådgiver til at vurdere, om tagkonstruktionen kan bære den ekstra vægt. Varde Kommune har telefon 79 94 68 00.", ["var_byg"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Varde Kommune?", "Ikke på enfamilie-, tofamilie-, række- og sommerhuse og tilhørende småbygninger, når byggeloven og bygningshøjden er overholdt. På alle andre bygningstyper kræves altid byggetilladelse.", ["var_byg"]),
   ("Tæller solcellerne med i husets højde?", "Ja. Varde Kommune skriver, at solceller og solfangere skal medregnes i bygningshøjden, som fortsat skal være overholdt.", ["var_byg"]),
   ("Kan en lokalplan forbyde solceller i Varde?", "Ja. Opsætning og placering kan være reguleret af eller forbudt i lokalplaner, byplanvedtægter og tinglyste deklarationer, så tjek din ejendom først.", ["var_byg"]),
  ],
}
SOL_REG["faxe"] = {
  "kw": "solceller faxe / solceller haslev / byggetilladelse solceller faxe kommune",
  "evidence": "Faxe Kommunes side om solceller og solfangeranlæg (tjekket 11/11 2026).",
  "intro": "Faxe Kommune skriver, at et solcelleanlæg på en bygning ikke kræver tilladelse, når det sidder mere end 2,5 meter fra skel – 5 meter i sommerhusområder. Lokalplaner, deklarationer og grundejerforeninger kan dog stille krav, og anlæg på jorden kræver byggetilladelse. Her er reglerne og hvem du kontakter.",
  "sections": [
   ("Det kan stoppe solceller på taget", [
     ("ul", [("<strong>Byplanvedtægter og lokalplaner</strong> – flere kræver fx, at solceller er nedfældet i tagfladen.", ["fax_sol"]),
             ("<strong>Deklarationer</strong> (tjek tinglysning.dk) og <strong>grundejerforeningsvedtægter</strong>.", ["fax_sol"]),
             ("<strong>Fredede eller bevaringsværdige bygninger</strong> og beskyttelseslinjer efter naturbeskyttelsesloven.", ["fax_sol"])]),
   ]),
   ("Dispensation og bevarende lokalplaner", [
     ("p", "Faxe Kommune er åben for at undersøge dispensation på baggrund af konkrete ansøgninger, som sendes til plan@faxekommune.dk. Der lægges vægt på, at anlægget har samme hældning som taget eller er integreret i tagbelægningen. I bevarende lokalplaner ser kommunen på husets arkitektur, bevaringsværdi og synlighed fra vej, sti eller fællesareal.", ["fax_sol"]),
   ]),
   ("Anlæg på jorden og registrering", [
     ("p", "Solceller på jorden er et teknisk anlæg og kræver byggetilladelse, og i landzone også landzonetilladelse. Uanset om anlægget kræver tilladelse, skal det anmeldes til BBR med antal paneler, m² og ydelse i kW. Byg: 56 20 30 30, BBR: 56 20 30 10.", ["fax_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller tilladelse i Faxe Kommune?", "Ikke på en bygning, når anlægget er mere end 2,5 m fra skel (5 m i sommerhusområder) og bygningsreglementets højde- og afstandskrav er overholdt. Ellers kræver det en helhedsvurdering, som du søger om via Byg og Miljø.", ["fax_sol"]),
   ("Kan jeg få dispensation, hvis lokalplanen kræver nedfældede solceller?", "Faxe Kommune skriver, at den er åben for at undersøge dispensation ud fra konkrete ansøgninger. Ansøgningen sendes til plan@faxekommune.dk.", ["fax_sol"]),
   ("Må mine solceller blænde naboen?", "Nej. Kommunen skriver, at solcellerne ikke må give generende refleksioner for naboer, trafikanter og andre omkringboende.", ["fax_sol"]),
  ],
}
FV_PAGE["varde"] = {
  "kw": "fjernvarme varde / fjernvarme pris varde kommune / varmepumpe landsby varde",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026 for kommunens 9 værker, Varde Kommunes varmeplan 2023-2030 og Dansk Fjernvarmes artikler om Helle Energi og Oksbøl Varmeværk (tjekket 11/11 2026).",
  "intro": "56 % af husene i Varde Kommune har fjernvarme fra ni forskellige værker, og prisen afhænger meget af, hvor du bor: Ølgod ligger i den billigste femtedel af landets værker, Nørre Nebel blandt de dyreste. Flere landsbyer får fjernvarme i disse år. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Ni værker:</strong> DIN Forsyning (Varde by og Alslev via transmissionsledning fra Esbjerg), Sig, Ølgod, Nørre Nebel, Ansager, Skovlund, Tistrup, Outrup og Oksbøl.", ["var_vpl"]),
   ("<strong>Billum og Janderup:</strong> Oksbøl Varmeværk har fået ca. 450 nye kunder ved konverteringen og har nu ca. 1.700 i alt. Tilslutning betales med 1.200 kr. om året i 20 år.", ["var_oks"]),
   ("<strong>Helle-byerne:</strong> Helle Energi bygger seks små varmecentraler til Nordenskov, Agerbæk, Fåborg, Næsbjerg, Årre og Starup-Tofterup; ca. 1.300 husstande kan tilsluttes i løbet af 2026 og 2027.", ["var_helle"]),
   ("<strong>Resten:</strong> områder, der er for små eller ligger for langt fra et fjernvarmenet, anbefales en individuel løsning som en varmepumpe.", ["var_vpl"]),
  ],
  "local_take": "Ølgod Fjernvarmeselskab er nr. 65 af 374 værker i Forsyningstilsynets statistik, Outrup nr. 75, Ansager nr. 92 og Oksbøl nr. 109 – alle under landsgennemsnittet. DIN Forsyning, der leverer til Varde by, er nr. 208. Sig, Skovlund, Tistrup og Nørre Nebel ligger alle over 20.000 kr. for et standardhus. Har du fjernvarme i Ølgod, Outrup, Ansager eller Oksbøl, er der sjældent penge i at skifte. I landsbyer uden fjernvarmeplaner er en luft til vand-varmepumpe det realistiske valg.",
  "contact": ("Varde Kommune", "79 94 68 00 · vardekommune@varde.dk", "var_byg"),
  "faq": [
   ("Hvad koster fjernvarme i Varde Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 14.502 kr. om året inkl. moms i Ølgod, 18.249 kr. hos DIN Forsyning (Varde by) og 25.205 kr. i Nørre Nebel. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvem leverer fjernvarme i Varde by?", "DIN Forsyning Varme leverer til Varde by og Alslev via en transmissionsledning. Selskabet leverer også til Esbjerg by og opland.", ["var_vpl"]),
   ("Hvad koster det at blive tilsluttet fjernvarme i Billum og Janderup?", "Oksbøl Varmeværk har valgt en model, hvor man betaler 1.200 kr. om året i konverteringsbidrag i 20 år, inklusive de første 10 meter stikledning.", ["var_oks"]),
  ],
}
FV_PAGE["faxe"] = {
  "kw": "fjernvarme faxe / haslev fjernvarme pris / varmepumpe faxe ladeplads",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026 for Faxe Fjernvarmeselskab og Haslev Fjernvarme, Faxe Kommunes sager om fjernvarme i Haslev og Faxe Ladeplads og Energy Supply om Rønnede, Karise og Dalby (tjekket 11/11 2026).",
  "intro": "Kun hvert femte hus i Faxe Kommune har fjernvarme, og fjernvarmeprojekterne i Faxe Ladeplads, Karise, Dalby og Rønnede er opgivet. I Haslev mangler tre projekter stadig en afklaring. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Faxe Ladeplads:</strong> Byrådet besluttede 30/4 2025, at byen ikke længere er muligt fjernvarmeområde, fordi kun 23 % af det opvarmede areal havde skrevet kontrakt.", ["fax_fl"]),
   ("<strong>Rønnede/Kongsted, Karise og Dalby:</strong> projekterne blev droppet i december 2023 på grund af for lille interesse.", ["fax_es"]),
   ("<strong>Haslev:</strong> Sclerosehospitalet og Bækvej/Lysholm Allé er gennemført; Lysholm Allé/Blomsterkvarteret og Gildringeparken nåede ikke 60 % tilslutning; Floraparken, Pilevang og Grøndalsparken venter på tilslutningsundersøgelse.", ["fax_haslev"]),
   ("<strong>Tilskud:</strong> bor du i et område med fjernvarme eller planlagt fjernvarme, kan du ikke søge statens varmepumpepulje. Uden en realistisk plan inden udgangen af 2026 vil kommunen bede Haslev Fjernvarme føre områderne tilbage til individuel forsyning.", ["fax_haslev"]),
  ],
  "local_take": "Faxe Fjernvarmeselskab er nr. 108 af 374 værker i Forsyningstilsynets statistik og ligger under landsgennemsnittet. Haslev Fjernvarme er nr. 311 og over 5.000 kr. dyrere for et standardhus. Har du fjernvarme i Faxe by, er der sjældent penge i at skifte. Har du gasfyr i Faxe Ladeplads, Karise, Dalby eller Rønnede, er en luft til vand-varmepumpe det realistiske valg.",
  "contact": ("Faxe Kommune", "56 20 30 00 · kommunen@faxekommune.dk", "fax_sol"),
  "faq": [
   ("Hvad koster fjernvarme i Faxe Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 15.566 kr. om året inkl. moms hos Faxe Fjernvarmeselskab og 21.199 kr. hos Haslev Fjernvarme. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Kommer der fjernvarme til Faxe Ladeplads?", "Nej, ikke som det ser ud nu. Byrådet besluttede 30. april 2025, at Faxe Ladeplads ikke længere skal være udlagt som muligt fjernvarmeområde. Faxe Energi havde kun fået kontrakter for 23 % af det opvarmede areal, mens målet var ca. 60-75 %.", ["fax_fl"]),
   ("Kan jeg få tilskud til varmepumpe i Haslev?", "Ikke hvis du bor i et område med fjernvarme eller planlagt fjernvarme. Det gælder bl.a. Floraparken, Pilevang og Grøndalsparken, så længe projekterne ikke er aflyst. Spørg kommunen om status for din adresse.", ["fax_haslev"]),
  ],
}

# ---------- daglig by-rutine 12. nov. 2026: Kalundborg og Skive ----------
# Forsyningstilsynet jan. 2026 (research-archive/energitjekket/2026-11-01/ft_prisstatistik_jan2026.csv), rang af 374 efter enfamiliehus-pris:
# Kalundborg Kommune: Svebølle-Viskinge 162, Hvidebæk 206, Høng 233, Kalundborg Varmeforsyning 299.
# Skive Kommune (værkerne på skive.dk/kollektiv-varmeforsyning): Roslev 149, Glyngøre 166, Durup 186, Højslev-Nr. Søby 192, Skive Fjernvarme 222, Balling-Rødding 241, Ramsing-Lem-Lihme 343, Fur 349.
FV_PRICES["kalundborg"] = [("Svebølle-Viskinge Fjernvarmeselskab", "4470", "16.893", "562"), ("Hvidebæk Fjernvarmeforsyning", "4490", "18.207", "595"),
                           ("Høng Varmeværk", "4270", "18.808", "762"), ("Kalundborg Varmeforsyning A/S", "4400", "20.861", "806")]
FV_PRICES["skive"] = [("Roslev Fjernvarmeselskab", "7870", "16.583", "587"), ("Glyngøre Fjernvarmeværk", "7870", "16.949", "618"), ("Durup Fjernvarme", "7860", "17.741", "593"),
                      ("Højslev-Nr. Søby Fjernvarmeværk", "7840", "17.888", "722"), ("Skive Fjernvarme", "7800", "18.408", "785"), ("Balling-Rødding Varmeværk", "7860", "18.985", "652"),
                      ("Ramsing-Lem-Lihme Kraftvarmeværk", "7860", "23.000", "812"), ("Fur Kraftvarmeværk", "7884", "23.777", "920")]
SOL_REG["kalundborg"] = {
  "kw": "solceller kalundborg / byggetilladelse solceller kalundborg kommune / solceller høng gørlev",
  "evidence": "Kalundborg Kommunes sider om byggetilladelser, sagsbehandlingstider og lokalplaner samt SparEnergis regler for solceller (tjekket 12/11 2026).",
  "intro": "Kalundborg Kommune har ingen særskilt side om solceller, så de generelle regler gælder: ligger panelerne plant på taget af et enfamiliehus, og overholder huset byggeretten i bygningsreglementet, kræver det som udgangspunkt ikke byggetilladelse. Lokalplaner og servitutter kan dog stille krav. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Uden byggetilladelse", [
     ("ul", [("Panelerne ligger <strong>plant på taget</strong> af et enfamiliehus.", ["se_sol"]),
             ("Huset overholder <strong>byggeretten i BR18 kapitel 8</strong> – højde og afstand til skel – også med solcellerne.", ["kal_byg"]),
             ("Hverken lokalplan, byplanvedtægt, fredning eller servitut regulerer solceller på grunden.", ["se_sol", "kal_lp"])]),
   ]),
   ("Lokalplaner og dispensation", [
     ("p", "En lokalplan kan fastsætte bindende regler for, hvordan bebyggelsen skal se ud, og kan kun ændres med en ny lokalplan. Du kan søge dispensation, men kun til mindre væsentlige lempelser, der ikke strider mod planens hovedprincipper. Er din ejendom ikke omfattet af en lokalplan, gælder kommuneplanrammerne og byggelovens almindelige regler.", ["kal_lp"]),
   ]),
   ("Når du skal søge", [
     ("p", "Ansøgningen sendes via Byg og Miljø. For småhusbyggeri lover kommunen en maksimal sagsbehandlingstid på 65 dage, når ansøgningen er indsendt efter 1. september 2026, er fuldt oplyst og kun kræver byggetilladelse. Sager, der også kræver landzonetilladelse, har intet servicemål. Byggesagsområdet kan ikke ringes op direkte, men du kan bestille et telefonmøde på 15 minutter eller skrive til dto@kalundborg.dk.", ["kal_sbt", "kal_byg"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Kalundborg Kommune?", "Som udgangspunkt ikke på taget af et enfamiliehus, når panelerne ligger plant, og byggeretten i bygningsreglementet er overholdt. Overholdes byggeretten efter BR18 kapitel 8 ikke, skal du altid søge.", ["se_sol", "kal_byg"]),
   ("Hvor lang tid tager en byggesag i Kalundborg?", "For småhusbyggeri, der kun kræver byggetilladelse, lover kommunen højst 65 dage fra ansøgningen er fuldt oplyst, hvis den er indsendt efter 1. september 2026. Kommunen skriver selv, at den har lange sagsbehandlingstider, og at nogle sagstyper tager væsentligt længere tid.", ["kal_sbt"]),
   ("Kan jeg få dispensation fra en lokalplan til solceller?", "Det kan du søge om, men Kalundborg Kommune kan kun give dispensation til mindre væsentlige lempelser, der ikke strider mod lokalplanens hovedprincipper.", ["kal_lp"]),
  ],
}
SOL_REG["skive"] = {
  "kw": "solceller skive / byggetilladelse solceller skive kommune / solceller på jorden skive",
  "evidence": "Skive Kommunes side om opsætning af solenergianlæg (tjekket 12/11 2026).",
  "intro": "Skive Kommune skriver, at solceller på taget af enfamiliehuse, sommerhuse, udhuse, carporte og garager ikke kræver byggetilladelse, hvis byggeretten er overholdt. Anlæg på jorden kræver derimod både byggetilladelse, VVM-screening og landzonetilladelse. Her er reglerne og hvordan du søger.",
  "sections": [
   ("Det skal du tjekke først", [
     ("ul", [("Om ejendommen er omfattet af en <strong>lokalplan, byplanvedtægt eller tinglyste servitutter</strong> med krav til fx farve, materiale eller blankhed – planerne findes på ois.dk og servitutter på tinglysning.dk.", ["ski_sol"]),
             ("Om <strong>kommuneplan, beskyttet natur eller bygge- og fredningslinjer</strong> berører grunden.", ["ski_sol"]),
             ("Om <strong>tagkonstruktionen</strong> kan bære den ekstra belastning.", ["ski_sol"])]),
   ]),
   ("Hvornår kræver det tilladelse?", [
     ("p", "Ændrer anlægget bygningens højde- og afstandsforhold, eller påvirker det den bærende konstruktion, skal du søge byggetilladelse – fx hvis solceller på en garage gør den højere end 2,5 m inden for 2,5 m fra naboskel. Anlæg på driftsbygninger i landzone, på erhvervsbyggeri og etageboliger kræver altid byggetilladelse. Har du søgt om et anlæg under 50 kW og ikke fået svar inden for en måned, betragtes tilladelsen som givet.", ["ski_sol"]),
   ]),
   ("Genskin, landzone og BBR", [
     ("p", "Kommunen anbefaler refleksbehandlede paneler, så genskin ikke generer naboerne. Kræver anlægget byggetilladelse i landzone, kræver det også landzonetilladelse – undtagen anlæg på et eksisterende stuehus. Anlæg, der ikke kræver tilladelse, skal registreres i BBR: send areal og ydelse til tek@skivekommune.dk.", ["ski_sol"]),
   ]),
  ],
  "faq": [
   ("Kræver solceller byggetilladelse i Skive Kommune?", "Ikke på enfamiliehuse, sommerhuse, udhuse, carporte og garager, når byggeretten er overholdt, og anlægget ikke ændrer højde- og afstandsforhold eller påvirker bæreevnen. Anlæg på jorden kræver altid byggetilladelse.", ["ski_sol"]),
   ("Hvad hvis kommunen ikke svarer på min ansøgning?", "Skive Kommune skriver, at en ansøgning om et solenergianlæg under 50 kW betragtes som godkendt, hvis du ikke har fået svar inden for en måned. Det følger af en EU-forordning.", ["ski_sol"]),
   ("Hvordan registrerer jeg solceller i BBR i Skive?", "Send anlæggets areal og ydelse til tek@skivekommune.dk, når anlægget er sat op. Det gælder også anlæg, der ikke kræver tilladelse.", ["ski_sol"]),
  ],
}
FV_PAGE["kalundborg"] = {
  "kw": "fjernvarme kalundborg / fjernvarme gørlev / varmepumpe kalundborg kommune",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026 for kommunens 4 værker, Kalundborg Forsynings sider om fjernvarme og tilslutning og TV-Kalundborg om projektet i Gørlev og Kirke Helsinge (tjekket 12/11 2026).",
  "intro": "47 % af husene i Kalundborg Kommune har fjernvarme fra fire værker, og fjernvarmen i Kalundborg by er blandt de dyreste i landet. Projektet i Gørlev og Kirke Helsinge er opgivet, og Sæby og Reerslev er for små til en fælles løsning. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Kalundborg by:</strong> Kalundborg Forsyning leverer fjernvarme til 5.150 husstande og ca. 10 storkunder. Varmen kommer fra Asnæsværket, hvor den laves på flis sammen med el og damp.", ["kal_ff"]),
   ("<strong>Gørlev og Kirke Helsinge:</strong> projektet, som kommunalbestyrelsen godkendte 29. maj 2024, er indstillet, fordi kun 60 % viste interesse mod de nødvendige 70 %.", ["kal_tv"]),
   ("<strong>Sæby og Reerslev:</strong> ifølge Kalundborg Forsyning for lille volumen til en rentabel central varmeløsning.", ["kal_tv"]),
   ("<strong>Høng, Svebølle-Viskinge og Hvidebæk:</strong> egne værker, som alle er billigere end Kalundborg by i Forsyningstilsynets statistik.", ["ft_pris"]),
  ],
  "local_take": "Svebølle-Viskinge Fjernvarmeselskab er nr. 162 af 374 værker i Forsyningstilsynets statistik, Hvidebæk nr. 206 og Høng nr. 233. Kalundborg Varmeforsyning er nr. 299 og næsten 4.000 kr. dyrere end landsgennemsnittet for et standardhus. Har du gasfyr i Gørlev, Kirke Helsinge, Sæby eller Reerslev, er fjernvarme ikke på vej, og en luft til vand-varmepumpe er det realistiske valg.",
  "contact": ("Kalundborg Forsyning", "59 57 17 00 · kundecenter@kalfor.dk", "kal_ff"),
  "faq": [
   ("Hvad koster fjernvarme i Kalundborg Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 16.893 kr. om året inkl. moms hos Svebølle-Viskinge, 18.207 kr. hos Hvidebæk, 18.808 kr. i Høng og 20.861 kr. hos Kalundborg Varmeforsyning. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvordan bliver jeg tilsluttet fjernvarme i Kalundborg?", "Du udfylder Kalundborg Forsynings tilslutningsformular. Forsyningen ejer og vedligeholder hoved- og stikledninger til og med hovedventilerne i huset; du står selv for dit tilslutningsanlæg, bortset fra måleren.", ["kal_tf"]),
   ("Hvor kommer fjernvarmen i Kalundborg fra?", "Fra Asnæsværket, der laver varmen sammen med el og damp på flis. En akkumuleringstank på over 60 meter rummer varmt vand til en uges forbrug om sommeren.", ["kal_ff"]),
  ],
}
FV_PAGE["skive"] = {
  "kw": "fjernvarme skive / skive fjernvarme pris / varmepumpe landsby skive kommune",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026 for kommunens 8 værker, Skive Kommunes sider om kollektiv og individuel varmeforsyning, lokale initiativer og GreenLab Skive samt Skive Fjernvarmes udvidelsesplan (tjekket 12/11 2026).",
  "intro": "45 % af husene i Skive Kommune har fjernvarme fra otte værker, og prisen afhænger af, hvor du bor: Roslev og Glyngøre ligger lige under landsgennemsnittet, mens Fur og Ramsing-Lem-Lihme er blandt de dyreste i landet. Skive Fjernvarme udvider i byen frem mod 2028. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
   ("<strong>Skive by:</strong> Skive Fjernvarme tilbyder fjernvarme til områder med næsten 2.500 boliger frem mod 2028. Det kræver, at helst op imod halvdelen i et område tilmelder sig.", ["ski_sf"]),
   ("<strong>Oddense, Jebjerg, Breum og Hem:</strong> naturgasbyer, som overskudsvarme fra GreenLab Skive ifølge kommunen kan hjælpe med at konvertere. Hvor ledningen skal ligge, er endnu ikke fastlagt.", ["ski_gl"]),
   ("<strong>Durup og Glyngøre:</strong> kommunen skriver, at der arbejdes på at udvide fjernvarmen i begge byer.", ["ski_lok"]),
   ("<strong>Landsbyer langt fra et net:</strong> kommunen peger på termonet eller en individuel varmepumpe.", ["ski_kol", "ski_ind"]),
  ],
  "local_take": "Roslev Fjernvarmeselskab er nr. 149 af 374 værker i Forsyningstilsynets statistik og Glyngøre nr. 166 – begge lige under landsgennemsnittet. Durup er nr. 186, Højslev-Nr. Søby nr. 192, Skive Fjernvarme nr. 222 og Balling-Rødding nr. 241, mens Ramsing-Lem-Lihme (nr. 343) og Fur (nr. 349) er blandt de dyreste i landet. Har du fjernvarme i Roslev eller Glyngøre, er der sjældent penge i at skifte. Har du gasfyr i en landsby uden fjernvarmeplaner, er en luft til vand-varmepumpe det realistiske valg.",
  "contact": ("Skive Fjernvarme", "97 52 09 66 · skivefjernvarme@skivefjernvarme.dk", "ski_sf"),
  "faq": [
   ("Hvad koster fjernvarme i Skive Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 16.583 kr. om året inkl. moms i Roslev, 18.408 kr. hos Skive Fjernvarme og 23.777 kr. på Fur. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
   ("Hvem leverer fjernvarme i Skive Kommune?", "Skive Kommune nævner Skive Fjernvarme, Højslev-Nr. Søby Fjernvarmeværk, Ramsing-Lem-Lihme Kraftvarmeværk, Balling-Rødding Varmeværk, Fur Kraftvarmeværk, Roslev Fjernvarmeselskab, Durup Fjernvarme og Glyngøre Fjernvarme. Naturgassen leveres af Evida.", ["ski_kol"]),
   ("Hvad er et termonet?", "Et mindre, fælles jordvarmeanlæg i landsbyer og boligområder langt fra fjernvarmen. Skive Kommune peger på fælles investering og service, færre støjgener og mere plads ved det enkelte hus som fordele frem for individuelle løsninger.", ["ski_kol"]),
  ],
}

# ---------- daglig by-rutine 13. nov. 2026: Gladsaxe og Kongens Lyngby ----------
# Forsyningstilsynet jan. 2026 (research-archive/energitjekket/2026-11-01/ft_prisstatistik_jan2026.csv), rang af 374 efter enfamiliehus-pris:
# Gladsaxe: I/S Vestforbrænding (registreret som Glostrup) 106, Fællesdriften af Høje Gladsaxe 265, Gladsaxe kommunes Fjernvarmeforsyning 272.
# Lyngby-Taarbæk: Vestforbrænding 106; Åbrinken forsynes af Norfors (361).
FV_PRICES["gladsaxe"] = [("I/S Vestforbrænding (statistikkens post: Glostrup)", "2600", "15.482", "526"), ("Fællesdriften af Høje Gladsaxe", "2860", "19.520", "377"),
                         ("Gladsaxe kommunes Fjernvarmeforsyning", "2860", "19.710", "377")]
FV_PRICES["kongens-lyngby"] = [("I/S Vestforbrænding (statistikkens post: Glostrup)", "2600", "15.482", "526"), ("I/S Norfors – Norfors Fjernvarme (Åbrinken)", "2970", "25.084", "937")]
SOL_REG["gladsaxe"] = {
  "kw": "solceller gladsaxe / byggetilladelse solceller gladsaxe kommune / solceller rækkehus gladsaxe",
  "evidence": "Gladsaxe Kommunes sider 'Før du bygger' (afsnittet om solvarme- og solcelleanlæg) og 'Solceller' (tjekket 13/11 2026).",
  "intro": "Gladsaxe Kommune skelner mellem fritliggende enfamiliehuse, dobbelt- og rækkehuse og andre bygninger. På en fritliggende villa uden høj bevaringsværdi kræver solceller på det eksisterende tag ikke byggetilladelse; på rækkehuse og dobbelthuse skal du kontakte Byggesag først. Her er reglerne og hvordan du søger.",
  "sections": [
    ("Fritliggende enfamiliehus", [
      ("ul", [("Slå husets <strong>bevaringsværdi</strong> op hos Slots- og Kulturstyrelsen.", ["gla_byg"]),
              ("<strong>Bevaringsværdi 1-4:</strong> kontakt Byggesag, før du går i gang.", ["gla_byg"]),
              ("<strong>Bevaringsværdi 5 eller mere:</strong> ingen byggetilladelse, så længe solcellerne sidder på husets eksisterende tag og i flugt med taghældningen.", ["gla_byg"])]),
    ]),
    ("Rækkehuse, dobbelthuse og andre bygninger", [
      ("p", "Ved dobbelt- og rækkehuse skal du kontakte Byggesag, fordi der kan være særlige regler i deklarationer og lokalplaner. Opsætning på andre typer bygninger kan kræve byggetilladelse. Stort set alle lokalplaner og byplaner i Gladsaxe har desuden en byggelinje mod vej, som intet byggeri må overskride, og det er dit ansvar, at byggeri uden tilladelse overholder lokalplanen.", ["gla_byg"]),
    ]),
    ("Når anlægget er sat op", [
      ("p", "Elinstallatøren registrerer anlægget hos netselskabet og sørger for den endelige tilslutning. Du skal selv indberette anlægget i BBR. Kræver projektet tilladelse, søger du via Byg og Miljø. Byggesag svarer på byggesag@gladsaxe.dk og 39 57 59 05.", ["gla_sol", "gla_byg"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse i Gladsaxe Kommune?", "Ikke på et fritliggende enfamiliehus med bevaringsværdi 5 eller mere, når solcellerne sidder på det eksisterende tag i flugt med taghældningen. Har huset bevaringsværdi 1-4, eller bor du i rækkehus eller dobbelthus, skal du kontakte Byggesag.", ["gla_byg"]),
    ("Hvor ser jeg, om mit hus er bevaringsværdigt?", "Gladsaxe Kommune henviser til Slots- og Kulturstyrelsens hjemmeside, hvor du kan finde husets bevaringsværdi (SAVE). Værdi 1-4 betyder, at du skal kontakte Byggesag før opsætning.", ["gla_byg"]),
    ("Kan jeg få hjælp til at søge om tilladelse?", "Kommunen foreslår, at du bruger en privat byggerådgiver, som kan vejlede om byggetilladelse til solcelleanlæg og hjælpe med ansøgningen.", ["gla_sol"]),
  ],
}
SOL_REG["kongens-lyngby"] = {
  "kw": "solceller lyngby / solceller lyngby-taarbæk kommune / bevaringsværdig solceller lyngby",
  "evidence": "Lyngby-Taarbæk Kommuneplan 2025 (generelle rammer) og kommunens sider om byggetilladelse og dispensation (tjekket 13/11 2026).",
  "intro": "I Lyngby-Taarbæk er det især kommuneplanens generelle rammer, der sætter grænserne: solceller er tilladt på alle bygninger, men ikke på bevaringsværdig bebyggelse, hvis det påvirker bevaringsværdien, og på rækkehuse og dobbelthuse kun efter ensartede retningslinjer. Her er reglerne og hvordan du søger.",
  "sections": [
    ("Det siger kommuneplanen", [
      ("ul", [("Der <strong>må opsættes solceller på alle bygninger</strong>, se dog reglerne for bevaringsværdig bebyggelse.", ["lyn_kp"]),
              ("Alle ejendomme med <strong>høj bevaringsværdi (1-3)</strong> er udpeget som bevaringsværdige, og her må der generelt ikke opsættes solceller, medmindre det ikke påvirker bevaringsværdien.", ["lyn_kp"]),
              ("I områder med <strong>rækkehuse og dobbelthuse</strong> må solceller kun opsættes efter ensartede retningslinjer.", ["lyn_kp"]),
              ("Tagmateriale må højst have en <strong>glansværdi på 15</strong>.", ["lyn_kp"])]),
    ]),
    ("Lokalplan, SAVE-værdi og dispensation", [
      ("p", "Din ejendom kan være omfattet af en lokalplan og af natur- eller bygningsbeskyttelseslinjer. Har bygningen en SAVE-værdi mellem 1 og 3, vil kommunen gerne se projektet, før du går i gang. Strider projektet mod lokalplanen, skal du søge dispensation; sagen kan blive sendt i naboorientering, høring eller politisk behandling.", ["lyn_byg", "lyn_disp"]),
    ]),
    ("Når du skal søge", [
      ("p", "Ansøgninger sendes via Byg og Miljø. Kommunen oplyser en køtid på ca. 3 måneder, før sagen får en byggesagsbehandler, og der betales gebyr for sagsbehandlingen. En forhåndsdialog på 30 minutter er gratis, og byggesagsvagten træffes alle hverdage på 45 97 38 87.", ["lyn_byg"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på et bevaringsværdigt hus i Lyngby?", "Generelt ikke. Kommuneplanen tillader kun solceller på bevaringsværdig bebyggelse (SAVE 1-3), i det omfang det ikke påvirker bevaringsværdien. Kontakt kommunen, før du bestiller.", ["lyn_kp", "lyn_byg"]),
    ("Gælder der særlige regler for rækkehuse i Lyngby-Taarbæk?", "Ja. I områder med rækkehuse og dobbelthuse må solceller kun opsættes efter ensartede retningslinjer, og opsætning på samlede, ens bebyggelser vurderes i forbindelse med lokalplanlægningen.", ["lyn_kp"]),
    ("Hvad koster en byggesag i Lyngby-Taarbæk?", "Kommunen opkræver gebyr for den tid, den bruger på din ansøgning – også ved afslag og tilbagetrukne ansøgninger. Den første forhåndsdialog er gratis.", ["lyn_byg"]),
  ],
}
FV_PAGE["gladsaxe"] = {
  "kw": "fjernvarme gladsaxe / gladsaxe fjernvarme pris / hvornår kommer fjernvarme gladsaxe",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Gladsaxe Kommunes side om fjernvarme og Varmeplan 2030 samt afrapporteringen på driftsaftalen med Gentofte Gladsaxe Fjernvarme (tjekket 13/11 2026).",
  "intro": "37 % af husene i Gladsaxe Kommune har fjernvarme, og næsten lige så mange har naturgas – men der er godkendt fjernvarme til stort set hele kommunen frem mod 2029. Gladsaxe Fjernvarme leverer i syd og Vestforbrænding i nord, og prisforskellen er stor. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Syd (Gentofte Gladsaxe Fjernvarme):</strong> projektforslag for ca. 5.000 bygninger. Et enkelt projektforslag for Vadgårdsparken ventes behandlet i 2026.", ["gla_ggf"]),
    ("<strong>Nord for Motorring 3 og vest for Stengårds Allé (Vestforbrænding):</strong> ca. 4.000 bygninger; kommunen skriver frem mod 2030, hvis muligt allerede 2028.", ["gla_fv", "gla_vp30", "gla_ggf"]),
    ("<strong>Nybrovej:</strong> en håndfuld spredte bygninger er endnu ikke omfattet af et projektforslag.", ["gla_ggf"]),
    ("<strong>Tidsplan:</strong> opdateret i efteråret 2025 med de sidste etaper i 2029; selskabernes egne kort er det gældende.", ["gla_ggf", "gla_fv"]),
  ],
  "local_take": "Vestforbrænding er nr. 106 af 374 værker i Forsyningstilsynets statistik og under landsgennemsnittet for et standardhus, mens Fællesdriften af Høje Gladsaxe (nr. 265) og Gladsaxe kommunes Fjernvarmeforsyning (nr. 272) ligger 2.500-2.800 kr. over. Fjernvarmen er på vej næsten overalt, og der er ingen tilslutningspligt. Har du et gasfyr, der stadig virker, kan det betale sig at se tidsplanen for din vej, før du køber varmepumpe.",
  "contact": ("Gladsaxe Fjernvarme", "70 20 58 50 · info@ggfjernvarme.dk", "gla_kort"),
  "faq": [
    ("Hvad koster fjernvarme i Gladsaxe?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 19.710 kr. om året inkl. moms hos Gladsaxe kommunes Fjernvarmeforsyning, 19.520 kr. hos Fællesdriften af Høje Gladsaxe og 15.482 kr. hos Vestforbrænding. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
    ("Er der tilslutningspligt til fjernvarme i Gladsaxe?", "Nej. Gladsaxe Kommune skriver, at borgerne som udgangspunkt selv kan vælge den opvarmningsform, de ønsker.", ["gla_fv"]),
    ("Hvor kommer fjernvarmen i Gladsaxe fra?", "Ifølge kommunen kommer omtrent 80 % af fjernvarmens energi fra halm, flis, affald og samproduktion med el. Vestforbrændings varme kommer primært fra affaldsforbrænding.", ["gla_fv"]),
  ],
}
FV_PAGE["kongens-lyngby"] = {
  "kw": "fjernvarme lyngby / fjernvarme lyngby-taarbæk tidsplan / vestforbrænding fjernvarme lyngby pris",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Lyngby-Taarbæk Kommunes side om fjernvarme og naturgas (Varmeplan 2022-2030), Vestforbrændings informationsmøder 2026 og præsentationen fra 26. januar 2026 (tjekket 13/11 2026).",
  "intro": "Kun 18 % af husene i Lyngby-Taarbæk Kommune har fjernvarme i dag, og to ud af tre har naturgas. Vestforbrænding er midt i en udrulning til ca. 8.625 adresser frem mod december 2030, men en række områder får ikke tilbudt fjernvarme. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Etape 1 (2023-2028):</strong> Bondebyen er afsluttet som det første område. Virum og Sorgenfri (område C1) skulle alle have tilbud senest i 2025.", ["lyn_fvng"]),
    ("<strong>Etape 2 (2026-2030):</strong> graveopstart i 2026 i bl.a. Ulrikkenborg Øst og Syd for O4, Jægersborg, Digterkvarteret, Ulrikkenborg Vest og Lundtofte.", ["lyn_info", "lyn_pdf"]),
    ("<strong>Ingen fjernvarme:</strong> Spring Forbi, Raadvad, Bakken, Frederiksdal, Ny Frederiksdal og spredt bebyggelse i det østlige Virum ved Mølleåen.", ["lyn_fvng"]),
    ("<strong>Åbrinken:</strong> forsynes af Norfors, ikke Vestforbrænding.", ["lyn_fvng"]),
  ],
  "local_take": "Vestforbrænding er nr. 106 af 374 værker i Forsyningstilsynets statistik og ca. 1.500 kr. under landsgennemsnittet for et standardhus, og i kampagneperioden koster tilslutningen 15.000 kr. Ligger din adresse i et udrulningsområde, er fjernvarme som regel det billigste skifte fra gas. Bor du i et af områderne uden fjernvarme, er en luft til vand-varmepumpe – eller et termonet – det realistiske valg.",
  "contact": ("Lyngby-Taarbæk Kommune, Klima og Forsyning – Varme", "45 97 35 00", "lyn_fvng"),
  "faq": [
    ("Hvad koster fjernvarme i Lyngby-Taarbæk?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 15.482 kr. om året inkl. moms hos Vestforbrænding. Landsgennemsnittet er 16.953 kr. Tilslutningen koster 15.000 kr. i kampagneperioden (op til 50 m stikledning, derefter 2.500 kr. pr. meter) og 45.000 kr. uden for den.", ["ft_pris", "lyn_pdf"]),
    ("Hvad koster det at afkoble gassen?", "Vestforbrænding oplyser et afkoblingsgebyr på 9.500 kr. i 2026, som kan dækkes af Energistyrelsens afkoblingspulje. Ansøgningen til puljen sker automatisk via Evida.", ["lyn_pdf"]),
    ("Hvor skal varmen komme fra?", "Lyngby-Taarbæk Kommune skriver, at der arbejdes på et geotermianlæg, som skal forsyne 10.000 kunder i Virum-området, og at der i etape 2 også ses på overskudsvarme fra Mølleåværket.", ["lyn_fvng"]),
  ],
}

# ---------- daglig by-rutine 16. nov. 2026: Holstebro og Fredensborg ----------
# Forsyningstilsynet jan. 2026 (research-archive/energitjekket/2026-11-01/ft_prisstatistik_jan2026.csv), rang af 374 efter enfamiliehus-pris:
# Holstebro: Vinderup 24, Vestforsyning Varme 82, Ulfborg 200, Thorsminde 256, Ejsing 323 (Vemb Varmeværk indgår ikke i statistikken).
# Fredensborg: Norfors 361 (priseftervisning 2024).
FV_PRICES["holstebro"] = [("Vinderup Varmeværk", "7830", "12.708", "500"), ("Vestforsyning Varme A/S", "7500", "14.846", "673"),
                          ("Ulfborg Fjernvarmeværk", "6990", "18.111", "685"), ("Thorsminde Varmeværk", "6990", "19.370", "700"),
                          ("Ejsing Fjernvarme", "7830", "21.936", "862")]
FV_PRICES["fredensborg"] = [("I/S Norfors - Norfors Fjernvarme", "2970", "25.084", "937")]
SOL_REG["holstebro"] = {
  "kw": "solceller holstebro / solceller holstebro kommune tilladelse / solceller skel holstebro",
  "evidence": "Holstebro Kommunes side 'Byggeri' (afsnittene om solcelleanlæg, landzone og ansøgning) (tjekket 16/11 2026).",
  "intro": "Holstebro Kommune skelner mellem solceller på taget, som som udgangspunkt ikke kræver tilladelse, og fritstående anlæg på jorden, som kræver byggetilladelse – i det åbne land også landzonetilladelse. Ansvaret for, at reglerne er overholdt, ligger hos dig som ejer. Her er reglerne og hvordan du søger.",
  "sections": [
    ("Solceller på taget", [
      ("ul", [("Et solcelleanlæg i sig selv kræver som udgangspunkt <strong>ikke tilladelse</strong> fra kommunen; ejeren har ansvaret for, at lovgivningen er overholdt.", ["hol_byg"]),
              ("Se om huset er <strong>fredet eller bevaringsværdigt</strong> på kulturarv.dk.", ["hol_byg"]),
              ("Tjek <strong>andre fredninger</strong> som kirkezone, kystbeskyttelseslinjer, beskyttet natur, skove og vandløb på Miljøportalen.", ["hol_byg"]),
              ("Se om ejendommen er omfattet af en <strong>lokalplan eller byplanvedtægt</strong> på Plandata.dk.", ["hol_byg"])]),
    ]),
    ("Højden ved skel", [
      ("p", "Placeres solceller på en bygning tættere på skel end 2,5 m, må ingen højde inkl. solceller overstige 2,5 m. Sker det, skal du søge byggetilladelse og dispensation for højden i skel, og kommunen skriver, at der ikke gives tilladelse til alt. Det er især aktuelt, hvis anlægget sættes oven på en garage som en selvstændig del, der ikke følger tagfladen.", ["hol_byg"]),
    ]),
    ("Det åbne land og ansøgningen", [
      ("p", "På taget af en landejendom skal der ikke søges byggetilladelse. Et fritstående anlæg på jorden skal placeres tæt på de eksisterende bygninger og kræver både landzonetilladelse og byggetilladelse. Ansøgningen sendes via Byg og Miljø med situationsplan, placering, mål og data på anlægget. Kommunen anbefaler også, at leverandøren vurderer risikoen for genskin mod naboerne.", ["hol_byg"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller tilladelse i Holstebro Kommune?", "Ikke på taget som udgangspunkt. Du skal dog selv sikre, at fredning, lokalplan og bygningsreglementets højdegrænse på 2,5 m ved skel er overholdt. Et fritstående anlæg på jorden kræver byggetilladelse.", ["hol_byg"]),
    ("Hvad gør jeg, hvis jeg er i tvivl?", "Holstebro Kommune skriver, at du til enhver tid kan henvende dig til Teknik og Miljø. Er du i tvivl, om anlægget kræver tilladelse, kan du sende en ansøgning med ansøgningsskema og tegninger, der viser anlæggets størrelse og placering.", ["hol_byg"]),
    ("Kan solceller blænde naboen?", "Ja, ligesom glaserede teglsten kan blanke paneler reflektere solen. Kommunen anbefaler, at leverandøren af anlægget vurderer risikoen for genskin.", ["hol_byg"]),
  ],
}
SOL_REG["fredensborg"] = {
  "kw": "solceller fredensborg / solceller fredensborg kommune dispensation / solceller bevaringsværdig fredensborg",
  "evidence": "Fredensborg Kommunes side om solceller (tilladelse, ansøgningsproces, dispensation, bevaringsværdige bygninger og landzone) (tjekket 16/11 2026).",
  "intro": "I Fredensborg Kommune kræver solceller på et privat tag som udgangspunkt ingen byggetilladelse. Det er lokalplaner, deklarationer og bevaringsværdi, der kan sætte grænser – og kommunen skriver, at den så vidt muligt imødekommer ansøgninger om dispensation. Her er reglerne og hvordan du søger.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [("På mange ejendomme kan der sættes solceller op <strong>uden tilladelse</strong>, men anlægget skal altid overholde afstandskravene til skel i BR18 § 179.", ["fre_sol"]),
              ("Dispensation kan være nødvendig, hvis ejendommen er omfattet af en <strong>bevarende lokalplan</strong> eller af bestemmelser om tagmaterialer eller anlæg til vedvarende energi.", ["fre_sol"]),
              ("Det samme gælder inden for <strong>naturbeskyttelseslovens beskyttelseslinjer</strong> ved sø, å, skov og strand.", ["fre_sol"]),
              ("På <strong>bevaringsværdige bygninger (SAVE 1-4)</strong> gives der som udgangspunkt ikke tilladelse til solceller på taget; de kan ses på kommunens kort.", ["fre_sol"])]),
    ]),
    ("Sådan vurderer kommunen en dispensation", [
      ("p", "Kommunen kan dispensere, hvis det ikke strider mod lokalplanens principper. Der lægges vægt på, at solcellerne passer til bygningen og kvarteret, og at de ikke generer naboerne. Derfor anbefales matte, antirefleksbehandlede paneler, der er sorte eller har tagets farve og følger tagfladens hældning. Er ejendommen fredet, kan kommunen ikke dispensere – så skal Slots- og Kulturstyrelsen give tilladelse.", ["fre_sol"]),
    ]),
    ("Landzone og ansøgning", [
      ("p", "Vil du sætte solceller på terræn eller på driftsbygninger i landzone, skal du søge landzonetilladelse og bagefter byggetilladelse. Ansøgninger sendes via Byg og Miljø, og afdelingen Byg kan kontaktes på byggesager@fredensborg.dk. Kommunen går også gerne i dialog med grundejerforeninger i områder, hvor der opleves barrierer for solceller.", ["fre_sol"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på et bevaringsværdigt hus i Fredensborg?", "Som udgangspunkt ikke. Fredensborg Kommune giver som udgangspunkt ikke tilladelse til solceller på tagene af bevaringsværdige bygninger (SAVE 1-4). Se husets bevaringsværdi på kommunens kort, før du bestiller.", ["fre_sol"]),
    ("Hvilke paneler foretrækker kommunen?", "Matte, antirefleksbehandlede paneler, der fremstår sorte eller i tagets eksisterende farve, og som følger tagfladens hældning. Det er udgangspunktet, når kommunen vurderer en dispensation.", ["fre_sol"]),
    ("Hvilken taghældning anbefaler kommunen?", "Fredensborg Kommune skriver, at den mest optimale placering er mod syd med en hældning på 45 grader, men at øst- og vestvendte tage også kan være gode, fordi de producerer morgen og aften, når mange er hjemme.", ["fre_sol"]),
  ],
}
FV_PAGE["holstebro"] = {
  "kw": "fjernvarme holstebro / vestforsyning fjernvarme pris / fjernvarme eller varmepumpe holstebro",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Holstebro Kommunes side om varmeforsyning og Vestforsynings sider om forsyningsområde og udbygning (tjekket 16/11 2026).",
  "intro": "Fire ud af fem huse i Holstebro Kommune har allerede fjernvarme. Vestforsyning forsyner Holstebro by og omegnsbyerne, mens Vinderup, Ulfborg, Vemb, Thorsminde og Ejsing har egne værker – og prisforskellen mellem dem er stor. Her er priserne fra Forsyningstilsynet, status for udbygningen og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Vestforsyning Varme:</strong> Holstebro by og alle større bysamfund omkring byen, mere end 12.000 forbrugere.", ["hol_vfomr", "hol_varme"]),
    ("<strong>Sønderlundvej:</strong> to nye fjernvarmerør presses under jernbanen og skal efter planen være på plads ved nytår.", ["hol_vfjern"]),
    ("<strong>Egne værker:</strong> Vinderup, Ulfborg, Vemb, Thorsminde og Ejsing har hver deres fjernvarmeselskab.", ["hol_varme"]),
    ("<strong>Tilslutningspligt:</strong> i mange fjernvarmeområder planlagt før januar 2019 er der tilslutnings- og forblivelsespligt; områderne ses på Plandata.dk.", ["hol_varme"]),
  ],
  "local_take": "Vestforsyning er nr. 82 af 374 værker i Forsyningstilsynets statistik og ca. 2.100 kr. under landsgennemsnittet for et standardhus, og Vinderup Varmeværk (nr. 24) er endnu billigere. Ulfborg (nr. 200), Thorsminde (nr. 256) og Ejsing (nr. 323) ligger derimod over gennemsnittet. Har du fjernvarme fra Vestforsyning eller Vinderup, er der sjældent økonomi i at skifte til varmepumpe; varmepumpen er mest relevant for huse med oliefyr eller elvarme uden for nettet.",
  "contact": ("Vestforsyning", "96 12 73 00 · kundeservice@vestforsyning.dk", "hol_vfkan"),
  "faq": [
    ("Hvad koster fjernvarme i Holstebro?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 14.846 kr. om året inkl. moms hos Vestforsyning Varme, 12.708 kr. hos Vinderup Varmeværk, 18.111 kr. hos Ulfborg Fjernvarmeværk, 19.370 kr. hos Thorsminde Varmeværk og 21.936 kr. hos Ejsing Fjernvarme. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
    ("Er fjernvarmen hos Vestforsyning blevet dyrere?", "Ja. Forsyningstilsynet opgør, at prisen for et standardhus hos Vestforsyning Varme er steget 2.291 kr. (18,3 %) siden januar 2025 og 6.979 kr. siden januar 2023. Den ligger dog stadig under landsgennemsnittet.", ["ft_pris"]),
    ("Hvor kommer fjernvarmen i Holstebro fra?", "Vestforsyning skriver, at varmen primært kommer fra MEC – BioHeat & Power, som producerer varme af lokale energikilder som affald, halm og flis. Den fordeles via fem vekslerstationer i Holstebro og stationer i Mejrup og Tvis.", ["hol_vfomr"]),
  ],
}
FV_PAGE["fredensborg"] = {
  "kw": "fjernvarme fredensborg / norfors fjernvarme fredensborg / fjernvarme humlebæk kokkedal nivå",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Fredensborg Kommunes sider om fjernvarme og varmepumper, orienteringen til Udvalget for Natur, Miljø og Bæredygtig udvikling 11/11 2025, Norfors om Nivå Bymidte og omtalen af byrådets beslutning i oktober 2026 (tjekket 16/11 2026).",
  "intro": "36 % af husene i Fredensborg Kommune har fjernvarme fra Norfors, og lidt flere har naturgas. Efter byrådets annullering af projekterne i Fredensborg by i oktober 2026 er billedet delt: i Humlebæk og Kokkedal er nye områder godkendt, i Fredensborg og Nivå er der ingen konkrete planer for nye områder. Her er status, prisen og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Humlebæk:</strong> de nye områder, der blev godkendt i 2024, skal forsynes med varme fra Helsingør; Norfors forventede at kontakte boligejerne i 2026.", ["fre_monrad"]),
    ("<strong>Kokkedal:</strong> områderne godkendt i 2024 kan først tilbydes fjernvarme, når der er etableret nye varmeanlæg.", ["fre_monrad"]),
    ("<strong>Fredensborg By og Fredensborg Øst:</strong> projekterne med 316 bygninger blev annulleret af byrådet i oktober 2026.", ["fre_es", "fre_humle"]),
    ("<strong>Nivå:</strong> ingen planer om nye fjernvarmeområder ud over Nivå Bymidte, hvor den første sektion blev taget i brug 26. januar 2026.", ["fre_monrad", "fre_nivaa"]),
  ],
  "local_take": "Norfors er nr. 361 af 374 værker i Forsyningstilsynets statistik, og et standardhus betaler ca. 8.100 kr. mere om året end landsgennemsnittet. Der kan ikke længere pålægges ny tilslutningspligt, så i nye fjernvarmeområder vælger du selv. Bor du i Fredensborg by eller i Nivå uden for det eksisterende net, er en luft til vand-varmepumpe det realistiske skifte fra gas – men tjek støjgrænsen på 35 dB, især i rækkehuse.",
  "contact": ("Norfors", "45 16 05 00 · norfors@norfors.dk", "fre_nf"),
  "faq": [
    ("Hvad koster fjernvarme i Fredensborg Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 (Norfors' priseftervisning 2024) koster et standardhus 25.084 kr. om året inkl. moms hos Norfors. Landsgennemsnittet er 16.953 kr. Prisen er steget 2.804 kr. (12,6 %) siden januar 2025.", ["ft_pris"]),
    ("Er der tilslutningspligt til fjernvarme i Fredensborg?", "Der kan ikke længere pålægges ny tilslutningspligt, så når Norfors udruller fjernvarme i nye områder, vælger du selv. I områder, der allerede er udlagt til fjernvarme, kan en lokalplan dog have tilslutningspligt. Til naturgas er der hverken tilslutnings- eller forblivelsespligt.", ["fre_fv"]),
    ("Hvad er Norfors' incitamentstarif?", "Kunder betaler en incitamentstarif på 3 %, hvis returvandet er over 45 grader, når det sendes tilbage til Norfors. Det kan ramme huse med enstrengede varmesystemer, hvor det kan være dyrt at ombygge.", ["fre_monrad"]),
  ],
}

# ---------- daglig by-rutine 17. nov. 2026: Nakskov og Assens ----------
FV_PRICES["nakskov"] = [("Lolland Varme A/S", "4900", "13.723", "445"), ("Rødbyhavn Fjernvarme Amba", "4970", "14.880", "327"),
                        ("Holeby Fjernvarme", "4960", "15.590", "557"), ("Rødby Varmeværk a.m.b.a.", "4970", "16.925", "500")]
FV_PRICES["assens"] = [("Assens Fjernvarme (Fyn) Distribution A/S", "5610", "15.621", "649"), ("Tommerup Bys Fjernvarmeforsyning A.m.b.a.", "5690", "16.727", "631"),
                       ("Glamsbjerg-Haarby Varmeværk A.m.b.a.", "5620", "18.030", "800"), ("Tommerup St. Varmeforsyning A.m.b.a.", "5690", "20.915", "781")]
SOL_REG["nakskov"] = {
  "kw": "solceller nakskov / solceller lolland kommune tilladelse / solceller byggetilladelse lolland",
  "evidence": "Lolland Kommunes sider 'Solcelleanlæg' og 'Generelt om byggeri' (tjekket 17/11 2026).",
  "intro": "I Lolland Kommune afhænger det af monteringen, om dine solceller kræver tilladelse. Kommunen lægger vægt på, at panelerne følger tagets hældning og passer til huset, og i landzone kan der kræves både landzone- og byggetilladelse. Her er reglerne, og hvad ansøgningen skal indeholde.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [("Om der skal søges <strong>tilladelse</strong>, afhænger ifølge kommunen af, hvordan anlægget monteres på taget.", ["nak_sol"]),
              ("Kommunens generelle byggeside nævner <strong>solcelleanlæg</strong> blandt de tekniske anlæg, der kræver byggetilladelse – spørg derfor, hvis du er i tvivl.", ["nak_byg"]),
              ("Tjek krav i <strong>deklarationer og byplanvedtægter</strong>, og om ejendommen er bevaringsværdig eller fredet.", ["nak_sol"]),
              ("I <strong>landzone</strong> kan det være nødvendigt at søge både landzone- og byggetilladelse.", ["nak_sol"])]),
    ]),
    ("Placering på taget", [
      ("p", "Lolland Kommune skriver, at et solcelleanlæg bør placeres med samme hældning som taget eller som en integreret del af tagbelægningen, og at placeringen skal være harmonisk, så der tages hensyn til kviste, tagvinduer, skorstene og husets generelle fremtræden. Undersøg også, om taget kan bære den ekstra vægt.", ["nak_sol"]),
    ]),
    ("Ansøgningen", [
      ("p", "Ansøgningen skal som minimum have tegninger, der viser anlæggets placering, afstanden til skel, totalhøjden over terræn og anlæggets størrelse i m². Den sendes digitalt via Byg og Miljø – ansøgninger på papir eller mail behandles ikke – og du må ikke gå i gang, før du har fået tilladelse. Anlægget skal indberettes til BBR.", ["nak_sol", "nak_byg"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse i Lolland Kommune?", "Det afhænger af monteringen. Kommunens solcelleside siger, at du i visse tilfælde skal have tilladelse, og den generelle byggeside nævner solcelleanlæg blandt tekniske anlæg, der kræver byggetilladelse. Kontakt Teknik og Miljø, før du bestiller.", ["nak_sol", "nak_byg"]),
    ("Må jeg sende ansøgningen på mail?", "Nej. Lolland Kommune skriver, at ansøgninger om byggetilladelse skal sendes digitalt via Byg og Miljø; ansøgninger på papir eller mail anses for ugyldige.", ["nak_byg"]),
    ("Skal jeg tjekke taget først?", "Ja. Kommunen anbefaler, at du undersøger, om taget er bygget til at kunne modstå den ekstra vægt af et solcelleanlæg.", ["nak_sol"]),
  ],
}
SOL_REG["assens"] = {
  "kw": "solceller assens / solceller assens kommune byggetilladelse / solceller fladt tag assens",
  "evidence": "Assens Kommunes side 'Solceller' (bolig og udhuse, erhvervs- og etagebygninger, terræn, BBR og ansøgning) (tjekket 17/11 2026).",
  "intro": "Assens Kommune har en enkel regel: følger solcellerne tagets hældning, skal du ikke søge byggetilladelse. Fladt tag, terræn og erhvervs- og etagebygninger kræver derimod tilladelse – og lokalplaner og beskyttelseslinjer kan stadig kræve dispensation. Her er reglerne og hvordan du søger.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [("Solceller på bolig og udhuse, der lægges i <strong>samme hældning som taget</strong>, kræver ikke byggetilladelse.", ["ass_sol"]),
              ("På et <strong>fladt tag</strong> skal der søges, så kommunen kan vurdere, om det kræver byggetilladelse.", ["ass_sol"]),
              ("På alle <strong>erhvervs- og etagebygninger</strong> kræver solceller byggetilladelse.", ["ass_sol"]),
              ("Et anlæg på <strong>terræn</strong> kræver altid byggetilladelse, og i landzone også landzonetilladelse.", ["ass_sol"])]),
    ]),
    ("Dispensation og lokalplaner", [
      ("p", "Selv om der ikke skal søges byggetilladelse, kan anlægget kræve dispensation fra fx skovbyggelinjer, åbyggelinjer, søbeskyttelseslinjer, lokalplaner eller tinglyste bestemmelser på ejendommen. Find lokalplanen for din adresse på kommunens kort over lokalplaner for hele Assens Kommune.", ["ass_sol"]),
    ]),
    ("Ansøgning og BBR", [
      ("p", "En ansøgning skal have en situationsplan med afstand til skel og andre bygninger og facadetegninger med højder og materialer, og den sendes via Byg og Miljø. Uanset om der skal søges eller ej, skal solcellerne registreres i BBR med areal, anlæggets størrelse i kW og årstal for opsætning.", ["ass_sol"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller på fladt tag tilladelse i Assens?", "Ja. Assens Kommune skriver, at der skal søges byggetilladelse, hvis solcellerne opsættes på et fladt tag, så kommunen kan vurdere anlægget.", ["ass_sol"]),
    ("Må jeg sætte solceller på jorden i Assens Kommune?", "Kun med byggetilladelse – et anlæg på terræn kræver det altid. Ligger grunden i landzone, skal du også have landzonetilladelse.", ["ass_sol"]),
    ("Hvad skal registreres i BBR?", "Areal, anlæggets størrelse i kW og årstal for opsætning. Det gælder også, når der ikke skal søges byggetilladelse.", ["ass_sol"]),
  ],
}
FV_PAGE["nakskov"] = {
  "kw": "fjernvarme nakskov / lolland varme pris / fjernvarme eller varmepumpe nakskov",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Lolland Forsynings sider om forsyningsområde, varmeværker og tilslutning, sagsfremstillingen om 40 MW elkedel (Lolland Kommune, nov. 2026) og Dansk Fjernvarme om Sydhavsvarme (tjekket 17/11 2026).",
  "intro": "Lolland Varme leverer fjernvarme i Nakskov, Søllested og på Midtlolland – og er blandt de billigere værker i Forsyningstilsynets statistik. Rødby, Rødbyhavn og Holeby har egne værker, og Maribo forsynes af Sydhavsvarme. Her er priserne, planen om en elkedel i Nakskov og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Lolland Varme:</strong> ca. 4.500 kunder i Nakskov (300 km ledningsnet), ca. 500 i Søllested og ca. 525 på Midtlolland.", ["nak_lf"]),
    ("<strong>Elkedel på Drammenvej:</strong> et projektforslag om en 40 MW elkedel ved halmværket blev i november 2026 indstillet til offentlig høring; planlagt drift fra 1. januar 2029.", ["nak_elk"]),
    ("<strong>Maribo:</strong> Maribo Varmeværk og Sakskøbing Fjernvarmeselskab er lagt sammen i Sydhavsvarme, der leverer til omkring 6.000 husstande og virksomheder.", ["nak_syd"]),
    ("<strong>Tilslutning:</strong> ligger ejendommen i Lolland Varmes forsyningsområde, kan du som udgangspunkt få fjernvarme, medmindre varmeplanen eller tekniske og økonomiske hensyn er til hinder.", ["nak_lft"]),
  ],
  "local_take": "Lolland Varme er nr. 46 af 374 værker i Forsyningstilsynets statistik, og et standardhus betaler ca. 3.200 kr. mindre om året end landsgennemsnittet. Har du fjernvarme i Nakskov, er der sjældent økonomi i at skifte til varmepumpe. Varmepumpen er mest relevant for husene med oliefyr eller elvarme uden for værkernes net – og dem er der relativt mange af i Lolland Kommune.",
  "contact": ("Lolland Forsyning (Lolland Varme)", "72 30 11 11 · forsyning@lollandforsyning.dk", "nak_lf"),
  "faq": [
    ("Hvad koster fjernvarme i Nakskov?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 13.723 kr. om året inkl. moms hos Lolland Varme. I Rødbyhavn er prisen 14.880 kr., i Holeby 15.590 kr. og i Rødby 16.925 kr. Landsgennemsnittet er 16.953 kr. Lolland Varmes pris er steget 1.181 kr. (9,4 %) siden januar 2025.", ["ft_pris"]),
    ("Hvad betyder elkedlen for varmeprisen i Nakskov?", "Ifølge projektforslaget kan Lolland Varme skære op til 40 % af halmforbruget, og en standardejendom i forsyningsområdet forventes at spare ca. 590 kr. om året. Elkedlen skal efter planen i drift 1. januar 2029, hvis alle tilladelser kommer på plads.", ["nak_elk"]),
    ("Hvor kommer fjernvarmen i Nakskov fra?", "Fra flisværket på Savnsøvej og halmværket på Drammenvej. Lolland Varme producerer ca. 135.000 MWh om året i Nakskov og bruger ca. 14.000 tons flis og op mod 60.000 bigballer halm. Et olieværk på Svingelsvej bruges kun som nødforsyning.", ["nak_lf", "nak_lfvv"]),
  ],
}
FV_PAGE["assens"] = {
  "kw": "fjernvarme assens / assens fjernvarme aarup / fjernvarme eller varmepumpe assens",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Assens Fjernvarmes nyhed og tidsplan for Aarup og landsbyer, Assens Kommunes varmeplan-side og NB-Forsyning & Klima 2/6 2026 (tjekket 17/11 2026).",
  "intro": "Assens Fjernvarme har netop udrullet fjernvarme til Aarup og landsbyerne via en 18 km lang transmissionsledning fra Assens – men langs selve ledningen blev en etape droppet, fordi varmepumper var billigere. Her er status, priserne fra Forsyningstilsynet og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Aarup og landsbyerne:</strong> mere end 900 boliger, institutioner og virksomheder har fået fjernvarme, og 82 % af de potentielle kunder i de to første etaper sagde ja.", ["ass_af900"]),
    ("<strong>Etape 3:</strong> Aarup nord og landsbyerne Sandager, Salbrovad og Barløse; de sidste deletaper i Aarup nord er planlagt til juni-december 2026.", ["ass_aftid", "ass_af900"]),
    ("<strong>Droppet etape:</strong> ca. 40 ejendomme langs transmissionsledningen fra Assens mod Aarup får ikke fjernvarme; reduktionen blev godkendt af kommunen i maj 2026.", ["ass_nb"]),
    ("<strong>Din adresse:</strong> kommunens kort viser, om fjernvarme er vedtaget, undersøges, eller om der ingen planer er.", ["ass_vplan"]),
  ],
  "local_take": "Assens Fjernvarme er nr. 111 af 374 værker i Forsyningstilsynets statistik og ca. 1.300 kr. under landsgennemsnittet for et standardhus, mens Tommerup St. Varmeforsyning (nr. 303) ligger ca. 4.000 kr. over. Bor du langs transmissionsledningen eller i yderkanten af det oprindelige område, viste Assens Fjernvarmes egne beregninger, at individuelle varmepumper samlet er billigst – her er en luft til vand-varmepumpe det realistiske skifte fra olie og gas.",
  "contact": ("Assens Fjernvarme", "64 71 10 24 · post@assensfjernvarme.dk", "ass_af900"),
  "faq": [
    ("Hvad koster fjernvarme i Assens Kommune?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 15.621 kr. om året inkl. moms hos Assens Fjernvarme, 16.727 kr. hos Tommerup Bys Fjernvarmeforsyning, 18.030 kr. hos Glamsbjerg-Haarby Varmeværk og 20.915 kr. hos Tommerup St. Varmeforsyning. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
    ("Hvorfor blev fjernvarmen droppet langs transmissionsledningen?", "Etapen nåede ikke de krævede over 60 % tilslutning. Beregningerne viste, at fjernvarme langs ledningen ville være 24 % dyrere end individuelle varmepumper og i yderkanten 9 % dyrere – for et gennemsnitligt parcelhus langs ledningen ca. 14.382 kr. mere om året.", ["ass_nb"]),
    ("Kan jeg stadig komme med på fjernvarmen i Aarup?", "Ja. Assens Fjernvarme skriver, at de tager imod alle, der vil med, også efter projektet er afsluttet – men at det er nemmest, mens de arbejder i området.", ["ass_af900"]),
  ],
}

# ---------- daglig by-rutine 18. nov. 2026: Hinnerup og Helsinge ----------
FV_PRICES["hinnerup"] = [("Hinnerup Fjernvarme Amba", "8382", "13.326", "528"), ("Thorsø Fjernvarmeværk A.m.b.a.", "8881", "13.375", "368"),
                         ("Hammel Fjernvarme Amba", "8450", "15.859", "593"), ("Hadsten Varmeværk", "8370", "17.848", "737")]
FV_PRICES["helsinge"] = [("Helsinge Fjernvarme", "3200", "19.875", "875"), ("Gilleleje Fjernvarme A.m.b.a.", "3250", "13.978", "531"),
                         ("Vejby-Tisvilde Fjernvarme Amba", "3210", "19.411", "800"), ("Græsted Fjernvarme A.m.b.a.", "3230", "19.419", "693")]
SOL_REG["hinnerup"] = {
  "kw": "solceller hinnerup / solceller favrskov kommune tilladelse / solceller byggetilladelse favrskov",
  "evidence": "Favrskov Kommunes sider 'Byggeri', 'Skift varmekilde', 'Landzonetilladelser' og 'Planlægning for vedvarende energianlæg' (tjekket 18/11 2026).",
  "intro": "Favrskov Kommune har ingen særskilt side om solceller på boliger. Derfor er det byggeretten i bygningsreglementet, din lokalplan og eventuelle deklarationer, der afgør, om du skal søge – og anlægget skal under alle omstændigheder meldes til BBR. Her er det, kommunen selv skriver.",
  "sections": [
    ("Hvad siger Favrskov Kommune?", [
      ("ul", [("Når du etablerer <strong>solceller eller solvarme</strong>, skal du give kommunen besked, så BBR kan blive rettet – via Byg og Miljø eller Digital Post. Det er ejerens ansvar, at BBR er opdateret.", ["hin_skift"]),
              ("En <strong>lokalplan, deklaration</strong> eller retningslinjer for samlede bebyggelser kan begrænse valget af tagmaterialer og udvendige farver.", ["hin_byg"]),
              ("Kommunen beder dig orientere dig i <strong>kommuneplan, lokalplan og byplanvedtægt</strong>, da arbejdet kan kræve en planmæssig godkendelse.", ["hin_byg"]),
              ("Nogle ændringer ved tag og vægge kan betyde <strong>krav om ekstra isolering</strong> – spørg kommunen, inden du går i gang.", ["hin_byg"])]),
    ]),
    ("Landzone og ansøgning", [
      ("p", "Ligger ejendommen i landzone, kan projektet kræve landzonetilladelse. Er det en del af et byggeprojekt, søges landzone- og byggetilladelse samlet i Byg og Miljø; kræver projektet ikke byggetilladelse, kan ansøgningen med tegninger sendes til byg@favrskov.dk. Ved godkendelse af en byggeansøgning opkræves byggesagsgebyr efter kommunens takstoversigt.", ["hin_land", "hin_byg"]),
    ]),
    ("Store anlæg på marker er en anden sag", [
      ("p", "Store solcelleanlæg på terræn i det åbne land kræver lokalplan, miljøvurdering og en § 25-tilladelse. Favrskov Kommunes seneste ansøgningsrunde for større VE-anlæg sluttede 31. oktober 2026 med 26 ansøgninger. Det gælder ikke solceller på dit eget tag.", ["hin_ve"]),
    ]),
  ],
  "faq": [
    ("Skal jeg søge byggetilladelse til solceller i Hinnerup?", "Favrskov Kommune har ingen særskilt regel for solceller på boliger. Overholder anlægget byggeretten og din lokalplan, er udgangspunktet, at du ikke skal søge – men du skal melde det til BBR. Er du i tvivl, så spørg Byggeri på byg@favrskov.dk.", ["hin_byg", "hin_skift"]),
    ("Hvordan melder jeg solceller til BBR i Favrskov?", "Via selvbetjeningsportalen Byg og Miljø eller med Digital Post til Favrskov Kommune. Det gælder også, hvis du etablerer solvarme eller en brændeovn.", ["hin_skift"]),
    ("Hvad koster en byggesag i Favrskov Kommune?", "Kommunen opkræver byggesagsgebyr efter sin takstoversigt, når en ansøgning om byggetilladelse godkendes.", ["hin_byg"]),
  ],
}
SOL_REG["helsinge"] = {
  "kw": "solceller helsinge / solceller gribskov kommune tilladelse / solceller byggetilladelse gribskov",
  "evidence": "Gribskov Kommunes sider 'Praktisk information ved byggeri', 'Byggetilladelse trin for trin' og 'Kommuneplan 2025-37' samt miljørapporten for kommuneplanen (tjekket 18/11 2026).",
  "intro": "Gribskov Kommune har ingen særskilt side om solceller på boliger. Udgangspunktet er byggeretten i bygningsreglementets kapitel 8 og din lokalplan – kan anlægget ikke holde sig inden for dem, skal du søge, og så koster sagsbehandlingen 904 kr. pr. time. Her er reglerne, og hvad kommunen selv skriver.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [("Bygningsreglementets <strong>byggeret</strong> (kapitel 8) beskriver, hvad man oftest kan få lov til rent byggemæssigt.", ["hel_byg"]),
              ("Kan byggeriet ikke overholde byggeretten, skal kommunen lave en <strong>helhedsvurdering</strong>, som kan gøre sagsbehandlingen længere.", ["hel_byg"]),
              ("Er ejendommen omfattet af en <strong>lokalplan eller byplanvedtægt</strong>, skal bestemmelserne overholdes – ellers skal du søge dispensation via TMS eller sammen med byggeansøgningen i Byg og Miljø.", ["hel_byg"]),
              ("Byggeri skal også overholde bygningsreglementets <strong>tekniske bestemmelser</strong>; kan det ikke, kræver det dispensation.", ["hel_byg"])]),
    ]),
    ("Gebyr og tidsfrister", [
      ("p", "Gribskov Kommune opkræver 904 kr. pr. time i byggesagsgebyr for sager oprettet i 2026, beregnet efter det faktiske tidsforbrug. En byggetilladelse gælder i 1 år, og du skal anmelde til kommunen, før du går i gang. Klager over afgørelser skal være modtaget inden for 4 uger.", ["hel_byg", "hel_trin"]),
    ]),
    ("Kommuneplanen", [
      ("p", "Kommuneplan 2025-37 blev endeligt vedtaget den 9. september 2025. Ifølge miljørapporten udpeger den områder, hvor store solenergianlæg på terræn som udgangspunkt ikke kan opføres, og giver samtidig mulighed for solenergi på tagarealer og i andre multifunktionelle sammenhænge.", ["hel_kp", "hel_kpmv"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse i Gribskov Kommune?", "Ikke hvis anlægget holder sig inden for byggeretten i bygningsreglementets kapitel 8 og din lokalplan. Ellers skal du søge via Byg og Miljø, og kommunen laver en helhedsvurdering.", ["hel_byg"]),
    ("Hvad koster det at få behandlet en byggesag i Gribskov?", "904 kr. pr. time for sager oprettet i 2026. Gebyret beregnes ud fra den tid, kommunen bruger på sagen.", ["hel_byg"]),
    ("Hvad hvis min lokalplan ikke tillader solceller?", "Så skal du søge dispensation fra lokalplanen – enten via TMS eller sammen med ansøgningen om byggetilladelse i Byg og Miljø.", ["hel_byg"]),
  ],
}
FV_PAGE["hinnerup"] = {
  "kw": "fjernvarme hinnerup / hinnerup fjernvarme pris / fjernvarme eller varmepumpe hinnerup",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Hinnerup Fjernvarmes beretning 2026 og nyheder om elkedel, priser og Søften, samt Favrskov Kommunes side 'Skift varmekilde' (tjekket 18/11 2026).",
  "intro": "Hinnerup Fjernvarme er blandt de billigste fjernvarmeværker i Forsyningstilsynets statistik, og nettet vokser i Søften og Norring/Foldby. I Hadsten er prisen derimod steget kraftigt siden januar 2025. Her er priserne, planerne og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Hinnerup Fjernvarme:</strong> 5.405 forbrugere i 2025 (113 flere end året før) og ca. 195 km fjernvarmerør.", ["hin_ber"]),
    ("<strong>Elkedel i Søften Erhverv:</strong> en stor elkedel og en akkumuleringstank er under planlægning, så varmen kan produceres, når strømmen er billigst.", ["hin_elk", "hin_ber"]),
    ("<strong>Nye områder:</strong> projektforslag for et boligområde syd for Haldumvej (70 boliger) og for Norring/Foldby (35 boliger og en skole); nettet udvides også under Ølstedvej i Søften.", ["hin_ber", "hin_soef"]),
    ("<strong>Prisen:</strong> bestyrelsen har fastholdt 2025-priserne ind i 2026.", ["hin_pris"]),
  ],
  "local_take": "Hinnerup Fjernvarme er nr. 38 af 374 værker i Forsyningstilsynets statistik og ca. 3.600 kr. under landsgennemsnittet for et standardhus. Har du fjernvarme i Hinnerup eller Søften, er der sjældent økonomi i at skifte til varmepumpe. Varmepumpen er mest relevant for de godt 1.000 huse med naturgas og husene uden for nettene – og en ejendom med tilslutningspligt skal have dispensation, før den kan skifte.",
  "contact": ("Hinnerup Fjernvarme", "86 98 53 40 · info@hinnerupfjernvarme.dk", "hin_ber"),
  "faq": [
    ("Hvad koster fjernvarme i Hinnerup?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 13.326 kr. om året inkl. moms hos Hinnerup Fjernvarme. Thorsø ligger på 13.375 kr., Hammel på 15.859 kr. og Hadsten på 17.848 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
    ("Hvorfor er fjernvarmen i Hadsten blevet dyrere?", "Forsyningstilsynets statistik viser, at et standardhus hos Hadsten Varmeværk betaler 3.200 kr. (21,9 %) mere end i januar 2025. Hinnerup Fjernvarmes beretning nævner, at Hadsten justerede sin varmepris pr. 1. oktober 2025.", ["ft_pris", "hin_ber"]),
    ("Kan jeg skifte fra fjernvarme til varmepumpe i Favrskov Kommune?", "Kun hvis ejendommen ikke er omfattet af tilslutningspligt, du har fået dispensation, eller du bygger et nyt lavenergihus, skriver Favrskov Kommune.", ["hin_skift"]),
  ],
}
FV_PAGE["helsinge"] = {
  "kw": "fjernvarme helsinge / helsinge fjernvarme pris / fjernvarme eller varmepumpe helsinge",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Helsinge Fjernvarmes beretning 2025 og forbrugerorientering, samt Gribskov Kommunes sider om Varmeplan 2022 og fjernvarme (tjekket 18/11 2026).",
  "intro": "Helsinge Fjernvarme har kraftvarme, elkedel og solvarme – og betalte for 2025 hele MWh-prisen tilbage til forbrugerne. Samtidig planlægger kommunen fjernvarme i gasområderne Helsinge Øst og Vest. Her er status, priserne fra Forsyningstilsynet og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Helsinge Fjernvarme:</strong> over 2.059 tilsluttede husstande, og antallet forventes at stige.", ["hel_ber"]),
    ("<strong>Helsinge Øst og Vest:</strong> Varmeplan 2022 planlægger fjernvarme i gasområderne ved Fuglekvarteret/Nejlinge og Tofte/Skærød; det kræver ny produktionskapacitet, og der er udpeget en grund i Helsinge Nord.", ["hel_fj"]),
    ("<strong>Annisse Nord og Ramløse:</strong> her undersøges byvarme (ø-varme) i dialog med varmegruppe og lokalråd.", ["hel_fj"]),
    ("<strong>Din adresse:</strong> ligger boligen ikke i et markeret område på kommunens kort, er der ingen umiddelbare planer om fjernvarme eller ø-varme.", ["hel_fj"]),
  ],
  "local_take": "Helsinge Fjernvarme er nr. 279 af 374 værker i Forsyningstilsynets statistik og ca. 2.900 kr. over landsgennemsnittet for et standardhus – men statistikken bygger på tarifferne, og for 2025 fik forbrugerne hele MWh-prisen tilbage ved årsopgørelsen. Gilleleje Fjernvarme (nr. 50) ligger ca. 3.000 kr. under gennemsnittet. Uden for nettene er en varmepumpe det typiske valg i Gribskov – og ingen af byerne på dette site har en større andel huse med varmepumpe.",
  "contact": ("Helsinge Fjernvarme", "48 79 52 25 · kontor@helsingefjernvarme.dk", "hel_ber"),
  "faq": [
    ("Hvad koster fjernvarme i Helsinge?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 19.875 kr. om året inkl. moms hos Helsinge Fjernvarme – 1.357 kr. (6,4 %) mindre end i januar 2025. Gilleleje ligger på 13.978 kr., Vejby-Tisvilde på 19.411 kr. og Græsted på 19.419 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
    ("Fik forbrugerne i Helsinge penge tilbage for 2025?", "Ja. Den budgetterede pris var 950 kr. pr. MWh inkl. moms, men ved årsopgørelsen blev MWh-prisen for hele 2025 betalt tilbage. Forbrugerne betalte stadig et reduceret fast bidrag og målerleje. Helsinge Fjernvarme forklarer det med elkedel og akkumuleringstanke ved lave elpriser og elproduktion på gasmotorerne ved høje priser.", ["hel_ber"]),
    ("Hvornår kommer fjernvarmen til Helsinge Øst og Vest?", "Gribskov Kommune skriver, at Helsinge Fjernvarme skal udarbejde et projektforslag, at godkendelsen normalt tager 3-6 måneder, og at udrulningen derefter kan tage op til 18 måneder. Først skal der bygges ny produktionskapacitet. Kontakt Helsinge Fjernvarme for status på din adresse.", ["hel_fj"]),
  ],
}

# ---------- daglig by-rutine 19. nov. 2026: Middelfart og Tønder ----------
FV_PRICES["middelfart"] = [("Middelfart Fjernvarme a.m.b.a.", "5500", "15.860", "705"), ("Gelsted Fjernvarmecentral", "5591", "22.766", "912"),
                           ("Føns Nærvarme A.m.b.a.", "5580", "30.965", "1150")]
FV_PRICES["toender"] = [("Tønder Fjernvarmeselskab A.m.b.a.", "6270", "16.261", "612"), ("Bredebro Varmeværk", "6261", "11.768", "437"),
                        ("Skærbæk Fjernvarme", "6780", "13.056", "437"), ("Løgumkloster Fjernvarme", "6240", "14.118", "562"),
                        ("Toftlund Fjernvarme Amba", "6520", "19.387", "750")]
SOL_REG["middelfart"] = {
  "kw": "solceller middelfart / solceller middelfart kommune tilladelse / solceller byggetilladelse middelfart",
  "evidence": "Middelfart Kommunes side 'Byggetilladelser' med afsnittene om solceller, jordvarme, bevaringsværdige bygninger og byggesagsgebyrer (tjekket 19/11 2026).",
  "intro": "Middelfart Kommune beder om en skriftlig redegørelse, før du lægger solceller på et tag: Hvor meget øger anlægget lasten på bygningen, og hvad betyder det for brandvæsenets indsats? Her er reglerne, og hvad kommunen selv skriver.",
  "sections": [
    ("Redegørelsen til kommunen", [
      ("ul", [("Send en redegørelse til <strong>teknik@middelfart.dk</strong> om, hvorvidt anlægget øger lastpåvirkningen på bygningen med mere eller mindre end 5 % (BR18 kap. 1, § 5, stk. 1, nr. 4).", ["mid_byg"]),
              ("Øges lasten med <strong>mere end 5 %</strong>, kræver anlægget byggetilladelse, som søges via Byg og Miljø.", ["mid_byg"]),
              ("Redegør også for, om <strong>indsatstaktiske muligheder</strong> ændres (BR18 § 510): adgang til taget ved brand, ventilering og slukning oppefra, brandspredning og elektriske farer.", ["mid_byg"]),
              ("Kommunen sender redegørelsen videre til <strong>TrekantBrand</strong>, der vurderer, om indsatsmulighederne forringes væsentligt.", ["mid_byg"])]),
    ]),
    ("Gebyr og BBR", [
      ("p", "Byggesager koster 800 kr. pr. time for private. Middelfart Kommune har besluttet ikke at opkræve gebyr i sager, hvor der gives afslag. Husk at anmelde ændringen til BBR – det er ejerens ansvar, at oplysningerne er korrekte.", ["mid_byg"]),
    ]),
    ("Bevaringsværdige huse", [
      ("p", "Middelfart Kommune har et kort over bevaringsværdige bygninger. Et hus kan også være bevaringsværdigt via en lokalplan, en tinglyst bevaringsdeklaration eller kulturministeren, selv om det ikke står på kortet. Er du i tvivl, så spørg Teknik- og Miljøforvaltningen, før du bestiller.", ["mid_byg"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse i Middelfart Kommune?", "Kun hvis anlægget øger lastpåvirkningen på bygningen med mere end 5 %. Redegørelsen om last og brandvæsenets indsatsmuligheder skal dog altid sendes til teknik@middelfart.dk.", ["mid_byg"]),
    ("Hvad koster en byggesag i Middelfart Kommune?", "800 kr. pr. time for private. Får du afslag, opkræver kommunen ikke gebyr.", ["mid_byg"]),
    ("Hvem vurderer brandsikkerheden ved solceller i Middelfart?", "TrekantBrand. Middelfart Kommune videresender din redegørelse, så beredskabet kan vurdere, om indsatsmulighederne forringes væsentligt.", ["mid_byg"]),
  ],
}
SOL_REG["toender"] = {
  "kw": "solceller tønder / solceller tønder kommune tilladelse / solceller byggetilladelse tønder",
  "evidence": "Tønder Kommunes sider 'Solenergianlæg' (opdateret 3/7 2026) og 'Byggetilladelse' (opdateret 15/9 2026), tjekket 19/11 2026.",
  "intro": "Tønder Kommune har en side alene om solenergianlæg. Kort fortalt: solceller på taget eller facaden af et almindeligt hus kræver ikke byggetilladelse, men anlæg på jorden, på erhvervsbygninger og anlæg, der overskrider byggeretten, gør. Her er reglerne, og hvad kommunen selv skriver.",
  "sections": [
    ("Hvornår skal du ikke søge?", [
      ("ul", [("Solceller og solfangere <strong>på eller i tagfladen eller facaden</strong> af et enfamiliehus, sommerhus, rækkehus eller udhus – medmindre byggeretten overskrides.", ["ton_sol"]),
              ("Du skal selv sikre, at anlægget overholder <strong>BR18</strong>, lokalplaner, tinglyste deklarationer og andre registreringer på ejendommen.", ["ton_sol"]),
              ("Er huset <strong>fredet eller bevaringsværdigt</strong>, skal du søge om tilladelse.", ["ton_sol"])]),
    ]),
    ("Hvornår skal du søge?", [
      ("ul", [("Anlæg <strong>direkte på terræn</strong> – det regnes som en selvstændig konstruktion (BR18 § 2).", ["ton_sol"]),
              ("Anlæg på <strong>avls- og driftsbygninger, industri-, lager-, erhvervs- og etagebyggeri</strong>.", ["ton_sol"]),
              ("Anlæg, der <strong>overskrider byggeretten</strong> – fx tæt på skel med en højde over 2,5 m; i landzone kræver det også landzonetilladelse.", ["ton_sol"])]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Kræver dit anlæg byggetilladelse, søges den via Byg og Miljø. Gebyret beregnes efter tidsforbrug til 783 kr. pr. time, og servicemålet for almindelige byggesager er 4-8 uger. Lokalplanen for din adresse finder du i kommunens 'Hvad gælder for mig'.", ["ton_byg"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse i Tønder Kommune?", "Ikke på taget eller facaden af et enfamiliehus, rækkehus, sommerhus eller udhus, så længe byggeretten er overholdt, og huset hverken er fredet eller bevaringsværdigt. Anlæg på jorden kræver altid byggetilladelse.", ["ton_sol"]),
    ("Hvad koster en byggetilladelse i Tønder Kommune?", "Gebyret beregnes efter den tid, kommunen bruger: 783 kr. pr. time. Det opkræves ved byggetilladelse og ibrugtagningstilladelse.", ["ton_byg"]),
    ("Hvor lang tid tager en byggesag i Tønder?", "Tønder Kommunes servicemål for almindelige byggesager er 4-8 uger.", ["ton_byg"]),
  ],
}
FV_PAGE["middelfart"] = {
  "kw": "fjernvarme middelfart / middelfart fjernvarme pris / tilslutning fjernvarme middelfart / fjernvarme eller varmepumpe middelfart",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Middelfart Fjernvarmes takstblad og tilslutningspriser 2026, Middelfart Kommunes varmeplan-FAQ og udvalgsbeslutningen om Båring-Asperup 7/10 2026 (tjekket 19/11 2026).",
  "intro": "Middelfart Fjernvarme lader nye kunder betale tilslutningen over varmeregningen i 20 år i stedet for kontant – og prisen for et standardhus er uændret siden januar 2025. I Båring-Asperup er fjernvarmen derimod droppet. Her er priserne, planerne og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Tilslutning over 20 år:</strong> grøn omstillingsbidrag på 10 kr. pr. m² BBR-boligareal om året i 20 år inkl. moms, stikledning inkluderet.", ["mf_takst"]),
    ("<strong>Eller kontant:</strong> investeringsbidrag 112,50 kr. pr. m² plus stikledningsbidrag 1.250 kr. pr. meter, mindst 10.000 kr. (inkl. moms).", ["mf_tilsl", "mf_takst"]),
    ("<strong>Gasområder:</strong> skriver du kontrakt, efter at hovedledningen er lagt forbi dit hus, kommer et genopgravningsgebyr på 10.000 kr. inkl. moms oveni.", ["mf_takst"]),
    ("<strong>Båring-Asperup:</strong> et tidligere godkendt fjernvarmeområde med ca. 373 ejendomme overgår til individuel opvarmning (besluttet 7/10 2026).", ["mid_baer"]),
  ],
  "local_take": "Middelfart Fjernvarme er nr. 120 af 374 værker i Forsyningstilsynets statistik og ca. 1.100 kr. under landsgennemsnittet for et standardhus. Gelsted (nr. 338) og Føns Nærvarme (nr. 373) ligger langt over. Har du fjernvarme fra Middelfart Fjernvarme, er der sjældent økonomi i at skifte. Har du gasfyr i et område, hvor fjernvarmen kommer, anbefaler kommunen at vente – og du kan ikke få tilskud til varmepumpe i et godkendt fjernvarmeområde. I Båring-Asperup er varmepumpen nu det oplagte valg.",
  "contact": ("Middelfart Fjernvarme", "64 41 03 42 · post@middelfartfjernvarme.dk", "mf_tilsl"),
  "faq": [
    ("Hvad koster fjernvarme i Middelfart?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 15.860 kr. om året inkl. moms hos Middelfart Fjernvarme – samme pris som i januar 2025. Gelsted Fjernvarmecentral ligger på 22.766 kr. og Føns Nærvarme på 30.965 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
    ("Hvad koster det at blive tilsluttet Middelfart Fjernvarme?", "Du kan vælge grøn omstillingsbidrag: 10 kr. pr. m² boligareal om året i 20 år inkl. moms og stikledning – for et hus på 150 m² 1.500 kr. om året. Eller kontant: 112,50 kr. pr. m² plus mindst 10.000 kr. for stikledningen. En fjernvarmeunit kan lejes for 2.700 kr. om året eller købes for 30.000 kr. (alle priser inkl. moms, 2026).", ["mf_takst", "mf_tilsl"]),
    ("Hvad koster varmen hos Middelfart Fjernvarme i 2026?", "705 kr. pr. MWh, 500 kr. pr. måler om året og et grundbidrag på 20 eller 30 kr. pr. m² boligareal afhængigt af, hvornår området blev etableret. I Ejby betales desuden et transmissionsbidrag på 16,25 kr. pr. m², som bortfalder ved udgangen af 2029 (alle inkl. moms).", ["mf_takst"]),
  ],
}
FV_PAGE["toender"] = {
  "kw": "fjernvarme tønder / tønder fjernvarme pris / fjernvarme eller varmepumpe tønder",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Tønder Fjernvarmeselskabs fakta og priser 2026, Tønder Kommunes kommuneplan (varmeforsyning) og Tønder Dagblads gennemgang af projektforslaget for Rosinfeltvej 6/11 2026 (tjekket 19/11 2026).",
  "intro": "Fjernvarmen i Tønder Kommune er billigere end landsgennemsnittet i Bredebro, Skærbæk og Løgumkloster – og i Tønder by er prisen for et standardhus faldet med 12 % siden januar 2025. Her er status, priserne fra Forsyningstilsynet og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Tønder Fjernvarmeselskab:</strong> ca. 3.200 forbrugere og 52,2 km hovedledninger.", ["tf_fakta"]),
    ("<strong>Rosinfeltvej:</strong> værket vil lægge rør ud til 45 ejendomme (32 med naturgas) for 8 mio. kr. ekskl. moms; 73 % har vist interesse, og de første huse ventes at få varme i foråret eller sommeren 2027.", ["tf_rosin"]),
    ("<strong>Tilslutning 2026:</strong> investeringsbidrag 6.250 kr. og stikledning op til 15 m 18.750 kr. – derover 625 kr. pr. meter (inkl. moms).", ["tf_priser"]),
    ("<strong>Frivilligt:</strong> ingen kan tvinges til at tilslutte sig; værket lægger kun rør, hvis nok husejere skriver kontrakt.", ["tf_rosin"]),
  ],
  "local_take": "Tønder Fjernvarmeselskab er nr. 137 af 374 værker i Forsyningstilsynets statistik og ca. 700 kr. under landsgennemsnittet for et standardhus. Bredebro (nr. 17) og Skærbæk (nr. 29) er blandt de billigste i landet. Ifølge Tønder Dagblads gennemgang af projektforslaget for Rosinfeltvej koster fjernvarme og en luft til vand-varmepumpe næsten det samme over 10 år for en villa på 181 m² – så uden for nettene, og for de mange huse med olie eller elvarme, er varmepumpen et reelt alternativ.",
  "contact": ("Tønder Fjernvarmeselskab", "74 72 28 01 · e-mail@tonder-fjernvarme.dk", "tf_priser"),
  "faq": [
    ("Hvad koster fjernvarme i Tønder?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 16.261 kr. om året inkl. moms hos Tønder Fjernvarmeselskab – 2.262 kr. (12,2 %) mindre end i januar 2025. Bredebro ligger på 11.768 kr., Skærbæk på 13.056 kr., Løgumkloster på 14.118 kr. og Toftlund på 19.387 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
    ("Er fjernvarme eller varmepumpe billigst i Tønder?", "Ifølge Tønder Dagblads gennemgang af projektforslaget for Rosinfeltvej koster fjernvarme en gennemsnitlig villa på 181 m² 245.000 kr. over 10 år, mens en luft til vand-varmepumpe koster 246.000 kr. i samme periode. Kunderne på Rosinfeltvej betaler dog et tillæg på 11 kr. pr. m² ekskl. moms i 30 år til det nye ledningsnet.", ["tf_rosin"]),
    ("Hvor kommer fjernvarmen i Tønder fra?", "Tønder Fjernvarmeselskab har to fliskedler på 3,75 og 10 MW, en elkedel på 15 MW og en akkumuleringstank på 4.400 m³ på Energivej samt varmepumper på 3,6 MW på Hydrovej. Gaskedlerne bruges som supplement i spidsbelastning.", ["tf_fakta"]),
  ],
}

# ---------- daglig by-rutine 20. nov. 2026: Rønne og Hobro ----------
FV_PRICES["roenne"] = [("Rønne Varme A/S", "3700", "17.526", "792"), ("Bornholms Varme A/S", "3700", "22.669", "727")]
FV_PRICES["hobro"] = [("Hobro Varmeværk A M B A", "9500", "16.236", "753"), ("Hobro Varmeværk – Hobro Syd og Hørby (første 10 år)", "9500", "21.504", "753"),
                      ("Mariager Fjernvarme A M B A", "9550", "11.285", "295"), ("Als Fjernvarme a.m.b.a.", "9560", "14.747", "562"),
                      ("Hadsund Fjernvarmeværk", "9560", "16.466", "629"), ("Assens Fjernvarme Amba – Jylland", "9550", "17.502", "587"),
                      ("Arden Varmeværk", "9510", "17.921", "687")]
SOL_REG["roenne"] = {
  "kw": "solceller rønne / solceller bornholm tilladelse / solceller byggetilladelse bornholms regionskommune",
  "evidence": "Bornholms Regionskommunes sider 'Solcelleanlæg, husstandsvindmøller, jordvarme' og 'Sagsbehandlingstider og gebyrer' (tjekket 20/11 2026).",
  "intro": "Bornholms Regionskommune skønner, at ca. halvdelen af de bornholmske husejere skal have en tilladelse, før de må sætte solceller op. Det skyldes ikke bygningsreglementet alene, men især lokalplaner, deklarationer og beskyttelseslinjer. Her er reglerne, og hvad kommunen selv skriver.",
  "sections": [
    ("Hvornår skal du ikke søge?", [
      ("ul", [("Solceller på et <strong>enfamiliehus eller sommerhus</strong>, når BR18's regler om bygningshøjde og det skrå højdegrænseplan mod skel og nabo er overholdt.", ["brk_sol"]),
              ("Anlægget må ikke stride mod <strong>byplanvedtægter, lokalplaner, deklarationer, private servitutter eller vedtægter</strong>.", ["brk_sol"]),
              ("Det må heller ikke stride mod <strong>beskyttelseslinjerne</strong> i naturbeskyttelseslovens §§ 15-19.", ["brk_sol"]),
              ("Skal du ikke søge, skal du selv melde anlægget til kommunen via skemaet <strong>BBR-oplysninger om teknisk anlæg</strong>.", ["brk_sol"])]),
    ]),
    ("Hvornår skal du søge?", [
      ("ul", [("Anlæg <strong>på terræn</strong> kræver altid byggetilladelse.", ["brk_sol"]),
              ("<strong>Erhvervsejendomme, etageboliger, institutioner og skoler</strong> skal altid have byggetilladelse, før arbejdet går i gang.", ["brk_sol"]),
              ("Strider anlægget mod en af reglerne – fx en <strong>bevarende lokalplan</strong> eller en deklaration for svenskehuse – skal du søge dispensation med en konkret begrundelse.", ["brk_sol"])]),
    ]),
    ("Det skal ansøgningen indeholde", [
      ("ul", [("Anlæggets størrelse (længde, totalhøjde, antal og m²) og ydelse i kW.", ["brk_sol"]),
              ("En målfast tegning og evt. fotoillustration af placeringen på taget eller grunden.", ["brk_sol"]),
              ("Et datablad, der viser panelernes overflade og udseende.", ["brk_sol"])]),
    ]),
    ("Gebyr", [
      ("p", "Kræver dit anlæg byggetilladelse, søges den via Byg og Miljø. Byggesagsgebyret beregnes efter tidsforbrug: 993 kr. pr. time i 2026 (970 kr. i 2025). Det opkræves i to rater – ved tilladelsen og ved færdigmeldingen – og kan også opkræves, hvis du får afslag eller trækker ansøgningen tilbage.", ["brk_gebyr"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse på Bornholm?", "Ikke på et enfamiliehus eller sommerhus, hvis BR18, lokalplaner, deklarationer, servitutter og beskyttelseslinjer er overholdt. Anlæg på terræn og på erhvervsejendomme, etageboliger og institutioner kræver altid byggetilladelse.", ["brk_sol"]),
    ("Hvad koster en byggetilladelse til solceller i Bornholms Regionskommune?", "Gebyret beregnes efter den tid, kommunen bruger: 993 kr. pr. time i 2026. Det kan også opkræves ved afslag.", ["brk_gebyr"]),
    ("Må jeg sætte solceller på et svenskehus?", "Kun hvis deklarationen for huset tillader det. Bornholms Regionskommune skriver, at alle svenskehusene er omfattet af deklarationer, der kan begrænse valget af byggematerialer – undersøg den, og søg om nødvendigt dispensation.", ["brk_sol"]),
  ],
}
SOL_REG["hobro"] = {
  "kw": "solceller hobro / solceller mariagerfjord kommune tilladelse / solceller byggetilladelse mariagerfjord",
  "evidence": "Mariagerfjord Kommunes side 'Solcelle- og solfangeranlæg' (opdateret 1/7 2026), kommunens administrationsgrundlag for solcelleanlæg og siden om sagsbehandlingstid og gebyr (tjekket 20/11 2026).",
  "intro": "Mariagerfjord Kommune skelner skarpt mellem solceller, der følger taget, og alt andet. Følger anlægget tagets hældning og afgrænsning, kræver det som udgangspunkt ikke byggetilladelse; på et fladt tag, på terræn og på erhvervsbygninger gør det. Her er reglerne, og hvad kommunen selv skriver.",
  "sections": [
    ("Hvornår skal du ikke søge?", [
      ("ul", [("Et anlæg på taget af et <strong>enfamiliehus, sommerhus eller rækkehus</strong>, der følger tagets hældning, kræver som udgangspunkt ikke byggetilladelse.", ["mfk_sol"]),
              ("Anlæg, der følger tagets hældning, og hvor den <strong>ændrede last er under 5 %</strong>, er undtaget fra kravet om byggetilladelse (BR18 § 5, stk. 1, nr. 4) – men skal registreres i BBR.", ["mfk_sol"])]),
    ]),
    ("Hvornår skal du søge?", [
      ("ul", [("Anlæg, der <strong>ikke følger tagets hældning eller afgrænsning</strong> – fx på et fladt tag – og anlæg på terræn kræver byggetilladelse.", ["mfk_solgr", "mfk_sol"]),
              ("Inden for 2,5 m fra skel må et anlæg som udgangspunkt <strong>højst være 2,5 m højt</strong>, og et anlæg på terræn højst 4 m over terræn.", ["mfk_solgr"]),
              ("<strong>Strand-, sø- og å-beskyttelseslinjen</strong>, kirkebyggelinjen (bygninger over 8,5 m), fortidsmindebeskyttelseslinjen, Natura 2000 og visse fredninger kan kræve dispensation – også for anlæg på taget.", ["mfk_sol"]),
              ("I <strong>landzone</strong> kan et anlæg på terræn også kræve landzonetilladelse.", ["mfk_sol"])]),
    ]),
    ("Gebyr og ventetid", [
      ("p", "Kræver dit anlæg byggetilladelse, søges den via Byg og Miljø. Mariagerfjord Kommune tager 768 kr. pr. time i 2026 (776 kr. i 2025), opkrævet i to rater: når tilladelsen gives, og når byggesagen afsluttes. Den aktuelle ventetid på byggesager er 8 uger fra modtagelsen af ansøgningen.", ["mfk_gebyr"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse i Mariagerfjord Kommune?", "Ikke hvis anlægget sidder på taget af et enfamiliehus, sommerhus eller rækkehus og følger tagets hældning og afgrænsning – medmindre en lokalplan, en servitut eller en beskyttelseslinje kræver andet. Anlæg på fladt tag, på terræn og på erhvervsbyggeri kræver byggetilladelse.", ["mfk_sol", "mfk_solgr"]),
    ("Hvad koster en byggetilladelse i Mariagerfjord Kommune?", "768 kr. pr. time i 2026, opkrævet i to rater. Ventetiden er ca. 8 uger.", ["mfk_gebyr"]),
    ("Hvem kan svare på, om mit anlæg kræver tilladelse i Hobro?", "Byggesagsteamet i Mariagerfjord Kommune på byg@mariagerfjord.dk. Kommunen beder dig skrive, hvis du er i tvivl om, hvorvidt anlægget er omfattet af en beskyttelseslinje eller anden lovgivning.", ["mfk_sol"]),
  ],
}
FV_PAGE["roenne"] = {
  "kw": "fjernvarme rønne / rønne varme pris / fjernvarme bornholm pris / fjernvarme eller varmepumpe rønne",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Rønne Varmes varmepriser 2026, Bornholms Energi & Forsynings tilslutningspriser og takster pr. 1/7 2026 og Bornholm.nu 28/1 2026 (tjekket 20/11 2026).",
  "intro": "På Bornholm er der to fjernvarmeselskaber med vidt forskellige priser: Rønne Varme i Rønne og Bornholms Varme i resten af øens byer. Begge ligger over landsgennemsnittet for et standardhus. Her er priserne, hvad tilslutning koster, og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Rønne Varme 2026:</strong> 220 kr. pr. GJ, 1.875 kr. pr. måler og 10,13 kr. pr. m² i arealbidrag om året (inkl. moms).", ["rvv_priser"]),
    ("<strong>Bornholms Varme fra 1/7 2026:</strong> fast afgift 2.838,75 kr., rumafgift 51,25 kr. pr. m² (højst 175 m²) og 697,50 kr. pr. MWh plus 30 kr. pr. MWh i garantiprovision (inkl. moms).", ["beof_takst"]),
    ("<strong>Tilslutning hos Bornholms Varme:</strong> 40.000 kr. nær en eksisterende hovedledning inkl. 10 m stikledning, derefter 750-1.000 kr. pr. meter. En standardinstallation af fjernvarmeunit koster yderligere 40.000 kr.", ["beof_tilsl"]),
    ("<strong>Prisstrid:</strong> Rønne Vand & Varme peger på høje indkøbspriser fra BEOF og BOFA som hovedårsag til prisen i Rønne og venter på en afklaring af en mangeårig strid med BEOF.", ["bnu_rvv"]),
  ],
  "local_take": "Rønne Varme er nr. 182 af 374 værker i Forsyningstilsynets statistik regnet fra det billigste og ca. 570 kr. over landsgennemsnittet for et standardhus, mens Bornholms Varme er nr. 335 og ca. 5.700 kr. over. Har du allerede fjernvarme i Rønne, er der sjældent penge i at skifte. Står du med elvarme eller oliefyr uden for fjernvarmenettet, er en varmepumpe det oplagte valg – der er ikke noget gasnet at vælge i stedet. Og i en by med Bornholms Varme kan en varmepumpe være et reelt alternativ til en tilslutning til 40.000 kr. plus unit.",
  "contact": ("Rønne Varme A/S (RVV)", "56 91 04 04 · rvv@rvv.dk", "rvv_priser"),
  "faq": [
    ("Hvad koster fjernvarme i Rønne?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 17.526 kr. om året inkl. moms hos Rønne Varme – samme pris som i januar 2025. Hos Bornholms Varme, der forsyner resten af øens fjernvarmebyer, er det 22.669 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
    ("Hvad koster det at få fjernvarme hos Bornholms Varme?", "40.000 kr. for tilslutning, hvis ejendommen ligger tæt på en eksisterende hovedledning, inkl. 10 m stikledning – længere stik koster 750-1.000 kr. pr. meter afhængigt af overfladen. En standardinstallation af fjernvarmeunit med varmtvandsbeholder koster 40.000 kr. mere, inkl. bortskaffelse af oliefyr.", ["beof_tilsl"]),
    ("Hvor kommer fjernvarmen i Rønne fra?", "Rønne Varme køber varmen hos kraftvarmeværket Bornholms Elproduktion og affaldsforbrændingsanlægget BOFA og driver selv kun en reserve- og spidsbelastningscentral.", ["rvv_fv"]),
  ],
}
FV_PAGE["hobro"] = {
  "kw": "fjernvarme hobro / hobro varmeværk pris / fjernvarme mariagerfjord / fjernvarme eller varmepumpe hobro",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Hobro Varmeværks spørgsmål og svar, Dansk Fjernvarmes artikel 9/12 2025, Mariagerfjord Kommunes varmeplan 2022 og statusorienteringen 4/12 2025 (tjekket 20/11 2026).",
  "intro": "I Mariagerfjord Kommune spænder fjernvarmeprisen for et standardhus fra 11.285 kr. i Mariager til over 21.000 kr. for kunder i Hobro Syd og Hørby de første 10 år. Samtidig ligger ca. 2.200 boliger med olie eller gas uden for fjernvarmeområdet. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Hobro Syd:</strong> konverteringen er afsluttet, og Hobro Varmeværk fik 208 nye forbrugere i 2025 – i alt ca. 3.500.", ["df_hobro"]),
    ("<strong>Tilslutning:</strong> unit og tilslutning koster 0 kr. her og nu; betalingen sker via et forhøjet fast bidrag de første 10 år. Du betaler selv VVS-installatøren.", ["hv_faq"]),
    ("<strong>Bærkvarteret (Hobro Vest):</strong> projektforslaget blev godkendt i juni 2025, og værket samler tilslutninger.", ["mfk_status"]),
    ("<strong>Valsgaard og Hørby Kirkeby (ca. 500 boliger):</strong> afventer – etableringsprisen er højere, og der forventes for lav tilslutning.", ["mfk_status"]),
  ],
  "local_take": "Hobro Varmeværk er nr. 134 af 374 værker i Forsyningstilsynets statistik regnet fra det billigste og ca. 700 kr. under landsgennemsnittet for et standardhus i de gamle områder, mens kunder i Hobro Syd og Hørby betaler 21.504 kr. de første 10 år og derefter 17.024 kr. Mariager Fjernvarme er nr. 14 og blandt de billigste i landet. Har du fjernvarme, er der sjældent penge i at skifte. Bor du i en landsby i områdetype 3, eller afventer dit område stadig fjernvarme, er en luft til vand-varmepumpe det oplagte alternativ til olie- og gasfyret.",
  "contact": ("Hobro Varmeværk", "98 52 18 25 · info@hobrovarme.dk", "hv_faq"),
  "faq": [
    ("Hvad koster fjernvarme i Hobro?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 16.236 kr. om året inkl. moms hos Hobro Varmeværk – 430 kr. (2,6 %) mindre end i januar 2025. I Hobro Syd og Hørby er prisen 21.504 kr. de første 10 år og 17.024 kr. derefter. Mariager Fjernvarme ligger på 11.285 kr., Als på 14.747 kr., Hadsund på 16.466 kr., Assens på 17.502 kr. og Arden på 17.921 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
    ("Er det gratis at blive tilsluttet Hobro Varmeværk?", "Nej. Selve unitten og tilslutningen koster 0 kr. her og nu, men du betaler via et forhøjet fast bidrag de første 10 år, og du betaler selv VVS-installatøren for at fjerne det gamle fyr og montere unitten. Efter 10 år sænkes prisen.", ["hv_faq"]),
    ("Hvor kommer fjernvarmen i Hobro fra?", "Ifølge Dansk Fjernvarme kommer ca. 15 % af Hobro Varmeværks varme i 2026 fra overskudsvarme og resten fra flis, en elkedel på 40 MW og fire varmepumper på i alt 7,2 MW, som skulle i drift fra uge 35 i 2026.", ["df_hobro"]),
  ],
}

# keyword-backlog 18/11 2026: 'fjernvarmeanlæg vejle' (GSC 16 visninger, pos. 52,7) -> afsnit om tilslutningspris for et fjernvarmeanlæg hos Vejle Fjernvarme
_vf = FV_PAGE["vejle"]
_vf["kw"] = "fjernvarme vejle / fjernvarmeanlæg vejle / tilslutning fjernvarme vejle pris / varmepumpe eller fjernvarme vejle"
_vf["evidence"] = _vf["evidence"] + " Tilslutningspriser: Vejle Fjernvarmes takster og regler for tilslutning pr. 1. januar 2026 (tjekket 18/11 2026)."
_vf["intro"] = "Vejle Kommune er midt i en stor udrulning af fjernvarme med frist i 2028, og kommunen beder dig selv overveje at vente, hvis dit område er på kortet. Her er status, hvad det koster at få et fjernvarmeanlæg tilsluttet hos Vejle Fjernvarme, de lokale priser og hvornår en varmepumpe alligevel er det rigtige valg."
_vf["status"] = _vf["status"] + [
   ("<strong>Tilslutning hos Vejle Fjernvarme 2026:</strong> en stikledning fra skel på 0-20 m til en eksisterende privatbolig koster 40.000 kr. inkl. moms og 1.500 kr. pr. meter derover. Bidraget betales, før anlægsarbejdet går i gang.", ["vf_takst"]),
]
_vf["faq"] = [
   ("Hvad koster det at få et fjernvarmeanlæg tilsluttet i Vejle?", "Vejle Fjernvarmes takster for 2026: stikledning fra skel 0-20 m til en eksisterende privatbolig 40.000 kr. inkl. moms og 1.500 kr. pr. meter over 20 m. Bagefter betaler du 618,75 kr. pr. MWh, et effektbidrag på 23,75 kr. pr. m² BBR-areal og 625 kr. pr. måler i abonnementsbidrag (alle inkl. moms). Installationen inde i huset står ikke i takstbladet.", ["vf_takst"]),
   ("Hvornår skal jeg begynde at bruge fjernvarmen, når stikket er lagt?", "Senest 6 måneder efter, at stikledningen er etableret. Ellers kan Vejle Fjernvarme opkræve effektbidrag, ifølge selskabets tilslutningsbetingelser for 2026.", ["vf_takst"]),
] + _vf["faq"]

# keyword-backlog 20/11 2026: 'byggetilladelse silkeborg' (GSC 10 visninger, pos. 38,4) -> afsnit om byggetilladelse i Silkeborg Kommune generelt (gebyr, servicemål, tegninger, færdigmelding)
_sr = SOL_REG["silkeborg"]
_sr["kw"] = "byggetilladelse silkeborg / solceller silkeborg kommune / byggetilladelse solceller silkeborg"
_sr["evidence"] = "Silkeborg Kommunes side 'Ansøg om byggetilladelse' med afsnittene om solceller, gebyr, sagsbehandlingstid, tegninger og færdigmelding (tjekket 27/10 2026, gebyr, servicemål og tegningskrav gentjekket 20/11 2026)."
_sr["intro"] = "Byggetilladelse i Silkeborg: Silkeborg Kommune lister præcis, hvornår solceller kræver byggetilladelse, og tager 700 kr. i timen for at behandle sagen. For de fleste parcelhuse er det lokalplanen, der afgør det. Her er de fire tilfælde, gebyret, sagsbehandlingstiden, kravene til tegningerne og et eksempel fra Planklagenævnet."
_sr["sections"] = [("Byggetilladelse i Silkeborg Kommune kort fortalt", [
    ("ul", [("<strong>Gebyr:</strong> 700 kr. pr. time fra 1. januar 2026, opkrævet i to rater – ved byggetilladelsen og ved afslutningen af sagen. Sekundær bebyggelse som carporte, udhuse og overdækninger koster et fast gebyr på 1.210 kr.", ["sil_byg"]),
            ("<strong>Også forespørgsler koster:</strong> kommunen tager gebyr for forespørgsler og forhåndsdialoger om byggeloven og for telefonopkald om konkrete sager.", ["sil_byg"]),
            ("<strong>Sagsbehandlingstid:</strong> servicemålet er 40 dage for enfamiliehuse, sommerhuse, rækkehuse og simple konstruktioner, men kommunen oplyser lige nu ca. 12-14 uger på grund af ekstraordinært mange ansøgninger.", ["sil_byg"]),
            ("<strong>Tegninger:</strong> de behøver ikke være professionelle, men skal tydeligt vise, hvad du søger om, og være målfaste, fx i 1:50 eller 1:100.", ["sil_byg"]),
            ("<strong>Når du er færdig:</strong> byggeriet skal færdigmeldes via Byg og Miljø, og har det krævet tilladelse, skal du vente på kommunens ibrugtagningstilladelse.", ["sil_byg"])]),
  ])] + _sr["sections"]
_sr["faq"] = _sr["faq"] + [
   ("Hvad koster en byggetilladelse i Silkeborg Kommune?", "700 kr. pr. time for behandlingen fra 1. januar 2026, opkrævet i to rater. For sekundær bebyggelse som carport, udhus eller overdækket terrasse ved et enfamiliehus er gebyret fast: 1.210 kr. Søger du solceller sammen med et nyt hus, tager kommunen ikke særskilt gebyr for solcellerne.", ["sil_byg"]),
]

# ---------- daglig by-rutine 23. nov. 2026: Ebeltoft og Thisted ----------
FV_PRICES["ebeltoft"] = [("Ebeltoft Fjernvarmeværk", "8400", "14.566", "553"), ("Rønde Fjernvarmeværk", "8410", "17.072", "662"),
                         ("Thorsager Fjernvarmeværk", "8410", "17.808", "650"), ("Ryomgård Fjernvarmeværk", "8550", "18.619", "720"),
                         ("Mørke Fjernvarmeselskab", "8544", "19.370", "825"), ("Kolind Fjernvarmeværk", "8560", "19.679", "715"),
                         ("Hornslet Fjernvarmeselskab", "8543", "20.287", "937"), ("Nimtofte – NOFF takstområde 1", "8550", "22.904", "715")]
FV_PRICES["thisted"] = [("Hanstholm Varmeværk", "7730", "13.270", "450"), ("Ræhr Fjernvarme", "7730", "13.925", "500"),
                        ("Vestervig Fjernvarme", "7770", "15.129", "405"), ("Thisted Varmeforsyning", "7700", "15.228", "656"),
                        ("Frøstrup Fjernvarmeværk", "7741", "15.864", "473"), ("Hurup Fjernvarme", "7760", "16.950", "556"),
                        ("Snedsted Varmeværk", "7752", "19.706", "601"), ("Bedsted Fjernvarme", "7755", "19.840", "837"),
                        ("Vorupør Kraftvarmeværk", "7700", "20.665", "700"), ("Vesløs Fjernvarme", "7742", "20.872", "725")]
SOL_REG["ebeltoft"] = {
  "kw": "solceller ebeltoft / solceller syddjurs kommune tilladelse / solceller byggetilladelse syddjurs",
  "evidence": "Syddjurs Kommunes sider 'Solceller og solvarme' og 'Sagsbehandling og gebyr på byggesager' (opdateret 8/7 2026) samt Takstblad 2026 (tjekket 23/11 2026).",
  "intro": "I Syddjurs Kommune afhænger kravet om tilladelse af, hvor solcellerne sidder, og hvilken bygning de sidder på. På et parcelhus, rækkehus eller sommerhus er de som udgangspunkt fri – på alle andre bygninger kræver de altid byggetilladelse. Her er reglerne, og hvad kommunen selv skriver.",
  "sections": [
    ("Hvornår skal du ikke søge?", [
      ("ul", [("Solceller og solfangere på <strong>enfamilie-, tofamilie-, række- og sommerhuse</strong> og småbygninger til dem kan udføres uden byggetilladelse eller anmeldelse efter byggeloven.", ["syd_sol"]),
              ("Anlægget skal dog <strong>medregnes i bygningshøjden</strong>, og højden skal stadig være overholdt.", ["syd_sol"]),
              ("Lokalplaner, byplanvedtægter og tinglyste deklarationer kan <strong>regulere eller forbyde</strong> solceller – tjek dem, før du bestiller.", ["syd_sol"])]),
    ]),
    ("Hvornår skal du søge?", [
      ("ul", [("Solceller på <strong>alle andre typer bygninger</strong> – fx erhverv og etageboliger – kræver altid byggetilladelse på forhånd.", ["syd_sol"]),
              ("Ved anlæg <strong>på terræn</strong> afgør kommunen, om konstruktionen er væsentlig i forhold til omgivelserne. Du skal derfor altid sende projektmateriale ind.", ["syd_sol"]),
              ("I <strong>landzone</strong> gælder der særlige regler for bebyggelse.", ["syd_sol"])]),
    ]),
    ("Kommunens anbefalinger", [
      ("ul", [("Panelerne bør have <strong>samme hældning som taget</strong> eller være integreret i tagbelægningen og placeres harmonisk i forhold til kviste, tagvinduer og skorstene.", ["syd_sol"]),
              ("Kommunen henstiller til <strong>antirefleksbelægning</strong>, så naboer og trafikanter ikke generes af genskin.", ["syd_sol"]),
              ("Få en rådgiver til at vurdere, om <strong>tagkonstruktionen kan bære</strong> den ekstra vægt.", ["syd_sol"])]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Kræver dit anlæg byggetilladelse, koster sagsbehandlingen 731 kr. pr. time i 2026 (707 kr. i 2025), opkrævet i to rater: ved afgørelsen og når sagen afsluttes. Får du afslag, betaler du samme gebyr som for en tilladelse, dog højst 10.000 kr. Kommunen forventer at overholde KL's servicemål på 40 dage for enfamiliehuse, sommerhuse og sekundær bebyggelse.", ["syd_gebyr"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse i Syddjurs Kommune?", "Ikke på enfamilie-, tofamilie-, række- og sommerhuse, så længe bygningshøjden inkl. anlægget er overholdt, og lokalplan og deklarationer ikke siger andet. På alle andre bygninger kræves altid byggetilladelse, og ved anlæg på terræn afgør kommunen det konkret.", ["syd_sol"]),
    ("Hvad koster en byggetilladelse i Syddjurs Kommune?", "731 kr. pr. time i 2026. Ved afslag opkræves samme gebyr som ved en tilladelse, dog højst 10.000 kr.", ["syd_gebyr"]),
    ("Hvor lang tid tager en byggesag i Syddjurs?", "Kommunen forventer at behandle byggesager inden for KL's servicemål: 40 dage for enfamiliehuse, sommerhuse og sekundær bebyggelse. Sager om lovliggørelse tager længere tid.", ["syd_gebyr"]),
  ],
}
SOL_REG["thisted"] = {
  "kw": "solceller thisted / solceller thisted kommune tilladelse / solceller byggetilladelse thy",
  "evidence": "Thisted Kommunes vejledning om solcelleanlæg (version 2.0, 3/9 2025) og siden 'Byggeri og nedrivning' med byggesagsgebyr 2026 (tjekket 23/11 2026).",
  "intro": "Thisted Kommune har en egen vejledning om solcelleanlæg. Hovedreglen er enkel: ligger panelerne helt plant med taget på et parcelhus, rækkehus eller sommerhus, skal du som udgangspunkt ikke søge. Vinkles de op, står de på terræn, eller er huset fredet eller bevaringsværdigt, ser det anderledes ud. Her er reglerne, og hvad kommunen selv skriver.",
  "sections": [
    ("Hvornår skal du ikke søge?", [
      ("ul", [("Solceller på <strong>enfamiliehuse, dobbelthuse, rækkehuse og sommerhuse</strong> samt garager, carporte og udhuse kræver som udgangspunkt ikke byggetilladelse.", ["thi_sol"]),
              ("Anlægget skal ligge <strong>helt plant med den eksisterende tagflade</strong> og overholde BR18's afstand til skel.", ["thi_sol"]),
              ("Det må ikke stride mod <strong>lokalplan, deklarationer eller andre tinglysninger</strong> – fx et krav om, at taget skal fremstå med rød tegl – og må ikke være til væsentlig gene, fx med genskin.", ["thi_sol"])]),
    ]),
    ("Hvornår skal du søge?", [
      ("ul", [("Anlæg <strong>på terræn</strong> kræver altid byggetilladelse, og i landzone også landzonetilladelse.", ["thi_sol"]),
              ("Solceller på en <strong>fredet eller bevaringsværdig bygning</strong> er ikke omfattet af undtagelsen.", ["thi_sol"]),
              ("På <strong>erhvervs- og landbrugsbygninger</strong> kræver anlægget byggetilladelse, hvis det øger lasten på bygningen med mere end 5 %, eller hvis det ændrer de brandmæssige forhold.", ["thi_sol"])]),
    ]),
    ("Gebyr", [
      ("p", "Kræver dit anlæg byggetilladelse, søges den digitalt via Byg og Miljø. Thisted Kommune opkræver 699 kr. pr. time i 2026 (677 kr. i 2025) for at behandle byggesagen, og der opkræves også gebyr for en forhåndsdialog.", ["thi_byg"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse i Thisted Kommune?", "Ikke på et enfamiliehus, dobbelthus, rækkehus eller sommerhus, hvis panelerne ligger helt plant med tagfladen, skelafstanden er overholdt, og lokalplan og tinglysninger ikke siger andet. Anlæg på terræn kræver altid byggetilladelse.", ["thi_sol"]),
    ("Hvad koster en byggetilladelse i Thisted Kommune?", "699 kr. pr. time i 2026. Gebyret beregnes efter den tid, kommunen bruger på sagen.", ["thi_byg"]),
    ("Hvem kan svare på, om mit anlæg kræver tilladelse i Thisted?", "Team Byg i Thisted Kommune på byggesag@thisted.dk. Vil du have en forhåndsdialog, skal du sende beskrivelse og tegninger med – og være opmærksom på, at kommunen opkræver gebyr for den.", ["thi_byg"]),
  ],
}
FV_PAGE["ebeltoft"] = {
  "kw": "fjernvarme ebeltoft / ebeltoft fjernvarme pris / fjernvarme syddjurs / fjernvarme eller varmepumpe ebeltoft",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Ebeltoft Fjernvarmes prisliste 2026 og nyheder 18/12 2024 og 25/11 2025, Syddjurs Kommunes fjernvarmeside og pressemeddelelse om byrådsmødet 24/6 2026 (tjekket 23/11 2026).",
  "intro": "I Syddjurs Kommune spænder fjernvarmeprisen for et standardhus fra 14.566 kr. i Ebeltoft til over 20.000 kr. i Hornslet. Og der er ingen huse med naturgas – alternativet til fjernvarme er en varmepumpe. Her er status, priserne og regnestykket.",
  "status": [
    ("<strong>Ebeltoft Fjernvarme 2026:</strong> administrationsbidrag 1.325,26 kr. pr. måler, fast bidrag 24,75 kr. pr. m² og forbrugsbidrag 0,5532 kr. pr. kWh (inkl. moms).", ["ef_priser"]),
    ("<strong>Tilslutning i Ebeltoft:</strong> investeringsbidrag 87,50 kr. pr. m² plus stikledning 1.345,13 kr. pr. meter. Huse uden vandbåret anlæg betaler samlet 12.500 kr. inkl. 10 m stik.", ["ef_priser"]),
    ("<strong>Rønde:</strong> byrådet prioriterede 24. juni 2026 en udvidelse af Rønde Fjernvarmeværk; planlægningen går i gang, når der frigøres kapacitet i kommunens planportefølje.", ["syd_energi"]),
    ("<strong>Tilslutningspligt:</strong> gælder kun, hvor kommunen pålagde den før 1. januar 2019.", ["syd_fv"]),
  ],
  "local_take": "Ebeltoft Fjernvarmeværk er nr. 68 af 374 værker i Forsyningstilsynets statistik regnet fra det billigste og ca. 2.400 kr. under landsgennemsnittet for et standardhus, mens Hornslet Fjernvarmeselskab er nr. 291 og ca. 3.300 kr. over. Har du fjernvarme i Ebeltoft, er der sjældent penge i at skifte. Har du elvarme i Ebeltoft, kan tilslutningen til 12.500 kr. være værd at regne på. Bor du uden for fjernvarmeområderne – fx på Mols – er en varmepumpe det oplagte valg, fordi der ikke er noget gasnet.",
  "contact": ("Ebeltoft Fjernvarme", "86 34 26 55 · mail@ebeltoftfjernvarme.dk", "ef_priser"),
  "faq": [
    ("Hvad koster fjernvarme i Ebeltoft?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 14.566 kr. om året inkl. moms hos Ebeltoft Fjernvarmeværk – 910 kr. (6,7 %) mere end i januar 2025. Rønde ligger på 17.072 kr., Ryomgård på 18.619 kr. og Hornslet på 20.287 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
    ("Hvorfor stiger fjernvarmen i Ebeltoft i 2026?", "Ebeltoft Fjernvarme skriver, at værket står over for investeringer for omkring 80 mio. kr. over fem år, fordi en fliskedel på 35-40 år ikke kan overholde de tekniske krav fra 2030, og fordi dele af produktionen skal kunne køre på el. Priserne blev sænket i 2024 og holdt uændrede i 2025.", ["ef_2026"]),
    ("Hvad koster det at få fjernvarme i Ebeltoft?", "Tilslutningsbidraget består af et investeringsbidrag på 87,50 kr. pr. m² (BBR-areal) og et stikledningsbidrag på 1.345,13 kr. pr. meter fra skel. Ejendomme uden vandbåret anlæg betaler samlet 12.500 kr. inkl. 10 m stikledning. Alle priser er inkl. moms.", ["ef_priser"]),
  ],
}
FV_PAGE["thisted"] = {
  "kw": "fjernvarme thisted / thisted varmeforsyning pris / fjernvarme thy / fjernvarme eller varmepumpe thisted",
  "evidence": "Forsyningstilsynets prisstatistik januar 2026, Thisted Varmeforsynings varsling af priser 2026 og produktionsside, Thisted Kommunes side om miljøvenlig varmeforsyning, KunThy 13/10 2026 og Dagbladet Thisted 20/11 2026 (tjekket 23/11 2026).",
  "intro": "Fjernvarmen i Thisted blev 27,4 % dyrere for et standardhus fra januar 2025 til januar 2026, men ligger stadig under landsgennemsnittet. I resten af Thy spænder priserne fra 13.270 kr. i Hanstholm til over 20.000 kr. i Vorupør og Vesløs. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Thisted Varmeforsyning 2026:</strong> forbrugspris 656,25 kr. pr. MWh (tidligere 570 kr.), abonnement 750 kr. om året og effektbidrag 20 kr. pr. m² om året – ca. 96 kr. mere om måneden for et standardhus på 125 m².", ["tvf_2026"]),
    ("<strong>Midtthy:</strong> fjernvarmeprojektet for Vilsund, Sundby, Koldby, Hørdum og Hundborg fra Snedsted er trukket tilbage på grund af manglende interesse.", ["kun_snedsted"]),
    ("<strong>Vestervig:</strong> økonomiudvalget anbefaler en lokalplan for varmepumper, energioptagere og en ekstra akkumuleringstank; kommunalbestyrelsen beslutter 24. november 2026.", ["dbt_vest"]),
    ("<strong>Varmeplan:</strong> udrulningen af fjernvarme til nye områder er beskrevet i Thisted Kommunes Varmeplan 2022. Spørgsmål om tilslutning skal stilles til det nærmeste værk.", ["thi_varme"]),
  ],
  "local_take": "Thisted Varmeforsyning er nr. 94 af 374 værker i Forsyningstilsynets statistik regnet fra det billigste og ca. 1.700 kr. under landsgennemsnittet for et standardhus, og Hanstholm Varmeværk er nr. 36. Snedsted (nr. 271), Bedsted (nr. 277) og Vorupør (nr. 297) ligger derimod 2.700-3.700 kr. over. Har du fjernvarme i Thisted eller Hanstholm, er der sjældent penge i at skifte. Bor du i en af landsbyerne i Midtthy, hvor fjernvarmen ikke kommer, er en luft til vand-varmepumpe det oplagte alternativ til olie- og gasfyret.",
  "contact": ("Thisted Varmeforsyning", "97 92 66 66 · post@t-vf.dk", "tvf_2026"),
  "faq": [
    ("Hvad koster fjernvarme i Thisted?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus 15.228 kr. om året inkl. moms hos Thisted Varmeforsyning – 3.278 kr. (27,4 %) mere end i januar 2025. Hanstholm ligger på 13.270 kr., Vestervig på 15.129 kr., Hurup på 16.950 kr. og Snedsted på 19.706 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
    ("Hvorfor steg fjernvarmen i Thisted i 2026?", "Thisted Varmeforsyning skriver, at stigningen skyldes øgede brændsels- og CO₂-relaterede omkostninger. Stigningen er lagt på forbrugsprisen, der gik fra 570 til 656,25 kr. pr. MWh, mens abonnement og effektbidrag er uændrede.", ["tvf_2026"]),
    ("Hvor kommer fjernvarmen i Thisted fra?", "Fra Kraftvarmeværk Thisted, der brænder ca. 50.000 tons affald om året og laver ca. 130.000 MWh varme, samt fra Thisted Varmeforsynings geotermianlæg og halmvarmeanlæg.", ["tvf_prod"]),
  ],
}

# keyword-backlog 23/11 2026: 'fjernvarme haderslev' (GSC 10 visninger, pos. 83,1) -> Haderslev Fjernvarmes takster 2026/2027 + prisudvikling fra Forsyningstilsynet på FV-siden
_hfp = FV_PAGE["haderslev"]
_hfp["kw"] = "fjernvarme haderslev / haderslev fjernvarme pris / fjernvarme haderslev 2027 / haderslev fjernvarme udvidelse / varmepumpe haderslev"
_hfp["evidence"] = _hfp["evidence"] + " Haderslev Fjernvarmes prisside med priser pr. 1/1 2026 og 1/1 2027 og Forsyningstilsynets prisudvikling (tjekket 23/11 2026)."
_hfp["intro"] = "Fjernvarme i Haderslev: Haderslev Fjernvarme er blandt de billigere værker i landet og er blevet billigere siden 2025, mens Vojens og Gram ligger over landsgennemsnittet. " + _hfp["intro"]
_hfp["status"] = [("<strong>Haderslev Fjernvarmes priser:</strong> 665,75 kr. pr. MWh i 2026 og 680,00 kr. fra 1. januar 2027. Effektbetalingen på 16,50 kr. pr. m² BBR (op til 650 m²) og administrations-/målerbidraget på 992,50 kr. om året er uændrede (inkl. moms).", ["hfv_priser"])] + _hfp["status"]
_hfp["faq"] = [("Hvad koster fjernvarme i Haderslev?", "Ifølge Forsyningstilsynets statistik pr. 31. januar 2026 koster et standardhus på 130 m² med 18,1 MWh 15.187 kr. om året inkl. moms hos Haderslev Fjernvarme – 905 kr. (5,6 %) mindre end i januar 2025 og 16,8 % mindre end i januar 2023. Vojens Fjernvarme ligger på 19.063 kr. og Gram Fjernvarme på 21.010 kr. Landsgennemsnittet er 16.953 kr.", ["ft_pris"]),
              ("Bliver fjernvarmen i Haderslev dyrere i 2027?", "Lidt. Haderslev Fjernvarme hæver prisen pr. MWh fra 665,75 kr. til 680,00 kr. inkl. moms 1. januar 2027, mens effektbetaling og målerbidrag er uændrede. For Forsyningstilsynets standardhus med 18,1 MWh svarer det efter vores udregning til ca. 258 kr. mere om året.", ["hfv_priser", "ft_pris"])] + _hfp["faq"][1:]
# ---------- dry-run 25. nov. 2026: Frederiksberg ----------
FV_PRICES["frederiksberg"] = [("Frederiksberg Fjernvarme A/S (jan. 2026)", "2000", "16.600", "728")]
SOL_REG["frederiksberg"] = {
  "kw": "solceller frederiksberg / byggetilladelse solceller frederiksberg kommune / frederiksberg solceller regler",
  "evidence": "Frederiksberg Kommunes sider 'Miljø og energi', 'Sagsbehandlingstid og gebyr' og 'Fredede og bevaringsværdige bygninger' samt Bæredygtig Frederiksberg (tjekket 25/11 2026).",
  "intro": "På Frederiksberg kræver opsætning af solceller altid byggetilladelse. Kommunen lægger vægt på arkitektur og bevaringsværdi og vurderer hver enkelt ansøgning konkret. Her er de præcise bilagskrav, sagsbehandlingstid og gebyr for 2026.",
  "sections": [
    ("Byggetilladelse er altid et krav", [
      ("p", "Du skal søge byggetilladelse i Frederiksberg Kommune, før du etablerer et solcelleanlæg. Når kommunen behandler ansøgningen, ser den på både planmæssige forhold og byggeloven, herunder bevaringsværdi og byggeret. Nogle sager skal i naboorientering eller partshøring, og enkelte forelægges By- og Miljøudvalget.", ["frb_sol"]),
    ]),
    ("Det skal du vedlægge ansøgningen", [
      ("ul", [("<strong>Fuldmagt</strong>, hvis du ikke selv står som ejer af ejendommen.", ["frb_sol"]),
              ("<strong>Beskrivelse af arbejderne</strong>, bl.a. om solcellerne sættes op sammen med tagudskiftning eller facaderenovering.", ["frb_sol"]),
              ("<strong>Situationsplan</strong> samt målfast <strong>tagplan og snittegning</strong> af både de eksisterende forhold og den ønskede placering.", ["frb_sol"]),
              ("Kommunen kan desuden bede om statiske ingeniørberegninger, dokumentation mod refleksioner eller en brandmæssig redegørelse.", ["frb_sol"])]),
    ]),
    ("Arkitektur og bevaringsværdi", [
      ("p", "Solcelleanlæg skal integreres nænsomt i bygningens arkitektur. På skrå tage skal anlægget som eksempel nedfældes i tagfladen, og paneler oven på taget skal følge tagets kanter med afskårne plader. På bevaringsværdige ejendomme peger kommunen på placering mod gård- eller havesiden, hvor den synlige tagflade mod gaden ikke brydes.", ["frb_sol", "frb_bev"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Sagsbehandlingstiden er cirka 7 uger fra al nødvendig dokumentation er modtaget – og helt ned til 2 uger i enkle sager. Byggesagsgebyret beregnes efter medgået tid til 1.411 kr. pr. time (for ansøgninger modtaget efter 1. januar 2024) og opkræves i to rater: ved byggetilladelsen og ved ibrugtagningstilladelsen. Gebyret opkræves også ved afslag eller hvis ansøgningen trækkes tilbage.", ["frb_gebyr"]),
    ]),
  ],
  "faq": [
    ("Skal man søge byggetilladelse til solceller på Frederiksberg?", "Ja. Frederiksberg Kommune kræver byggetilladelse til alle solcelleanlæg og vurderer både planforhold, byggelov, arkitektur og bevaringsværdi i den konkrete sag.", ["frb_sol"]),
    ("Hvad koster sagsbehandlingen hos Frederiksberg Kommune?", "1.411 kr. pr. time i 2026 (sats gældende for ansøgninger efter 1. januar 2024), opkrævet i to rater. Gebyret gælder også ved afslag eller tilbagetrukket ansøgning.", ["frb_gebyr"]),
    ("Hvilke tegninger kræver kommunen til solceller?", "Situationsplan samt målfast tagplan og snittegning for både eksisterende forhold og den ønskede placering, sammen med en beskrivelse af arbejderne og eventuel fuldmagt.", ["frb_sol"]),
  ],
}
FV_PAGE["frederiksberg"] = {
  "kw": "fjernvarme frederiksberg / frederiksberg forsyning priser 2026 / varmepumpe frederiksberg",
  "evidence": "Frederiksberg Forsynings prisliste 2026, nyhed om 2026-priser (29/12 2025), side om fjernvarme og miljødeklarationer samt Forsyningstilsynets prisstatistik (tjekket 25/11 2026).",
  "intro": "97,6 % af de beboede parcel- og rækkehuse på Frederiksberg har fjernvarme fra Frederiksberg Forsyning, og Danmarks Statistik registrerer ingen huse med naturgas. Samtidig faldt den vægtede varmepris 2,5 % i 2026. Her er priserne, tallene og sammenligningen med en varmepumpe.",
  "status": [
    ("<strong>Lavere MWh-pris i 2026:</strong> den vægtede årsgennemsnitspris faldt fra 640,01 kr. til 624,26 kr. pr. MWh inkl. moms (499,41 kr. ekskl. moms).", ["frb_fv_2026", "frb_fv_priser"]),
    ("<strong>Månedlige priser:</strong> varmeprisen varierer efter årstiden fra 454,14 kr. pr. MWh i august til 728,64 kr. pr. MWh i januar inkl. moms.", ["frb_fv_priser"]),
    ("<strong>Fast belastningsbetaling:</strong> 26,25 kr. pr. m² etageareal om året inkl. moms (21,00 kr. ekskl. moms), plus 5,31 kr. pr. MWh pr. grad ved dårlig afkøling over 50 °C retur.", ["frb_fv_priser"]),
    ("<strong>Nyt stik:</strong> tilslutningsafgiften for det første fjernvarmestik er 8.500 kr. inkl. moms plus 2,69 kr. pr. m² for de første 10 meter dobbeltrør.", ["frb_fv_priser"]),
  ],
  "local_take": "Frederiksberg Forsyning ligger under landsgennemsnittet i Forsyningstilsynets statistik for januar 2026 (16.600 kr. for et 130 m² standardhus med 18,1 MWh, mod 16.953 kr. i vægtet landsgennemsnit), og i forsyningens eget eksempel for et nyere 125 m² hus med 13,4 MWh er årsprisen 11.646 kr. inkl. moms i 2026. Har du allerede fjernvarme på Frederiksberg, kan det næsten aldrig betale sig at skifte til varmepumpe.",
  "contact": ("Frederiksberg Forsyning, kundeservice", "38 18 50 00 · ff@frb-forsyning.dk", "frb_fv_kontakt"),
  "faq": [
    ("Hvad koster fjernvarme på Frederiksberg i 2026?", "Den vægtede årspris er 624,26 kr. pr. MWh inkl. moms plus 26,25 kr. pr. m² etageareal om året. For en 125 m² villa med 13,4 MWh svarer det i forsyningens priseksempel til 11.646 kr. om året inkl. moms.", ["frb_fv_priser", "frb_fv_2026"]),
    ("Hvorfor skifter fjernvarmeprisen fra måned til måned på Frederiksberg?", "Frederiksberg Forsyning afregner efter månedens faktiske produktionsomkostninger, fordi varmen er dyrere at producere om vinteren (728,64 kr./MWh i januar) end om sommeren (454,14 kr./MWh i august).", ["frb_fv_priser"]),
    ("Hvor kommer fjernvarmen på Frederiksberg fra?", "Frederiksberg Forsyning køber varmen gennem CTR fra hovedstadsområdets kraftvarmeværker og affaldsforbrændingsanlæg. Mindst 85 % af varmen produceres på fossilfrie brændsler som træpiller, halmpiller, affald og geotermi.", ["frb_fv_varme", "frb_fv_miljoe"]),
  ],
}

# ---------- daglig by-rutine 25. nov. 2026: Gentofte ----------
FV_PRICES["gentofte"] = [("Gentofte Fjernvarme (aug. 2026)", "2920", "17.609", "334")]
SOL_REG["gentofte"] = {
  "kw": "solceller gentofte / byggetilladelse solceller gentofte kommune / bevaringsværdig gentofte",
  "evidence": "Gentofte Kommunes sider om byggetilladelse, bevaringsværdige bygninger, byggesagsgebyr og energiguiden (tjekket 25/11 2026).",
  "intro": "I Gentofte Kommune slipper du normalt for byggetilladelse til solceller på et almindeligt parcelhus – men over otte ud af ti huse er fra før 1960, og mange ligger i bevarende lokalplaner. Her er hvornår du skal søge, hvad sagsbehandlingen koster, og hvor lang ventetiden er.",
  "sections": [
    ("Almindeligt hus kontra bevaringsværdig ejendom", [
      ("ul", [
        ("<strong>Almindeligt hus:</strong> kræver som udgangspunkt ikke byggetilladelse, hvis opsætningen ikke medfører andre tilladelseskrævende ændringer og overholder lokalplanens bestemmelser.", ["gen_sol_byg"]),
        ("<strong>Bevaringsværdig bygning:</strong> alle udvendige ændringer – herunder solceller på tag eller facade – kræver tilladelse. Ansøgningen sendes som <em>Planmæssig forespørgsel</em> i Byg- og Miljøportalen.", ["gen_sol_byg", "gen_bev"]),
        ("<strong>Arkitektur og tilpasning:</strong> i ejendomme med bevaringsværdi kan sagen kræve dispensation og politisk forelæggelse, og kommunens energiguide peger på integrerede løsninger eller placering væk fra gadefacade.", ["gen_energi_pdf", "gen_bev"]),
      ]),
    ]),
    ("Gebyr, formøde og ventetid", [
      ("p", "Plan og Byg afregner byggesager efter tidsforbrug til 888 kr. pr. time inkl. moms (ren plansagsbehandling er uden gebyr). Både det første 30-minutters vejledningsmøde og et sagsforberedende møde er gratis. Forvent omkring 2 måneders ventetid, fra ansøgningen er fuldt oplyst via Byg- og Miljøportalen, til en sagsbehandler tager sagen.", ["gen_kontakt_byg", "gen_ansoeg"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse i Gentofte Kommune?", "Ikke på et almindeligt hus, så længe lokalplanen er overholdt og der ikke laves andre tilladelseskrævende ændringer. På bevaringsværdige ejendomme skal du altid søge tilladelse som en planmæssig forespørgsel.", ["gen_sol_byg", "gen_bev"]),
    ("Hvad koster byggesagsbehandling i Gentofte?", "Timeprisen er 888 kr. inkl. moms for byggesager, mens plansager er gebyrfrie. Første 30-minutters vejledningsmøde er gratis.", ["gen_kontakt_byg"]),
    ("Hvor lang er sagsbehandlingstiden i Gentofte?", "Plan og Byg oplyser ca. 2 måneders ventetid fra fuldt oplyst sag til tildeling til sagsbehandler, samt op til 20 arbejdsdage på skriftlige forespørgsler.", ["gen_kontakt_byg"]),
  ],
}
FV_PAGE["gentofte"] = {
  "kw": "fjernvarme gentofte / gentofte fjernvarme priser 2026 / varmepumpe gentofte",
  "evidence": "Gentofte Fjernvarmes takstblad 2026, tilslutningsbidrag 2026, miljødeklaration 2024, Gentofte Kommunes forsyningsside (22/6 2026) og Forsyningstilsynet aug. 2026 (tjekket 25/11 2026).",
  "intro": "64,4 % af parcel- og rækkehusene i Gentofte Kommune har fjernvarme, men 3.430 huse fyrer fortsat med naturgas – og den 22. juni 2026 besluttede kommunen at droppe fjernvarmeudbygningen i otte delområder. Her er priserne i 2026 og vurderingen mod varmepumpe.",
  "status": [
    ("<strong>Takster i 2026 (inkl. moms):</strong> variabelt bidrag 334,36 kr./MWh, fast bidrag 575,39 kr./MWh og administrationsbidrag 1.143,01 kr./år – 2,2 % lavere end i 2025 for et standardhus.", ["gen_fv_takst", "gen_fv_2026"]),
    ("<strong>Årsudgift i 2026:</strong> 13.330 kr. inkl. moms for et nyere 125 m² standardhus (13,4 MWh) i forsyningens eget regnestykke, og 17.609 kr. i Forsyningstilsynets 130 m² standard (18,1 MWh).", ["gen_fv_2026", "ft_pris_aug26"]),
    ("<strong>Otte udbygningsområder stoppet:</strong> 22. juni 2026 godkendte kommunalbestyrelsen aflysning af fjernvarme i områderne 4.6, 4.7, 4.8 og 5.4–5.8 til fordel for luft til vand-varmepumper.", ["gen_forsyning", "gen_niras"]),
    ("<strong>Tilslutning og returtemperatur:</strong> nyt standardstik op til 80 kW koster 90.000 kr. inkl. moms i eksisterende net (0 kr. i kampagneområder). Incitamentstaksten afregner 5,00 kr./MWh pr. °C over/under 42 °C retur.", ["gen_fv_takst", "gen_fv_tilslut"]),
  ],
  "local_take": "Har huset allerede fjernvarme fra Gentofte Gladsaxe Fjernvarme, ligger årsprisen tæt på landsgennemsnittet i Forsyningstilsynets statistik for august 2026 (17.609 kr. mod 16.960 kr.), og udskiftning til varmepumpe betaler sig sjældent. For de 3.430 gashuse – især i de otte aflyste udbygningsområder – er en luft til vand-varmepumpe derimod den løsning, kommunen selv peger på.",
  "contact": ("Gentofte Gladsaxe Fjernvarme, kundeservice", "70 20 58 50 · info@ggfjernvarme.dk", "gen_fv_kontakt"),
  "faq": [
    ("Hvad koster fjernvarme i Gentofte i 2026?", "Variabelt bidrag er 334,36 kr./MWh, fast bidrag 575,39 kr./MWh og administrationsbidrag 1.143,01 kr./år inkl. moms. Det giver 13.330 kr./år for et 125 m² standardhus (13,4 MWh) og 17.609 kr./år i Forsyningstilsynets 130 m²-statistik.", ["gen_fv_takst", "gen_fv_2026", "ft_pris_aug26"]),
    ("Hvorfor blev fjernvarme aflyst i otte områder i Gentofte?", "NIRAS' samfundsøkonomiske analyse fra marts 2026 viste ca. 277 mio. kr. (19 %) lavere omkostninger over 20 år ved individuelle luft til vand-varmepumper end ved ny fjernvarmeudbygning i de otte ikke-igangsatte delområder.", ["gen_niras", "gen_forsyning"]),
    ("Hvor kommer fjernvarmen i Gentofte fra?", "Gentofte Fjernvarme køber varmen gennem CTR. Ifølge miljødeklarationen for 2024 var 94 % af brændslerne fossilfrie – primært træpiller (37,2 %), flis (30,3 %) og bioaffald (23,0 %) samt halm og biogas.", ["gen_fv_miljoe"]),
  ],
}
# ---------- daglig by-rutine 26. nov. 2026: Hvidovre og Hørsholm ----------
# Forsyningstilsynet, prisstatistik januar 2026 (standardhus 130 m², 18,1 MWh): FD Hvidovre og Avedøre Fjernvarme (Hvidovre Fjernvarmeselskab er fordelingsselskab uden slutbrugere, udeladt); Norfors (priseftervisning 2024).
FV_PRICES["hvidovre"] = [("FD Hvidovre Fjernvarme", "2650", "19.513", "477"), ("Avedøre Fjernvarme", "2650", "19.874", "470")]
SOL_REG["hvidovre"] = {
  "kw": "solceller hvidovre / byggetilladelse solceller hvidovre kommune / lokalplan solceller hvidovre",
  "evidence": "Hvidovre Kommunes sider om solceller og solfangere, byggetilladelse (gebyr og sagsbehandlingstid), lokalplaner og bevaringsværdige bygninger samt kommunens pressemeddelelse om byggesagstider (tjekket 26/11 2026).",
  "intro": "I Hvidovre Kommune kan solceller i de fleste tilfælde sættes op uden tilladelse – men næsten alle ejendomme er omfattet af en lokalplan eller byplanvedtægt, og bevaringsværdige huse har egne regler. Her er hvad du skal tjekke, hvad en byggesag koster, og hvor lang tid den tager.",
  "sections": [
    ("Hovedregel: ingen tilladelse, men tjek planforholdene", [
      ("ul", [
        ("<strong>Hovedreglen:</strong> solceller og solfangere kan i de fleste tilfælde opsættes uden tilladelse fra kommunen, fordi etableringen hverken udvider etagearealet eller medfører en væsentlig anvendelsesændring.", ["hvi_sol"]),
        ("<strong>Lokalplan og byplanvedtægt:</strong> næsten alle ejendomme i kommunen er omfattet af en af de to, og de kan regulere solceller. Du kan slå din adresse op i kommunens kort over gældende planer.", ["hvi_lokalplan", "hvi_bygg"]),
        ("<strong>Bevaringsværdige bygninger:</strong> en bygning er bevaringsværdig, når den er optaget i kommuneplanen eller omfattet af nedrivningsforbud i en lokalplan eller byplanvedtægt – og indtil udpegningen er sket, når den har SAVE-karakter 1–4.", ["hvi_bev"]),
      ]),
    ]),
    ("Højde, afstand og BBR", [
      ("p", "Et solcelleanlæg bliver en del af bygningen, så huset skal også efter opsætningen leve op til højde- og afstandskravene i bygningsreglementets kapitel 8. Kommunen anbefaler, at du bagefter opdaterer BBR (bbrbolig@hvidovre.dk) og spørger dit forsikringsselskab, hvilke registreringer det kræver.", ["hvi_sol"]),
    ]),
    ("Hvis du skal søge: gebyr og sagsbehandlingstid", [
      ("p", "Byggetilladelse søges via Byg og Miljø. Gebyret er 1.163 kr. pr. sag for ansøgninger indsendt i 2026; kommunen arbejder efter enkeltsagsprincippet, så nybyggeri, lovliggørelse og nedrivning hver får et gebyr. Den gennemsnitlige sagsbehandlingstid er 2–3 måneder fra sagen er fuldt oplyst. Dispensation forlænger den, og politisk forelæggelse i By- og Planudvalget kan lægge op til to måneder oveni.", ["hvi_bygg"]),
    ]),
    ("Hvidovres byggesagstider i tal", [
      ("p", "I en opgørelse fra KL og DI Byggeri, som kommunen omtaler i en pressemeddelelse 19. marts 2026, lå Hvidovre som nr. 16 af 98 kommuner. I 2025 tog enfamiliehuse i gennemsnit 20 dage og simple konstruktioner 23 dage mod et servicemål på 40 dage.", ["hvi_tid"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse i Hvidovre Kommune?", "I de fleste tilfælde ikke. Men du skal tjekke, om din adresse har en lokalplan eller byplanvedtægt med regler for solceller, og om huset er bevaringsværdigt; begge dele kan kræve dispensation eller særlig godkendelse.", ["hvi_sol", "hvi_lokalplan", "hvi_bev"]),
    ("Hvad koster en byggesag i Hvidovre?", "1.163 kr. pr. sag i 2026 – et fast gebyr, ikke en timepris. Flere sagstyper på samme grund giver flere gebyrer.", ["hvi_bygg"]),
    ("Hvordan kommer jeg i kontakt med byggesagsteamet?", "Via telefonvagten på 36 39 35 70, som svarer uden ventetid på en sagsbehandler: mandag 9.30–11.30 og 13.00–14.30, tirsdag 9.30–11.30 og 12.30–14.30, torsdag 12.30–15.00 og fredag 9.30–11.30. Onsdag er der lukket.", ["hvi_bygg"]),
  ],
}
FV_PAGE["hvidovre"] = {
  "kw": "fjernvarme hvidovre / hvidovre fjernvarme priser 2026 / varmepumpe hvidovre",
  "evidence": "Takstblade 2026 fra FD Hvidovre og Avedøre Fjernvarme, Hvidovre Fjernvarmes forside og selskabssider, Hvidovre Kommunes sider om varmeplan og grøn opvarmning samt Forsyningstilsynets prisstatistik jan. 2026 (tjekket 26/11 2026).",
  "intro": "37 % af de beboede parcel- og rækkehuse i Hvidovre Kommune har fjernvarme, mens 46 % stadig fyrer med naturgas. Fjernvarmen leveres af to andelsselskaber, FD Hvidovre og Avedøre Fjernvarme, og kommunen anbefaler grøn fjernvarme frem for individuelle varmepumper i den tætte bebyggelse. Her er priserne i 2026 og sammenligningen med en varmepumpe.",
  "status": [
    ("<strong>FD Hvidovre 2026 (inkl. moms):</strong> fast afgift 566,91 kr./MWh, variabel afgift 477,87 kr./MWh og abonnement 750 kr./år for et årsforbrug op til 42 MWh. Fastafgiften reduceres med 0–2 % efter normalårsforbrug.", ["hvi_fdh"]),
    ("<strong>Avedøre Fjernvarme 2026 (inkl. moms):</strong> fast afgift 602,78 kr./MWh, variabel afgift 470,78 kr./MWh og abonnement 600 kr./år op til 42 MWh. Takstbladets vejledende sum af fast og variabel afgift er 1.073,55 kr./MWh før reduktion.", ["hvi_ave"]),
    ("<strong>Afkøling hos FD Hvidovre:</strong> mellem 25 og 35 °C er der hverken gevinst eller afgift i den variable afgift; bedre end 35 °C giver ½ % gevinst pr. grad (højst 10 %), og under 25 °C er afgiften 1 % pr. grad (højst 10 %).", ["hvi_fdh"]),
    ("<strong>Udbygning og pris i 2027:</strong> Hvidovre Fjernvarme nævner udbygningsområderne Nymarken og Mågeparken, Strandmark Nord og Avedøre Landsby, og FD Hvidovre melder på forsiden, at fjernvarmeprisen fastholdes i 2027.", ["hvi_fv"]),
  ],
  "local_take": "Både FD Hvidovre (19.513 kr.) og Avedøre Fjernvarme (19.874 kr.) ligger over landsgennemsnittet på 16.953 kr. i Forsyningstilsynets statistik for januar 2026 (standardhus på 130 m² med 18,1 MWh). Har du allerede fjernvarme, skal du regne grundigt efter, før en varmepumpe kan betale sig. Har du naturgas, peger kommunen på fjernvarme – men kun hvis dit område bliver udbygget.",
  "contact": ("Hvidovre Fjernvarme, kundeservice", "36 38 38 00", "hvi_fv"),
  "faq": [
    ("Hvad koster fjernvarme i Hvidovre i 2026?", "Det afhænger af selskabet. Hos FD Hvidovre er den variable afgift 477,87 kr./MWh og fastafgiften 566,91 kr./MWh inkl. moms plus abonnement; hos Avedøre Fjernvarme er satserne 470,78 og 602,78 kr./MWh. For et standardhus på 130 m² (18,1 MWh) viser Forsyningstilsynets januarstatistik 19.513 kr. om året hos FD Hvidovre og 19.874 kr. hos Avedøre Fjernvarme.", ["hvi_fdh", "hvi_ave", "ft_pris"]),
    ("Hvilket fjernvarmeselskab har jeg i Hvidovre?", "Hvidovre Fjernvarme dækker tre selskaber: FD Hvidovre og Avedøre Fjernvarme forsyner forbrugerne, mens Hvidovre Fjernvarmeselskab (HFS) tilslutter nye forbrugere og udbygger nettet og selv ikke har slutbrugere. Dit selskab fremgår af varmeregningen.", ["hvi_hfs", "hvi_ave_om", "hvi_fv"]),
    ("Bliver fjernvarmen dyrere i 2027 i Hvidovre?", "FD Hvidovre skriver på forsiden af Hvidovre Fjernvarmes site, at prisen fastholdes i 2027. Vi har endnu ikke fundet et takstblad for 2027 hos hverken FD Hvidovre eller Avedøre Fjernvarme; de nyeste takstblade gælder fra 1. januar 2026.", ["hvi_fv", "hvi_fdh", "hvi_ave"]),
  ],
}
FV_PRICES["hoersholm"] = [("I/S Norfors - Norfors Fjernvarme", "2970", "25.084", "937")]
SOL_REG["hoersholm"] = {
  "kw": "solceller hørsholm / byggetilladelse solceller hørsholm kommune / bevaringsværdig hørsholm",
  "evidence": "Hørsholm Kommunes sider om solceller og varmepumper, byggesagsgebyr, sagsbehandlingstider, dispensationer og bevaringsværdige bygninger (tjekket 26/11 2026).",
  "intro": "I Hørsholm Kommune kræver solceller som udgangspunkt ikke byggetilladelse – men byggeretten skal være overholdt, lokalplanen kan stille krav til udseendet, og bevaringsværdige huse har egne regler. Her er hvad du skal tjekke, hvad en sag koster, og hvor lang tid den tager i øjeblikket.",
  "sections": [
    ("Tre betingelser for at undgå byggetilladelse", [
      ("ul", [
        ("<strong>Byggeretten er overholdt</strong> (bygningsreglementets kapitel 8). Du kan fx ikke sætte solceller på en garage inden for 2,5 m fra skel, hvis garagen allerede er de tilladte 2,5 m høj; så skal kommunen lave en helhedsvurdering, og du skal søge tilladelse.", ["hsm_sol"]),
        ("<strong>Brandsikre løsninger:</strong> anlægget skal udføres efter de præ-accepterede løsninger i bilag 1a til bygningsreglementets vejledning om brand.", ["hsm_sol"]),
        ("<strong>Tekniske regler:</strong> anlægget skal udføres efter bygningsreglementets tekniske kapitler, byggeforskrifter og anden relevant lovgivning.", ["hsm_sol"]),
      ]),
    ]),
    ("Lokalplan og bevaringsværdige huse", [
      ("p", "Lokalplan, byplanvedtægt eller servitutter kan regulere solcellers fremtoning, fx at anlægget skal være integreret i tagfladen med en glansgrad på højst 30. Bygninger udpeget som bevaringsværdige i Temalokalplan 143 eller en anden lokalplan er underlagt regler for istandsættelse og ændringer, og kommunen skal godkende ændringer af husets ydre. Ansøgning om dispensation sendes som en separat ansøgning til bom-post@horsholm.dk.", ["hsm_sol", "hsm_bev"]),
      ("p", "Bevaringsværdi er registreret med SAVE-værdi 1–3 i Kommuneatlasset fra 2000 og en bygningsregistrering fra 2008–2010, men juridisk er en bygning først bevaringsværdig, når den er udpeget i en lokalplan eller kommuneplanen. Kommunens GIS-kort viser lagene for Temalokalplan 143, SAVE-registreringer og kommuneplanens udpegninger.", ["hsm_bev"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Byggesagsgebyret er 920 kr. pr. time i 2026, beregnet efter faktisk tidsforbrug med mindste enhed på ét minut. Kræver sagen færdigmelding eller ibrugtagningstilladelse, opkræves gebyret i to rater. Ansøgning sker via Byg og Miljø.", ["hsm_gebyr"]),
      ("p", "Kommunen har i øjeblikket forlængede sagsbehandlingstider: i gennemsnit 4–5 måneder fra ansøgningen er indsendt til tilladelse er givet. Byudviklingsudvalget har besluttet, at byggesager om enfamiliehuse i overensstemmelse med plangrundlaget og byggeretten har fast track og forventes at tage 2–3 måneder. Det vejledende servicemål for en byggetilladelse til et enfamiliehus er 9 uger fra sagen er fuldt oplyst.", ["hsm_tid"]),
    ]),
    ("Dispensation og helhedsvurdering", [
      ("p", "Kan byggeretten ikke overholdes, er der ikke tale om en dispensation, men om en helhedsvurdering efter faste kriterier, som i udgangspunktet indebærer forudgående partshøring af berørte naboer. Kommunens servicemål for dispensation og helhedsvurdering er 20 uger.", ["hsm_disp", "hsm_tid"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller byggetilladelse i Hørsholm?", "Som udgangspunkt ikke, hvis byggeretten er overholdt, og anlægget følger de præ-accepterede brandløsninger og bygningsreglementets tekniske regler. På bevaringsværdige huse og i områder med lokalplanbestemmelser om solceller bør du afklare reglerne med kommunen først.", ["hsm_sol", "hsm_bev"]),
    ("Hvor lang er sagsbehandlingstiden i Hørsholm?", "I gennemsnit 4–5 måneder fra ansøgningen er indsendt, og 2–3 måneder for enfamiliehuse, der følger plangrundlaget og byggeretten (fast track). Servicemålet fra fuldt oplyst sag er 9 uger for et enfamiliehus.", ["hsm_tid"]),
    ("Hvordan kontakter jeg byggesagen i Hørsholm?", "Ring til byggesagsvagten på 48 49 00 24 (mandag, tirsdag, torsdag og fredag 9–12.30, torsdag også 15–17), eller skriv til Team Plan og Byg på bom-post@horsholm.dk.", ["hsm_kontakt", "hsm_bev"]),
  ],
}
FV_PAGE["hoersholm"] = {
  "kw": "fjernvarme hørsholm / norfors fjernvarme hørsholm / varmepumpe hørsholm",
  "evidence": "Norfors' takstblad 2026 og fjernvarmeside, Hørsholm Kommunes side om varmeforsyning og Forsyningstilsynets prisstatistik jan. 2026 (tjekket 26/11 2026).",
  "intro": "24 % af de beboede parcel- og rækkehuse i Hørsholm Kommune har fjernvarme fra Norfors, og 54 % har stadig naturgas. Norfors ligger 8.131 kr. over landsgennemsnittet i Forsyningstilsynets statistik, og nye fjernvarmeområder i kommunen er ikke længere på vej. Her er priserne i 2026 og vurderingen mod varmepumpe.",
  "status": [
    ("<strong>Norfors' takster 2026 (inkl. moms):</strong> variabel energiafgift 937,58 kr./MWh, fast målerafgift 1.269,35 kr./år og fast arealafgift 52,66 kr. pr. m² op til 800 m² (42,12 kr. ekskl. moms); større arealer har lavere satser pr. interval.", ["nf_takst26"]),
    ("<strong>Incitamentstarif:</strong> 3 % af energiafgiften (28,13 kr. pr. MWh pr. °C inkl. moms) opkræves, når returtemperaturen overstiger kravet. I Norfors' regneeksempel er kravet højst 45 °C retur ved 95 °C fremløb.", ["nf_takst26"]),
    ("<strong>Tilslutning:</strong> Norfors' tilslutningsafgift består af grundafgift, arealafgift og stikledning efter aktuelle omkostninger. Prisen varierer med boligens størrelse og afstanden fra vejen til husmuren.", ["hsm_nf"]),
    ("<strong>Nye områder trukket tilbage:</strong> Norfors har trukket projektforslaget om fjernvarme i nye områder af Hørsholm tilbage, fordi værket, der leverer varmen, har en usikker fremtid.", ["hsm_varme"]),
  ],
  "local_take": "Norfors ligger 8.131 kr. over landsgennemsnittet i Forsyningstilsynets statistik for januar 2026 (25.084 kr. mod 16.953 kr. for et standardhus på 130 m² med 18,1 MWh). For de mange huse uden adgang til fjernvarme er en varmepumpe den vej, kommunen peger på, og har du fjernvarme, er det værd at spørge Norfors, hvad dit hus præcist betaler, før du overvejer at skifte.",
  "contact": ("Norfors, kundeservice", "45 16 05 00 · norfors@norfors.dk", "hsm_nf"),
  "faq": [
    ("Hvad koster fjernvarme hos Norfors i Hørsholm?", "Norfors opkræver 937,58 kr. pr. MWh inkl. moms i 2026 plus en fast målerafgift på 1.269,35 kr. og en arealafgift på 52,66 kr. pr. m² (op til 800 m²). Forsyningstilsynets statistik for januar 2026 viser 25.084 kr. om året for et standardhus på 130 m² med 18,1 MWh.", ["nf_takst26", "ft_pris"]),
    ("Hvorfor kommer der ikke flere fjernvarmeområder i Hørsholm?", "Efter Energistyrelsens afgørelse i december 2024 om Usserødværket vurderede Norfors, at selskabet ikke kunne etablere et nyt område inden for de fem år fra godkendelsen, som loven kræver, og trak projektforslaget tilbage. I slutningen af maj 2026 stævnede Norfors staten på grund af ændret lovgivning på affaldsområdet.", ["hsm_varme"]),
    ("Bliver jeg pålagt tilslutningspligt, hvis der kommer fjernvarme?", "Nej, der kan ikke pålægges ny tilslutningspligt i nye fjernvarmeområder. Tidligere pålagt tilslutnings- eller forblivelsespligt gælder fortsat, men er alene en økonomisk forpligtelse og ikke en pligt til at aftage varme.", ["hsm_varme"]),
  ],
}
# ---------- daglig by-rutine 27. nov. 2026: Rødovre og Ballerup ----------
# Forsyningstilsynet, prisstatistik januar 2026 (standardhus 130 m², 18,1 MWh): Rødovre Kommunale Fjernvarme (uændret 19.905 kr. i augustudgaven); Vestforbrænding (statistikposten I/S Vestforbrænding Glostrup; MWh-prisen 526 svarer til Vestforbrændings takstblad, som gælder alle kunder).
FV_PRICES["roedovre"] = [("Rødovre Kommunale Fjernvarme", "2610", "19.905", "780")]
SOL_REG["roedovre"] = {
  "kw": "solceller rødovre / byggetilladelse solceller rødovre kommune / lokalplan solceller rødovre",
  "evidence": "Rødovre Kommunes vejledning til opsætning af solenergianlæg, gebyr- og servicemålssider samt siden om kulturhistoriske kvaliteter og SAVE-registrering (tjekket 27/11 2026).",
  "intro": "I Rødovre Kommune er de fleste boligområder dækket af en lokalplan eller byplanvedtægt, og kommunen har otte retningslinjer for, hvordan solenergianlæg skal se ud. Her er hvad du skal tjekke, hvad en byggesag koster, og hvad der gælder for bevaringsværdige huse.",
  "sections": [
    ("Tjek først: planforhold, bevaring og byggetilladelse", [
      ("ul", [
        ("<strong>Lokalplan, deklaration eller byplanvedtægt:</strong> de fleste boligområder er dækket af en lokalplan eller byplanvedtægt. Du kan fremsøge gældende planer via kommunens Borgergis.", ["rod_sol"]),
        ("<strong>Bevaringsværdi eller kulturmiljø:</strong> kommunen peger på at tjekke, om huset er bevaringsværdigt eller ligger i et kulturmiljø, før du sætter anlægget op.", ["rod_sol"]),
        ("<strong>Byggetilladelse:</strong> kommunen spørger, om anlægget kræver en byggetilladelse, og tilbyder at hjælpe med at afklare det. Byggesagsafdelingen kan kontaktes på 36 37 70 00.", ["rod_sol"]),
      ]),
    ]),
    ("Kommunens otte retningslinjer", [
      ("p", "Solenergianlæg skal i videst muligt omfang udføres refleksfrit, integreres i tagfladen i samme hældning, sættes op i ens retning som én samlet firkantet flade med mindst en halv meters afstand til tagkip og -kanter og have samme farve som tagmaterialet. På flade tage skal anlægget placeres, så det ikke ses fra vej og naboer, og rør og kabler skal være skjulte. Nyere lokalplaner kan også kræve, at anlægget skal godkendes af kommunen.", ["rod_sol"]),
    ]),
    ("SAVE-værdier og bevaringsværdige huse", [
      ("p", "Rødovre har SAVE-registreret enkeltbygninger, etagehuse og rækkehuse i 31 bykvarterer, og bevaringsværdierne går fra 1 (højest) til 9. Bygninger med værdi 1-3 og rækkehuse med værdi 1-4 er med enkelte undtagelser medtaget i Kommuneplan 2022 og omfattet af bevaringshensyn. I høje bevaringsværdier og kulturmiljøer kan solenergianlæg være vanskelige at indpasse; spørg kommunen først.", ["rod_bev", "rod_sol"]),
    ]),
    ("Gebyr og servicemål", [
      ("p", "I 2026 koster byggesagsbehandling 999 kr. pr. medgået time for øvrige bygningstyper (958 kr. i 2025) og 1.229 kr. pr. bygning for simple konstruktioner. Der er ikke gebyr for den første forhåndsdialog. Servicemålet for énfamiliehuse og simple konstruktioner er 40 dage, regnet fra sagen er tilstrækkeligt oplyst.", ["rod_gebyr", "rod_mal"]),
    ]),
  ],
  "faq": [
    ("Er mit hus i Rødovre omfattet af en lokalplan?", "Sandsynligvis. Kommunen oplyser, at de fleste boligområder er dækket af en lokalplan eller byplanvedtægt. Du kan fremsøge gældende planer i Borgergis eller kontakte Byggesagsafdelingen.", ["rod_sol"]),
    ("Hvad betyder SAVE-værdi 1-3 for solceller i Rødovre?", "Huse med høj bevaringsværdi (1-3, rækkehuse 1-4) er omfattet af kommuneplanens bevaringshensyn, og kommunen skriver, at det kan være vanskeligt at indpasse solenergianlæg i områder med høje bevaringsværdier. Tjek husets SAVE-værdi i FBB-registret og kontakt kommunen, før du bestiller.", ["rod_bev", "rod_sol"]),
    ("Hvad er servicemålet for en byggesag i Rødovre?", "40 dage for énfamiliehuse og simple konstruktioner, regnet fra den dato, hvor sagen er tilstrækkeligt oplyst.", ["rod_mal"]),
  ],
}
FV_PAGE["roedovre"] = {
  "kw": "fjernvarme rødovre / rødovre fjernvarme pris 2026 / varmepumpe rødovre",
  "evidence": "Rødovre Kommunale Fjernvarmeforsynings takstblad 2026, om-os-, spørgsmål-og-svar- og prisstigningssider samt Rødovre Kommunes side om varmekilder og Forsyningstilsynets prisstatistik jan. 2026 (tjekket 27/11 2026).",
  "intro": "29 % af de beboede parcel- og rækkehuse i Rødovre Kommune har fjernvarme, mens 55 % stadig fyrer med naturgas. Fjernvarmen leveres af kommunens eget forsyningsselskab, som køber varmen hos VEKS og udbygger nettet frem mod 2032. Her er priserne i 2026 og sammenligningen med en varmepumpe.",
  "status": [
    ("<strong>Takster 2026 (inkl. moms):</strong> variabelt bidrag 780 kr./MWh, fast bidrag for et fritliggende enfamiliehus 38,75 kr./m² for de første 130 m² boligareal og administration 750 kr./år.", ["rkf_takst"]),
    ("<strong>Udbygningstillæg:</strong> i udbygningsområderne nord og syd for Jyllingevej og vest for M3 (Islev) kommer et tillæg på 31,25 kr./m² for de første 130 m², som opkræves i 20 hele kalenderår.", ["rkf_takst"]),
    ("<strong>Tilslutning og abonnement:</strong> tilslutning koster 31.250 kr., men med rabat i udbygningsområderne ved underskrevet aftale inden fristen. En fjernvarmeunit på abonnement koster 312,50 kr./måned og tilbydes i udbygningsområder tilsluttet i 2023 eller senere.", ["rkf_takst"]),
    ("<strong>Prisudvikling og tidsplan:</strong> den variable pris steg i 2025 fra 530 til 780 kr./MWh, fordi VEKS' indkøbspris steg. I april 2026 blev kunde nummer 1.500 koblet på.", ["rkf_faq", "rkf_om"]),
  ],
  "local_take": "Rødovres fjernvarme koster 19.905 kr. for standardhuset (130 m², 18,1 MWh) i Forsyningstilsynets statistik for januar 2026 – 2.952 kr. mere end landsgennemsnittet på 16.953 kr. Har du allerede fjernvarme, skal du regne grundigt efter, før en varmepumpe kan betale sig. Har du naturgas, afhænger fjernvarme af, om din adresse kommer med i udbygningen, og hvornår.",
  "contact": ("Rødovre Kommunale Fjernvarmeforsyning, kundeservice", "36 37 72 50 · fjernvarme@rk.dk", "rkf_fors"),
  "faq": [
    ("Hvad koster fjernvarme i Rødovre i 2026?", "Variabelt bidrag 780 kr./MWh, fast bidrag 38,75 kr./m² for de første 130 m² (for et fritliggende enfamiliehus) og administration 750 kr./år, alt inkl. moms. For standardhuset på 130 m² med 18,1 MWh er årsprisen 19.905 kr. ifølge Forsyningstilsynets januarstatistik.", ["rkf_takst", "ft_pris"]),
    ("Hvilket fjernvarmeselskab har jeg i Rødovre?", "Rødovre Kommunale Fjernvarmeforsyning (RKF), som er en del af kommunens Tekniske Forvaltning. RKF producerer ikke selv varme, men køber den hos VEKS og leverer den videre i fem separate ledningsnet.", ["rkf_om"]),
    ("Hvad koster det at blive tilsluttet fjernvarme i Rødovre?", "Tilslutningen koster 31.250 kr. inkl. moms. I udbygningsområderne får du rabat, så stikledningen føres ind uden omkostning, hvis du underskriver en tilmeldingsaftale inden fristen. Selve fjernvarmeunitten kan købes eller lejes på abonnement til 312,50 kr./måned.", ["rkf_takst", "rkf_faq"]),
  ],
}
FV_PRICES["ballerup"] = [("Vestforbrænding (Forsyningstilsynets post: I/S Vestforbrænding Glostrup)", "2600", "15.482", "526")]
SOL_REG["ballerup"] = {
  "kw": "solceller ballerup / byggetilladelse solceller ballerup kommune / lokalplan solceller ballerup",
  "evidence": "Ballerup Kommunes sider om byggeri (spørgsmål og svar), fredede og bevaringsværdige bygninger og solceller, vejledningen til Lokalplan 104 og Lokalplan 204 samt Ballerup Avis' referat af sagsbehandlingstiden (tjekket 27/11 2026).",
  "intro": "I Ballerup Kommune koster det ikke noget at søge byggetilladelse, men solceller kan være reguleret af lokalplaner, og bevaringsværdige bygninger har egne regler. Her er hvad du skal tjekke, hvad en byggesag koster, og hvor lang tid den tager.",
  "sections": [
    ("Tjek først: byggetilladelse og planforhold", [
      ("ul", [
        ("<strong>Kommunens liste over byggeri, der kræver byggetilladelse</strong> nævner nye enfamilie- og rækkehuse, tilbygninger, inddragelse af tagetage og småbygninger over 50 m². Solceller står ikke blandt eksemplerne.", ["bal_bygg"]),
        ("<strong>Lokalplaner, byplanvedtægter og deklarationer:</strong> kommunen henviser til kortet 'Hvad gælder for din ejendom' og til tinglyste deklarationer og servitutter, som også kan stille krav til byggeriet.", ["bal_bygg"]),
        ("<strong>Eksempel Bispevangen:</strong> Lokalplan 204 (januar 2025) tillader solcelleanlæg som en integreret del af tagfladen, og solcellerne skal være antirefleksbehandlede.", ["bal_lp204"]),
      ]),
    ]),
    ("Fredede, bevaringsværdige bygninger og Gl. Skovlunde", [
      ("p", "For fredede og bevaringsværdige bygninger henviser kommunen til at søge byggetilladelse via Bygogmiljø.dk og anbefaler at gennemgå oplysningerne på siden for at afkorte sagsbehandlingen. I Gl. Skovlunde fastslår vejledningen til Lokalplan 104, at der ikke må placeres solfangere eller solceller på bevaringsværdige bygninger, og at anlæg skal placeres uden for syne fra sti, vej og fællesarealer.", ["bal_bev", "bal_skov"]),
    ]),
    ("Gebyr: det er gratis", [
      ("p", "Ballerup Kommune har afskaffet byggesagsgebyret for både private og virksomheder, så det koster ikke noget at søge byggetilladelse eller anmelde et byggeri.", ["bal_bygg"]),
    ]),
    ("Sagsbehandlingstid", [
      ("p", "I oktober 2026 tog en byggesag i Ballerup i gennemsnit 75 dage, mod 82 dage i marts. Kommunen har skiftet fra et eget mål på 20 dage til de fælles servicemål (40 dage for énfamiliehuse), og i 93 % af alle ansøgninger sender den et brev om, at noget mangler.", ["bal_tid"]),
    ]),
  ],
  "faq": [
    ("Hvad koster byggesagsbehandling i Ballerup?", "Ingenting. Kommunen har afskaffet byggesagsgebyret for private og virksomheder.", ["bal_bygg"]),
    ("Må jeg sætte solceller på et bevaringsværdigt hus i Gl. Skovlunde?", "Ifølge vejledningen til Lokalplan 104 (fra 2009) må der ikke placeres solfangere eller solceller på bevaringsværdige bygninger i Gl. Skovlunde. Kontakt kommunen for at få bekræftet, hvad der gælder for din adresse i dag.", ["bal_skov"]),
    ("Hvordan kommer jeg i kontakt med byggesagen?", "Center for By og Miljø kan kontaktes på 44 77 63 70 eller byggesag@balk.dk. Fredede og bevaringsværdige huse søger via Bygogmiljø.dk.", ["bal_bev"]),
  ],
}
FV_PAGE["ballerup"] = {
  "kw": "fjernvarme ballerup / vestforbrænding fjernvarme pris 2026 / varmepumpe ballerup",
  "evidence": "Vestforbrændings takstblad, udbygningsside og fjernvarmedeklaration 2025, Ballerup Kommunes side om fjernvarme og varmeforsyning samt Forsyningstilsynets prisstatistik jan. 2026 (tjekket 27/11 2026).",
  "intro": "21 % af de beboede parcel- og rækkehuse i Ballerup Kommune har fjernvarme, mens 63 % fyrer med naturgas. Vestforbrænding leverer fjernvarmen til store dele af kommunen og udbygger nettet i to etaper frem mod 2030. Her er taksterne i 2026 og sammenligningen med en varmepumpe.",
  "status": [
    ("<strong>Takster (inkl. moms):</strong> fast varmepris 329,20 kr./MWh for de første 799 MWh (baseret på en prognose for forbruget) og variabel varmepris 526,19 kr./MWh inkl. affaldsvarmeafgift. For et standardhus på 18,1 MWh giver det ca. 15.482 kr. om året.", ["vf_pris"]),
    ("<strong>Tilslutning:</strong> stikledningsbidraget er 45.000 kr. for op til 50 meter fra skel (15.000 kr. i kampagneperioden), og hver ekstra meter koster 2.500 kr. Fra 1. januar 2027 er prisen 65.000 kr.", ["vf_pris", "vf_beregn"]),
    ("<strong>Model A og B:</strong> med abonnement (model A) ejer Vestforbrænding unitten; abonnementet er 3.500 kr./år for kunder, der er tilmeldt senest 30. november 2025, og 4.995 kr./år for senere kontrakter. Med model B køber du selv unitten, og startomkostningerne er ca. 50.000 kr.", ["vf_pris", "vf_beregn"]),
    ("<strong>Udrulning:</strong> etape 1 giver ca. 3.300 kunder tilbud om fjernvarme frem til 2028, etape 2 omfatter ca. 4.000 kunder. Gershøj og Egebjerg V er afsluttet, og Skovlunde udrulles 2026-2027.", ["vf_nyhed", "bal_fv"]),
  ],
  "local_take": "Vestforbrændings takst giver 15.482 kr. for standardhuset (130 m², 18,1 MWh) i Forsyningstilsynets statistik for januar 2026 – 1.471 kr. under landsgennemsnittet på 16.953 kr. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. Har du naturgas og bor i et område, der er med i udrulningen, bør du regne på fjernvarme, før du vælger en individuel løsning.",
  "contact": ("Vestforbrænding, fjernvarme", "70 25 70 60", "bal_fv"),
  "faq": [
    ("Hvad koster fjernvarme i Ballerup i 2026?", "Vestforbrænding opkræver fast 329,20 kr./MWh og variabelt 526,19 kr./MWh inkl. moms. For et standardhus på 130 m² med 18,1 MWh er årsprisen 15.482 kr. ifølge Forsyningstilsynets januarstatistik.", ["vf_pris", "ft_pris"]),
    ("Hvornår kan jeg få fjernvarme i Ballerup?", "Det afhænger af dit energidistrikt. Etape 1 (ca. 3.300 kunder) løber til 2028, og Skovlunde-områderne forventes tilsluttet 2026-2027. Etape 2 (ca. 4.000 kunder) graves i 2026-2030. Slå din adresse op hos Vestforbrænding eller tjek kommunens tidsplan.", ["bal_fv", "vf_bal", "vf_nyhed"]),
    ("Hvad koster det at blive tilsluttet fjernvarme i Ballerup?", "Stikledningen koster 45.000 kr. for op til 50 meter fra skel, men 15.000 kr. i kampagneperioden; fra 2027 er prisen 65.000 kr. Hertil kommer fjernvarmeunitten: abonnement (model A) eller køb (model B, ca. 50.000 kr. i startomkostninger).", ["vf_pris", "vf_beregn"]),
  ],
}
FV_PRICES["taarnby"] = [("Tårnby Forsyning (Forsyningstilsynets post: TÅRNBYFORSYNING Varme A/S)", "2770", "15.449", "478")]
SOL_REG["taarnby"] = {
  "kw": "solceller tårnby / byggetilladelse solceller tårnby kommune / solceller kastrup",
  "evidence": "Tårnby Kommunes sider om montering af solceller, byggeansøgning, sagsbehandlingstider og kontakt (tjekket 28/11 2026).",
  "intro": "I Tårnby Kommune kræver solceller på enfamilie- og dobbelthuse ikke tilladelse, hvis nogle få betingelser er opfyldt. Her er hvad du skal overholde, hvornår du skal søge, og hvor lang tid en byggesag tager.",
  "sections": [
    ("Hvornår skal du ikke søge?", [
      ("p", "Kommunen skriver, at du ikke skal søge om lov til at montere solcelleanlæg på enfamiliehuse og dobbelthuse, hvis du overholder en række bestemmelser. Anlægget skal følge tagets hældning, overholde bestemmelser om fx tagets udseende eller ensartet bebyggelse i lokalplaner, byplanvedtægter og tinglyste deklarationer, overholde afstands- og højdebestemmelserne i bygningsreglementet og de konstruktionsmæssige regler og anmeldes til BBR.", ["taa_sol"]),
    ]),
    ("Hvornår skal du søge byggetilladelse?", [
      ("ul", [
        ("<strong>Erhvervs- og etagebygninger</strong> kræver byggetilladelse til solceller.", ["taa_sol"]),
        ("<strong>Fredede og bevaringsværdige bygninger</strong> kræver også byggetilladelse.", ["taa_sol"]),
        ("<strong>Fritstående anlæg</strong> på terræn eller stativ kræver byggetilladelse. Ansøgningen sendes via Byg og Miljø, og du skal bruge MitID.", ["taa_sol", "taa_bygg"]),
        ("<strong>Kan du ikke overholde bestemmelserne</strong>, kan du kontakte kommunen og eventuelt søge om dispensation.", ["taa_sol"]),
      ]),
    ]),
    ("Gebyr", [
      ("p", "Kræver dit projekt ingen byggesag, er der ingen sagsbehandling at betale for. Kommunens gebyroversigt for byggesagsbehandling kunne ikke åbnes, da vi tjekkede den 28/11 2026, så vi angiver ikke en sats her. Spørg byggesag, hvis du skal søge tilladelse.", ["taa_kontakt"]),
    ]),
    ("Sagsbehandlingstid og forhåndsdialog", [
      ("p", "Kommunens servicemål for énfamiliehuse er 40 dage, men den gennemsnitlige sagsbehandlingstid var 120 dage i 2023. Kommunen skriver, at KL's statistik medregner alle åbne sager, og at byggesagsteamet fra oktober 2026 behandler sager modtaget primo september 2026. Før du ansøger, kan du booke et møde om forhåndsdialog; en byggetilladelse er gyldig i 1 år.", ["taa_tid", "taa_tid_ef", "taa_bygg"]),
    ]),
  ],
  "faq": [
    ("Skal jeg anmelde solceller til BBR i Tårnby?", "Ja. Kommunen angiver, at anlægget skal anmeldes til Bygnings- og Boligregistret (BBR), også når du ikke skal søge om tilladelse.", ["taa_sol"]),
    ("Hvad gør jeg, hvis jeg ikke kan overholde bestemmelserne?", "Kontakt kommunen. Så kan du eventuelt søge om dispensation.", ["taa_sol"]),
    ("Hvordan kontakter jeg byggesagen i Tårnby?", "Via Tårnby Rådhus på 32 47 11 11 (telefontid mandag-fredag kl. 9-11) eller ved at bestille tid hos byggesager. Byggesagen ligger på Amager Landevej 76, 2770 Kastrup.", ["taa_kontakt"]),
  ],
}
FV_PAGE["taarnby"] = {
  "kw": "fjernvarme tårnby / tårnby forsyning fjernvarme pris 2026 / varmepumpe tårnby",
  "evidence": "Tårnby Forsynings takster, tilslutningspriser, tidsplan og fjernvarmedeklaration samt Tårnby Kommunes varmestrategiplan og Forsyningstilsynets prisstatistik jan. 2026 (tjekket 28/11 2026).",
  "intro": "Kun 5 % af de beboede parcel- og rækkehuse i Tårnby Kommune har fjernvarme, mens 72 % fyrer med naturgas. Tårnby Forsyning udbygger nettet til gasområderne, men tidsplanen er ændret for flere af dem. Her er taksterne i 2026, tilslutningsprisen og sammenligningen med en varmepumpe.",
  "status": [
    ("<strong>Takster pr. 1. januar 2026 (inkl. moms):</strong> variabelt bidrag 132,81 kr./GJ, effektbidrag 120,38 kr./GJ og målerbidrag 987,99 kr./år for et standardhus (DN15). Effektbidraget beregnes det første år ud fra et standardhus på 125 m² med 13,4 MWh (48,24 GJ).", ["tf_pris"]),
    ("<strong>Tilslutning:</strong> investeringsbidraget er 23.471,61 kr. for enfamiliehuse og 15.647,74 kr. for række- og kædehuse, men 0 kr., hvis du tilmelder dig, før der graves i dit område. Stikledningen koster 1.875 kr. pr. påbegyndt meter fra skel (højst 25 meter).", ["tf_tilsl"]),
    ("<strong>Udbygningstillæg:</strong> nye kunder i udbygningsområderne betaler 5.400 kr. om året inkl. moms (450 kr. om måneden) i 30 år. Tilmelder du dig først efter gravestart, kommer et opgravningsbidrag på 25.000 kr. til. Udgangspunktet er et krav om 65 % tilslutning i udbygningsområderne.", ["tf_tilsl"]),
    ("<strong>Tidsplan:</strong> områderne nord for motorvejen er udbygget efter planen, mens nogle områder får fjernvarme senere end udmeldt, og andre endnu ikke har et årstal (opdateret 26. juni 2026).", ["tf_tid"]),
  ],
  "local_take": "Tårnby Forsynings takst giver 15.449 kr. for standardhuset (130 m², 18,1 MWh) i Forsyningstilsynets statistik for januar 2026 – 1.504 kr. under landsgennemsnittet på 16.953 kr. Bor du i et område, der er med i udbygningen, bør du regne på fjernvarme, før du vælger en individuel løsning. Ligger dit område uden tidsplan, og har du gasfyr eller oliefyr, er en varmepumpe et realistisk alternativ, du kan vurdere nu.",
  "contact": ("Tårnby Forsyning, kundeservice", "32 46 20 30 · kundeservice@taarnbyforsyning.dk", "tf_fv"),
  "faq": [
    ("Hvad koster fjernvarme i Tårnby i 2026?", "Variabelt bidrag 132,81 kr./GJ, effektbidrag 120,38 kr./GJ og målerbidrag 987,99 kr./år, alt inkl. moms. For standardhuset på 130 m² med 18,1 MWh er årsprisen 15.449 kr. ifølge Forsyningstilsynets januarstatistik.", ["tf_pris", "ft_pris"]),
    ("Hvad koster det at blive tilsluttet fjernvarme i Tårnby?", "Investeringsbidraget er 23.471,61 kr. for et enfamiliehus, men falder til 0 kr., hvis du tilmelder dig før gravestart. Hertil kommer stikledning (1.875 kr. pr. meter, højst 25 meter) og et årligt udbygningstillæg på 5.400 kr. i 30 år.", ["tf_tilsl"]),
    ("Hvad koster det at blive koblet fra naturgas?", "Afkobling hos Evida koster normalt 9.500 kr. (2025-priser) for kunder med måler til og med G6, men du kan få den uden beregning, hvis du får andel i den årlige afkoblingspulje.", ["tf_tilsl"]),
  ],
}
FV_PRICES["fredericia"] = [("Fredericia Fjernvarme a.m.b.a. (januar 2026)", "7000", "12.432", "403")]
SOL_REG["fredericia"] = {
  "kw": "solceller fredericia / byggetilladelse solceller fredericia kommune / landzonetilladelse solceller",
  "evidence": "Fredericia Kommunes sider om byggetilladelse, byggeri i landzone, bevaringsværdige bygninger, BBR, takstoversigt 2026 og sagsbehandlingstider (tjekket 28/11 2026).",
  "intro": "Fredericia Kommune har ikke en særskilt side om solceller på tag, men henviser til bygningsreglementet for byggearbejde uden tilladelse. Her er hvad kommunen skriver, hvad en byggesag koster, og hvornår frit stående anlæg kræver landzonetilladelse.",
  "sections": [
    ("Tjek først: bygningsreglement og planforhold", [
      ("ul", [
        ("<strong>BR18, plangrundlag og deklarationer:</strong> kommunen beder dig tjekke bygningsreglementet BR-18, lokalplan eller byplanvedtægt på Plandata.dk og tinglyste deklarationer på tinglysning.dk.", ["frc_for"]),
        ("<strong>Uden byggetilladelse:</strong> kommunen skriver, at noget byggearbejde kan foretages uden tilladelse (BR-18 § 4-6), og at du altid skal sikre, at BBR opdateres, og at lovgivningen er overholdt.", ["frc_for"]),
        ("<strong>Gratis forhåndsdialog:</strong> kommunen anbefaler, at du og din rådgiver kommer forbi til en gratis forhåndsdialog, inden du indsender en byggeansøgning.", ["frc_for"]),
      ]),
    ]),
    ("Frit stående anlæg i landzone", [
      ("p", "Frit stående solcelleanlæg kræver landzonetilladelse. Der er intet gebyr, men det tager typisk 8-12 uger, naboer høres i ca. 3 uger, og sagen annonceres med 4 ugers klagefrist. Landzonetilladelsen er gyldig i 3 år, og først derefter kan kommunen give en byggetilladelse.", ["frc_land"]),
    ]),
    ("Gebyr", [
      ("p", "Byggesagsgebyret er i 2026 783 kr. pr. time (759 kr. i 2025) for alt undtagen sekundær bebyggelse, som koster 1.114 kr. pr. sag.", ["frc_tak"]),
    ]),
    ("Sagsbehandlingstid", [
      ("p", "Kommunens mål er at behandle ansøgninger inden for de nationale servicemål, som er 40 dage for énfamiliehuse. For nye énfamiliehuse uden andre godkendelser, dispensation eller naboorientering er den maksimale sagsbehandlingstid 14 kalenderdage fra sagen er fyldestgørende. Kræver sagen også landzonetilladelse eller dispensation, må du regne med længere tid.", ["frc_tid"]),
    ]),
  ],
  "faq": [
    ("Hvad koster byggesagsbehandling i Fredericia?", "783 kr. pr. time i 2026 (undtagen sekundær bebyggelse, som er 1.114 kr. pr. sag). Landzonetilladelse er uden gebyr.", ["frc_tak", "frc_land"]),
    ("Hvor lang tid tager en landzonetilladelse i Fredericia?", "Typisk 8-12 uger, herunder ca. 3 ugers naboorientering og 4 ugers klagefrist. Tilladelsen er gyldig i 3 år.", ["frc_land"]),
    ("Hvor finder jeg ud af, om mit hus er bevaringsværdigt?", "Kommunen har en side med de fredede og bevaringsværdige bygninger i Fredericia Kommune og deres SAVE-vurdering. Du kan også ringe på 72 10 77 17 eller 72 10 77 05.", ["frc_bev"]),
  ],
}
FV_PAGE["fredericia"] = {
  "kw": "fjernvarme fredericia / fredericia fjernvarme pris 2026 / varmepumpe fredericia",
  "evidence": "Fredericia Fjernvarmes tarifblade 2026 og 2027, Fredericia Kommunes side om varmeforsyning og beslutning om opdatering af varmeplanen, TVIS' sider om varmeleverandører og fjernvarmeselskaber samt Forsyningstilsynets prisstatistik jan. 2026 (tjekket 28/11 2026).",
  "intro": "86 % af de beboede parcel- og rækkehuse i Fredericia Kommune har fjernvarme, og kommunen skriver, at 9 ud af 10 ejendomme forsynes med fjernvarme. Fredericia Fjernvarme leverer til flere områder, og prisen er steget pr. 1. juli 2026. Her er taksterne, tilslutningsprisen og hvornår en varmepumpe giver mening.",
  "status": [
    ("<strong>Takster fra 1. juli 2026 (inkl. moms):</strong> energi 116,25 kr./GJ, abonnementsbidrag 650 kr. pr. måler om året og effektbidrag 34,50 kr./m². I første halvår var energiprisen 112,00 kr./GJ.", ["ff_jul", "ff_jan"]),
    ("<strong>Prisstigning 1. januar 2027:</strong> energi 124,25 kr./GJ, abonnement 675 kr. og effektbidrag 38,00 kr./m². For en standardhusstand betyder det ifølge selskabet en samlet stigning på cirka 7,1 %.", ["ff_vars"]),
    ("<strong>Tilslutning (januar 2026):</strong> stikledningsbidraget er 28.000 kr. pr. stik for enfamiliesejendomme, og investeringsbidraget er 100 kr./m² for de første 400 m² BBR-areal (50 % for bygninger efter BR18 eller renoveringsklasse 1).", ["ff_jan", "ff_tilsl"]),
    ("<strong>Flere selskaber:</strong> kommunen skriver, at fjernvarmen leveres af Fredericia Fjernvarme eller TREFOR Varme, afhængigt af området. Taksterne her gælder Fredericia Fjernvarme.", ["frc_varme", "tvis_fvs"]),
  ],
  "local_take": "Fredericia Fjernvarmes takst giver 12.432 kr. for standardhuset (130 m², 18,1 MWh) i Forsyningstilsynets statistik for januar 2026 – 4.521 kr. under landsgennemsnittet på 16.953 kr. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. En varmepumpe er et reelt valg, hvis du bor uden for fjernvarmeområdet og i dag har olie- eller elvarme.",
  "contact": ("Fredericia Fjernvarme", "76 20 28 00 · mail@fredericia-fjv.dk", "ff_om"),
  "faq": [
    ("Hvad koster fjernvarme i Fredericia i 2026?", "Fra 1. juli 2026 koster energien 116,25 kr./GJ, abonnementet 650 kr. pr. måler og effektbidraget 34,50 kr./m², alt inkl. moms hos Fredericia Fjernvarme. For standardhuset på 130 m² med 18,1 MWh var årsprisen 12.432 kr. i Forsyningstilsynets januarstatistik.", ["ff_jul", "ft_pris"]),
    ("Hvad koster det at blive tilsluttet fjernvarme i Fredericia?", "Hos Fredericia Fjernvarme er stikledningsbidraget 28.000 kr. for enfamiliesejendomme, og investeringsbidraget er 100 kr./m² for de første 400 m² BBR-areal. For et hus på 130 m² BBR-areal giver det et investeringsbidrag på 13.000 kr. (halvt for nyere bygninger efter BR18).", ["ff_jan"]),
    ("Hvem leverer fjernvarmen i Fredericia?", "Fredericia Fjernvarme eller TREFOR Varme, afhængigt af området. Kommunens kort over kollektiv varmeforsyning viser, hvem der leverer hvor. TVIS leverer varmen til de lokale selskaber.", ["frc_varme", "tvis_fvs"]),
  ],
}
# ---------- daglig by-rutine 29. nov. 2026: Brøndby og Taastrup ----------
# Forsyningstilsynet, prisstatistik august 2026 (standardhus 130 m², 18,1 MWh). Brøndby Fjernvarmes eget takstblad 2026 angiver 488 kr./MWh inkl. moms; tilsynets enhedspris for AMBA er 642 kr./MWh.
FV_PRICES["broendby"] = [
    ("Brøndby Fjernvarme AMBA (august 2026)", "2605", "15.849", "642"),
    ("Brøndby Fjernvarme – Brøndbylund (august 2026)", "2605", "20.894", "773"),
    ("Brøndby Fjernvarme – Ragnesminde (august 2026)", "2605", "18.313", "827"),
]
SOL_REG["broendby"] = {
  "kw": "solceller brøndby / byggetilladelse solceller brøndby kommune / lokalplan solceller brøndby",
  "evidence": "Brøndby Kommunes sider om opsætning af solceller og om sagsbehandling og gebyr (tjekket 29/11 2026).",
  "intro": "I Brøndby Kommune kræver solceller på et almindeligt hus typisk ikke byggetilladelse, men erhvervs- og etagebyggeri, brud på højde- og afstandskrav og konflikt med lokalplan eller bevaring gør. Her er hvad du skal tjekke, og hvad en sag koster.",
  "sections": [
    ("Hvornår kan du undgå byggetilladelse?", [
      ("ul", [
        ("<strong>Enfamilie- og rækkehuse:</strong> solcelle- og solfangeranlæg kræver som udgangspunkt ikke byggetilladelse, hvis bygningsreglement og lokalplan overholdes.", ["bro_sol"]),
        ("<strong>Erhverv og etagebyggeri:</strong> her skal du som udgangspunkt søge tilladelse via Byg og Miljø.", ["bro_sol"]),
        ("<strong>Højde og afstand:</strong> hvis anlægget bryder det skrå højdegrænseplan eller afstandskravene til skel, skal du søge tilladelse.", ["bro_sol"]),
      ]),
    ]),
    ("Lokalplan, bevaring og reflekser", [
      ("p", "Du skal tjekke lokalplan, byplanvedtægt, deklarationer på tinglysning.dk, eventuelle grundejerforeningsvedtægter og om bygningen er fredet eller bevaringsværdig. Mange planer stiller krav til farve, materiale og taghældning. Er anlægget i strid med planerne, søger du dispensation hos Byplanteamet på tmf-byplan@brondby.dk. Solcellerne må ikke give generende reflekser for naboer.", ["bro_sol"]),
    ]),
    ("Gebyr, frist og BBR", [
      ("p", "Når solceller på bygninger eller terræn alligevel er en byggesag, er gebyret 769 kr. pr. time (satser pr. 1. oktober 2024). Første forhåndsdialog på 30 minutter er gratis, og servicemålet for byggetilladelser er 8 uger efter fuldt oplyst materiale. Er anlægget sat op uden tilladelse, skal størrelse og ydelse indberettes i Ret BBR.", ["bro_gebyr", "bro_sol"]),
    ]),
  ],
  "faq": [
    ("Må solceller være blanke i Brøndby?", "Kommunen skriver, at anlægget ikke må give generende reflekser for naboer og andre omkringboende, og at lokalplaner og deklarationer kan stille krav til blankhed og materiale. Tjek din lokalplan, og vælg typisk et refleksfrit anlæg.", ["bro_sol"]),
    ("Hvor lang tid tager en byggesag i Brøndby?", "Servicemålet for byggetilladelser er 8 uger, når kommunen har modtaget fuldt oplyst materiale. Lovliggørelsessager kan tage længere.", ["bro_gebyr"]),
  ],
}
FV_PAGE["broendby"] = {
  "kw": "fjernvarme brøndby / brøndby fjernvarme pris 2026 / varmepumpe brøndby",
  "evidence": "Brøndby Fjernvarmes takstblad 2026, tilslutningspriser 2026, information om Brøndby Strand, VEKS' fjernvarmedeklaration 2025 og Forsyningstilsynets prisstatistik august 2026 (tjekket 29/11 2026).",
  "intro": "65 % af de beboede parcel- og rækkehuse i Brøndby Kommune har fjernvarme. Varmen leveres af Brøndby Fjernvarme, som køber den hos VEKS, og nettet udvides blandt andet i Brøndby Strand syd for banen. Her er priserne i 2026 og sammenligningen med en varmepumpe.",
  "status": [
    ("<strong>Takstblad 2026 (inkl. moms):</strong> variabelt varmeforbrug 488 kr. pr. MWh, cirkulerende vand 4,50 kr. pr. m³, fastafgift 12 kr. pr. m³ opmålt rumfang (i Glostrup syd for banen og Brøndby Strand 12 kr. pr. BBR-m² × 2,4), små målere 393,75 kr. og serviceabonnement 1.620 kr.", ["bfjv_takst"]),
    ("<strong>Forsyningstilsynet, august 2026:</strong> for et standardhus på 130 m² med 18,1 MWh er årsprisen 15.849 kr. hos Brøndby Fjernvarme AMBA (enhedspris 642 kr./MWh), 20.894 kr. i Brøndbylund og 18.313 kr. i Ragnesminde.", ["ft_aug26"]),
    ("<strong>Tilslutning 2026 (ekskl. moms):</strong> grundafgift 3.000 kr. (10.000 kr. fra 10 m³-målere), anboring 4.000 kr. og tilslutningsafgift 60 kr. pr. m³ opmålt rumfang, plus stikledning efter prisliste. I Brøndby Strand syd for banen betaler nye kunder et grønt omstillingsbidrag kontant eller over 30 år og kan få unit på abonnement (2.989 kr. ifølge takstbladet).", ["bfjv_tilslut_pdf", "bfjv_strand", "bfjv_takst"]),
    ("<strong>Varmekilder:</strong> VEKS' deklaration for 2025 (gældende 2026) viser 94 % CO₂-neutrale brændsler, primært træpiller 38,6 %, flis 26,9 % og bioaffald 17,2 %, og rangerer varmen som grøn (3,8 kg CO₂/GJ).", ["veks_bfjv"]),
  ],
  "local_take": "Hovedforsyningen hos Brøndby Fjernvarme AMBA koster 15.849 kr. for standardhuset i Forsyningstilsynets auguststatistik 2026, mens Brøndbylund og Ragnesminde ligger højere. Har du allerede fjernvarme, skal du sammenligne dit faktiske forbrug med en varmepumpe. Har du gas, så spørg først, om nettet er eller bliver ført frem til din adresse – i Brøndby Strand syd for banen er udbygningen i gang.",
  "contact": ("Brøndby Fjernvarme", "43 45 20 60 · info@b-fjv.dk", "bfjv_pris"),
  "faq": [
    ("Hvad koster fjernvarme i Brøndby i 2026?", "Selskabets takstblad sætter den variable varme til 488 kr. pr. MWh inkl. moms plus fastafgift og måler- og serviceabonnement. Forsyningstilsynet opgør standardhuset til 15.849 kr. om året hos AMBA, 20.894 kr. i Brøndbylund og 18.313 kr. i Ragnesminde (august 2026).", ["bfjv_takst", "ft_aug26"]),
    ("Hvor kommer varmen fra i Brøndby?", "Brøndby Fjernvarme køber varmen hos VEKS. Deklarationen for 2025 viser 94 % CO₂-neutrale brændsler, især træpiller, flis og bioaffald, med en udledning på 3,8 kg CO₂ pr. GJ.", ["veks_bfjv"]),
    ("Hvad koster det at blive tilsluttet?", "I det eksisterende net er grundafgiften 3.000 kr. ekskl. moms, anboring 4.000 kr. og 60 kr. pr. m³ rumfang, plus stikledning. I Brøndby Strand syd for banen gælder et grønt omstillingsbidrag, som kan betales kontant eller over 30 år.", ["bfjv_tilslut_pdf", "bfjv_strand"]),
  ],
}
FV_PRICES["taastrup"] = [("Høje Taastrup Fjernvarme A.m.b.a (august 2026)", "2630", "18.850", "692")]
SOL_REG["taastrup"] = {
  "kw": "solceller taastrup / byggetilladelse solceller høje-taastrup / lokalplan solceller taastrup",
  "evidence": "Høje-Taastrup Kommunes sider om solcelleanlæg, byggetilladelse og takster (tjekket 29/11 2026).",
  "intro": "I Taastrup og resten af Høje-Taastrup Kommune kræver solceller på et almindeligt hustag typisk ikke byggetilladelse, men lokalplaner kan forbyde blanke materialer, og visse placeringer kræver tilladelse. Her er reglerne, gebyret og BBR-pligten.",
  "sections": [
    ("Udgangspunktet: typisk uden tilladelse på et almindeligt tag", [
      ("p", "Solceller på taget af et enfamiliehus eller rækkehus kræver som udgangspunkt ikke byggetilladelse, hvis bygningsreglement, lokalplan, byplanvedtægt og tinglyst deklaration overholdes. Kommunen anbefaler desuden, at du sikrer, at taget er stærkt nok til at bære anlægget.", ["htk_sol"]),
    ]),
    ("Lokalplaner og kommunens råd om udformning", [
      ("p", "I mange af kommunens lokalplaner og byplanvedtægter må der ikke opsættes blanke eller reflekterende tagmaterialer. Kommunen anbefaler refleksfrie anlæg i samme hældning som taget, i én eller flere rektangulære flader, med mindst en halv meters afstand til kip, tagkanter og skel på rækkehuse, og at anlægget ikke ligger på tværs af matrikelskel. Dispensation, hvor kommunen er påtaleberettiget, sendes til bmc@htk.dk.", ["htk_sol"]),
    ]),
    ("Hvornår skal du søge, og hvad koster det?", [
      ("p", "Byggetilladelse skal søges, hvis anlægget ikke overholder byggeretten i BR, kapitel 8, eller typisk ved etage-, erhvervs- og driftsbygninger og anlæg på terræn. I landzone skal landzonetilladelse være på plads først. Takstkataloget 2026 angiver 750 kr. pr. time for industri-, lager-, etage- og øvrigt erhvervsbyggeri; et typisk taganlæg på et enfamiliehus uden tilladelse er uden gebyr. Kommunen henviser til KL's servicemål, men advarer om længere ventetid end normalt. Efter opsætning uden tilladelse skal m² og kW sendes til bbr@htk.dk.", ["htk_sol", "htk_takst", "htk_bygg"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på et hus med teglkrav i lokalplanen?", "Hvis lokalplanen kræver et bestemt tagmateriale, for eksempel tegl, kan det være nødvendigt med dispensation, hvis anlægget udgør en stor del af tagfladen. Kommunen vurderer det konkret fra sag til sag. Skriv til bmc@htk.dk.", ["htk_sol"]),
    ("Hvordan kommer jeg i kontakt med kommunen om solceller?", "Plan og byg kan træffes på 43 59 12 02 og bmc@htk.dk. BBR-indberetning af et anlæg, der ikke har krævet tilladelse, sendes til bbr@htk.dk.", ["htk_bygg", "htk_sol"]),
  ],
}
FV_PAGE["taastrup"] = {
  "kw": "fjernvarme taastrup / høje taastrup fjernvarme pris 2026 / varmepumpe taastrup",
  "evidence": "Høje Taastrup Fjernvarmes prisblad 2026 og pixiudgave af årsrapport 2025, VEKS' fjernvarmedeklaration 2025, kommunens lokalplaner 1.84 og 2.30.8 samt Forsyningstilsynets prisstatistik august 2026 (tjekket 29/11 2026).",
  "intro": "I Høje-Taastrup Kommune har 76 % af de beboede parcel- og rækkehuse fjernvarme. Varmen leveres af Høje Taastrup Fjernvarme, som ifølge VEKS' deklaration får hovedparten fra VEKS-nettet. Her er priserne i 2026, og hvor nettet udbygges – og hvor det ikke gør.",
  "status": [
    ("<strong>Prisblad 2026 (inkl. moms, boliger under 500 m²):</strong> variabel afgift 692,50 kr. pr. MWh, målerabonnement 1.567,50 kr. om året og effektafgift 36,52 kr. pr. m². Tilslutning koster 26.475 kr. i stikledningsbidrag plus 40,37 kr. pr. m² i investeringsbidrag; i visse kampagne- og udbygningsområder opkræves der ikke tilslutningsbidrag.", ["htf_prisblad"]),
    ("<strong>Forsyningstilsynet, august 2026:</strong> et standardhus på 130 m² med 18,1 MWh koster 18.850 kr. om året, og enhedsprisen er 692 kr. pr. MWh.", ["ft_aug26"]),
    ("<strong>Udbygning og aflysninger:</strong> selskabet tilslutter nye boliger i Nærheden, Selsmosen, Rådhusgrunden og Høje Taastrup C og forventer de næste 2–3 år fortsat tilslutning i gasområder som Hedehusene, Fløng og Sengeløse. Fjernvarme til Reerslev, Stærkende og Tune er opgivet, fordi kun 46 % ønskede tilslutning mod et krav på mindst 60 %.", ["htf_pixi"]),
    ("<strong>Varmekilder:</strong> VEKS' deklaration for 2025 (gældende 2026) viser 95 % CO₂-neutrale brændsler, primært træpiller 35,6 %, flis 24,8 %, el 9,4 % og bioaffald 15,8 %, og rangerer varmen som grøn (4,1 kg CO₂/GJ).", ["veks_htf"]),
  ],
  "local_take": "Høje Taastrup Fjernvarme koster 18.850 kr. for standardhuset i Forsyningstilsynets auguststatistik 2026. I store dele af Taastrup er fjernvarmen allerede der, og nye boliger tilsluttes fortsat. I Reerslev og Stærkende er projektet opgivet, så her er en varmepumpe den vej, der er tilbage, hvis gasfyret skal skiftes. Opvarmningstallene er for hele kommunen, ikke kun for Taastrup by.",
  "contact": ("Høje Taastrup Fjernvarme", "43 55 30 10 · htf@htf.dk", "htf_takst"),
  "faq": [
    ("Hvad koster fjernvarme i Taastrup i 2026?", "Den variable afgift er 692,50 kr. pr. MWh inkl. moms, målerabonnementet 1.567,50 kr. om året og effektafgiften 36,52 kr. pr. m² for boliger under 500 m². Forsyningstilsynet opgør standardhuset til 18.850 kr. om året.", ["htf_prisblad", "ft_aug26"]),
    ("Hvor kommer varmen fra?", "Høje Taastrup Fjernvarme får hovedparten af varmen fra VEKS. Deklarationen for 2025 viser 95 % CO₂-neutrale brændsler, især træpiller, flis og bioaffald, med en udledning på 4,1 kg CO₂ pr. GJ.", ["veks_htf"]),
    ("Er der tilslutningspligt i Taastrup?", "Det afhænger af lokalplanen. I Høje Taastrup C er der tilslutningspligt for eksisterende og ny bebyggelse, mens ny bebyggelse i Selsmoseområdet tilsluttes uden tilslutningspligt. Spørg kommunen eller Høje Taastrup Fjernvarme for din adresse.", ["htk_lp2308", "htk_lp184"]),
  ],
}

# ---------- daglig by-rutine 30. nov. 2026: Hillerød og Herlev ----------
# Forsyningstilsynet, prisstatistik jan. 2026 (standardhus 130 m², 18,1 MWh), samme grundlag som FV_AVG. Hillerød Varme A/S: 670 kr./MWh inkl. moms (takstblad 2026) + abonnement min. 3.744 kr. Herlev: Vestforbrænding (tilsynets post: I/S Vestforbrænding Glostrup), taksten 329,20 + 526,19 kr./MWh giver 15.482 kr.
FV_PRICES["hilleroed"] = [("Hillerød Varme A/S", "3400", "15.871", "670")]
SOL_REG["hilleroed"] = {
  "kw": "solceller hillerød / byggetilladelse solceller hillerød kommune / lokalplan solceller hillerød",
  "evidence": "Hillerød Kommunes sider om nye energiløsninger, trin 1 før byggetilladelse og gebyr for byggesagsbehandling og sagsbehandlingstid (tjekket 30/11 2026).",
  "intro": "I Hillerød Kommune kræver solceller på taget af et enfamiliehus ikke byggetilladelse, hvis nogle få betingelser er opfyldt, men lokalplan, fredning og bevaring kan sætte grænser. Her er hvad du skal tjekke, hvad en byggesag koster, og hvor lang tid den tager.",
  "sections": [
    ("Hvornår kan du undgå byggetilladelse?", [
      ("ul", [
        ("<strong>Tag på enfamiliehus, sommerhus, udhus eller carport:</strong> ingen byggetilladelse, hvis anlægget ligger parallelt med tagfladen og overholder byggeretten.", ["hil_sol"]),
        ("<strong>Lokalplanens krav:</strong> anlægget må ikke stride mod lokalplanens bestemmelser om glansgrad, refleksioner og materialer.", ["hil_sol"]),
        ("<strong>Anlæg på andre bygninger:</strong> kræver byggetilladelse, hvis det står frit på terræn, ikke overholder byggeretten, sidder på en landbrugs- eller erhvervsbygning og ændrer statikken, eller øger lasten på taget med mere end 5 %.", ["hil_sol"]),
      ]),
    ]),
    ("Plan, fredning og landzone", [
      ("p", "Du skal altid undersøge de planmæssige forhold i kommunens lokalplanportal. Kommunen skriver, at du ikke kan forvente dispensation til solceller på en fredet eller bevaringsværdig bygning eller hvor en lokalplan forbyder dem. Solceller på terræn kræver landzonetilladelse, og kommunen oplyser, at landzone- og dispensationsansøgninger tager omkring seks måneder.", ["hil_sol", "hil_gebyr"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Kommunen opkræver 1.024 kr. pr. time for tiden brugt på en byggesag efter BR18 og byggeloven, fordelt på forhåndsdialog, journalisering, sagsbehandling og afslutning. Det første forhåndsdialogmøde er uden gebyr, og der sendes to fakturaer: efter tilladelsen og ved afslutningen. I sager søgt efter 31. december 2025 opkræves også gebyr, hvis der gives afslag. Den aktuelle gennemsnitlige sagsbehandlingstid for enfamiliehuse, rækkehuse og dobbelthuse er minimum 80 dage.", ["hil_gebyr", "hil_trin1"]),
    ]),
  ],
  "faq": [
    ("Hvem kontakter jeg om byggesag i Hillerød?", "By og Miljø på Trollesmindealle 27 kan kontaktes på 72 32 21 29 eller byg@hillerod.dk. Telefontiden er mandag og tirsdag kl. 10-14, torsdag kl. 10-17 og fredag kl. 10-12; onsdag er lukket.", ["hil_sol"]),
    ("Må jeg sætte solceller på et bevaringsværdigt hus i Hillerød?", "Kommunen skriver, at du ikke kan forvente dispensation, hvis bygningen er fredet eller bevaringsværdig, eller hvis lokalplanen forbyder solceller. Tjek derfor både lokalplanportalen og SAVE-registret, før du bestiller.", ["hil_sol", "hil_trin1"]),
    ("Hvor lang tid tager en byggesag i Hillerød?", "For enfamiliehuse, rækkehuse og dobbelthuse oplyser kommunen en aktuel gennemsnitlig sagsbehandlingstid på minimum 80 dage. Landzone- og dispensationsansøgninger tager omkring seks måneder.", ["hil_gebyr"]),
  ],
}
FV_PAGE["hilleroed"] = {
  "kw": "fjernvarme hillerød / hillerød varme pris 2026 / varmepumpe hillerød",
  "evidence": "Hillerød Forsynings takstblad 2026, prisnyhed og nyhed om de fem byområder, siden om fjernvarme og varmecentraler, fjernvarmedeklaration 2025 samt Forsyningstilsynets prisstatistik jan. 2026 (tjekket 30/11 2026).",
  "intro": "57 % af de beboede parcel- og rækkehuse i Hillerød Kommune har fjernvarme. Hillerød Forsyning leverer varmen til mere end 8.400 kunder og har sænket prisen i 2026, men har droppet udbygningen i fem byområder. Her er taksten, tilslutningspriserne og sammenligningen med en varmepumpe.",
  "status": [
    ("<strong>Takst 2026 (inkl. moms):</strong> 670 kr. pr. MWh for forbrugt varme og et årligt abonnement på minimum 3.744 kr. For et standardhus på 130 m² med 18,1 MWh giver det 15.871 kr. om året i Forsyningstilsynets statistik for januar 2026. Takstbladet gælder kun det nuværende fjernvarmeområde.", ["hf_takst", "ft_pris"]),
    ("<strong>Prisfald i 2026:</strong> prisen for den forbrugte varme blev sænket fra 750 til 670 kr. pr. MWh, mens abonnementet blev fastholdt. Forsyningen oplyser, at den variable del blev sænket med 11 % og standardhuset blev otte procent billigere.", ["hf_pris"]),
    ("<strong>Tilslutning 2026 (inkl. moms):</strong> i Ny Hammersholt tilbydes en kampagnepris på 40.000 kr., og kunderne betaler et årligt tilslutningstillæg (4 kr. pr. liter/time, minimum 1.200 kr.). I andre områder er investeringsbidraget 25.000 kr., og stikledningsbidraget er 60.000 kr. fast plus 1.500 kr. pr. meter op til 24 m og 2.000 kr. pr. meter derudover.", ["hf_takst"]),
    ("<strong>Varmekilder:</strong> deklarationen for 2025 viser 81,87 % vedvarende energi: træflis 50,9 %, el 15,8 %, naturgas 15,4 %, biogas 9,7 %, træpiller 4,5 %, brændselsfrit 3,2 % og solenergi 0,5 %. Udledningen er 15,2 kg CO₂-ækvivalenter pr. GJ, og varmen er gul i Energistyrelsens rangering (mindre CO₂ end et gasfyr).", ["hf_dekl", "hf_central"]),
    ("<strong>Nettet i dag og i morgen:</strong> forsyningen leverer til Hillerød by, Skævinge, Gørløse, Meløse, St. Lyngby og dele af Ny Hammersholt gennem ca. 374 km ledningsnet. I Ny Hammersholt kobles 55 husstande på frem til begyndelsen af 2027, men Nørre Herlev/Brødeskov, Ny Harløse, Gadevang, Salpetermosen og Sønder Strødam er droppet, fordi tilslutning og økonomi ikke længere holder.", ["hf_fv", "hf_stop"]),
  ],
  "local_take": "Hillerød Varmes pris giver 15.871 kr. for standardhuset i Forsyningstilsynets januarstatistik – 1.082 kr. under landsgennemsnittet på 16.953 kr. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. Bor du i et af de fem byområder, hvor fjernvarmen er droppet, eller uden for nettet, er varmepumpen det oplagte alternativ til gas, olie og elvarme, mens du i Ny Hammersholt bør spørge forsyningen om kampagnen.",
  "contact": ("Hillerød Forsyning, kundeservice", "48 23 10 00 · kundeservice@hfors.dk", "hf_fv"),
  "faq": [
    ("Hvad koster fjernvarme i Hillerød i 2026?", "Hillerød Forsyning opkræver 670 kr. pr. MWh inkl. moms plus et årligt abonnement på minimum 3.744 kr. For et standardhus på 130 m² med 18,1 MWh er årsprisen 15.871 kr. ifølge Forsyningstilsynets statistik for januar 2026.", ["hf_takst", "ft_pris"]),
    ("Hvorfor er fjernvarmen droppet i fem byområder?", "Bestyrelsen i Hillerød Forsynings varmeselskaber skriver, at borgernes opbakning er vigende, og at anlægsprisen er steget markant. Oprindeligt regnede forsyningen med 60 % tilslutning, men opdaterede beregninger viser, at økonomien ikke hænger sammen, selv med 90 % tilslutning.", ["hf_stop"]),
    ("Hvor kommer varmen fra i Hillerød?", "Fjernvarmen produceres lokalt på flere anlæg. I 2025 kom 50,9 % fra træflis, 15,8 % fra el, 15,4 % fra naturgas og 9,7 % fra biogas, og 81,87 % var vedvarende energi ifølge fjernvarmedeklarationen.", ["hf_dekl", "hf_fv"]),
  ],
}
FV_PRICES["herlev"] = [("Vestforbrænding (Forsyningstilsynets post: I/S Vestforbrænding Glostrup)", "2600", "15.482", "526")]
SOL_REG["herlev"] = {
  "kw": "solceller herlev / byggetilladelse solceller herlev kommune / lokalplan solceller herlev",
  "evidence": "Herlev Kommunes sider om regler for solfangere og solceller og om byggeri, gebyrer og sagsbehandlingstid (tjekket 30/11 2026).",
  "intro": "I Herlev Kommune kan solceller på almindelige villaer som regel sættes op uden byggetilladelse og uden anmeldelse. Her er hvornår du alligevel skal søge, hvad lokalplaner kan kræve, og hvad en byggesag koster.",
  "sections": [
    ("Hvornår skal du søge byggetilladelse?", [
      ("ul", [
        ("<strong>Almindelige villaer:</strong> solfangere og solceller kan normalt opsættes uden byggetilladelse, og etableringen skal ikke anmeldes til kommunen.", ["her_sol"]),
        ("<strong>Konstruktion, højde og afstand:</strong> byggetilladelse er kun aktuel, hvis anlægget påvirker bygningens konstruktive forhold eller ændrer højden og afstandsforholdene.", ["her_sol"]),
        ("<strong>Jord, etageboliger og institutioner:</strong> anlæg på jorden eller på etageboliger og institutioner kræver byggetilladelse.", ["her_sol"]),
      ]),
    ]),
    ("Lokalplan, deklaration og naboer", [
      ("p", "Selv uden byggetilladelse kan lokalplanen eller byplanvedtægten regulere udseendet eller forhindre solceller. Nogle planer har bestemmelser om blanke, reflekterende eller genskinnelige materialer, og så skal du bruge refleksfri paneler med matte kanter; i enkelte områder kræver solcelleanlæg dispensation, og der kan være krav om ensartethed. Din ejendom kan også være omfattet af en servitut eller deklaration, som du finder på tinglysning.dk. Kommunen anbefaler at orientere grundejerforening og naboer, så klager undgås.", ["her_sol"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Gebyr for byggesager opkræves efter medgået tid til en timepris på 1.047 kr. i 2026. Kommunen oplyser, at sagsbehandlingstiden lige nu er omkring 12-14 uger fra alt relevant materiale er modtaget, og at den tager udgangspunkt i servicemål, hvor familiehuse har 40 dage. Dispensation fra en lokalplan sendes til byg@herlev.dk og sendes som hovedregel i naboorientering, hvilket ofte forlænger sagsbehandlingen.", ["her_bygg"]),
    ]),
  ],
  "faq": [
    ("Skal solceller anmeldes til kommunen i Herlev?", "Nej. Kommunen skriver, at etableringen af solfangere eller solceller på almindelige villaer ikke skal anmeldes. Du skal dog sørge for, at BBR er korrekt, når du fx udskifter tagmateriale eller bygger nyt.", ["her_sol", "her_bygg"]),
    ("Hvordan søger jeg dispensation fra en lokalplan i Herlev?", "Hvis du alene har brug for en dispensation, sender du en mail med en begrundet ansøgning til byg@herlev.dk. En dispensation skal som hovedregel i naboorientering, før der kan træffes afgørelse, og det forlænger ofte sagsbehandlingen.", ["her_bygg"]),
    ("Hvordan kommer jeg i kontakt med Team Byg?", "Team Byg på Herlev Hovedgade 110 kan kontaktes på 44 52 64 57 eller byg@herlev.dk. Der er kun åbent for personligt fremmøde efter aftale, og åbningstiderne er mandag, tirsdag og fredag kl. 9-14.", ["her_bygg"]),
  ],
}
FV_PAGE["herlev"] = {
  "kw": "fjernvarme herlev / vestforbrænding fjernvarme herlev pris 2026 / varmepumpe herlev",
  "evidence": "Vestforbrændings takstblad 2026, siden om fjernvarme i Herlev, nyheden om anden etape og fjernvarmedeklaration 2025, Herlev Kommunes varmeplan samt Forsyningstilsynets prisstatistik jan. 2026 (tjekket 30/11 2026).",
  "intro": "Naturgas er stadig den største varmekilde i Herlev Kommune (52,5 %), mens 31 % af de beboede parcel- og rækkehuse har fjernvarme. Nettet kommer fra Vestforbrænding, som graver sig gennem otte kvarterer frem mod 2030; sidst nyt er anden etape fra november 2026. Siden samler priser, kvarterer og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Hvad regningen består af:</strong> en fast del på 329,20 kr. pr. MWh op til 799 MWh, som Vestforbrænding beregner ud fra en forbrugsprognose, og en variabel del på 526,19 kr. pr. MWh med affaldsvarmeafgiften indregnet. Alle takster er med moms og gælder 2026. Et standardhus på 18,1 MWh lander på cirka 15.482 kr. årligt.", ["vfh_pris", "ft_pris"]),
    ("<strong>Hvis du vil kobles på:</strong> kampagnepris på stikledningen er 15.000 kr. i dag mod listeprisen på 45.000 kr. (op til 50 m fra skel, 2.500 kr. pr. ekstra meter, inkl. moms). Prisen stiger til 65.000 kr. fra nytår 2027. Unitten kan lejes som abonnement.", ["vfh_pris"]),
    ("<strong>Tidsplan pr. område:</strong> Hjortespring Øst (2025-2026), Hjortespring Vest (2026-2027), Tvedvangen Syd (2026-2028), Tvedvangen Nord (2027-2028), Musikkvarteret (2027-2029), Gammelgårdsvej (2028), Skinderskov (2029) og Hækmosen (2029-2030).", ["vfh_herlev"]),
    ("<strong>Nyt i november:</strong> mandag den 23. november 2026 gik Vestforbrænding og entreprenøren NCC i gang med etape 2. Her skal 1.700 kunder have et tilbud, og de første gravemaskiner kommer til Musikkvarteret/Eventyrkvarteret. Etape 1 er ifølge planen færdig i 2028.", ["vfh_etape2"]),
    ("<strong>Varmekilder:</strong> i den reviderede deklaration for 2025 udgør bioaffald 40,4 % og fossilt affald 35,9 % af energien, resten er naturgas (14,7 %), el (7,0 %) og gasolie (2,1 %). Vedvarende andel: 83,2 %. Energistyrelsen placerer varmen i gul kategori.", ["vfh_dekl"]),
  ],
  "local_take": "Med 15.482 kr. for standardhuset ligger Herlev 1.471 kr. under landsgennemsnittet på 16.953 kr. i Forsyningstilsynets januartal. Sidder der fjernvarme i huset, er der sjældent økonomi i at skifte. Fyrer du med gas, er første skridt at se, om din vej står på Vestforbrændings liste over kvarterer: gør den det, så vent med at bestille og få fjernvarmetilbuddet med i sammenligningen; gør den ikke, er en varmepumpe det oplagte næste valg.",
  "contact": ("Vestforbrænding", "44 85 70 00 · vestfor@vestfor.dk", "vfh_dekl"),
  "faq": [
    ("Hvad koster fjernvarme i Herlev i 2026?", "Cirka 15.482 kr. om året for et standardhus (130 m², 18,1 MWh) efter Forsyningstilsynets januartal. Det dækker en fast pris på 329,20 kr. og en variabel pris på 526,19 kr. pr. MWh med moms.", ["vfh_pris", "ft_pris"]),
    ("Hvornår kan jeg få fjernvarme i Herlev?", "Det afgøres af kvarteret. Otte områder er sat på en tidsplan mellem 2025 og 2030, og i anden etape får 1.700 kunder tilbuddet. Find din adresse på Vestforbrændings kort, og meld interesse, hvis den er med.", ["vfh_herlev", "vfh_etape2"]),
    ("Hvad koster det at blive tilsluttet fjernvarme i Herlev?", "Stikledningen er sat til 15.000 kr. i kampagneperioden (ellers 45.000 kr. for de første 50 meter fra skel), og fra 2027 stiger prisen til 65.000 kr. Er afstanden længere, koster hver ekstra meter 2.500 kr. Selve unitten kommer oveni.", ["vfh_pris"]),
  ],
}

FV_PRICES["albertslund"] = [("Albertslund Varmeværk", "2620", "21.986", "914")]
SOL_REG["albertslund"] = {
  "kw": "solceller albertslund / byggetilladelse solceller albertslund kommune / lokalplan solceller albertslund",
  "evidence": "Albertslund Kommunes sider om byggeri, gebyr og sagsbehandlingstid og om BBR, lokalplan 4.10 for rækkehusene i Albertslund Syd, DI Byggeris opgørelse af sagsbehandlingstider samt Byggeri og energis guide til solcelleanlæg (tjekket 1/12 2026).",
  "intro": "Albertslund Kommune har ingen særskilt solcelleside, så reglerne bygger på bygningsreglementet og din lokalplan. Her er hvornår du skal søge, hvad lokalplan 4.10 siger om rækkehusene i Albertslund Syd, og hvad en byggesag koster.",
  "sections": [
    ("Hvornår kræves byggetilladelse?", [
      ("ul", [
        ("<strong>Udgangspunkt:</strong> solceller på tagfladen kræver som regel ikke byggetilladelse, men ejeren har ansvaret for, at bygningsreglementets krav til brand, sikkerhed og afstand til skel (mindst 2,5 meter for boliger) overholdes.", ["bge_sol"]),
        ("<strong>Fem situationer med krav om tilladelse:</strong> anlæg på stativ på taget, anlæg der kræver ændring af tagkonstruktionen, anlæg på jorden, fritstående anlæg på jorden i sommerhusområder, der ikke overholder afstandskravet, og anlæg på bygninger som erhvervsbygninger, skoler og etageboliger.", ["bge_sol"]),
        ("<strong>BBR:</strong> ændrer du på bygningerne, har du som ejer pligt til at rette dine BBR-oplysninger.", ["alb_bbr"]),
      ]),
    ]),
    ("Lokalplan og rækkehuse", [
      ("p", "Kommunen minder om, at en lokalplan kan indeholde andre regler end bygningsreglementet, og du kan finde den gældende plan for din adresse i kommunens lokalplansøger. For rækkehusene i Albertslund Syd angiver lokalplan 4.10, at der kan etableres solcelle- og solfangeranlæg på alle tage, at tagene kun må dækkes med sort, plant tagmateriale som tagpap eller begrønnede tage, og at tage på carporte og affaldsskure kan bestå af solfangerpaneler eller være begrønnede. Bor du i en anden bebyggelse, skal du læse den lokalplan eller deklaration, der gælder dér.", ["alb_bygg", "alb_lp410", "bge_sol"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Byggesagsgebyret udregnes efter medgået tid til 600 kr. i timen, og der opkræves ét gebyr ved byggetilladelsen og ét ved sagens afslutning. Kommunen bestræber sig på at begynde sagsbehandlingen inden for 9 uger og træffe afgørelse typisk inden for 4 uger efter, at den har det nødvendige materiale, og en dispensation kan forlænge behandlingen med op til 4 måneder. DI Byggeri opgjorde den gennemsnitlige byggesagstid i Albertslund til 145 dage i 2025 mod 69 dage året før.", ["alb_bygg", "alb_di"]),
    ]),
  ],
  "faq": [
    ("Hvem kontakter jeg om byggesag i Albertslund?", "Henvendelser om byggesager og den gratis forhåndsdialog sendes til byggesag@albertslund.dk. Kommunens hovednummer er 43 68 68 68.", ["alb_bygg"]),
    ("Må jeg sætte solceller på mit rækkehus i Albertslund Syd?", "Lokalplan 4.10 for rækkehusene i Albertslund Syd siger, at der kan etableres solcelle- og solfangeranlæg på alle tage. Tjek alligevel din grundejerforening og din egen adresse i lokalplansøgeren, før du bestiller.", ["alb_lp410", "alb_bygg"]),
    ("Hvor lang tid tager en byggesag i Albertslund?", "Kommunen sigter mod at begynde sagsbehandlingen inden for 9 uger og afgøre sagen inden for 4 uger efter komplet materiale. Dispensation kan give op til 4 måneders forlængelse, og DI Byggeri opgjorde gennemsnittet til 145 dage i 2025.", ["alb_bygg", "alb_di"]),
  ],
}
FV_PAGE["albertslund"] = {
  "kw": "fjernvarme albertslund / albertslund forsyning fjernvarme pris 2026 / varmepumpe albertslund",
  "evidence": "Albertslund Forsynings takstblade for 2026 og 2027, fjernvarmedeklaration 2025, siden om lavtemperaturfjernvarme, Albertslund Kommunes varmeplan 2022 samt Forsyningstilsynets prisstatistik jan. 2026 (tjekket 1/12 2026).",
  "intro": "98 % af parcel- og rækkehusene i Albertslund Kommune har fjernvarme, men Albertslund Varmeværk lå i Forsyningstilsynets januarstatistik på 21.986 kr. for standardhuset, 5.033 kr. over landsgennemsnittet. Her er taksterne for 2026 og 2027, varmekilderne og hvad det betyder, hvis du overvejer en varmepumpe.",
  "status": [
    ("<strong>Pris i januar 2026:</strong> Forsyningstilsynet opgør standardhuset (130 m², 18,1 MWh) til 21.986 kr. om året inkl. moms og varmeprisen til 914 kr. pr. MWh. Prisen er 1.501 kr. (7,3 %) højere end i januar 2025 og 6.521 kr. (42,2 %) højere end i januar 2023.", ["ft_pris"]),
    ("<strong>Takst 2026 (inkl. moms):</strong> en kW-takst på 2.469,60 kr. pr. kW om året, en målertakst på 328,93 kr. om året og en variabel varmepris, som skifter fra måned til måned, fra 1.014,26 kr. pr. MWh i januar til 716,05 kr. i juli.", ["alb_fv26"]),
    ("<strong>Takst 2027 (inkl. moms):</strong> kW-taksten stiger til 2.521,50 kr. pr. kW, mens målertaksten falder til 260,80 kr. Varmeprisen går fra 988,28 kr. pr. MWh i januar til 638,83 kr. i august.", ["alb_fv27"]),
    ("<strong>Varmekilder:</strong> deklarationen for 2025 viser træpiller 38,1 %, flis 26,5 %, bioaffald 17,0 %, fossilt affald 8,2 %, naturgas 4,9 %, el 2,9 %, halm 1,6 % og gasolie 0,7 %. 94 % er CO₂-neutrale brændsler, udledningen er 4,0 kg CO₂-ækvivalenter pr. GJ (11,1 med affaldets emissioner), og varmen er grøn i Energistyrelsens rangering.", ["alb_dekl"]),
    ("<strong>Lavtemperatur:</strong> i Albertslund bliver lavtemperaturfjernvarmen 60 grader mod typisk 80 grader eller mere i traditionelle net. Forsyningen peger på, at det giver mindre energitab i rørene og passer bedst til velisolerede bygninger.", ["alb_lt"]),
    ("<strong>Tilslutning og anlæg:</strong> nye tilslutninger betaler 42,83 kr. pr. m² nyt opvarmet areal inkl. moms, og ledningsarbejde på egen grund afregnes efter faktiske udgifter. Forsyningen tilbyder desuden en serviceordning (TAO), hvor den installerer og vedligeholder dit fjernvarmeanlæg; for private koster den 2.377,37 kr. om året plus 61,27 kr. pr. MWh i 2026.", ["alb_fv26", "alb_fv27"]),
  ],
  "local_take": "Fjernvarmen er næsten enerådende i Albertslund, og med 21.986 kr. er standardhuset dyrere end landsgennemsnittet på 16.953 kr. Har du allerede fjernvarmestik, betaler du de faste takster, selv om du ikke aftager varme, og udtræden kræver 18 måneders varsel ifølge 2027-takstbladet. Regn derfor hele økonomien igennem, før du overvejer en varmepumpe. For de få huse uden fjernvarme er en varmepumpe det naturlige valg, og kommunen anbefaler selv en grøn individuel løsning dér.",
  "contact": ("Albertslund Forsyning", "43 68 68 88 · forsyning@albertslund.dk", "alb_fv"),
  "faq": [
    ("Hvad koster fjernvarme i Albertslund i 2026?", "Forsyningstilsynet opgør et standardhus på 130 m² med 18,1 MWh til 21.986 kr. om året inkl. moms i januar 2026. Taksten består af en kW-takst, en målertakst og en varmepris, der skifter fra måned til måned.", ["ft_pris", "alb_fv26"]),
    ("Kan jeg melde mig ud af fjernvarmen i Albertslund?", "Takstbladet for 2027 oplyser, at udtræden af varmeforsyningen kræver 18 måneders varsel, og at ejendomme med etableret fjernvarmestik betaler de faste takster, selv om der ikke aftages fjernvarme.", ["alb_fv27"]),
    ("Hvor kommer fjernvarmen i Albertslund fra?", "Albertslund Forsyning har købt varmen hos VEKS siden 1987, og deklarationen for 2025 viser, at træpiller (38,1 %) og flis (26,5 %) er de største kilder, efterfulgt af bioaffald (17,0 %).", ["alb_vp", "alb_dekl"]),
  ],
}
FV_PRICES["glostrup"] = [("Glostrup Varme A/S", "2600", "20.998", "433")]
SOL_REG["glostrup"] = {
  "kw": "solceller glostrup / byggetilladelse solceller glostrup kommune / lokalplan solceller glostrup",
  "evidence": "Glostrup Kommunes sider om solenergianlæg, solenergi og retningslinjer samt byggesagsbehandling og gebyr (tjekket 1/12 2026).",
  "intro": "I Glostrup Kommune kræver solceller på enfamiliehuse, dobbelthuse og rækkehuse som udgangspunkt ikke byggetilladelse, men anlægget skal indberettes til BBR, overholde bygningsreglementet og lokalplanen og holde mindst 2,5 meter til skel. Her er hvad du skal tjekke, og hvad en byggesag koster.",
  "sections": [
    ("Hvornår skal du søge byggetilladelse?", [
      ("ul", [
        ("<strong>Terræn:</strong> solanlæg, der står på jorden, kræver altid byggetilladelse.", ["glo_sol", "glo_sol2"]),
        ("<strong>Konstruktion og brand:</strong> du skal søge, hvis anlægget belaster de bærende konstruktioner (en ændring af lastvirkningen på under 5 % med uændret statik regnes ikke som en ændring) eller påvirker brandsikkerheden.", ["glo_sol", "glo_sol2"]),
        ("<strong>Byggeret:</strong> overskrider anlægget byggeretten i BR18 kapitel 8, fx højde og byggelinjer, kræves der også tilladelse. Ansøgningen sendes via Byg og Miljø.", ["glo_sol"]),
      ]),
    ]),
    ("Lokalplan, retningslinjer og BBR", [
      ("p", "Er din ejendom omfattet af en lokalplan, byplanvedtægt eller servitut, skal anlægget leve op til kravene dér, fx om tagmaterialer, blanke og reflekterende overflader, byggelinjer og højder. Glostrup Kommune har retningslinjer for opsætning af solanlæg, som er skrevet ind i visse lokalplaner og dér er gældende regler. Kommunens anbefalinger kan læses på siden om solenergi. Kommunen anbefaler antirefleksbehandling for at undgå nabogener, og uanset om der kræves tilladelse, skal det indberettes til BBR med effekt, areal, fabrikat, opførelsesår og situationsplan.", ["glo_sol", "glo_sol2"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "En byggetilladelse til bl.a. enfamiliehuse, dobbelthuse og rækkehuse koster et fast gebyr på 1.210 kr., som opkræves, når afgørelsen udstedes, og kommunen opkræver ét gebyr pr. sag. Kommunen oplyser ca. 5-6 uger for byggetilladelser, ca. 6-8 uger for plansager og ca. 6-12 uger for dispensationer, regnet fra et fuldt oplyst ansøgningsmateriale. Sagsbehandlingstiden øges, hvis sagen kræver dispensation eller partshøring.", ["glo_gebyr"]),
    ]),
  ],
  "faq": [
    ("Hvem kontakter jeg om byggesag i Glostrup?", "Team Byg kan kontaktes på byg@glostrup.dk eller 43 23 61 71. Telefontiden er mandag til fredag kl. 10-12, og BBR-oplysninger sendes til bbr@glostrup.dk.", ["glo_sol", "glo_gebyr"]),
    ("Hvad skal jeg oplyse til BBR om mit solanlæg i Glostrup?", "Effekt i kW, anlæggets areal, fabrikat, opførelsesår og en situationsplan med placeringen. Du kan indberette via bbr.dk/ret eller på mail til bbr@glostrup.dk.", ["glo_sol", "glo_sol2"]),
    ("Hvor lang tid tager en byggesag i Glostrup?", "Kommunen oplyser ca. 5-6 uger for byggetilladelser og ca. 6-12 uger for dispensationer, regnet fra komplet materiale. Tiden kan variere henover året, og i sommerferien eller det tidlige forår kan den blive forlænget.", ["glo_gebyr"]),
  ],
}
FV_PAGE["glostrup"] = {
  "kw": "fjernvarme glostrup / glostrup forsyning fjernvarme pris 2026 / varmepumpe glostrup",
  "evidence": "Glostrup Forsynings prisnyhed for 2026, sider om tidsplan, tilmeldinger og PLUS og BASIS, fjernvarmedeklaration 2025 samt Forsyningstilsynets prisstatistik jan. 2026 (tjekket 1/12 2026).",
  "intro": "Gas og fjernvarme fylder tilsammen 85 % af opvarmningen i Glostrup Kommune, og fjernvarmen er på vej ud til resten af kommunen frem mod 2027. Her er priserne, de to tilslutningsmodeller PLUS og BASIS, varmekilderne og sammenligningen med en varmepumpe.",
  "status": [
    ("<strong>Pris i januar 2026:</strong> Forsyningstilsynet opgør standardhuset (130 m², 18,1 MWh) hos Glostrup Varme til 20.998 kr. om året inkl. moms og varmeprisen til 433 kr. pr. MWh. Forsyningen oplyser selv, at en PLUS-kunde betaler 23.638 kr. i 2026 mod 23.731 kr. i 2025. De to tal er opgjort hver for sig.", ["ft_pris", "glo_fv_pris"]),
    ("<strong>Takst 2026 (inkl. moms):</strong> forbrugsbidraget er 120,50 kr. pr. GJ, administrationsbidraget 1.053,50 kr. om året og det faste bidrag 930,25 kr. pr. kW. PLUS-kunder betaler desuden 375 kr. pr. måned i abonnementsbidrag.", ["glo_fv_pris"]),
    ("<strong>PLUS eller BASIS:</strong> som PLUS-kunde kan du blive tilsluttet for 0 kr., og forsyningen ejer og vedligeholder fjernvarmeanlægget; som BASIS-kunde køber og ejer du selv anlægget. Begge modeller har 13 meter stikledning inkluderet, de næste 10 meter koster 2.762 kr. pr. meter (maksimalt 27.620 kr.), og kampagneperioden giver 25.000 kr. i rabat.", ["glo_fv_plus"]),
    ("<strong>Udbygningen:</strong> udvidelsen omfatter 2.700 ejendomme, de første fik fjernvarme i 2022, og projektet løber frem mod 2027. I hvert udbygningsområde skal mindst 40 % have underskrevet en kundeaftale, før arbejdet går i gang, og syd for jernbanen er det Brøndby Fjernvarme, du skal kontakte.", ["glo_fv_tid", "glo_fv_status"]),
    ("<strong>Varmekilder:</strong> VEKS leverer fjernvarmen, og deklarationen for 2025 viser træpiller 37,8 %, flis 26,3 %, bioaffald 16,8 %, fossilt affald 8,1 %, naturgas 4,9 %, el 3,6 %, halm 1,6 % og gasolie 0,7 %. 94 % er CO₂-neutrale brændsler, udledningen er 3,6 kg CO₂-ækvivalenter pr. GJ (10,0 med affaldets emissioner), og varmen er grøn i Energistyrelsens rangering.", ["glo_dekl", "glo_veks"]),
  ],
  "local_take": "Glostrup Varmes pris er 20.998 kr. for standardhuset i Forsyningstilsynets januarstatistik, 4.045 kr. over landsgennemsnittet på 16.953 kr. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. Fyrer du med gas, så find først ud af, om din adresse ligger i et udbygningsområde, og få PLUS- eller BASIS-tilbuddet med i sammenligningen; ligger den uden for planen, er en varmepumpe det naturlige alternativ til gasfyret.",
  "contact": ("Glostrup Forsyning", "43 20 80 20 · forsyning@glostrupforsyning.dk", "glo_fv_pris"),
  "faq": [
    ("Hvad koster fjernvarme i Glostrup i 2026?", "Forsyningstilsynet opgør standardhuset hos Glostrup Varme til 20.998 kr. om året i januar 2026. Taksten består af et forbrugsbidrag på 120,50 kr. pr. GJ, et administrationsbidrag på 1.053,50 kr. og et fast bidrag på 930,25 kr. pr. kW, alt inkl. moms.", ["ft_pris", "glo_fv_pris"]),
    ("Hvad er forskellen på PLUS og BASIS i Glostrup?", "Som PLUS-kunde ejer og servicerer forsyningen anlægget i dit hus, og du betaler et abonnementsbidrag. Som BASIS-kunde køber og ejer du selv anlægget og står for vedligeholdelsen. I begge tilfælde er de første 13 meter stikledning inkluderet.", ["glo_fv_plus"]),
    ("Hvornår kan jeg få fjernvarme i Glostrup?", "Det afhænger af dit udbygningsområde: udvidelsen af fjernvarmen løber frem til og med 2027, og arbejdet går i gang, når mindst 40 % i området har underskrevet en kundeaftale. Slå din adresse op på forsyningens kort.", ["glo_fv_tid", "glo_fv_status"]),
  ],
}

FV_PRICES["noerresundby"] = [("Aalborg Varme A/S (januar 2026)", "9000", "20.348", "956")]
SOL_REG["noerresundby"] = {
  "kw": "solceller nørresundby / byggetilladelse solceller aalborg kommune / solceller stigsborg",
  "evidence": "Aalborg Kommunes vejledning til byggetilladelse og gebyrside samt BBR-tal for kommunen (tjekket 2/12 2026).",
  "intro": "I Nørresundby gælder Aalborg Kommunes byggeregler. Udskiftning af tagbeklædning kræver som udgangspunkt ikke byggetilladelse, men lokalplan og deklarationer kan alligevel stille krav, og timeprisen er 710 kr., hvis der opstår en byggesag. Her er det, du skal tjekke, før du bestiller.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Som udgangspunkt ikke</strong> ved udskiftning af tagbeklædning, døre, vinduer og facade, så længe arbejdet overholder bygningsreglement, lokalplan og tinglyste deklarationer.", ["ns_byg"]),
        ("<strong>Søg tilladelse</strong> til nye huse, tilbygninger, kviste der udvider etagearealet, og når anlægget ikke overholder lokalplan, deklaration eller bygningsreglementet.", ["ns_byg"]),
        ("<strong>Tjek lokalplanen først:</strong> nogle planer og servitutter kræver ansøgning eller bestemmer materialet, også når byggeloven ikke gør det.", ["ns_byg"]),
      ]),
    ]),
    ("Gebyr og kontakt", [
      ("p", "Byggesager afregnes i 2026 efter medgået tid til 710 kr. i timen, eller som et fast gebyr på 710 kr. for visse mindre sekundære bygninger, der overholder byggeretten. Gebyret opkræves typisk i to rater, og den første time i en forhåndsdialog faktureres ikke. Teknik og Miljø har adresse på Stigsborg Brygge 105 i Nørresundby.", ["ns_gebyr", "ns_varmeplan"]),
    ]),
  ],
  "faq": [
    ("Kræver solceller på taget i Nørresundby byggetilladelse?", "Som udgangspunkt ikke, når der er tale om udskiftning af tagbeklædning. Du skal stadig overholde lokalplan og bygningsreglement, og du skal søge, hvis anlægget afviger fra dem, eller hvis arbejdet tæller som tilbygning.", ["ns_byg"]),
    ("Hvad koster byggesagsbehandling i Aalborg Kommune?", "710 kr. i timen i 2026, og 710 kr. i fast gebyr for visse mindre sekundære bygninger, der overholder byggeretten. Første time i en forhåndsdialog er gratis.", ["ns_gebyr"]),
    ("Hvor ligger byggesagsafdelingen?", "Teknik og Miljø holder til på Stigsborg Brygge 105, 9400 Nørresundby. Byggeri træffes på 99 82 82 00 og byggeri@aalborg.dk.", ["ns_byg", "ns_varmeplan"]),
  ],
}
FV_PAGE["noerresundby"] = {
  "kw": "fjernvarme nørresundby / aalborg varme pris 2026 / varmepumpe nørresundby",
  "evidence": "Aalborg Kommunes varmeplan og varmeforsyningsside, Aalborg Forsynings takstblad 1. marts 2026 og Forsyningstilsynets prisstatistik januar 2026 (tjekket 2/12 2026).",
  "intro": "Nørresundby ligger i det centrale fjernvarmeområde hos Aalborg Varme, og næsten ni ud af ti parcel- og rækkehuse i kommunen har allerede fjernvarme. Her er prisen, taksterne og hvad varmeplanen siger om yderligere udbygning.",
  "status": [
    ("<strong>Pris i januar 2026:</strong> Forsyningstilsynet opgør standardhuset (130 m², 18,1 MWh) hos Aalborg Varme A/S til 20.348 kr. om året inkl. moms og varmeprisen til 956 kr. pr. MWh, mod 16.953 kr. for et standardhus på landsplan.", ["ft_pris"]),
    ("<strong>Takst fra 1. marts 2026 (inkl. moms):</strong> energiprisen er 0,956 kr. pr. kWh, abonnementet 1.220 kr. om året for typiske boliger (610 kr. for boliger på højst 50 m²) og effektbidraget 14 kr. pr. m² beregningsareal. Tilslutning af et enfamiliehus med op til 15 m stik og højst 500 m² koster 29.500 kr. ifølge takstbladet.", ["ns_takst"]),
    ("<strong>Udbygning:</strong> kommunen vurderer ikke, at der er grundlag for yderligere fjernvarmeudbygning på nuværende tidspunkt, ud over konverteringen i Ajstrup. Nørresundby er allerede en del af det centrale net.", ["ns_varmeplan"]),
    ("<strong>Tilslutningspligt:</strong> kommuner kan ikke pålægge ny tilslutningspligt efter 1. januar 2019, men ældre pålæg kan stadig gælde på den enkelte ejendom. Jordvarme kræver tilladelse.", ["ns_varme"]),
  ],
  "local_take": "Aalborg Varmes standardhus koster 20.348 kr. om året i januarstatistikken, cirka 3.400 kr. over landsgennemsnittet. Har du allerede stik i Nørresundby, er en varmepumpe som erstatning sjældent det første, du bør regne på. Ligger din adresse uden for nettet, peger kommunen selv på en individuel løsning som en varmepumpe.",
  "contact": ("Aalborg Forsyning (Aalborg Varme)", "99 82 82 99 · Norbis Park 100, 9310 Vodskov", "ns_fvpris"),
  "faq": [
    ("Hvad koster fjernvarme fra Aalborg Varme i 2026?", "Forsyningstilsynet opgør standardhuset til 20.348 kr. om året inkl. moms i januar 2026. Takstbladet fra 1. marts sætter energiprisen til 0,956 kr. pr. kWh inkl. moms plus abonnement og effektbidrag.", ["ft_pris", "ns_takst"]),
    ("Udbygges fjernvarmen til flere områder omkring Nørresundby?", "Kommunen skriver, at der ved udgangen af 2025 kun gennemføres konverteringen i Ajstrup blandt de områder, der blev screenet, og at der ikke vurderes at være mulighed for yderligere udbygning lige nu.", ["ns_varmeplan"]),
  ],
}

FV_PRICES["ringsted"] = [("RINGSTED FJERNVARME A/S (januar 2026)", "4100", "14.064", "570")]
SOL_REG["ringsted"] = {
  "kw": "solceller ringsted / byggetilladelse solceller ringsted kommune / solceller tag ringsted",
  "evidence": "Ringsted Kommuneplan 2021-2033 retningslinje 6.11 om solenergianlæg samt kommunens side om sagsbehandlingstider og bygningsgebyr (tjekket 2/12 2026).",
  "intro": "I Ringsted Kommune kan solceller lagt direkte på tagfladen som udgangspunkt sættes op uden tilladelse, også når lokalplanen styrer tagmaterialet. Gebyret er afskaffet. Her er undtagelserne og sagsbehandlingstiden, hvis du alligevel skal søge.",
  "sections": [
    ("Reglerne på taget", [
      ("ul", [
        ("<strong>Direkte på tagfladen:</strong> som udgangspunkt ingen tilladelse, selv om lokalplanen har bestemmelser om tagmaterialer. Der må dækkes svarende til højst halvdelen af en tagflade uden dispensation.", ["ri_sol"]),
        ("<strong>Skråtstillet på tagfladen:</strong> her kræves tilladelse.", ["ri_sol"]),
        ("<strong>Bevaringsværdige og fredede bygninger:</strong> solcellepaneler og solfangere må ikke opsættes.", ["ri_sol"]),
        ("<strong>På terræn:</strong> ikke i byzone. Ved en enkelt ejendom i landzone kræves som udgangspunkt landzonetilladelse, typisk med krav om afskærmende beplantning.", ["ri_sol"]),
      ]),
    ]),
    ("Gebyr og tid", [
      ("p", "Byggesagsgebyret blev afskaffet pr. 1. januar 2017. Servicemålet er op til 35 dage for simpelt byggeri og enfamiliehuse og 49 dage for etage- og erhvervsbyggeri, fra sagen er fuldt oplyst. Byggesag træffes hos Center for Klima og Vækst, Rønnedevej 9, på byggesager@ringsted.dk eller 57 62 63 44.", ["ri_gebyr"]),
    ]),
  ],
  "faq": [
    ("Må jeg lægge solceller på taget uden tilladelse i Ringsted?", "Ja, som udgangspunkt, når anlægget ligger direkte på tagfladen og dækker højst halvdelen af fladen. Skråtstillede anlæg kræver tilladelse, og bevaringsværdige eller fredede bygninger er undtaget.", ["ri_sol"]),
    ("Koster en byggesag noget i Ringsted?", "Nej. Gebyret er afskaffet for sager, kommunen er begyndt at behandle efter 31. december 2016.", ["ri_gebyr"]),
  ],
}
FV_PAGE["ringsted"] = {
  "kw": "fjernvarme ringsted / ringsted forsyning pris 2026 / varmepumpe ringsted",
  "evidence": "Ringsted Kommuneplan 2026-2038 om varmeforsyning, Ringsted Forsynings takst- og tilmeldingssider samt Forsyningstilsynets prisstatistik januar 2026 (tjekket 2/12 2026).",
  "intro": "Kun en tredjedel af parcel- og rækkehusene i Ringsted Kommune har fjernvarme, men nettet udbygges i Benløse frem mod 2028, og Kværkeby er i dialog. Her er prisen, tilslutningskravet og hvornår en varmepumpe er det rigtige spor.",
  "status": [
    ("<strong>Pris i januar 2026:</strong> Forsyningstilsynet opgør standardhuset (130 m², 18,1 MWh) hos RINGSTED FJERNVARME A/S til 14.064 kr. om året inkl. moms og varmeprisen til 570 kr. pr. MWh – under landsgennemsnittet på 16.953 kr.", ["ft_pris"]),
    ("<strong>Benløse:</strong> ca. 2.500 boliger er udlagt til fjernvarme, og antallet af fjernvarmeforsynede ejendomme ventes at stige fra ca. 8.000 til ca. 11.000 frem mod 2028. I hvert energidistrikt skal mindst 60 % være tilmeldt, før der graves.", ["ri_varme", "ri_benloese"]),
    ("<strong>Kværkeby:</strong> tilmelding er åbnet, men projektet afventer endelig godkendelse og et tilstrækkeligt antal aftaler.", ["ri_kvaerkeby"]),
    ("<strong>Mål i kommuneplanen:</strong> fjernvarmen skal være 100 % baseret på vedvarende energi i 2030, og boligopvarmning med naturgas skal ophøre senest i 2035.", ["ri_varme"]),
  ],
  "local_take": "Ringsted Fjernvarmes standardhus koster 14.064 kr. om året i januarstatistikken, under landsgennemsnittet. Har du allerede stik, er en varmepumpe sjældent det første valg. Fyrer du med gas i Benløse eller Kværkeby, så spørg forsyningen, om din adresse indgår i udbygningen, før du bestiller en varmepumpe; ligger du uden for planen, er varmepumpen et reelt alternativ.",
  "contact": ("Ringsted Forsyning (Ringsted Fjernvarme)", "69 89 80 00 · info@ringstedforsyning.dk", "ri_takst"),
  "faq": [
    ("Hvad koster fjernvarme i Ringsted i 2026?", "Forsyningstilsynet opgør standardhuset hos Ringsted Fjernvarme til 14.064 kr. om året inkl. moms i januar 2026, og MWh-prisen til 570 kr.", ["ft_pris"]),
    ("Hvornår kommer fjernvarmen til Benløse og Kværkeby?", "Benløse udbygges etapedelt frem mod 2028, hvis mindst 60 % i energidistriktet tilmelder sig. I Kværkeby er tilmelding åbnet, men projektet er ikke endeligt godkendt.", ["ri_benloese", "ri_kvaerkeby", "ri_varme"]),
  ],
}

FV_PRICES["ishoej"] = [("Ishøj Varmeværk", "2635", "21.161", "750")]
FV_PRICES["smoerumnedre"] = [("Smørum Kraftvarme", "2765", "7.226", "273")]
SOL_REG["ishoej"] = {
  "kw": "solceller ishøj / byggetilladelse solceller ishøj kommune / lokalplan solceller ishøj",
  "evidence": "Ishøj Kommunes sider om byggeri og solceller samt takstblad for byggesagsbehandling 2026 (tjekket 3/12 2026).",
  "intro": "Ishøj Kommune beder dig undersøge lokalplan, deklarationer og husets udseende, før du sætter solceller op, og kræver byggetilladelse til anlæg på jorden, på bygninger som etageboliger og til anlæg uden for byggeretten. Her er reglerne, gebyret og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Ingen tilladelse:</strong> anlægget sidder på og parallelt med tagfladen på enfamiliehuse, rækkehuse, udhuse m.m. og overholder byggeretten, eller det står på stativ på et fladt tag på enfamiliehuse, sommerhuse, rækkehuse og udhuse inden for byggeretten og uden at være væsentligt i størrelse og omfang i forhold til omgivelserne.", ["ish_sol"]),
        ("<strong>Tilladelse:</strong> anlæg på jorden, anlæg på erhvervsbygninger, skoler, ridehaller og etageboliger, og anlæg uden for byggeretten, fx på et carporttag, der er eller bliver højere end 2,5 meter inden for 2,5 meter fra skel.", ["ish_sol"]),
        ("<strong>BBR:</strong> når solcelleanlægget er installeret, skal du altid meddele det til BBR.", ["ish_sol"]),
      ]),
    ]),
    ("Det anbefaler kommunen", [
      ("p", "Kommunen anbefaler, at panelerne ligger parallelt med eller er integreret i tagfladen, at de er antirefleksbehandlede eller har en mat overflade, og at rammerne er sorte. Den foreslår også, at du tænker på tagvinduer og skorstene, så anlægget får et harmonisk udtryk. Husk, at det er dit ansvar at overholde lokalplaner, tinglyste deklarationer og fredninger, også selv om anlægget ikke kræver tilladelse.", ["ish_sol"]),
    ]),
    ("Ansøgning og sagsbehandlingstid", [
      ("p", "Kommunen beder om en ansøgning med farve på rammerne, placering af panelerne på tagfladen (gerne på et luftfoto), oplysning om anlæggets størrelse og refleksion, og fuldmagt fra alle ejere, hvis du ikke selv er ejer. En tilladelse vil have som betingelse, at panelerne ikke reflekterer, og at rammerne er sorte. En tilladelse efter planloven, herunder lokalplaner, er gratis. Før en dispensation skal der normalt holdes naboorientering. Kommunen oplyser en aktuel sagsbehandlingstid på op til 6 uger fra sagen er tilstrækkeligt oplyst, og ved dispensation tilkommer yderligere 14 dage.", ["ish_sol"]),
    ]),
    ("Gebyr og forhåndsdialog", [
      ("p", "Solenergianlæg hører under øvrigt byggeri i kommunens takstblad for 2026, der tager 700 kr. i timen. Gebyret faktureres, når afgørelsen meddeles, og igen, når sagen afsluttes. Den første forhåndsdialog med kommunen er gratis, og ansøgningen kan sendes på mail til byg@ishoj.dk eller med post til kommunen.", ["ish_gebyr", "ish_sol"]),
    ]),
  ],
  "faq": [
    ("Hvor lang tid tager en byggesag i Ishøj?", "Kommunen oplyser en aktuel sagsbehandlingstid på op til 6 uger, regnet fra sagen er tilstrækkeligt oplyst, og 14 dage ekstra ved dispensation. Byg i Ishøj Kommune kan kontaktes på 43 57 75 10 eller byg@ishoj.dk. Du kan sende ansøgningen på mail til byg@ishoj.dk eller med post til Ishøj Store Torv 20, 2635 Ishøj.", ["ish_sol"]),
    ("Hvad skal jeg tjekke, før jeg bestiller solceller i Ishøj?", "Lokalplan og tinglyste deklarationer, regler om husets udseende, om huset er fredet eller bevaringsværdigt, højden mod skel, risikoen for genskin hos naboerne og om taget kan klare den øgede belastning.", ["ish_sol"]),
    ("Kan jeg sætte solceller på stativ på mit flade tag i Ishøj?", "Ja, uden byggetilladelse på enfamiliehuse, rækkehuse og udhuse, hvis anlægget overholder byggeretten og ikke er væsentligt i størrelse og omfang i forhold til omgivelserne.", ["ish_sol"]),
  ],
}
FV_PAGE["ishoej"] = {
  "kw": "fjernvarme ishøj / ishøj forsyning fjernvarme pris 2026 / varmepumpe ishøj",
  "evidence": "Ishøj Varmeværks takstblad 2026, Ishøj Forsynings sider om udbygning og tilmelding, VEKS' fjernvarmedeklaration 2025 samt Forsyningstilsynets prisstatistik jan. 2026 (tjekket 3/12 2026).",
  "intro": "Naturgas er stadig den mest udbredte opvarmning i Ishøj Kommune, og fjernvarmen fra Ishøj Varmeværk lå i Forsyningstilsynets januarstatistik på 21.161 kr. for standardhuset, 4.208 kr. over landsgennemsnittet. Her er taksten, tilslutningsprisen, varmekilderne og hvad det betyder for en varmepumpe.",
  "status": [
    ("<strong>Pris i januar 2026:</strong> Forsyningstilsynet opgør standardhuset (130 m², 18,1 MWh) til 21.161 kr. om året inkl. moms og varmeprisen til 750 kr. pr. MWh, nr. 309 af 374 værker. Prisen er 5.135 kr. (32,0 %) højere end i januar 2025.", ["ft_pris"]),
    ("<strong>Takst 2026 (inkl. moms):</strong> varmen koster 750 kr. pr. MWh, det faste ledningsbidrag er 5.937,50 kr. om året for små kunder, og administrationsbidraget er 1.648,75 kr. Vælger du unitordningen, hvor forsyningen ejer og servicerer anlægget, koster den 3.435 kr. om året.", ["ish_fv_takst"]),
    ("<strong>Tilslutning:</strong> i udpegede fjernvarmeområder betaler små kunder et stikledningsbidrag på 5.750 kr. om året i 10 år eller 57.500 kr. kontant, begge inkl. moms. Takstbladets eksempel for første år lyder på 16.771,25 kr. i faste bidrag og afdrag med abonnement (model A) og 13.336,25 kr. uden (model B), uden varmeforbrug.", ["ish_fv_takst"]),
    ("<strong>Udbygningen:</strong> forsyningen udvider nettet i etaper og har åbent for tilmelding i bl.a. Ørnekærs og Vibeholms Vænge, Pilegårds Vænge, Jægerbuen og Vejlebrovej, Ishøj Landsby, Vestervang, Torslunde og flere villakvarterer. Området ved stranden står som område 5.", ["ish_fv_omr"]),
    ("<strong>Varmekilder:</strong> VEKS leverer varmen, og deklarationen for 2025 viser træpiller 38,6 %, flis 26,9 %, bioaffald 17,2 %, fossilt affald 8,3 %, naturgas 5,0 %, el 1,7 %, halm 1,6 % og gasolie 0,7 %. 94 % er CO₂-neutrale brændsler, udledningen er 3,5 kg CO₂-ækvivalenter pr. GJ (9,5 med affaldets emissioner), og varmen er grøn i Energistyrelsens rangering.", ["ish_dekl"]),
    ("<strong>Opsigelse:</strong> ønsker du at stoppe, koster nedtagning af forsyningens unit 5.000 kr. og afbrydelse af stikledningen i vej 37.500 kr., plus eventuelt resterende stikledningsbidrag.", ["ish_fv_takst"]),
  ],
  "local_take": "Ishøj Varmeværks pris er 21.161 kr. for standardhuset i Forsyningstilsynets januarstatistik, 4.208 kr. over landsgennemsnittet på 16.953 kr. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. Fyrer du med gas, så find først ud af, om din adresse ligger i et område, der er åbent for tilmelding, og læg stikledningsbidraget og de faste takster ind i sammenligningen; ligger den uden for planen, er en varmepumpe det naturlige alternativ til gasfyret.",
  "contact": ("Ishøj Forsyning", "43 53 26 35 · info@ishojforsyning.dk", "ish_fv_omr"),
  "faq": [
    ("Hvad koster fjernvarme i Ishøj i 2026?", "Forsyningstilsynet opgør et standardhus på 130 m² til 21.161 kr. om året inkl. moms i januar 2026. Taksten består af varmeprisen på 750 kr. pr. MWh, et fast ledningsbidrag på 5.937,50 kr. og et administrationsbidrag på 1.648,75 kr.", ["ft_pris", "ish_fv_takst"]),
    ("Hvad er forskellen på model A og B i Ishøj?", "I model A har du abonnement, så Ishøj Forsyning ejer og servicerer fjernvarmeanlægget, og abonnementet koster 3.435 kr. om året. I model B har du ikke abonnement, og du er selv ansvarlig for de indvendige installationer.", ["ish_fv_takst", "ish_fv_tilmeld"]),
    ("Hvad koster det at få fjernvarme i Ishøj?", "I udpegede områder betaler små kunder 5.750 kr. om året i 10 år eller 57.500 kr. kontant i stikledningsbidrag inkl. moms. I områder, hvor nettet allerede er udbygget, kontakter du forsyningen for et tilbud beregnet efter de forventede faktiske omkostninger.", ["ish_fv_takst"]),
  ],
}
SOL_REG["smoerumnedre"] = {
  "kw": "solceller smørum / solceller smørumnedre / byggetilladelse solceller egedal kommune",
  "evidence": "Egedal Kommunes sider om solceller og byggesagsgebyr samt Danmarks Statistiks BY3-tal for Smørumnedre (tjekket 3/12 2026).",
  "intro": "Smørumnedre ligger i tre kommuner, så start med at finde ud af, hvor din adresse ligger. I Egedal Kommune er det dit ansvar at overholde lokalplan og bygningsreglement, og kommunen tager 805 kr. i timen for en byggesag. Her er reglerne og hvem du kontakter.",
  "sections": [
    ("Hvilken kommune bor du i?", [
      ("p", "Smørumnedre-byområdet har i alt 21.918 indbyggere, hvoraf 10.835 bor i Egedal Kommune, 8.663 i Ballerup Kommune og 2.420 i Furesø Kommune. Reglerne nedenfor gælder Egedal Kommune. Bor du i den del af byområdet, der ligger i Ballerup eller Furesø, er det den kommunes byggesag, du skal kontakte.", ["dst_by3"]),
    ]),
    ("Dit ansvar og dispensation i Egedal", [
      ("ul", [
        ("Du skal selv sikre, at anlægget overholder gældende lokalplaner, bygningsreglement og tinglyste deklarationer, også når der ikke er behov for en tilladelse.", ["ege_sol"]),
        ("Står der i en deklaration eller lokalplan, hvilken tagbelægning der må bruges, eller at den ikke må være reflekterende, skal du søge dispensation.", ["ege_sol"]),
        ("Placerer du anlægget på terræn, kræver det byggetilladelse.", ["ege_sol"]),
      ]),
    ]),
    ("Ansøgning, nabohøring og gebyr", [
      ("p", "Kommunen vil have en ansøgning med begrundelse, fuldmagt hvis du ikke er ejer, facadetegning og tagplan med anlægget indtegnet, anlæggets areal og kWh, oplysninger om glans, refleksion og farve på rammer og et datablad for solcellerne. Ansøgningen sendes normalt i nabohøring. Gebyret afregnes efter anvendt tid til 805 kr. i timen fra 1. januar 2026 i to rater, og det første formøde med kommunen koster ikke noget.", ["ege_sol", "ege_gebyr"]),
    ]),
  ],
  "faq": [
    ("Hvor lang tid tager nabohøringen i Egedal?", "Kommunens solcelleside oplyser ingen frist, men skriver, at den normalt skal sende ansøgningen i nabohøring, før den kan behandles. Spørg byggesagsafdelingen, hvis du er i tvivl.", ["ege_sol"]),
    ("Hvad skal en solcelleansøgning indeholde i Egedal?", "Ansøgning med begrundelse, fuldmagt hvis du ikke er ejer, facadetegning og tagplan med anlægget, areal og kWh, størrelse og placering, glans og refleksion, farve på rammerne og datablad for solcellerne.", ["ege_sol"]),
    ("Hvem kontakter jeg om solceller i den del af Smørumnedre, der ligger i Egedal?", "Byggesag i Egedal Kommune på 72 59 72 60, Dronning Dagmars Vej 200, 3650 Ølstykke, eller via digital post til kommunen.", ["ege_sol"]),
  ],
}
FV_PAGE["smoerumnedre"] = {
  "kw": "fjernvarme smørum / smørum kraftvarme pris 2026 / varmepumpe smørumnedre",
  "evidence": "Smørum Kraftvarmes sider om priser 2026, takstblad og om os, Egedal Kommunes side om varme, Dansk Fjernvarmes artikel fra 2024 samt Forsyningstilsynets prisstatistik jan. 2026 (tjekket 3/12 2026).",
  "intro": "Smørum Kraftvarme er nr. 3 af 374 værker i Forsyningstilsynets januarstatistik med 7.226 kr. for standardhuset, 9.727 kr. under landsgennemsnittet. Værket er forbrugerejet og forsyner ca. to tredjedele af bebyggelsen i Smørumnedre, men har droppet udvidelsen til de gasopvarmede områder. Her er priserne, varmekilderne og hvad det betyder for en varmepumpe.",
  "status": [
    ("<strong>Pris i januar 2026:</strong> Forsyningstilsynet opgør standardhuset (130 m², 18,1 MWh) til 7.226 kr. om året inkl. moms og varmeprisen til 273 kr. pr. MWh. Prisen er 1.914 kr. (20,9 %) lavere end i januar 2025.", ["ft_pris"]),
    ("<strong>Værkets egne takster 2026:</strong> den variable pris er 250 kr. pr. MWh inkl. moms fra 1. januar, 273,75 kr. fra 1. april og 300 kr. fra 1. oktober. Den faste afgift for private op til 100 m² stiger fra 18,06 over 19,75 til 21,63 kr. pr. m², og for arealet over 100 m² fra 9,03 over 9,88 til 10,81 kr. pr. m².", ["smk_pris"]),
    ("<strong>Nedsat pris for 2025:</strong> bestyrelsen besluttede samtidig ekstraordinært at nedsætte den variable pris for hele 2025 fra 250 til 125 kr. pr. MWh. Nedsættelsen sker på årsopgørelsen for 2025, som blev afregnet sammen med første aconto-rate for 2026.", ["smk_pris"]),
    ("<strong>Betaling og motivationstarif:</strong> der opkræves fire aconto-rater om året, 1. marts, 1. juni, 1. september og 1. november. Motivationstariffen giver et fradrag på 1,0 % af det målte energiforbrug for hver grad, den årlige returtemperatur er lavere end forventet, og et tillæg på 1,0 % for hver grad, den er højere, begge maksimalt 20 %. For 2027 er satsen 1,5 % pr. grad og loftet 50 %.", ["smk_takst"]),
    ("<strong>Varmekilder:</strong> siden 2021 er værkets produktion ifølge værket frivilligt baseret på sol, el fra vindmøller via en 5 MW varmepumpe og lidt naturgas til nødsituationer. Solpanelparken er på ca. 12.000 m², og værket arbejder på at udfase naturgas helt. I en artikel fra 2024 oplyste Dansk Fjernvarme, at gas udgjorde cirka 15 % af varmeproduktionen, og at ca. 75 % kom fra vedvarende energi ifølge deklarationen.", ["smk_om", "smk_dfj"]),
    ("<strong>Ejerskab og net:</strong> værket startede i 1967 og er et nonprofit, 100 % forbrugerejet selskab med ca. 2.800 andelshavere og 42 km fjernvarmenet. Nye forbrugere kan optages, når det giver økonomisk og produktionsmæssigt mening.", ["smk_om"]),
  ],
  "local_take": "Smørum Kraftvarmes pris er 7.226 kr. for standardhuset, og værket er blandt de billigste i landet, så har du adgang til fjernvarmen, er en varmepumpe sjældent økonomisk oplagt. Bor du i et gasopvarmet område uden for forsyningsområdet, fx i den del af centrale Smørum eller Frugtvangen og Hindbærvangen, hvor udvidelsen er droppet, er en luft til vand-varmepumpe det naturlige alternativ til gasfyret.",
  "contact": ("Smørum Kraftvarme", "44 65 08 71 · admin@smkv.dk", "smk_om"),
  "faq": [
    ("Hvad koster fjernvarme hos Smørum Kraftvarme i 2026?", "Forsyningstilsynet opgør et standardhus på 130 m² til 7.226 kr. om året inkl. moms i januar 2026. Værkets egne takster for 2026 har en variabel pris på 250 kr. pr. MWh fra 1. januar, 273,75 kr. fra 1. april og 300 kr. fra 1. oktober, plus faste afgifter pr. m².", ["ft_pris", "smk_pris"]),
    ("Hvorfor er fjernvarmen så billig i Smørum?", "Det vides ikke ud fra de kilder, vi har læst, men værket er forbrugerejet og nonprofit, og siden 2021 har det baseret produktionen på sol, vindstrøm via en 5 MW varmepumpe og kun lidt naturgas. I 2025 nedsatte bestyrelsen desuden den variable pris fra 250 til 125 kr. pr. MWh for hele året.", ["smk_om", "smk_pris"]),
    ("Kan jeg få fjernvarme fra Smørum Kraftvarme, hvis jeg har gasfyr?", "Kun hvis din adresse ligger i det eksisterende forsyningsområde. Udvidelserne til de gasopvarmede områder i centrale Smørum, Frugtvangen og Hindbærvangen er droppet eller anbefalet annulleret.", ["smk_udv", "smk_ann", "smk_flod"]),
  ],
}

FV_PRICES["birkeroed"] = [("I/S Norfors - Norfors Fjernvarme", "2970", "25.084", "937")]
FV_PRICES["farum"] = [("Værløse Varmeværk (aug. 2026)", "3500", "17.876", "526")]
SOL_REG["birkeroed"] = {
  "kw": "solceller birkerød / byggetilladelse solceller rudersdal / lokalplan 81 solceller",
  "evidence": "Rudersdal Kommunes side om solceller og varmepumpe og kommunens side om sagsbehandlingstider og gebyrer (tjekket 4/12 2026).",
  "intro": "Rudersdal Kommune, som Birkerød hører under, kræver ikke tilladelse til solceller, der overholder lokalplan, servitutter og bygningsreglement, men peger på ældre lokalplaner fra før 2000, herunder nr. 81 fra tidligere Birkerød, som kan kræve dispensation. Her er reglerne, gebyret og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Tilladelse fra Byplan:</strong> huset er fredet eller bevaringsværdigt med værdi 1-3, ejendommen er omfattet af fredning, en bevarende lokalplan, værdifuld karakter eller ensartet bebyggelse, eller projektet overholder ikke lokalplan, servitutter eller bygningsreglement.", ["bir_sol"]),
        ("<strong>Ingen tilladelse fra Byplan:</strong> bygningen er hverken fredet eller bevaringsværdig med værdi 1-3, ligger uden for fredning, og projektet overholder lokalplan eller byplanvedtægt, servitutter og bygningsreglement.", ["bir_sol"]),
        ("<strong>BBR:</strong> opsætningen skal anmeldes til kommunens BBR-afdeling på bbr@rudersdal.dk.", ["bir_sol"]),
      ]),
    ]),
    ("Lokalplan nr. 81 og de andre ældre planer", [
      ("p", "Kommunen peger på lokalplan nr. 81 fra tidligere Birkerød og nr. 10, 31 og 49 fra tidligere Søllerød som ældre lokalplaner fra før 2000, der i flere tilfælde regulerer bygningernes ydre, fx krav til tagbelægning eller bestemmelser om solanlæg. I så fald skal du søge dispensation ved at sende en mail til byplan@rudersdal.dk med begrundelse, situationsplan, facadetegninger, datablad og en redegørelse for panelernes farve og refleksion.", ["bir_sol"]),
    ]),
    ("Byggeretten og byggetilladelse", [
      ("p", "Byggeretten overskrides, hvis anlægget står for tæt på skel, for tæt på skel i forhold til sin højde (det skrå højdegrænseplan), eller får bygningshøjden til samlet at overstige 8,5 m, fx på stativ på taget. Så skal du søge byggetilladelse via Byg og Miljø med situationsplan, facadetegninger, datablad og en redegørelse for udseende og refleksion. Bor du i en boligforening, har kommunen sammen med rådgivere udarbejdet en miniguide til en indledende screening af solcellepotentialet.", ["bir_sol"]),
    ]),
    ("Gebyr, tid og forhåndsdialog", [
      ("p", "Byggesagsgebyret beregnes efter den tid, Byplan bruger på sagen, og timeprisen er 963 kr. i 2026. Den første forhåndsdialog er gratis og varer 30 minutter. Servicemålene regnes fra den dag, sagen er fuldt oplyst, og er 40 dage for enfamiliehuse og simple konstruktioner (opdateret 13. maj 2026). Dispensationer og høringer giver længere tid. Byplan besvarer mails inden for 5 arbejdsdage som gennemsnit.", ["bir_gebyr"]),
    ]),
  ],
  "faq": [
    ("Hvem kontakter jeg om solceller i Birkerød?", "Byplan i Rudersdal Kommune på byplan@rudersdal.dk eller telefon 46 11 25 00. Byplan har kun telefontid mandag-tirsdag 10-12, torsdag 13-15 og fredag 10-12, og kommunen lover at ringe tilbage inden for to arbejdsdage.", ["bir_gebyr"]),
    ("Har kommunen principper for solceller på bevaringsværdige huse?", "Ja. Arkitektur- og Byplanudvalget vedtog i august 2024 principper for solceller på bevaringsværdige bygninger, ensartede bebyggelser og bygninger i landzone. Er huset bevaringsværdigt med værdi 1-3, skal du søge tilladelse hos Byplan.", ["bir_sol"]),
    ("Hvor kan jeg se, om mit hus er bevaringsværdigt?", "Kommunen henviser til Rudersdal SAVE, hvor du kan slå ejendommen op. Får du bevaringsværdien -1, er ejendommen ikke registreret, og huse opført efter 31. december 2011 registreres ikke med bevaringsværdi.", ["bir_sol"]),
  ],
}
FV_PAGE["birkeroed"] = {
  "kw": "fjernvarme birkerød / norfors birkerød bistrup / varmepumpe birkerød",
  "evidence": "Rudersdal Kommunes statusside og spørgsmål og svar om fjernvarme, kommunens høring om varmepumpeanlægget på Blokken, Norfors' takstblad 2026 og Forsyningstilsynets prisstatistik (tjekket 4/12 2026).",
  "intro": "I Rudersdal Kommune har 60 % af husene naturgas og 15 % fjernvarme, og i Birkerød og Bistrup arbejder Norfors på at lægge fjernvarme til ca. 4.700 kunder, hvis mindst 70 % melder sig til. Norfors' pris lå i Forsyningstilsynets statistik på 25.084 kr. for standardhuset. Her er status, priserne og hvad det betyder for en varmepumpe.",
  "status": [
    ("<strong>Birkerød og Bistrup:</strong> Norfors fortsætter projektet, hvor både private og kommunale bygninger kan tilslutte sig. Projektet omfatter ca. 4.700 kunder og kræver en tilslutning på mindst 70 %.", ["bir_fjv", "bir_qa"]),
    ("<strong>Anlægget:</strong> luft-til-vand-varmepumper med energioptagere og teknikhus på Blokken 47A og akkumuleringstanke på Blokken 48-60, med vejadgang over Hammerbakken 10. Støjberegningerne viser ifølge kommunen, at Miljøstyrelsens vejledende støjgrænser overholdes ved alle nabo-ejendomme.", ["bir_hoer"]),
    ("<strong>Høring og plan:</strong> projekt, miljøkonsekvensrapport og udkast til § 25-tilladelse er i offentlig høring fra 20. oktober til 15. december 2026, samtidig med forslag til lokalplan 309 og kommuneplantillæg 2. Kommunalbestyrelsen forventes at behandle lokalplanen i foråret 2027, og byggetilladelse kan først komme derefter.", ["bir_hoer", "bir_fjv"]),
    ("<strong>Norfors' takst 2026 (inkl. moms):</strong> varmen koster 937,58 kr. pr. MWh, den faste målerafgift er 1.269,35 kr. om året, og arealafgiften er 52,66 kr. pr. m² op til 800 m². Der er desuden en incitamentstarif på 3 % af energiafgiften for dårlig afkøling.", ["bir_nftakst"]),
    ("<strong>Andre områder:</strong> projekterne for Holte, Øverød, Gl. Holte, Nærum, Søllerød, Trørød og Skodsborg er formelt aflyst, mens E.ON's projekt for ca. 530 kunder i Vedbæk er forsinket.", ["bir_fjv"]),
  ],
  "local_take": "Norfors ligger med 25.084 kr. for standardhuset i Forsyningstilsynets statistik blandt de dyreste værker i landet. Bor du i Birkerød eller Bistrup, kan fjernvarmen tidligst komme efter lokalplanen i foråret 2027 og kun ved mindst 70 % tilslutning, så er dit gasfyr ved at være slidt, er en varmepumpe det sikre valg i dag. Er fyret nyt, kan du vente på Norfors' konkrete tilbud og regne på tilslutningen, før du vælger.",
  "contact": ("Norfors", "45 16 05 00 · norfors@norfors.dk", "bir_qa"),
  "faq": [
    ("Hvornår kan jeg få fjernvarme i Birkerød?", "Tidligst efter lokalplanen er vedtaget i foråret 2027 og byggetilladelsen er givet, og kun hvis mindst 70 % tilmelder sig. Hvis plangrundlaget er godkendt, vil Norfors fremlægge en proces og et tilbud til kunderne i Birkerød og Bistrup.", ["bir_fjv", "bir_qa"]),
    ("Hvad koster fjernvarmen fra Norfors?", "Norfors opkræver 937,58 kr. pr. MWh inkl. moms i 2026, en fast målerafgift på 1.269,35 kr. og en arealafgift på 52,66 kr. pr. m² op til 800 m². Forsyningstilsynet opgør standardhuset hos Norfors til 25.084 kr. om året.", ["bir_nftakst", "ft_pris"]),
    ("Kan jeg komme med i høringen om varmepumpeanlægget på Blokken?", "Ja. Du kan sende bemærkninger til byplan@rudersdal.dk eller med post til Byplan, Øverødvej 2, 2840 Holte, senest den 15. december 2026.", ["bir_hoer"]),
  ],
}
SOL_REG["farum"] = {
  "kw": "solceller farum / byggetilladelse solceller furesø kommune / dispensation solceller lokalplan furesø",
  "evidence": "Furesø Kommunes side om solceller og andre faste konstruktioner og kommunens takstside for byggesagsgebyr (tjekket 4/12 2026).",
  "intro": "Furesø Kommune, som Farum hører under, kræver normalt ikke byggetilladelse til solceller direkte på tagfladen og mindst 2,5 meter fra skel på enfamilie-, dobbelt- og rækkehuse, men en lokalplan kan kræve dispensation. Fritstående anlæg kræver tilladelse. Her er reglerne, gebyret og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Normalt ingen byggetilladelse:</strong> solceller eller solfangere direkte på tagfladen og mindst 2,5 meter fra skel på enfamiliehuse, dobbelthuse, rækkehuse, sommerhuse og sekundære bygninger.", ["far_sol"]),
        ("<strong>Byggetilladelse:</strong> fritstående solcelle- eller solfangeranlæg kræver normalt tilladelse, og det samme gælder andre konstruktioner omfattet af byggeloven.", ["far_sol"]),
        ("<strong>Dispensation:</strong> kræves ofte, hvis en lokalplan, fredningsbestemmelse eller anden regel stiller krav til tagets hældning, blankhed eller lignende.", ["far_sol"]),
      ]),
    ]),
    ("Dispensation og naboer", [
      ("p", "Ansøgningen skal indeholde en produktbeskrivelse og oplysninger om de valgte solceller samt en facadetegning, der viser placering og omfang, gerne angivet i m². Fordi du søger om dispensation, skal sagen i naboorientering i mindst 14 dage, før kommunen kan træffe afgørelse. Kommunen foreslår, at du vedlægger billeder af eksempler på, hvordan solceller ser ud på et tag. Solcellerne må ikke give naboer og andre omkringboende generende refleksioner.", ["far_sol"]),
    ]),
    ("Gebyr", [
      ("p", "Byggesagsgebyret beregnes efter medgået tid og opkræves i to rater: den første til og med byggetilladelsen, den anden fra tilladelsen til færdigmelding eller ibrugtagning. Takstsiden viser en timepris på 1.062 kr., opført som 2025-sats. Der opkræves ikke gebyr for forespørgsler uden byggeansøgning eller for afslag på en byggeansøgning.", ["far_gebyr"]),
    ]),
    ("Ansøg og kontakt", [
      ("p", "Du søger om byggetilladelse og eller dispensation via Byg og Miljø. Plan og Byg i Furesø Kommune sidder på Stiager 2, 3500 Værløse, og kan kontaktes på telefon 72 35 40 00 eller via digital post.", ["far_sol"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på mit tag i Farum uden at søge?", "Normalt ja på enfamiliehuse, dobbelthuse, rækkehuse og sommerhuse, hvis panelerne ligger direkte på tagfladen og mindst 2,5 meter fra skel. Men en lokalplan kan kræve dispensation, så tjek den først.", ["far_sol"]),
    ("Hvad skal en dispensationsansøgning indeholde?", "En produktbeskrivelse og oplysninger om solcellerne samt en facadetegning, der viser placering og omfang, gerne med m². Sagen skal i naboorientering i mindst 14 dage.", ["far_sol"]),
    ("Skal jeg betale gebyr, hvis kommunen siger nej?", "Kommunens takstside oplyser, at der ikke opkræves gebyr for afslag på en byggeansøgning eller for forespørgsler uden byggeansøgning.", ["far_gebyr"]),
  ],
}
FV_PAGE["farum"] = {
  "kw": "fjernvarme farum / vestforbrænding farum fjernvarme / varmepumpe farum",
  "evidence": "Furesø Kommunes side om fjernvarme i Farum og omegn, Vestforbrændings takstblad og nyhed om sammenlægningen med Farum Fjernvarme samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 4/12 2026).",
  "intro": "Fjernvarmen i Farum leveres af Vestforbrænding, der har overtaget Farum Fjernvarme, og 36 % af husene i Furesø Kommune har fjernvarme. Vestforbrændings variable varmepris er 526,19 kr. pr. MWh inkl. moms, og udbygningen er fokuseret på Lillevang og Solvang. Her er status, taksterne og hvad det betyder for en varmepumpe.",
  "status": [
    ("<strong>Leverandør:</strong> Konkurrence- og Forbrugerstyrelsen godkendte i april 2024 sammenlægningen, hvor Farum Fjernvarmes aktiviteter blev overdraget til Vestforbrænding. Farum Fjernvarme står nu som «under nedlukning», og henvendelser går til Vestforbrænding.", ["far_vfnyt", "far_ffj"]),
    ("<strong>Takst (inkl. moms):</strong> den variable varmepris er 526,19 kr. pr. MWh inkl. affaldsvarmeafgift, og den faste varmepris er 329,20 kr. pr. MWh af prognosen for de første 799 MWh, med rabat fra 800 MWh. Model A (abonnement) koster 3.500 kr. for kunder, der skrev kontrakt senest 30. november 2025, og 4.995 kr. for senere kontrakter.", ["far_vf"]),
    ("<strong>Tilslutning:</strong> stikledningsbidraget for små kunder er 45.000 kr. op til 50 meter fra skel (65.000 kr. fra 1. januar 2027), med en kampagnepris på 15.000 kr., og merprisen er 2.500 kr. pr. meter ud over 50 meter. Priserne er inkl. moms.", ["far_vf"]),
    ("<strong>Udbygning:</strong> Vestforbrænding genoptager de to politisk godkendte projekter i Lillevang og Solvang, hvor mindst 50 % af boligerne skal tilmelde sig. Der er ifølge kommunen ikke økonomi til de øvrige områder, som varmeplanen fra 2022 udpegede.", ["far_fjv"]),
    ("<strong>Værløse Varmeværk:</strong> kommunens andet fjernvarmeværk i Værløse lå i Forsyningstilsynets statistik pr. 31. august 2026 på 17.876 kr. om året for standardhuset og 526 kr. pr. MWh.", ["ft_aug26"]),
  ],
  "local_take": "Priserne i tabellen er for Værløse Varmeværk, som er det værk i Furesø Kommune, Forsyningstilsynets statistik viser en standardhuspris for. Farum afregnes efter Vestforbrændings takstblad, hvor den variable varmepris er 526,19 kr. pr. MWh. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. Fyrer du med gas, så find ud af, om din adresse ligger i Lillevang, Solvang eller et område med eksisterende net; ligger den uden for, er en varmepumpe det naturlige alternativ til gasfyret.",
  "contact": ("Vestforbrænding, kundeservice", "70 25 70 60 · kundeservice@vestfor.dk", "far_ffj"),
  "faq": [
    ("Hvad koster fjernvarme fra Vestforbrænding i Farum?", "Vestforbrændings takstblad har en variabel varmepris på 526,19 kr. pr. MWh inkl. moms og en fast varmepris på 329,20 kr. pr. MWh af prognosen for de første 799 MWh. Dertil kommer en tilslutningsafgift for nye kunder.", ["far_vf"]),
    ("Hvad koster det at blive tilsluttet fjernvarme i Farum?", "Stikledningsbidraget er 45.000 kr. inkl. moms op til 50 meter fra skel, med en kampagnepris på 15.000 kr., og fra 1. januar 2027 stiger det til 65.000 kr. Hver meter ud over 50 meter koster 2.500 kr.", ["far_vf"]),
    ("Hvornår kommer fjernvarmen til Lillevang og Solvang?", "Projekterne er genoptaget, men Furesø Kommune oplyser ingen dato. Mindst 50 % af boligerne i området skal tilmelde sig, før udbygningen kan gennemføres.", ["far_fjv"]),
  ],
}

FV_PRICES["vallensbaek"] = [("Vallensbæk Fjernvarme Nord a.m.b.a. (aug. 2026)", "2625", "18.397", "641"), ("Vallensbæk Fjernvarme Syd (aug. 2026)", "2665", "17.425", "633")]
FV_PRICES["solroed-strand"] = [("Solrød Fjernvarme a.m.b.a. (aug. 2026)", "2680", "19.885", "786")]
SOL_REG["vallensbaek"] = {
  "kw": "solceller vallensbæk / byggetilladelse solceller vallensbæk kommune / solceller lokalplan vallensbæk landsby",
  "evidence": "Vallensbæk Kommunes sider om solceller og byggetilladelser samt kommunens afgørelse om solceller i Vallensbæk Landsby (tjekket 5/12 2026).",
  "intro": "Vallensbæk Kommune nævner kun fritstående solceller som tilladelsespligtige og beder dig tjekke lokalplan, deklaration og grundejerforening for krav til hældning og blankhed. I Vallensbæk Landsby gælder en lokalplan, der forbyder blanke tagmaterialer. Her er reglerne, gebyret og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Fritstående solceller eller solfangere:</strong> kræver en byggetilladelse, som du søger via Byg og Miljø.", ["val_sol"]),
        ("<strong>Solceller på taget:</strong> kommunens side beder dig altid orientere dig i lokalplan eller deklaration og undersøge, om grundejerforeningen har retningslinjer. Der kan være krav til tagkonstruktionens hældning og blankhed.", ["val_sol"]),
        ("<strong>Dispensation:</strong> kan dit anlæg ikke overholde en bestemmelse, der gælder for huset eller grunden, kan du søge dispensation. Ansøgningen sendes til kommunens byggesagsafdeling og skal begrunde, hvorfor reglerne ikke kan overholdes.", ["val_byg"]),
      ]),
    ]),
    ("Vallensbæk Landsby og lokalplan 73", [
      ("p", "Landsbyens lokalplan nr. 73 begrænser tagene til bestemte materialer og forbyder blanke eller reflekterende tagmaterialer i hele landsbyen. Klima-, Teknik- og Miljøudvalget behandlede 15. september 2026 en ansøgning om 20 antireflekterende paneler på et parcelhus og en carport i delområde B5 og vurderede, at panelerne visuelt fremstår blanke. Dispensationen blev godkendt på vilkår om, at anlægget placeres mindst 2,5 meter fra naboskel og som ét sammenhængende anlæg. Sagen havde været i naboorientering i 14 dage.", ["val_disp"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Byggesagsgebyret er 808 kr. i timen i 2026, mod 781 kr. i 2025. For en ansøgning om byggetilladelse er sagsbehandlingstiden højst 4 uger, regnet fra kommunen har modtaget alt materiale. Byggesager, der kræver dispensation, har en længere sagsbehandlingstid end øvrige byggesager, og sager, der alene skal anmeldes, kan påbegyndes, hvis kommunen ikke har reageret inden for to uger.", ["val_byg"]),
    ]),
    ("Ansøg og kontakt", [
      ("p", "Du søger om byggetilladelse via Byg og Miljø, og en ansøgning om dispensation sendes til kommunen på cet@vallensbaek.dk. Rådhuset ligger på Vallensbæk Stationstorv 100, 2665 Vallensbæk Strand, telefon 47 97 40 00.", ["val_byg", "val_fjv"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på taget i Vallensbæk uden at søge?", "Kommunens side kræver kun byggetilladelse til fritstående anlæg, men du skal altid tjekke lokalplan, deklaration og grundejerforening, som kan stille krav til hældning og blankhed.", ["val_sol"]),
    ("Må jeg bruge antireflekterende paneler i Vallensbæk Landsby?", "Lokalplan nr. 73 forbyder blanke og reflekterende tagmaterialer, og i en sag fra 2026 vurderede kommunen, at antireflekterende paneler visuelt fremstod blanke. Anlægget fik dispensation med vilkår.", ["val_disp"]),
    ("Hvor lang tid tager en byggetilladelse i Vallensbæk?", "Højst 4 uger fra kommunen har modtaget alt materiale. Sager med dispensation tager længere tid.", ["val_byg"]),
  ],
}
FV_PAGE["vallensbaek"] = {
  "kw": "fjernvarme vallensbæk / vallensbæk fjernvarme syd / varmepumpe vallensbæk",
  "evidence": "Vallensbæk Kommunes fjernvarmeside, Vallensbæk Fjernvarme SYD's sider om pris, Etape 2 og Etape 4, kommunalbestyrelsens godkendelse af Etape 4 og Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 5/12 2026).",
  "intro": "Fjernvarmen i Vallensbæk leveres af VEKS og fordeles af Vallensbæk Fjernvarme Nord og Syd, og 42 % af husene i kommunen har fjernvarme. Forsyningstilsynet opgjorde standardhuset til 18.397 kr. om året i Nord og 17.425 kr. i Syd pr. 31. august 2026. Her er status, priserne og hvad det betyder for en varmepumpe.",
  "status": [
    ("<strong>Leverandører:</strong> VEKS leverer fjernvarmen, som primært fordeles af Vallensbæk Fjernvarme Nord a.m.b.a. nord for Holbækmotorvejen og Vallensbæk Fjernvarme Syd a.m.b.a. syd for motorvejen. Kommunen henviser til selskabet i dit område.", ["val_fjv"]),
    ("<strong>Priser (aug. 2026):</strong> Forsyningstilsynet opgjorde standardhuset til 18.397 kr. om året og 641 kr. pr. MWh hos Nord og til 17.425 kr. og 633 kr. pr. MWh hos Syd, alt inkl. moms. Siden august 2025 steg prisen 1,0 % (190 kr.) hos Nord og 1,7 % (294 kr.) hos Syd.", ["ft_aug26"]),
    ("<strong>Tilslutning i syd:</strong> kampagneprisen for den udvendige tilslutning er 35.000 kr. for Etape 1, 2 og 4 og dækker gravearbejde, hele stikledningen og genetablering. Beløbet opkræves først, når startdatoen er kendt, ca. 6-8 uger før arbejdet. Varmemesterordningen med fjernvarmeunit koster 299 kr. om måneden.", ["val_vfsyd"]),
    ("<strong>Etape 1 og 2:</strong> Etape 1 er afsluttet. Etape 2 i Vallensbæk Strand kræver 65 % tilmeldte senest 28. februar 2027, før projektet kan sendes i EU-udbud.", ["val_vfsyd0", "val_e2"]),
    ("<strong>Etape 4:</strong> kommunalbestyrelsen godkendte 7. oktober 2026 projektforslaget med 562 tilslutningspunkter og et forventet forbrug på ca. 11.466 MWh, betinget af mindst 65 % tilslutning. Selskabet forventer at kunne påbegynde etableringen i sidste halvdel af 2027, når tilmeldingerne er nået.", ["val_e4", "val_vfe4"]),
  ],
  "local_take": "Priserne i tabellen er Forsyningstilsynets standardhuspriser for de to selskaber, og din adresse afgør, hvilket der gælder. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. Fyrer du med gas, så find ud af, om din adresse ligger i et af udbygningsområderne i syd, og husk, at projekterne kræver 65 % tilmeldte, før de kan udføres. Ligger adressen uden for, eller er tidsplanen for usikker, er en varmepumpe det sikre alternativ til gasfyret.",
  "contact": ("Vallensbæk Fjernvarme SYD", "43 73 36 83 · info@vfsyd.dk", "val_vfsyd0"),
  "faq": [
    ("Hvad koster fjernvarme i Vallensbæk?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 18.397 kr. om året hos Vallensbæk Fjernvarme Nord (641 kr. pr. MWh) og 17.425 kr. hos Vallensbæk Fjernvarme Syd (633 kr. pr. MWh), alt inkl. moms.", ["ft_aug26"]),
    ("Hvad koster det at blive tilsluttet i Vallensbæk Syd?", "Kampagneprisen for den udvendige tilslutning er 35.000 kr. for Etape 1, 2 og 4. Beløbet opkræves først ca. 6-8 uger før gravearbejdet. Varmemesterordningen koster 299 kr. om måneden.", ["val_vfsyd"]),
    ("Hvornår kommer fjernvarmen i Etape 4?", "Kommunalbestyrelsen godkendte projektforslaget 7. oktober 2026, men der kræves mindst 65 % tilmeldte, før det kan udføres. Selskabet forventer at kunne begynde etableringen i sidste halvdel af 2027.", ["val_e4", "val_vfe4"]),
  ],
}
SOL_REG["solroed-strand"] = {
  "kw": "solceller solrød strand / byggetilladelse solceller solrød kommune / byggesagsgebyr solrød",
  "evidence": "Solrød Kommunes side om at bygge nyt eller bygge til, kommunens side om gebyr for byggesagsbehandling og kommunens nyhed om sagsbehandlingstid (tjekket 5/12 2026).",
  "intro": "Solrød Kommune kræver som udgangspunkt ikke tilladelse til solceller på det eksisterende bygningstag, men lokalplanen kan kræve dispensation, og bygningen kan være fredet eller omfattet af en deklaration. Private byggesager om én bolig koster fast 1.000 kr. Her er reglerne, gebyret og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Som udgangspunkt ingen tilladelse:</strong> solceller eller solfangere på det eksisterende bygningstag kræver som udgangspunkt ikke tilladelse.", ["slr_byg"]),
        ("<strong>Lokalplan:</strong> kommunen anbefaler, at du orienterer dig i lokalplanen, for lokale forhold kan gøre, at et anlæg kræver dispensation fra reglerne.", ["slr_byg"]),
        ("<strong>Fredning, bevaringsværdi og deklarationer:</strong> tjek, om bygningen er fredet eller bevaringsværdig, og om tinglyste deklarationer begrænser, hvad du må gøre ved grunden.", ["slr_byg"]),
      ]),
    ]),
    ("Forhåndsdialog og ansøgning", [
      ("p", "Overvejer du et større byggeri, anbefaler kommunen en forhåndsdialog, hvor I taler om mulighederne og om det materiale, du skal indsende. Du søger om byggetilladelse gennem portalen Byg og Miljø med bl.a. projektbeskrivelse, situationsplan, plantegning og facadetegning.", ["slr_byg"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Solrød Byråd besluttede med budgetaftalen 2026-2029 et fast gebyr på 1.000 kr. for private byggesager, der vedrører en enkelt boligenhed, fx enfamiliehuse og sekundær bebyggelse, for sager modtaget i 2026. Det betales, når byggetilladelsen er givet, og der opkræves ikke gebyr ved afslag. Sager om dobbelthuse, rækkehuse, etagebyggeri og erhverv afregnes efter tidsforbrug til 730 kr. i timen. Kommunen skrev i marts 2026, at en byggeansøgning i gennemsnit er behandlet efter 13 dage mod 55 dage på landsplan.", ["slr_gebyr", "slr_hurtig"]),
    ]),
    ("Ansøg og kontakt", [
      ("p", "Center for By og Bæredygtighed i Solrød Kommune sidder på Solrød Center 1, 2680 Solrød Strand, og kan kontaktes på telefon 56 18 20 00 eller cbb@solrod.dk.", ["slr_gebyr"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på taget i Solrød Strand uden at søge?", "Som udgangspunkt ja, hvis de sidder på det eksisterende bygningstag. Men lokalplanen kan kræve dispensation, så tjek den, og tjek om huset er fredet eller bevaringsværdigt.", ["slr_byg"]),
    ("Hvad koster en byggesag for et enfamiliehus i Solrød?", "Et fast gebyr på 1.000 kr. for private byggesager om én boligenhed modtaget i 2026. Det betales ved byggetilladelsen, og der opkræves ikke gebyr ved afslag.", ["slr_gebyr"]),
    ("Hvad koster en byggesag for et rækkehus eller etagebyggeri?", "Sager om dobbelthuse, rækkehuse og etagebyggeri afregnes efter tidsforbrug til 730 kr. i timen for sager modtaget i 2026, dog ikke sager om en enkelt bolig i et rækkehus eller dobbelthus.", ["slr_gebyr"]),
  ],
}
FV_PAGE["solroed-strand"] = {
  "kw": "fjernvarme solrød strand / solrød fjernvarme / varmepumpe solrød strand",
  "evidence": "Solrød Kommunes sider om fjernvarmeudbygning og varmeforsyning, Solrød Forsynings sider om fjernvarme og Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 5/12 2026).",
  "intro": "Fjernvarmen i Solrød Kommune leveres af Solrød Fjernvarme, og 44 % af husene har fjernvarme. Forsyningstilsynet opgjorde standardhuset til 19.885 kr. om året pr. 31. august 2026 med en varmepris på 786 kr. pr. MWh. Udbygningen i nye delområder er sat i bero i 2026. Her er status, prisen og hvad det betyder for en varmepumpe.",
  "status": [
    ("<strong>Leverandør:</strong> Solrød Fjernvarme a.m.b.a. anlægger og leverer fjernvarmen i hele kommunen. Selskabet skriver, at det i over 50 år har leveret varme til 5.000 brugere, altovervejende gennem VEKS, og at et solfangeranlæg i Havdrup og et halmfyret biofyr i Gl. Havdrup med ca. 100 aftagere også leverer varme.", ["slr_fjv", "slr_sfv"]),
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynet opgjorde standardhuset til 19.885 kr. om året og 786 kr. pr. MWh inkl. moms. Prisen steg 3,2 % (607 kr.) siden august 2025.", ["ft_aug26"]),
    ("<strong>Udbygning i bero:</strong> kommunen skriver, at Solrød Fjernvarme midlertidigt stopper alle planlagte konverteringer i nye områder. Aktuelle arbejder færdiggøres, men udbygning i nye delområder er sat i bero i 2026.", ["slr_fjv"]),
    ("<strong>Havdrup:</strong> fase 2 med 285 husstande er gennemført, mens fase 3-6 er sat i bero. Selskabet har meddelt, at det vil genbesøge muligheden i 2027-2028, og områderne er indtil videre udlagt til naturgas.", ["slr_fjv"]),
    ("<strong>Solrød Strand Vest:</strong> byrådet godkendte 11. oktober 2023 projektforslaget for 1.255 primært gasforsynede ejendomme, og projektet fik i juli 2024 tilskud fra den statslige fjernvarmepulje. Kommunens statustekst er opdateret 5. november 2024, så spørg selskabet om status på din adresse.", ["slr_fjv"]),
  ],
  "local_take": "Priserne i tabellen er Forsyningstilsynets standardhuspris for Solrød Fjernvarme. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. Fyrer du med gas i et område uden fjernvarme, er udbygningen sat i bero i 2026, så en varmepumpe er det realistiske valg, når gasfyret skal skiftes. Kommunen skriver, at tilslutning er frivillig, og at boligejere i gasområderne kan vælge fx luft-til-vand-varmepumpe eller jordvarme.",
  "contact": ("Solrød Fjernvarme", "56 14 28 14 · post@sfv-amba.dk", "slr_sfv"),
  "faq": [
    ("Hvad koster fjernvarme fra Solrød Fjernvarme?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 19.885 kr. om året og en varmepris på 786 kr. pr. MWh inkl. moms.", ["ft_aug26"]),
    ("Kan jeg få fjernvarme i Havdrup eller Solrød Strand Vest?", "Havdrup fase 2 er gennemført, mens fase 3-6 er sat i bero og først skal genbesøges i 2027-2028. I Solrød Strand Vest er projektforslaget godkendt, men kommunen oplyser, at udbygning i nye delområder er sat i bero i 2026, så spørg Solrød Fjernvarme om din adresse.", ["slr_fjv"]),
    ("Er der tilslutningspligt til fjernvarme i Solrød?", "Nej. Kommunen skriver, at tilslutning er frivillig, og at en godkendelse af et projektforslag hverken medfører tilslutningspligt eller forblivelsespligt.", ["slr_varme", "slr_fjv"]),
  ],
}

FV_PRICES["hedehusene"] = [("Høje Taastrup Fjernvarme a.m.b.a. (aug. 2026)", "2630", "18.850", "692")]
FV_PRICES["nyborg"] = [("Nyborg Forsyning Varme A/S (aug. 2026)", "5800", "16.405", "750")]
SOL_REG["hedehusene"] = {
  "kw": "solceller hedehusene / lokalplan solceller nærheden hedehusene / byggetilladelse solceller høje-taastrup kommune",
  "evidence": "Høje-Taastrup Kommunes sider om solcelleanlæg, byggetilladelse, takster og lokalplaner for Hedehusene og Baldersbrønde samt lokalplan 4.42 for Nærheden (tjekket 6/12 2026).",
  "intro": "Høje-Taastrup Kommune kræver som udgangspunkt ikke byggetilladelse til solceller på taget af et enfamilie- eller rækkehus, men lokalplaner og byplanvedtægter skal overholdes. I Hedehusene gælder bl.a. lokalplan 4.42 for Nærheden, der kræver solceller integreret i tagfladen. Her er reglerne, og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Tag på enfamilie- eller rækkehus:</strong> som udgangspunkt ingen byggetilladelse, men bygningsreglementet og bestemmelserne i lokalplan og byplanvedtægt skal overholdes.", ["hdh_sol"]),
        ("<strong>Byggeretten overskrides:</strong> du skal søge, hvis anlægget ikke overholder byggeretten i bygningsreglementets kapitel 8, fx højde- og afstandskrav, hvis anlægget sidder på en carport tættere end 2,5 meter på skel og bliver højere end 2,5 meter.", ["hdh_sol"]),
        ("<strong>Etagebyggeri, erhverv og terræn:</strong> solenergianlæg på etagebebyggelse, erhvervs- eller driftsbygninger eller på terræn kan kræve byggetilladelse. Kommunen anbefaler, at du sender en forespørgsel, og i landzone skal du søge landzonetilladelse først.", ["hdh_sol"]),
      ]),
    ]),
    ("Lokalplaner i Hedehusene og Baldersbrønde", [
      ("p", "Kommunen har samlet lokalplaner og byplanvedtægter for Hedehusene og Baldersbrønde på én side, og du kan finde den plan, der gælder for din adresse, på kommunens digitale kort. I mange af kommunens planer må tagmaterialer ikke være blanke eller reflekterende, og nogle kræver et bestemt tagmateriale som tegl, så en dispensation kan være nødvendig, hvis anlægget fylder for meget af tagfladen.", ["hdh_lp", "hdh_sol"]),
      ("p", "I lokalplan 4.42 for Nærheden gælder der for delområde 1.1 (tæt-lave boliger), at tagene skal være flade eller have saddeltag eller ensidig hældning på højst 30 grader, og at tagmaterialet skal være tagpap, uglaseret tegl, flade skiferfliser, metalplader med stående fals eller grønne tage. Eventuelle solpaneler skal integreres i tagfladen, og kravet om ikke-reflekterende tag- og facadematerialer omfatter ikke solenergianlæg.", ["hdh_lp442"]),
    ]),
    ("Meld anlægget til BBR", [
      ("p", "Kan anlægget opsættes uden forudgående tilladelse, er du selv ansvarlig for, at det registreres i BBR. Send kommunens BBR-ansvarlige en mail med anlæggets størrelse i m² og ydelse i kW, når anlægget er sat op.", ["hdh_sol"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Kommunens takstkatalog opfører en timepris på 750 kr. for byggesager om industri- og lagerbygninger, etagebyggeri og øvrigt erhvervsbyggeri, og beløbet står i kolonnen for 2027. Der er ikke anført et særskilt gebyr for enfamiliehuse. Kommunen skriver, at sagsbehandlingstiderne tager udgangspunkt i servicemål aftalt mellem regeringen og KL, og at der for tiden kan være længere sagsbehandlings- og svartider end normalt. Byggetilladelser søges via Byg og Miljø.", ["hdh_takst", "hdh_bygg"]),
    ]),
    ("Ansøg og kontakt", [
      ("p", "Plan og byg i Høje-Taastrup Kommune kan kontaktes på telefon 43 59 12 02 eller bmc@htk.dk. Dispensation fra en lokalplan, byplanvedtægt eller deklaration, hvor kommunen er påtaleberettiget, sendes til samme adresse.", ["hdh_bygg", "hdh_sol"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på taget i Hedehusene uden at søge?", "Som udgangspunkt ja på et enfamilie- eller rækkehus, hvis anlægget overholder byggeretten og de bestemmelser, der gælder for din adresse. Tjek lokalplanen, og meld anlægget til BBR bagefter.", ["hdh_sol"]),
    ("Må solceller være blanke i Hedehusene?", "I mange af kommunens lokalplaner må tagmaterialer ikke være blanke eller reflekterende, og kommunen anbefaler refleksfri solceller. I Nærheden er solenergianlæg dog undtaget fra kravet om ikke-reflekterende materialer, men skal integreres i tagfladen.", ["hdh_sol", "hdh_lp442"]),
    ("Hvor sender jeg en dispensationsansøgning i Høje-Taastrup Kommune?", "Dispensation fra en lokalplan, byplanvedtægt eller deklaration, hvor kommunen er påtaleberettiget, kan sendes til bmc@htk.dk. Du kan også ansøge via Byg og Miljø.", ["hdh_sol", "hdh_bygg"]),
  ],
}
FV_PAGE["hedehusene"] = {
  "kw": "fjernvarme hedehusene / høje taastrup fjernvarme hedehusene / varmepumpe hedehusene",
  "evidence": "Høje Taastrup Fjernvarmes budget for 2026, prisblad 2026, kampagneside og kort over nye områder samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 6/12 2026).",
  "intro": "Fjernvarmen i Hedehusene leveres af Høje Taastrup Fjernvarme, og 76 % af husene i Høje-Taastrup Kommune har fjernvarme. Forsyningstilsynet opgjorde standardhuset til 18.850 kr. om året pr. 31. august 2026 med en varmepris på 692 kr. pr. MWh. Udrulningen i Hedehusene Vest afventer en jernbanekrydsning. Her er status og prisen.",
  "status": [
    ("<strong>Leverandør:</strong> Høje Taastrup Fjernvarme a.m.b.a., Malervej 7 A i Taastrup, har et udbygningsområde for Hedehusene og Fløng og et for Sengeløse. Selskabet kalder sig en fjernvarme ejet af kunderne.", ["hdh_htfkort"]),
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynet opgjorde standardhuset til 18.850 kr. om året og 692 kr. pr. MWh inkl. moms. Prisen steg 2,6 % (473 kr.) siden august 2025 og 21,8 % (3.370 kr.) siden august 2023.", ["ft_aug26"]),
    ("<strong>Hedehusene Øst:</strong> budgettet for 2026 skriver, at der kun mangler et mindre boligområde i Baldersbrønde, og at ca. 42 enheder skal tilsluttes. Projektet forventedes færdiggjort i 2026.", ["hdh_htfbud"]),
    ("<strong>Hedehusene Vest:</strong> den resterende del med bl.a. Jernalderen og Guldalderen kræver, at jernbanen krydses. Da budgettet blev skrevet 27. november 2025, havde selskabet ikke aftalt krydsningen med Banedanmark, og det regnede med at blive færdigt i 2028. Det kalder tidsplanen et foreløbigt estimat, så spørg selskabet om status.", ["hdh_htfbud"]),
    ("<strong>Kampagne og tilslutning:</strong> selskabet åbner for 30 ejendomme med olie- eller gasfyr, hvor det kan levere. Stikledningen koster 26.475 kr. inkl. moms plus 40,37 kr. pr. m², og for gaskunder kan kampagnen dække afkoblingsgebyret på op til 9.500 kr. efter kampagnens betingelser.", ["hdh_htfkamp", "hdh_htfpris"]),
  ],
  "local_take": "Priserne i tabellen er Forsyningstilsynets standardhuspris for Høje Taastrup Fjernvarme, som også forsyner Taastrup. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. Fyrer du med gas eller olie, så find ud af, om din adresse ligger i et område, hvor udrulningen er afsluttet eller på vej, eller om du kan få en af kampagnens pladser. Ligger din adresse uden for, er en varmepumpe det naturlige alternativ til fyret.",
  "contact": ("Høje Taastrup Fjernvarme", "43 55 30 10 · htf@htf.dk", "hdh_htfkort"),
  "faq": [
    ("Hvad koster fjernvarme fra Høje Taastrup Fjernvarme i Hedehusene?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 18.850 kr. om året og en varmepris på 692 kr. pr. MWh inkl. moms. Prisbladet for 2026 har en variabel afgift på 692,50 kr. pr. MWh og for boliger under 500 m² et målerabonnement på 1.567,50 kr. om året og en effektafgift på 36,52 kr. pr. m².", ["ft_aug26", "hdh_htfpris"]),
    ("Hvornår kommer fjernvarmen til Jernalderen og Guldalderen i Hedehusene Vest?", "Selskabets budget for 2026 siger, at udrulningen afventer en krydsning af jernbanen, og at projektet forventes endeligt færdigt i 2028. Tidsplanen er et foreløbigt estimat, så kontakt selskabet for status på din adresse.", ["hdh_htfbud"]),
    ("Hvad koster det at koble gasfyret fra i Hedehusene?", "Selskabets kampagneside oplyser, at en almindelig gaskunde kan få et afkoblingsgebyr på op til 9.500 kr. Opfylder du betingelserne for Statens Afkoblingsordning, kan afkoblingen dækkes der, og er puljen tom, dækker selskabet gebyret efter kampagnens betingelser.", ["hdh_htfkamp"]),
  ],
}
SOL_REG["nyborg"] = {
  "kw": "solceller nyborg / byggetilladelse solceller nyborg kommune / byggesagsgebyr nyborg",
  "evidence": "Nyborg Kommunes sider om solceller og byggetilladelse samt Kommuneplan 2025's rammebestemmelser for solceller og boligområder (tjekket 6/12 2026).",
  "intro": "Nyborg Kommune skriver, at mindre solcelleanlæg i nogle tilfælde kan opsættes uden tilladelse, men at andre kræver byggetilladelse, landzonetilladelse eller dispensation fra lokalplan. Timeprisen for byggesager er 747 kr. i 2026. Her er reglerne, gebyret og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Nogle anlæg uden tilladelse:</strong> mindre solcelle- og solfangeranlæg kan i nogle tilfælde opsættes helt uden tilladelse.", ["nyb_sol"]),
        ("<strong>Andre anlæg:</strong> kan kræve byggetilladelse, landzonetilladelse, dispensation fra lokalplan eller en vurdering af, om andre regler er overholdt.", ["nyb_sol"]),
        ("<strong>Bevaringsværdige huse og bykerne:</strong> ejer du et bevaringsværdigt hus eller bor i et historisk område som Nyborg bykerne, kan det forudsætte kommunens tilladelse at ændre facade, tag, vinduer og døre.", ["nyb_bygg"]),
      ]),
    ]),
    ("Retningslinjer for solceller i kommuneplanen", [
      ("p", "Kommuneplan 2025's rammebestemmelser for mindre solceller og solfangere gælder ved lokalplanlægning. Anlæg på bygninger skal placeres på taget og følge tagfladens hældning, mens flade tage kan få en hældning, hvis den visuelle påvirkning begrænses mest muligt. Anlæggene må ikke have reflekterende materialer eller overflader, der kan give generende eller blændende reflekser for naboer eller trafik, og de må ikke sættes op på fredede bygninger, bygninger med bevaringsværdi 1-4 eller inden for udpegede kulturmiljøer, hvis det vurderes at give en væsentlig negativ visuel påvirkning. Siden omtaler stadig forslaget, som var i høring til 9. marts 2026.", ["nyb_kp"]),
      ("p", "For boligområder fastsætter rammerne, at lokalplaner ikke må give mulighed for tage med reflekterende materialer med en glansværdi over 10. Kommunen skriver, at helt almindelige uglaserede røde tegl normalt ligger på 2-5, og at der i særlige tilfælde kan tillades højere glansværdi af arkitektoniske hensyn.", ["nyb_kpbol"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Kommunen opkræver en timepris for sagsbehandlingen, som er sat til 747 kr. i 2026. Gebyret beregnes, når byggetilladelsen udstedes, uanset hvornår ansøgningen kom, og det opkræves, når der træffes afgørelse. Forventet sagsbehandlingstid er 10-12 uger for boligsager og 3-4 uger for forespørgsler, og kommunen skriver, at tiden i perioder kan være længere, fordi Nyborg er en kommune i vækst.", ["nyb_bygg"]),
    ]),
    ("Ansøg og kontakt", [
      ("p", "Du søger byggetilladelse via Byg og Miljø og kan sende spørgsmål og ansøgninger om solceller til byggesag@nyborg.dk. Byggesag har telefontid mandag-torsdag kl. 12.30-14.30 på 63 33 70 65, og kommunen anbefaler at booke et forhåndsdialogmøde, hvis du har brug for hjælp før ansøgningen.", ["nyb_bygg", "nyb_sol"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på taget i Nyborg uden at søge?", "I nogle tilfælde, skriver kommunen. Andre anlæg kræver byggetilladelse, landzonetilladelse eller dispensation fra lokalplan, så skriv til byggesag@nyborg.dk, hvis du er i tvivl.", ["nyb_sol"]),
    ("Må solceller være reflekterende i Nyborg?", "Nej, ifølge kommuneplanens rammer for solenergianlæg må de ikke udføres med reflekterende materialer eller overflader, der kan give generende eller blændende reflekser for naboer eller trafik. Siden omtaler forslaget til Kommuneplan 2025, så tjek også lokalplanen for din adresse.", ["nyb_kp"]),
    ("Hvad koster en byggesag for et enfamiliehus i Nyborg?", "Kommunen oplyser timeprisen 747 kr. i 2026, og gebyret beregnes efter den tid, sagen tager. Der er ikke anført en fast pris for et enfamiliehus.", ["nyb_bygg"]),
  ],
}
FV_PAGE["nyborg"] = {
  "kw": "fjernvarme nyborg / nyborg forsyning fjernvarme / varmepumpe nyborg",
  "evidence": "Nyborg Forsyning & Services sider om fjernvarme og projektet i Refsvindinge og Ørbæk, Nyborg Kommunes varmeplan og Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 6/12 2026).",
  "intro": "Fjernvarmen i Nyborg leveres af Nyborg Forsyning & Service, og 61 % af husene i Nyborg Kommune har fjernvarme. Forsyningstilsynet opgjorde standardhuset til 16.405 kr. om året pr. 31. august 2026 med en varmepris på 750 kr. pr. MWh. Ørbæk og Refsvindinge er under udbygning. Her er status og prisen.",
  "status": [
    ("<strong>Leverandør:</strong> Nyborg Forsyning & Service A/S, Gasværksvej 2 i Nyborg, driver det kommunale fjernvarmenet, og forsyningsområdet dækker størstedelen af Nyborg og Ullerslev. Selskabet skriver, at 96 % af fjernvarmen er overskudsvarme fra byens produktionsvirksomheder.", ["nyb_nfs", "nyb_varmeplan"]),
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynet opgjorde standardhuset til 16.405 kr. om året og 750 kr. pr. MWh inkl. moms. Siden august 2023 er prisen steget 12,0 % (1.754 kr.).", ["ft_aug26"]),
    ("<strong>Refsvindinge:</strong> selskabet skrev i juni 2025, at der var driftstryk på fjernvarmen i Refsvindinge og langs hovedvejen, så husejere kan kontakte en vvs-installatør for at få udført husinstallationen.", ["nyb_ref"]),
    ("<strong>Ørbæk:</strong> områderne åbnes efterhånden, og selskabets seneste opdatering fra oktober 2026 nævner bl.a. dele af Rosenvej og Assensvej. De sidste zoner, gul og orange, forventes færdige i 1. kvartal 2027 og 3.-4. kvartal 2027.", ["nyb_ref"]),
    ("<strong>Tilslutningspris i Ørbæk og Refsvindinge:</strong> projektsiden nævner en standardtilslutning til 34.500 kr. plus 2.750 kr. om året i 10 år, inkl. højst 20 meter stikledning og højst 334 m² bolig- eller erhvervsareal. Regler og vilkår gælder.", ["nyb_ref"]),
  ],
  "local_take": "Priserne i tabellen er Forsyningstilsynets standardhuspris for Nyborg Forsyning Varme. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. Bor du i et område, der er planlagt til fjernvarme, anbefaler kommunens varmeplan en midlertidig opvarmningsform, som senere kan udskiftes, når gasfyret eller oliefyret skal skiftes. Ligger din adresse uden for fjernvarmens område, er en varmepumpe det naturlige alternativ, og selskabet kan oplyse, om din adresse kan få fjernvarme.",
  "contact": ("Nyborg Forsyning & Service", "63 31 50 00 · nfs@nfs.as", "nyb_nfs"),
  "faq": [
    ("Hvad koster fjernvarme fra Nyborg Forsyning?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 16.405 kr. om året og en varmepris på 750 kr. pr. MWh inkl. moms.", ["ft_aug26"]),
    ("Hvornår får Ørbæk fjernvarme?", "Det sker i zoner. Selskabet har åbnet flere områder i Ørbæk fra oktober 2025 til oktober 2026 og forventer, at de sidste zoner bliver færdige i 1. kvartal 2027 og 3.-4. kvartal 2027. Spørg selskabet om status på din vej.", ["nyb_ref"]),
    ("Hvor stor en del af fjernvarmen i Nyborg er overskudsvarme?", "Nyborg Forsyning skriver, at 96 % af fjernvarmen fra selskabet er overskudsvarme fra byens produktionsvirksomheder. Det er selskabets egen oplysning på siden om at få fjernvarme.", ["nyb_nfs"]),
  ],
}

# ---------- 7. dec. 2026: Ikast og Lillerød ----------
FV_PRICES["ikast"] = [
  ("Energi Ikast Varme A/S, Ikast/Bording (aug. 2026)", "7430", "14.917", "596"),
  ("Brande Fjernvarme Amba (aug. 2026)", "7330", "16.958", "712"),
  ("Engesvang-Moselund Kraftvarmeværk (aug. 2026)", "7430", "17.971", "765"),
]
# Forsyningstilsynets CSV har ingen post for Allerød-området. Norfors er det planlagte leverandørvalg, men leverer ikke i Lillerød endnu.
FV_PRICES["lilleroed"] = [("Norfors Fjernvarme, kommende leverandør i Lillerød (aug. 2026)", "2970", "25.084", "937")]
SOL_REG["ikast"] = {
  "kw": "solceller ikast / byggetilladelse solceller ikast-brande kommune / byggesagsgebyr ikast-brande",
  "evidence": "Ikast-Brande Kommunes side om at bygge eller lave om og om Kommuneplan 2025 samt Energistyrelsens guide til solceller på tage (tjekket 7/12 2026).",
  "intro": "Ikast-Brande Kommunes side om at bygge eller lave om nævner ikke solceller særskilt, men alt byggeri skal overholde bygningsreglementet, og lokalplanen gælder, hvis din ejendom er omfattet af en. Byggesager er gebyrfrie. Her er reglerne, servicemålene og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Bygningsreglementet gælder altid:</strong> kommunen skriver, at noget byggeri kræver byggetilladelse, andet skal anmeldes, og noget kan opføres uden tilladelse, men at alt byggeri skal overholde bygningsreglementet. Siden nævner ikke solceller, så spørg byggeafdelingen om dit projekt.", ["ikb_bygg"]),
        ("<strong>Lokalplan eller kommuneplanramme:</strong> er dit område omfattet af en lokalplan, er det lokalplanens bestemmelser, der gælder. Er det ikke, er det de enkelte kommuneplanrammer. Hvis anlægget ikke stemmer med lokalplanens bestemmelser om tagmateriale, kan det kræve dispensation, skriver Energistyrelsen.", ["ikb_bygg", "ikb_kp", "ikb_ens"]),
        ("<strong>Andre forhold:</strong> Energistyrelsen anbefaler altid at kontakte kommunen, før du sætter solceller op, fordi lokalplaner, byplanvedtægter, fredninger og tinglyste servitutter kan have betydning, og nabohensyn i bygningsreglementet kan give krav om byggetilladelse.", ["ikb_ens"]),
      ]),
    ]),
    ("Servicemål og gebyr", [
      ("p", "Byggesager i Ikast-Brande Kommune er gebyrfrie, og det gælder alle afgørelser efter byggeloven, herunder byggetilladelser og nedrivningstilladelser. Kommunen tilbyder et indledende møde senest 5 arbejdsdage efter din henvendelse og screener sagen for at afgøre, om der kan gives en byggetilladelse med det samme. Målet er at behandle en byggetilladelse inden for 20 arbejdsdage, efter at kommunen har alle oplysninger. I sager med høring, dispensation eller andre tilladelser forventes byggetilladelsen 10 arbejdsdage efter, at den gældende tilladelse eller dispensation foreligger.", ["ikb_bygg"]),
    ]),
    ("Svarfrist for tagsolceller", [
      ("p", "Energistyrelsen skriver, at myndighederne som udgangspunkt har en frist på tre måneder til installation af solenergiudstyr, herunder solceller på tage. For tagsolceller på højst 100 kW betragtes tilladelsen som givet, hvis du ikke har fået svar fra myndighederne inden for en måned i tilladelsesprocessen. Et svar kan være en tilladelse, et afslag eller besked om, at ansøgningen ikke er fyldestgørende.", ["ikb_ens"]),
    ]),
    ("Meld anlægget til BBR og kontakt", [
      ("p", "Som ejer skal du sikre, at BBR har de korrekte oplysninger om din ejendom, når byggeriet er færdigt, også selv om du ikke skal søge om tilladelse. Du søger via Byg og Miljø. Teknik og Miljø i Ikast-Brande Kommune kan kontaktes på telefon 99 60 33 50 eller teknikogmiljoomraade@ikast-brande.dk.", ["ikb_bygg", "ikb_kp"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på taget i Ikast uden at søge?", "Kommunens side om at bygge eller lave om nævner ikke solceller særskilt. Alt byggeri skal overholde bygningsreglementet, og lokalplanen kan stille krav til tagmaterialet, så spørg Teknik og Miljø, før du bestiller.", ["ikb_bygg", "ikb_ens"]),
    ("Er der gebyr på en byggesag i Ikast-Brande Kommune?", "Nej. Kommunen skriver, at byggesager er gebyrfrie, og det gælder alle afgørelser efter byggeloven, herunder byggetilladelser og nedrivningstilladelser.", ["ikb_bygg"]),
    ("Hvor hurtigt svarer kommunen på en ansøgning om solceller på taget?", "Kommunens servicemål for en byggetilladelse er 20 arbejdsdage, efter at alle oplysninger er modtaget. Energistyrelsen skriver desuden, at en tilladelse til tagsolceller på højst 100 kW betragtes som givet, hvis du ikke har fået svar inden for en måned i tilladelsesprocessen.", ["ikb_bygg", "ikb_ens"]),
  ],
}
FV_PAGE["ikast"] = {
  "kw": "fjernvarme ikast / energi ikast fjernvarme / varmepumpe ikast",
  "evidence": "Energi Ikasts sider om fjernvarme og fakta samt takstbladene for 2026 og 2027 og Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 7/12 2026).",
  "intro": "Fjernvarmen i Ikast leveres af Energi Ikast Varme, og 66 % af husene i Ikast-Brande Kommune har fjernvarme. Forsyningstilsynet opgjorde standardhuset hos Energi Ikast Varme til 14.917 kr. om året pr. 31. august 2026 med en varmepris på 596 kr. pr. MWh. Her er status og prisen.",
  "status": [
    ("<strong>Leverandør:</strong> Energi Ikast forsyner Ikast, Tulstrup, Isenvad, Bording og Engesvang-Moselund med fjernvarme. Brande har sit eget værk, Brande Fjernvarme, som også står i Forsyningstilsynets statistik.", ["ikb_ei", "ft_aug26"]),
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynets eneste post for Energi Ikast Varme hedder Bording Kraftvarmeværk, og den svarer til selskabets takstblad for Ikast/Bording: 596 kr. pr. MWh. Standardhuset kostede 14.917 kr. om året, 7,0 % (1.131 kr.) mindre end i august 2025 og 5,9 % (837 kr.) mere end i august 2023.", ["ft_aug26", "ikb_takst"]),
    ("<strong>Takstblad 2026 og 2027:</strong> for 2026 er prisen 596,25 kr. pr. MWh inkl. moms, og for 2027 er den 573,75 kr. Arealafgiften er 25 kr. pr. m² og abonnementet 875 kr. om året i begge år. Selskabets eget eksempel for et parcelhus på 125 m² og 13,4 MWh giver en forbrugsafgift på 11.989,75 kr. om året med 2026-priser og 11.688,25 kr. med 2027-priser, begge inkl. moms og uden evt. motivationstarif.", ["ikb_takst", "ikb_takst27"]),
    ("<strong>Varmekilder:</strong> en stor del af varmen i Ikast kommer fra Herningværket via en 15 km lang transmissionsledning, i Bording dækker en varmepumpe op til 80 % af forbruget, og i Isenvad bidrager et solvarmeanlæg. Selskabet skriver, at omkring 90 % af den leverede varme kan kaldes grøn.", ["ikb_fakta"]),
    ("<strong>Tilslutning:</strong> tilslutningsbidraget til et parcelhus er 18.125 kr. inkl. moms med de første 15 meter stikledning, og hver ekstra meter koster 1.000 kr. inkl. moms. Selskabet skriver, at der som regel skal udarbejdes et projektforslag efter varmeforsyningsloven.", ["ikb_til"]),
  ],
  "local_take": "Priserne i tabellen er Forsyningstilsynets standardhuspris for de værker, der ligger i Ikast-Brande Kommune. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. Fyrer du med gas eller olie, så spørg Energi Ikast, om din adresse kan tilsluttes, og hvad en tilslutning koster. Ligger din adresse uden for forsyningsområdet, er en varmepumpe det naturlige alternativ.",
  "contact": ("Energi Ikast", "96 60 00 33 · info@energi-ikast.dk", "ikb_ei"),
  "faq": [
    ("Hvad koster fjernvarme fra Energi Ikast i Ikast?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 14.917 kr. om året og en varmepris på 596 kr. pr. MWh inkl. moms. Selskabets takstblad for 2026 har en pris på 596,25 kr. pr. MWh, en arealafgift på 25 kr. pr. m² og et abonnement på 875 kr. om året.", ["ft_aug26", "ikb_takst"]),
    ("Bliver fjernvarmen i Ikast billigere i 2027?", "Selskabets takstblad pr. 1. januar 2027 har en pris på 573,75 kr. pr. MWh inkl. moms mod 596,25 kr. i 2026. Arealafgiften på 25 kr. pr. m² og abonnementet på 875 kr. om året er uændrede.", ["ikb_takst", "ikb_takst27"]),
    ("Hvor kommer fjernvarmen i Ikast fra?", "Selskabet skriver, at en stor del af fjernvarmen i Ikast kommer fra Herningværket, som er selskabets største varmekilde, via en 15 km lang transmissionsledning.", ["ikb_fakta"]),
  ],
}
SOL_REG["lilleroed"] = {
  "kw": "solceller lillerød / byggetilladelse solceller allerød kommune / byggesagsgebyr allerød",
  "evidence": "Allerød Kommunes sider om regler og lovgivning for solceller, byggesagsgebyr og sagsbehandlingstider for byggesager (tjekket 7/12 2026).",
  "intro": "Allerød Kommune skriver, at solceller som udgangspunkt ikke kræver tilladelse, når anlægget ligger plant på taget, men at byggeretten og lokalplanen skal overholdes. Timeprisen for byggesager er 1.137 kr. i 2026. Her er reglerne, gebyret og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Plant på taget:</strong> som udgangspunkt kræver solceller ingen tilladelse, når anlægget ligger plant på taget. Overholdes byggeretten i bygningsreglementet ikke, kræves byggetilladelse.", ["all_sol"]),
        ("<strong>Lokalplan, byplanvedtægt og deklaration:</strong> de kan stille krav til placering og udseende. Kommunen skriver, at et anlæg kan have en størrelse og udformning, så det efter lokalplanens bestemmelser skal betragtes som en del af tagmaterialet, og at solceller på bevaringsværdige bygninger kan kræve dispensation.", ["all_sol"]),
        ("<strong>Terræn:</strong> et fritstående anlæg på terræn kræver byggetilladelse og vurderes konkret, fordi der ikke findes en byggeret til dem.", ["all_sol"]),
      ]),
    ]),
    ("Hvis du søger dispensation", [
      ("p", "Kræver projektet dispensation, skal du medsende en begrundet dispensationsansøgning og gerne angive, hvilken bestemmelse du søger om dispensation fra, fx paragraffen i bygningsreglementet eller lokalplanens nummer og paragraf. Kommunen beder om en situationsplan, der viser, hvilken tagflade anlægget skal sidde på, og hvor meget af tagfladen det fylder, samt panelernes afstand til skel. Er du i tvivl om, om det kræver dispensation, kan du kontakte Plan og Byg.", ["all_sol"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Byggesagsgebyret beregnes efter den tid, kommunen bruger, og timeprisen er 1.137 kr. fra 1. januar 2026. Gebyret opkræves i to rater, den første fra sagen påbegyndes til afgørelsen og den anden fra afgørelsen til sagens afslutning, og det dækker også afslag og tilbagetrukne ansøgninger. Kommunen kræver ikke gebyr, hvis sagen afvises ved ansøgning. Kommunens målsætning er i gennemsnit 10 uger (70 kalenderdage) fra sagen er fuldt oplyst, men kræver sagen dispensation, helhedsvurdering, anden tilladelse eller høring, skal du typisk regne med 2-3 måneder ekstra.", ["all_gebyr", "all_tider"]),
    ]),
    ("Ansøg og kontakt", [
      ("p", "Du søger via Byg og Miljø eller sender til planogbyg@alleroed.dk. Plan og Byg i Allerød Kommune har telefon 48 10 08 17, og telefontiden er mandag kl. 12-17, tirsdag kl. 8-14 og torsdag kl. 12-17.", ["all_sol", "all_gebyr"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på taget i Lillerød uden at søge?", "Som udgangspunkt ja, når anlægget ligger plant på taget, men kommunen skriver, at byggetilladelse kræves, hvis byggeretten ikke overholdes, og at lokalplan, byplanvedtægt eller deklaration kan stille krav. Er du i tvivl, så kontakt Plan og Byg.", ["all_sol"]),
    ("Hvad koster en byggesag i Allerød Kommune?", "Timeprisen er 1.137 kr. for 2026, og gebyret opkræves i to rater efter den tid, sagen tager. Kommunen skriver, at den ikke må opkræve mere, end sagen faktisk koster at behandle.", ["all_gebyr"]),
    ("Hvor lang tid tager en byggesag i Lillerød?", "Kommunens målsætning er i gennemsnit 10 uger (70 kalenderdage) fra sagen er fuldt oplyst. Kræver sagen dispensation, helhedsvurdering, anden tilladelse eller høring, skal du typisk regne med 2-3 måneder ekstra.", ["all_tider"]),
  ],
}
FV_PAGE["lilleroed"] = {
  "kw": "fjernvarme lillerød / norfors fjernvarme lillerød / varmepumpe lillerød",
  "evidence": "Allerød Kommunes sider om fjernvarme og kollektive løsninger og om olie- og naturgasfyr, Sagsvagts gengivelse af Økonomiudvalgets sag om varmeplanlægning 10. november 2026 og Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 7/12 2026).",
  "intro": "Der er endnu ikke fjernvarme til de fleste huse i Lillerød: 12 % af husene i Allerød Kommune har fjernvarme, og 60 % fyrer med gas. Kommunen skriver, at Norfors tidligst fremsender et projektforslag for Lillerød og Blovstrød medio 2028. Her er status, og hvad Forsyningstilsynet opgør for Norfors.",
  "status": [
    ("<strong>Leverandør:</strong> Allerød Kommunes varmeplan fra 2022 bygger på indmeldinger fra bl.a. Norfors, og Norfors er medejet af kommunen. Kommunen skriver, at der pågår afgrænsede projekter i Lynge-Uggeløse, blokvarme Brødeskov Kaserne og Teglværkskvarteret.", ["all_sags"]),
    ("<strong>Projekt for Lillerød og Blovstrød:</strong> det samlede område omfatter 5.100 ejendomme. Norfors' aktuelle tidsplan er, at kommunen modtager projektforslaget medio 2028, og byrådet godkendte tidsplanen 25. juni 2026. Kommunen skriver, at Norfors flere gange i 2025 og 2026 har meldt nye tidsplaner, som ikke blev overholdt.", ["all_sags"]),
    ("<strong>Varmeplanen:</strong> den gældende varmeplan er fra 2022 og er ikke retligt bindende. Kommunen arbejder på en revision, der skal udlægge mindst 75 % af kommunen til kollektiv forsyning, og forvaltningen forventede at fremlægge sag om valg af scenarie inden udgangen af 2026.", ["all_sags", "all_fjv"]),
    ("<strong>Ingen tilslutningspligt:</strong> kommunen skriver, at der ikke længere er tilslutningspligt til fjernvarme, så udbygningen afhænger af frivillig tilslutning, og at borgere, der i mellemtiden vælger individuelle varmepumper, kan reducere tilslutningsgrundlaget for et senere projekt.", ["all_sags"]),
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynets statistik har ingen post for et fjernvarmeværk i Allerød Kommune. Tabellen viser derfor Norfors, den kommende leverandør, som Forsyningstilsynet opgjorde til 25.084 kr. om året for standardhuset og 937 kr. pr. MWh inkl. moms, med noten priseftervisning 2024. Det er ikke en pris, du kan få i Lillerød i dag.", ["ft_aug26"]),
  ],
  "local_take": "Prisen i tabellen er Forsyningstilsynets standardhuspris for Norfors, som endnu ikke leverer i Lillerød, og den er kun en pejling. Ligger din adresse i et område uden fjernvarme, og skal gasfyret eller oliefyret skiftes, er en individuel varmepumpe det realistiske valg, mens du ikke kan regne med fjernvarme før tidligst efter 2028. Spørg kommunen, om din adresse ligger i et af de afgrænsede projekter, der allerede er i gang.",
  "contact": ("Allerød Kommune (varmeplan og fjernvarme)", "48 10 01 00 · kommunen@alleroed.dk", "all_fjv"),
  "faq": [
    ("Hvad koster fjernvarme i Lillerød?", "Det kan ikke opgøres endnu. Forsyningstilsynets statistik pr. 31. august 2026 har ingen post for et værk i Allerød Kommune. For Norfors, der er den planlagte leverandør, opgjorde Forsyningstilsynet standardhuset til 25.084 kr. om året og 937 kr. pr. MWh inkl. moms, men Norfors leverer ikke i Lillerød endnu.", ["ft_aug26"]),
    ("Hvornår kommer fjernvarmen til Lillerød?", "Kommunen skriver, at Norfors aktuelt planlægger at fremsende et projektforslag for Lillerød og Blovstrød medio 2028, og først derefter kan et projekt etableres. Tidsplanen har ændret sig flere gange.", ["all_sags"]),
    ("Må jeg stadig bruge mit gasfyr i Lillerød?", "Ja. Kommunen skriver, at regeringens mål er, at naturgasfyr er udfaset i 2035, men at der ikke er lovgivning på området, så naturgasfyr fortsat er lovlige. Nye oliefyr må ikke installeres siden 2016.", ["all_gas"]),
  ],
}

# ---------- 8. dec. 2026: Korsør og Grenaa ----------
# Forsyningstilsynets CSV har ingen særskilt post for Korsør. Envafors' fjernvarme i Slagelse og Korsør vises under posten SK Varme (postnr. 4200, Slagelse).
FV_PRICES["korsoer"] = [("SK Varme, Slagelse (aug. 2026)", "4200", "18.283", "671")]
FV_PRICES["grenaa"] = [
  ("Grenaa Varmeværk A.m.b.A. (aug. 2026)", "8500", "11.706", "390"),
  ("Auning Varmeværk (aug. 2026)", "8963", "16.597", "600"),
  ("Trustrup-Lyngby Varmeværk (aug. 2026)", "8570", "18.239", "736"),
  ("Allingåbro Varmeværk (aug. 2026)", "8961", "20.764", "810"),
]
SOL_REG["korsoer"] = {
  "kw": "solceller korsør / byggetilladelse solceller slagelse kommune / lokalplan korsør solceller",
  "evidence": "Slagelse Kommunes sider om solcelleanlæg, om at bygge og om hjælp fra en byggesagsbehandler samt kommunens administrationsgrundlag for solfangere og solcelleanlæg fra 20. september 2022 (tjekket 8/12 2026).",
  "intro": "Slagelse Kommune kræver ikke tilladelse til solceller, der overholder byggeretten og ligger uden for en lokalplan med krav til taget. I Korsør by er der en ny, restriktiv lokalplan, som du bør tjekke. Byggetilladelser er gebyrfrie. Her er reglerne, tiderne og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Byzone, lokalplanlagt område:</strong> stiller lokalplanen krav til bygningens udseende eller tagdækning, skal du søge dispensation, før du lægger solceller på taget. Kommunen skriver, at den er indstillet på at støtte grøn energi og så vidt muligt tillade solceller, men også på at værne om nærmiljøet og helheden.", ["kor_adm"]),
        ("<strong>Blanke tagmaterialer:</strong> en lokalplan kan sige, at blanke eller reflekterende tagmaterialer ikke må bruges. Kommunen skriver, at solceller ikke er et tagdækningsmateriale og kan sammenlignes med en række ovenlysvinduer, så de ikke specifikt vurderes at stride mod bestemmelsen. Størrelse, omfang og taghældning vurderes dog i forhold til naboerne.", ["kor_adm"]),
        ("<strong>Korsør by:</strong> administrationsgrundlaget nævner Korsør blandt de byer med bevarende lokalplaner, hvor kommunen foretager konkrete vurderinger. For Korsør by skriver kommunen, at registranten er til en vis hjælp, og at der er udarbejdet en ny, restriktiv lokalplan. Papiret er fra 2022, så bed kommunen om de gældende bestemmelser for din adresse.", ["kor_adm"]),
        ("<strong>SAVE-værdi:</strong> bygninger med SAVE-vurdering 1-2 er fredede eller særlig bevaringsværdige, og her kan dispensation normalt ikke komme på tale. Ved 3-4 kræves en særskilt vurdering, og ved 5-10 kan der dispenseres på visse betingelser.", ["kor_adm"]),
      ]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Kommunen skriver, at du ikke skal betale gebyr for en byggetilladelse. Er sagen fuldt belyst, og kræver den ikke dispensation, partshøring, naboorientering eller andre tilladelser, arbejder kommunen på svar inden for 3 arbejdsdage for straks-sager og 3 uger for enfamiliehuse. Kræver sagen dispensation, partshøring eller naboorientering, lægges normalt 3-4 uger til. Landzonetilladelser til private tager 12-15 uger.", ["kor_bygge"]),
    ]),
    ("Når du ikke skal søge", [
      ("p", "Kræver dit anlæg ingen tilladelse, skal du selv ændre oplysningerne i BBR. Kommunen skriver, at du først skal tjekke lokalplaner, tinglyste deklarationer, fredede og bevaringsværdige bygninger og naturbeskyttelse. Batterier kan ofte opsættes uden tilladelse, men de skal anmeldes til netselskabet og tilsluttes af en autoriseret elinstallatør.", ["kor_sol"]),
    ]),
    ("Kontakt", [
      ("p", "Plan, Byg og Erhverv i Slagelse Kommune kan kontaktes på telefon 58 57 37 37 mandag, tirsdag, torsdag og fredag kl. 10.00-12.15 (onsdag er der lukket) eller på teknik@slagelse.dk. Kommunen forsøger at svare på mails inden for 2-5 arbejdsdage.", ["kor_byg"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på taget i Korsør uden at søge?", "Ja, hvis huset ligger uden for en lokalplan med krav til taget, og anlægget overholder byggeretten. Ligger huset i en lokalplan, der stiller krav til udseende eller tagdækning, skal du søge dispensation. Tjek lokalplanen for din adresse først, især i Korsør by.", ["kor_adm", "kor_sol"]),
    ("Er der en restriktiv lokalplan i Korsør?", "Kommunens administrationsgrundlag fra 2022 skriver, at der for Korsør by er udarbejdet en ny, restriktiv lokalplan, og at en registrant er til en vis hjælp. Hvad den betyder for netop din bygning, afgør kommunen konkret, så spørg, før du bestiller.", ["kor_adm"]),
    ("Hvad koster en byggetilladelse til solceller i Slagelse Kommune?", "Kommunen skriver, at du ikke skal betale gebyr for en byggetilladelse.", ["kor_bygge"]),
  ],
}
FV_PAGE["korsoer"] = {
  "kw": "fjernvarme korsør / envafors fjernvarme korsør / varmepumpe korsør",
  "evidence": "Slagelse Kommunes side om fjernvarme (senest opdateret 2/12 2026), Envafors' side om 95 % vedvarende energi og Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 8/12 2026).",
  "intro": "I Korsør leverer Envafors fjernvarme fra et værk i den nordlige del af byen, og kommunen skriver, at fjernvarmen i Halsskov er udrullet. Forsyningstilsynet har ingen særskilt post for Korsør, så tabellen viser SK Varme i Slagelse, som er den nærmeste. Her er status, prisen og forbeholdene.",
  "status": [
    ("<strong>Leverandør:</strong> kommunen skriver, at Envafors, tidligere SK Forsyning A/S, forsyner de fleste områder i Slagelse og Korsør. Envafors skriver selv, at omkring 95 % af varmen fra selskabets værker er baseret på vedvarende energi, bl.a. halm, flis, solvarme og store varmepumper i Slagelse og Korsør.", ["kor_fv", "kor_env"]),
    ("<strong>Varmeværket i Korsør:</strong> værket i den nordlige del af byen producerer fjernvarmen på et halmfyret anlæg og et solvarmeanlæg. Kommunen skriver, at der arbejdes på at etablere en stor varmepumpe, og at anlægget leverer til Korsør og dele af Halsskov.", ["kor_fv"]),
    ("<strong>Halsskov, Svenstrup og Musholm:</strong> fjernvarmeudrulningen i Halsskov er gennemført (status februar 2025). For Svenstrup forventes en endelig afgørelse i 2029/30, og Musholm afventer den nye varmeplan.", ["kor_fv"]),
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynets statistik har ingen post for Korsør. Posten SK Varme, opført under postnummer 4200, kostede 18.283 kr. om året for standardhuset og 671 kr. pr. MWh inkl. moms, uændret siden august 2025 og 4.282 kr. (30,6 %) mere end i august 2023. Envafors forsyner både Slagelse og Korsør, men tjek din egen takst hos selskabet.", ["ft_aug26", "kor_fv"]),
    ("<strong>Ingen tvang:</strong> kommunen skriver, at tilslutningspligten i nye fjernvarmeområder er afskaffet fra 1. januar 2019, så du kan beholde din nuværende varmekilde, selv om der kommer fjernvarme, hvor du bor. Går du fra gas til fjernvarme, kan du søge Evidas afkoblingsordning, som kommunen skriver løber til udgangen af 2026.", ["kor_fv"]),
  ],
  "local_take": "Prisen i tabellen er Forsyningstilsynets standardhuspris for SK Varme i Slagelse og kun en pejling for Korsør, fordi statistikken ikke har en særskilt Korsør-post. Bor du i Korsør by eller Halsskov, så spørg Envafors, om din adresse kan tilsluttes, og hvad tilslutningen koster, før du vælger varmepumpe. Ligger du uden for forsyningsområdet, fx i Svenstrup eller på Musholm, er en luft til vand-varmepumpe det realistiske valg i de kommende år.",
  "contact": ("Envafors (fjernvarme i Slagelse og Korsør)", "58 36 25 00 · kontakt@envafors.dk", "kor_env"),
  "faq": [
    ("Hvad koster fjernvarme i Korsør?", "Forsyningstilsynet har ingen særskilt post for Korsør. For SK Varme i Slagelse opgjorde de standardhuset til 18.283 kr. om året pr. 31. august 2026 og en varmepris på 671 kr. pr. MWh inkl. moms. Envafors forsyner både Slagelse og Korsør, så kontakt selskabet for din egen takst.", ["ft_aug26", "kor_fv"]),
    ("Hvor kommer fjernvarmen i Korsør fra?", "Kommunen skriver, at Envafors' varmeværk i den nordlige del af Korsør producerer fjernvarmen på et halmfyret anlæg og et solvarmeanlæg, og at der arbejdes på at etablere en stor varmepumpe.", ["kor_fv"]),
    ("Er fjernvarmen udrullet i Halsskov?", "Ja. Kommunen skriver, at fjernvarmeudrulningen i Halsskov er gennemført, med status fra februar 2025. Værket i Korsør leverer til Korsør og dele af Halsskov.", ["kor_fv"]),
  ],
}
SOL_REG["grenaa"] = {
  "kw": "solceller grenaa / byggetilladelse solceller norddjurs kommune / byggesagsgebyr norddjurs",
  "evidence": "Norddjurs Kommunes sider om solcelleanlæg og solfangere, byggesagsgebyr, sagsbehandlingstider og straksbehandling samt kommunens nyhed om byggesagsbehandlingen fra 9. april 2026 (tjekket 8/12 2026).",
  "intro": "Norddjurs Kommune skriver, at solceller på enfamiliehuse, sommerhuse og sekundære bygninger ikke kræver byggetilladelse, når byggeretten overholdes. Byggesagsgebyret er 686 kr. i timen i 2026. Her er reglerne, gebyret og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>På bygninger:</strong> solceller på enfamiliehuse, sommerhuse og sekundære bygninger kræver ikke byggetilladelse, når bygningsreglementets højde- og afstandsregler overholdes. På andre bygninger kræves tilladelse, hvis anlægget ændrer de bærende konstruktioners virkemåde, eller hvis panelerne ikke monteres parallelt med tagfladen. Lastændringer under 5 % regnes ikke som en ændring.", ["nd_sol"]),
        ("<strong>På terræn:</strong> et anlæg på terræn er en selvstændig konstruktion og kræver byggetilladelse. I landzone kræves også landzonetilladelse.", ["nd_sol"]),
        ("<strong>Tjek først:</strong> kommunen anbefaler, at du undersøger lokalplan, byplanvedtægt og tinglyste servitutter, fx om tagmateriale, om huset er fredet eller bevaringsværdigt, om refleksioner kan genere naboerne, og om taget kan bære belastningen.", ["nd_sol"]),
      ]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Timeprisen for byggesager er 686 kr. i 2026 mod 659 kr. i 2025. Gebyret er momsfrit og betales i to rater, første rate ved tilladelsen og anden ved ibrugtagning eller afslutning. Solcelleanlæg er ikke undtaget for gebyr, medmindre de opføres ved landbrugets avls- og driftsbygninger eller erhvervsbygninger. Også tid til forhåndsdialog bliver pålagt gebyr.", ["nd_gebyr", "nd_tider"]),
      ("p", "Kommunens servicemål er svar inden for 15 arbejdsdage på fuldt oplyste og ukomplicerede sager. Er sagen ikke fuldt oplyst, kan der gå 8-10 uger, før kommunen begynder sagsbehandlingen. DI Byggeri har opgjort den gennemsnitlige sagsbehandlingstid til 32 dage, mod 56 dage på landsplan.", ["nd_tider", "nd_nyhed"]),
    ]),
    ("Meld til BBR og kontakt", [
      ("p", "Du skal altid melde et solcelleanlæg til BBR med adresse, anlæggets areal og effekt i kW. Byggegruppen i Norddjurs Kommune har telefon 89 59 11 68 og e-mail byggesag@norddjurs.dk.", ["nd_sol"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller på taget i Grenaa uden at søge?", "På et enfamiliehus, sommerhus eller en sekundær bygning ja, hvis byggerettens højde- og afstandsregler overholdes. Tjek lokalplan og servitutter først, og meld anlægget til BBR bagefter.", ["nd_sol"]),
    ("Hvad koster en byggesag i Norddjurs Kommune?", "Kommunen opkræver efter forbrugt tid, og timeprisen er 686 kr. i 2026. Gebyret betales i to rater. Solcelleanlæg på boliger er ikke fritaget.", ["nd_gebyr"]),
    ("Hvor hurtigt svarer Norddjurs Kommune på en byggeansøgning?", "Servicemålet er 15 arbejdsdage for fuldt oplyste, ukomplicerede sager. DI Byggeri har opgjort den gennemsnitlige sagsbehandlingstid til 32 dage i kommunen, mod 56 dage i landet.", ["nd_tider", "nd_nyhed"]),
  ],
}
FV_PAGE["grenaa"] = {
  "kw": "fjernvarme grenaa / grenaa varmeværk / varmepumpe grenaa",
  "evidence": "Norddjurs Kommunes side om kollektiv varmeforsyning, Grenaa Varmeværks takstblad 2026 og Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 8/12 2026).",
  "intro": "Grenaa har fjernvarme fra Grenaa Varmeværk, og 62 % af husene i Norddjurs Kommune er tilsluttet fjernvarme. Forsyningstilsynet opgjorde standardhuset hos Grenaa Varmeværk til 11.706 kr. om året pr. 31. august 2026 med en varmepris på 390 kr. pr. MWh. Her er status, taksterne og tilslutningen.",
  "status": [
    ("<strong>Leverandør:</strong> Grenaa Varmeværk A.m.b.A. på Energivej 6 er et af de kollektive fjernvarmeværker i kommunen. Kommunens liste anfører flis og solvarme som værkets primære energikilder.", ["nd_kvarme"]),
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynet opgjorde standardhuset til 11.706 kr. om året og 390 kr. pr. MWh inkl. moms. Det er 1.706 kr. (17,1 %) mere end i august 2023 og 226 kr. (2,0 %) mere end i august 2025. Takstbladet for 2026 har samme MWh-pris: 312 kr. ekskl. moms og 390 kr. inkl. moms.", ["ft_aug26", "gvv_takst"]),
    ("<strong>Faste takster 2026:</strong> effektbidraget er 28,25 kr. pr. m² bolig- og erhvervsareal inkl. moms, og abonnementet er 975 kr. om året for en 1,5 m³-måler. Leje af varmeunit koster 2.460 kr. om året inkl. moms, hvis du har en abonnementsaftale. Takstbladet har også en motivationstarif, der giver fradrag eller tillæg på 1 % af forbruget pr. grad, din returtemperatur afviger fra forventningen.", ["gvv_takst"]),
    ("<strong>Tilslutning:</strong> investeringsbidraget til et fritliggende enfamiliehus på op til 150 m² er 22.500 kr. inkl. moms, til et række- eller kædehus 15.000 kr. og til en etagebolig 11.250 kr. Stikledningen koster 1.210 kr. pr. meter inkl. moms. Et nyt lavenergihus får 50 % rabat på investeringsbidraget.", ["gvv_takst"]),
    ("<strong>Pligter:</strong> kommunen skriver, at der er tilslutningspligt for ny bebyggelse i flere områder, typisk i lokalplanen, og at eksisterende bebyggelse kan pålægges pligten med 9 års varsel. I områder udlagt til kollektiv varme er der forbud mod elvarme, men ikke mod eldrevne varmepumper.", ["nd_kvarme"]),
  ],
  "local_take": "Priserne i tabellen er Forsyningstilsynets standardhuspriser for de værker, der ligger i Norddjurs Kommune. Har du fjernvarme fra Grenaa Varmeværk, er en varmepumpe sjældent økonomisk oplagt. Bor du i Grenaa uden fjernvarme, så spørg værket og kommunen, om din adresse kan tilsluttes, og om der er tilslutningspligt, før du vælger. Ligger du uden for et fjernvarmeområde, er en luft til vand-varmepumpe det naturlige alternativ.",
  "contact": ("Grenaa Varmeværk", "86 32 17 44 · adm@grenaavarme.dk", "gvv_takst"),
  "faq": [
    ("Hvad koster fjernvarme fra Grenaa Varmeværk?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 11.706 kr. om året og en varmepris på 390 kr. pr. MWh inkl. moms. Takstbladet for 2026 har et effektbidrag på 28,25 kr. pr. m² og et abonnement på 975 kr. om året for en 1,5 m³-måler, begge inkl. moms.", ["ft_aug26", "gvv_takst"]),
    ("Hvad koster det at blive tilsluttet fjernvarme i Grenaa?", "Investeringsbidraget til et fritliggende enfamiliehus op til 150 m² er 22.500 kr. inkl. moms ifølge takstbladet for 2026, og stikledningen koster 1.210 kr. pr. meter inkl. moms. Nye lavenergihuse får 50 % rabat på investeringsbidraget.", ["gvv_takst"]),
    ("Kan kommunen tvinge mig til at tilslutte mig fjernvarme?", "Kommunen skriver, at ny bebyggelse kan have tilslutningspligt, typisk fastsat i en lokalplan, og at eksisterende bebyggelse kan pålægges pligten med 9 års varsel. Pligten skal tinglyses på ejendommen.", ["nd_kvarme"]),
  ],
}

# ---------- 9. dec. 2026: Odder og Værløse ----------
# Forsyningstilsynets CSV (aug. 2026): Odder har to værker med postnr. 8300; Værløse Varmeværk (3500) er byens eget værk. Farum bruger samme række.
FV_PRICES["odder"] = [
  ("Odder Varmeværk A.m.b.A. (aug. 2026)", "8300", "19.786", "862"),
  ("Boulstrup-Hou Kraftvarmeværk A.m.b.A. (aug. 2026)", "8300", "20.025", "875"),
]
FV_PRICES["vaerloese"] = [("Værløse Varmeværk (aug. 2026)", "3500", "17.876", "526")]
SOL_REG["odder"] = {
  "kw": "solceller odder / byggetilladelse solceller odder kommune / byggesagsgebyr solceller odder",
  "evidence": "Odder Kommunes sider om byggetilladelse, byggesagsgebyr, ofte stillede spørgsmål om byggeri og forhåndsdialog samt kommunens nyhed om gebyrfritagelse for vedvarende energi (tjekket 9/12 2026).",
  "intro": "Odder Kommune har ikke en særskilt solcelleside, men opkræver ikke byggesagsgebyr for solcelleanlæg, og den første time forhåndsdialog er gratis. Før du bestiller, skal du tjekke lokalplan, servitutter og eventuelle andre tilladelser. Her er reglerne, gebyret og hvem du kontakter.",
  "sections": [
    ("Hvornår skal du søge?", [
      ("ul", [
        ("<strong>Ikke nævnt som tilladelsespligtigt:</strong> kommunens FAQ om byggeri opregner udvidelse af boligarealet, udvidelse af erhvervsarealet og ændret anvendelse som sager, der kræver tilladelse, og skriver, at andre byggeprojekter også kan, afhængigt af størrelse, placering og reglerne for ejendommen. Solceller er ikke nævnt, og vi har ikke fundet en solcelleside på kommunens hjemmeside.", ["odd_faq"]),
        ("<strong>Lokalplan, servitut og deklaration:</strong> kommunen anbefaler, at du undersøger, om der gælder en lokalplan eller byplanvedtægt, om projektet overholder områdets bestemmelser, og om der er tinglyste servitutter eller deklarationer.", ["odd_byg"]),
        ("<strong>Landzone og dispensation:</strong> kræver projektet andre tilladelser, fx landzonetilladelse eller dispensation, skal du afklare det før opsætningen. Kræver projektet både bygge- og landzonetilladelse, søger du gennem Byg & Miljø; kræver det ikke byggetilladelse, sender du ansøgningen til byggeri@odder.dk.", ["odd_byg", "odd_faq"]),
      ]),
    ]),
    ("Gebyr", [
      ("p", "Byggesagsgebyret beregnes efter tidsforbrug, og timeprisen er 1.050 kr. for ansøgninger modtaget fra 11. juni 2025. Der opkræves dog ikke gebyr for ansøgninger om vedvarende energianlæg, fx solcelleanlæg og solvarmeanlæg, modtaget efter 1. april 2026. Kommunens nyhed fra 27. april 2026 oplyser, at det gælder både store og små anlæg, også til private. Er du i tvivl om, hvorvidt dit projekt er omfattet, kan du kontakte Team Byggeri.", ["odd_gebyr", "odd_nyhed"]),
    ]),
    ("Gratis forhåndsdialog", [
      ("p", "Kommunen tilbyder en forhåndsdialog om dit projekt, hvor den første time er gratis; varer mødet længere, opkræves gebyr for resten af tiden. Du booker ved at skrive til byggeri@odder.dk med adresse, type af projekt og eventuelle spørgsmål og gerne tegninger eller fotos. Dialogen er vejledende, erstatter ikke en tilladelse, og det er fortsat dit ansvar, at projektet overholder reglerne.", ["odd_for"]),
    ]),
    ("Ansøg og kontakt", [
      ("p", "Kræver dit projekt tilladelse, søger du digitalt via Byg & Miljø. Team Byggeri kan kontaktes på 87 80 36 07 eller byggeri@odder.dk. Telefontiderne er mandag, tirsdag og torsdag 10-14 og fredag 10-12, mens onsdag er lukket.", ["odd_gebyr"]),
    ]),
  ],
  "faq": [
    ("Hvad koster en byggesag til solceller i Odder Kommune?", "Intet i byggesagsgebyr, hvis ansøgningen er modtaget efter 1. april 2026, for kommunen opkræver ikke gebyr for vedvarende energianlæg som solceller. Til andre byggesager er timeprisen 1.050 kr. for ansøgninger modtaget fra 11. juni 2025.", ["odd_gebyr", "odd_nyhed"]),
    ("Hvordan søger jeg byggetilladelse i Odder Kommune?", "Digitalt via Byg & Miljø. Vedlæg tegninger, beskrivelser og nødvendig dokumentation; en ansøgning, der er fyldestgørende fra start, kan ofte behandles hurtigere, og manglende materiale kan forlænge sagsbehandlingen.", ["odd_byg", "odd_gebyr"]),
    ("Hvornår kan jeg ringe til Team Byggeri i Odder?", "Telefon 87 80 36 07 er åben mandag, tirsdag og torsdag 10-14 og fredag 10-12. Onsdag er lukket. Du kan også skrive til byggeri@odder.dk.", ["odd_gebyr"]),
  ],
}
FV_PAGE["odder"] = {
  "kw": "fjernvarme odder / odder varmeværk pris / varmepumpe odder",
  "evidence": "Odder Kommunes sider om varmeplanlægning, Odder Varmeværks firmaprofil, prisblad for 2026, nyhed om priserne og side om det nye varmeværk, Boulstrup-Hou Kraftvarmeværks prisside samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 9/12 2026).",
  "intro": "Fjernvarmen i Odder leveres af Odder Varmeværk, og 67 % af husene i Odder Kommune har fjernvarme. Værkets forbrugsbidrag er 862,50 kr. pr. MWh inkl. moms i 2026, og Forsyningstilsynet opgjorde standardhuset til 19.786 kr. om året. Her er status, taksterne og hvad det betyder for en varmepumpe.",
  "status": [
    ("<strong>Leverandør:</strong> Odder Varmeværk er et forbrugerejet andelsselskab, der startede i 1957 og i dag har ca. 5.500 andelshavere. Forsyningsområdet blev udvidet med Saksild og Rørt i 2017, og værket fusionerede i 2020 med Gylling Ørting Falling Kraftvarmeværk og i sommeren 2024 med Hundslund Oldrup Kraftvarmeværk.", ["odd_vv"]),
    ("<strong>Takst 2026 (inkl. moms):</strong> forbrugsbidraget er 862,50 kr. pr. MWh i Odder, Gylling, Ørting, Falling, Hundslund og Oldrup og 925 kr. i Saksild og Rørt. De faste bidrag er et abonnement på 1.250 kr. om året og et effektbidrag på 22,50 kr. pr. m² afregningsareal. I områder, der er markeret med grønt i værkets takstzoner, betales desuden et grønt omstillingsbidrag på 3.750 kr. om året for fritliggende enfamiliehuse og 1.875 kr. for øvrige boliger.", ["odd_pris"]),
    ("<strong>Ændring i 2026:</strong> værket skriver, at de faste bidrag var uændrede i forhold til 2025, mens det variable steg med 40 kr. pr. MWh inkl. moms, hvilket for et standardhus svarer til en merudgift på 536 kr. om året.", ["odd_pn"]),
    ("<strong>Tilslutning (inkl. moms):</strong> investeringsbidraget er 24.812,50 kr. for et fritliggende enfamiliehus, 16.500 kr. for et kæde- eller rækkehus og 12.375 kr. for en etagebolig. Stikledningen til og med dimension DN 25 koster 2.000 kr. pr. meter.", ["odd_pris"]),
    ("<strong>Hou:</strong> Boulstrup-Hou Kraftvarmeværk er et selvstændigt værk i kommunen. Det lå i Forsyningstilsynets statistik pr. 31. august 2026 på 20.025 kr. om året for standardhuset og 875 kr. pr. MWh, og kundeadministrationen sker gennem Odder Forsyning.", ["ft_aug26", "odd_bh"]),
    ("<strong>Fremtid:</strong> kontrakten med Kredsløb udløber i 2030, og Odder Varmeværk planlægger et nyt varmeværk med egen produktion. Projektet er stadig i planlægningsfasen.", ["odd_nv"]),
  ],
  "local_take": "Priserne i tabellen er Forsyningstilsynets standardhuspriser for de to værker i Odder Kommune, som statistikken knytter til postnummer 8300. Har du fjernvarme fra Odder Varmeværk, er en varmepumpe sjældent økonomisk oplagt. Ligger din adresse uden for et forsyningsområde, peger kommunen på en luft til vand-varmepumpe som det oplagte alternativ, så spørg først værket, om der er fjernvarme ved din vej.",
  "contact": ("Odder Forsyning (Odder Varmeværk)", "86 56 10 20 · info@odderforsyning.dk", "odd_vv"),
  "faq": [
    ("Hvad koster fjernvarme fra Odder Varmeværk?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 19.786 kr. om året og en varmepris på 862 kr. pr. MWh inkl. moms. Prisbladet for 2026 har et forbrugsbidrag på 862,50 kr. pr. MWh, et abonnement på 1.250 kr. om året og et effektbidrag på 22,50 kr. pr. m², alt inkl. moms.", ["ft_aug26", "odd_pris"]),
    ("Hvad koster det at blive tilsluttet Odder Varmeværk?", "Prisbladet for 2026 har et investeringsbidrag på 24.812,50 kr. inkl. moms til et fritliggende enfamiliehus, 16.500 kr. til et kæde- eller rækkehus og 12.375 kr. til en etagebolig. Stikledningen til og med DN 25 koster 2.000 kr. pr. meter inkl. moms.", ["odd_pris"]),
    ("Hvad sker der med fjernvarmen i Odder, når kontrakten med Kredsløb udløber i 2030?", "Odder Varmeværk skriver, at kontrakten udløber i 2030, og at værket planlægger at etablere sin egen produktion med bl.a. en stor luft til vand-varmepumpe, et biomasseanlæg og en elkedel. Værket håber at starte etableringen i 2027, og projektet er stadig i planlægningsfasen.", ["odd_nv"]),
  ],
}
SOL_REG["vaerloese"] = {
  "kw": "solceller værløse / byggetilladelse solceller furesø kommune / dispensation solceller lokalplan værløse",
  "evidence": "Furesø Kommunes side om solceller og andre faste konstruktioner og kommunens takstside for byggesagsgebyr (tjekket 9/12 2026).",
  "intro": "Furesø Kommune, hvor Værløse ligger, lader dig normalt sætte solceller direkte på tagfladen uden byggetilladelse, hvis de holder mindst 2,5 meter til skel. Lokalplanen kan dog kræve en dispensation først. Her er rækkefølgen, gebyret og kontakten.",
  "sections": [
    ("Hvad koster det?", [
      ("p", "Kommunens takstside nævner en timepris for byggesagsbehandling på 1.062 kr., men sætter den under 2025-overskriften, så spørg efter den gældende sats. Regningen følger medgået tid og kommer i to rater, den første til og med byggetilladelsen og den anden fra tilladelsen til færdigmelding eller ibrugtagning. En forespørgsel uden ansøgning og et afslag er gebyrfrie.", ["vae_gebyr"]),
    ]),
    ("Tre spørgsmål, før du bestiller", [
      ("ul", [
        ("<strong>Sidder anlægget direkte på taget?</strong> Så er det normalt tilladelsesfrit, hvis huset er et enfamilie-, dobbelt- eller rækkehus, et sommerhus eller en sekundær bygning, og panelerne holder mindst 2,5 meter til skel.", ["vae_sol"]),
        ("<strong>Skal det stå frit?</strong> Et fritstående anlæg ser kommunen som en konstruktion under byggeloven, og den kræver normalt byggetilladelse, på samme måde som skilte.", ["vae_sol"]),
        ("<strong>Siger planen noget om taget?</strong> En lokalplan eller en fredning kan fastsætte tagets hældning og blankhed, og så kræves der ofte dispensation. Kommunen opfordrer dig til at kontakte den, hvis det gælder dit hus.", ["vae_sol"]),
      ]),
    ]),
    ("Hvor henvender du dig?", [
      ("p", "Plan og Byg sidder på Stiager 2 i Værløse og har telefon 72 35 40 00. Telefontiderne er mandag til onsdag 10-14, torsdag 10-17 og fredag 10-14, og du kan skrive via digital post.", ["vae_sol"]),
    ]),
    ("Ansøgningen og naboerne", [
      ("p", "En dispensationsansøgning består af en produktbeskrivelse med oplysninger om panelerne og en facadetegning, der viser, hvor de sidder, og hvor stort et areal de dækker, gerne i m². Naboerne får mindst 14 dage til at kommentere, før kommunen afgør sagen, og eksempelbilleder af solceller på et tag kan gøre det lettere at bedømme udtrykket. Panelerne må ikke blænde de omkringboende.", ["vae_sol"]),
    ]),
  ],
  "faq": [
    ("Hvilke huse i Værløse må få solceller på taget uden byggetilladelse?", "Kommunens liste er enfamiliehuse, dobbelthuse, rækkehuse, sommerhuse og sekundære bygninger, når panelerne ligger direkte på tagfladen og mindst 2,5 meter fra skel. Står anlægget frit, skal du normalt søge tilladelse.", ["vae_sol"]),
    ("Hvor længe er naboerne inddraget i en dispensationssag?", "I mindst 14 dage. Først derefter kan kommunen afgøre, om du må afvige fra fx lokalplanen, og solcellerne må ikke give generende refleksioner.", ["vae_sol"]),
    ("Hvad koster byggesagsbehandling i Furesø Kommune?", "Takstsiden viser 1.062 kr. i timen under overskriften 2025, afregnet efter medgået tid i to rater. Kommunen tager ikke gebyr for forespørgsler uden ansøgning eller for afslag.", ["vae_gebyr"]),
  ],
}
FV_PAGE["vaerloese"] = {
  "kw": "fjernvarme værløse / værløse varmeværk pris / varmepumpe værløse",
  "evidence": "Furesø Kommunes sider om fjernvarme i Værløse og omegn og i hele Furesø, Værløse Varmeværks takstblad og forside, Vestforbrændings takstblad samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 9/12 2026).",
  "intro": "Fjernvarmen i Værløse kommer fra to forsyninger, Værløse Varmeværk og Vestforbrænding, og begge har en variabel varmepris på 526,19 kr. pr. MWh inkl. moms i 2026. Forsyningstilsynet opgjorde Værløse Varmeværk til 17.876 kr. om året for standardhuset. Her er status, taksterne og hvad det betyder for en varmepumpe.",
  "status": [
    ("<strong>Værløse Varmeværk:</strong> takstbladet for 2026 har en variabel varmepris på 526,19 kr. pr. MWh inkl. moms, en fast varmepris på 329,20 kr. pr. MWh af prognosen for de første 799 MWh (263,36 kr. fra 800 MWh) og et tillæg til drift og service på 118,75 kr. pr. MWh. Værket har kontor på Klostergårdsvej 59 i Værløse, og det åbner efter aftale.", ["vae_vvt", "vae_vv"]),
    ("<strong>Tilslutning til værket (inkl. moms):</strong> tilslutningsafgiften er 62,50 kr. pr. m² efter BBR, og stikledningsbidraget er et grundbeløb på 18.750 kr. plus 1.875 kr. pr. meter, målt fra skel. Ved større udvidelser, hvor tilslutningen sker, mens der graves, er kampagneprisen 15.000 kr. for en stikledning på højst 50 meter.", ["vae_vvt"]),
    ("<strong>Vestforbrænding:</strong> udrulningen i Værløse udføres af Vestforbrænding, hvis takstblad for 2026 har samme variable pris, 526,19 kr. pr. MWh. Stikledningsbidraget er 45.000 kr. inkl. moms op til 50 meter fra skel (65.000 kr. fra 1. januar 2027), med en kampagnepris på 15.000 kr., og merprisen er 2.500 kr. pr. meter ud over 50 meter.", ["vae_fjv", "vae_vf"]),
    ("<strong>Udbygning:</strong> kommunen deler Værløse Syd i fem distrikter med anlægsperioder fra 2024 til 2027, og Kirke Værløse, Laanshøj og Dalsø Park er nævnt som etape 2 fra 2025 til 2028. Siden er ikke dateret, så spørg Vestforbrænding, hvor langt din adresse er.", ["vae_fjv"]),
    ("<strong>Fra værket selv:</strong> Værløse Varmeværk skriver på sin forside, at Vestforbrænding har varslet en ekstraordinær engangsopkrævning for fjernvarme, baseret på det variable forbrug i 2025 og til betaling i efteråret 2026, og at bestyrelsen mener, at opkrævningen ikke følger samarbejdsaftalen, hvilket den har meddelt Vestforbrænding.", ["vae_vv"]),
  ],
  "local_take": "Priserne i tabellen er Forsyningstilsynets standardhuspris for Værløse Varmeværk, som er det værk i Værløse, statistikken viser en pris for. Ligger din adresse i et område, som Vestforbrænding bygger ud, gælder Vestforbrændings takstblad og tilslutningspris. Har du allerede fjernvarme, er en varmepumpe sjældent økonomisk oplagt. Fyrer du med gas, så find først ud af, om din vej er med i en etape; ellers er en luft til vand-varmepumpe det naturlige alternativ til gasfyret.",
  "contact": ("Værløse Varmeværk", "44 48 25 47 · info@v-v-v.dk", "vae_vv"),
  "faq": [
    ("Hvad koster fjernvarme fra Værløse Varmeværk?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 17.876 kr. om året. Takstbladet for 2026 har en variabel varmepris på 526,19 kr. pr. MWh og en fast varmepris på 329,20 kr. pr. MWh af prognosen for de første 799 MWh, begge inkl. moms.", ["ft_aug26", "vae_vvt"]),
    ("Hvad koster det at blive tilsluttet Værløse Varmeværk?", "Takstbladet for 2026 har en tilslutningsafgift på 62,50 kr. pr. m², et stikledningsbidrag på 18.750 kr. og 1.875 kr. pr. meter fra skel, alt inkl. moms. Ved større udvidelser er kampagneprisen 15.000 kr. for en stikledning på højst 50 meter, hvis du tilsluttes, mens der graves.", ["vae_vvt"]),
    ("Hvem leverer fjernvarme i Værløse?", "Både Værløse Varmeværk og Vestforbrænding. Kommunen skriver, at udrulningen i Værløse udføres af Vestforbrænding med Aarsleff som entreprenør, mens mindre områder, bl.a. Drengevejene, Mosegård Park, Fiskebækvej og Sækkedamsvej, hører under Værløse Varmeværk.", ["vae_fjv"]),
  ],
}

# ---------- 10. dec. 2026: Haslev og Frederiksværk ----------
# Forsyningstilsynets CSV (aug. 2026, hentet 10/12 2026): Haslev Fjernvarme A.m.b.a. (4690) er værket i Haslev; Halsnæs Varme A/S (3300) er værket i Frederiksværk. Faxe-siden bruger sin egen tabel (jan. 2026) og er ikke ændret.
FV_PRICES["haslev"] = [("Haslev Fjernvarme (aug. 2026)", "4690", "21.199", "861")]
FV_PRICES["frederiksvaerk"] = [("Halsnæs Varme (aug. 2026)", "3300", "18.949", "825")]
SOL_REG["haslev"] = {
  "kw": "solceller haslev / byggetilladelse solceller faxe kommune / solceller på jorden landzone haslev",
  "evidence": "Faxe Kommunes sider om solceller og solfangeranlæg, om at ansøge om byggetilladelse og om byggeri og landzone (tjekket 10/12 2026).",
  "intro": "Solceller i Haslev følger Faxe Kommunes regler. På en bygning er det tilladt uden ansøgning, når anlægget sidder mere end 2,5 meter fra skel, mens solceller på jorden kræver byggetilladelse. Her er rækkefølgen, du skal gennem, og hvad der kan koste ekstra.",
  "sections": [
    ("Tjek først, om noget forbyder det", [
      ("ul", [
        ("<strong>Lokalplan eller byplanvedtægt:</strong> bestemmelser om tagets farve, materiale, hældning og blankhed kan gøre, at du skal søge dispensation, før du går i gang.", ["hsl_sol"]),
        ("<strong>Deklarationer og vedtægter:</strong> deklarationer kan du finde på tinglysning.dk, og grundejerforeningens vedtægter kan også sætte grænser.", ["hsl_sol"]),
        ("<strong>Bevaring og beskyttelse:</strong> en fredet eller bevaringsværdig bygning og beskyttelseslinjer efter naturbeskyttelsesloven kan forhindre et anlæg på taget.", ["hsl_sol"]),
      ]),
    ]),
    ("Bygningsreglementet gælder altid", [
      ("p", "Også når der ikke skal søges tilladelse, skal anlægget overholde bygningsreglementet for højde, afstand til skel og skråplan mod naboen. Er afstands- og højdekravene ikke overholdt, kræver det en helhedsvurdering, som du ansøger om via Byg og Miljø. Solcellerne må heller ikke give generende refleksioner for naboer og trafikanter.", ["hsl_sol"]),
    ]),
    ("På jorden og i landzone", [
      ("p", "Et anlæg på jorden regnes som et teknisk anlæg og kræver byggetilladelse, og i landzone også landzonetilladelse. Kommunen giver normalt tilladelse til mindre anlæg til privat brug ved eksisterende bebyggelse på egen ejendom, hvis de ikke virker skæmmende eller reflekterende i landskabet, og den kan kræve skærmende beplantning. I områder med særlige natur-, kulturhistoriske eller landskabelige beskyttelseshensyn giver kommunen normalt afslag.", ["hsl_sol"]),
      ("p", "Landzonetilladelsen får vilkår om nedtagning senest 1 år efter, at anlægget tages ud af drift. Tinglysningen koster 1.660 kr. for ejeren og opkræves ved færdigmelding.", ["hsl_bbr"]),
    ]),
    ("Sådan søger du, og hvad det koster", [
      ("p", "Kommunen modtager kun byggeansøgninger via Byg og Miljø, hvor du logger ind med MitID, kan gemme sagen og se, hvilke oplysninger der kræves. Du skal bruge anlæggets størrelse (antal og m²) og ydelse i kW. Når tilladelsen er givet, kommer et byggesagsgebyr, og et afslag koster også gebyr. Tilladelsen gælder 1 år.", ["hsl_ans", "hsl_sol"]),
    ]),
  ],
  "faq": [
    ("Hvor søger jeg om byggetilladelse til solceller i Haslev?", "Via selvbetjeningsløsningen Byg og Miljø. Faxe Kommune skriver, at den siden 1. januar 2017 kun modtager byggeansøgninger sendt den vej, og at du logger ind med MitID og kan oprette og gemme sagen til senere.", ["hsl_ans"]),
    ("Hvor længe gælder en byggetilladelse?", "1 år. Kommunen skriver, at tilladelsen bortfalder, hvis byggeriet ikke er påbegyndt inden for det år.", ["hsl_ans"]),
    ("Hvad koster tinglysningen af en landzonetilladelse i Faxe Kommune?", "1.660 kr. Kommunen skriver, at tinglysningen sker på ejerens regning, og at afgiften opkræves, når anlægget færdigmeldes.", ["hsl_bbr"]),
  ],
}
FV_PAGE["haslev"] = {
  "kw": "haslev fjernvarme pris / fjernvarme haslev / varmepumpe haslev",
  "evidence": "Forsyningstilsynets prisstatistik pr. 31. august 2026 for Haslev Fjernvarme, værkets nyheder om tarifblad, nye områder og projektforslag samt Faxe Kommunes sag om fjernvarme i Haslev (tjekket 10/12 2026).",
  "intro": "Haslev Fjernvarme tager 21.199 kr. om året for et standardhus ifølge Forsyningstilsynets statistik pr. 31. august 2026, 5,1 % mere end i august 2025. Kun hvert femte parcel- og rækkehus i Faxe Kommune har fjernvarme, og flere projektområder i Haslev venter stadig på afklaring. Her er prisen, status og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynet opgjorde standardhuset til 21.199 kr. om året og 861 kr. pr. MWh inkl. moms, og en lejlighed til 16.679 kr. Regnet fra de billigste er værket nr. 311 af 375 i statistikken.", ["ft_aug26"]),
    ("<strong>Prisudvikling:</strong> standardhuset er 1.035 kr. (5,1 %) dyrere end i august 2025 og 4.253 kr. (25,1 %) dyrere end i august 2023.", ["ft_aug26"]),
    ("<strong>Takstblad:</strong> værket skriver, at der er et nyt tarifblad pr. 1. januar 2026 for regnskabsperioden 1.1.-31.12.2026. Det ligger under fanen Priser på værkets hjemmeside, som vi ikke har kunnet læse automatisk, så siden viser ikke takstbladets enkelte satser eller tilslutningsbidrag.", ["hsl_tb"]),
    ("<strong>Nye områder:</strong> værket skriver, at det i 2 områder ikke har nået de nødvendige 60 % tilslutning, og at det vil arbejde videre med områder, der ønsker lokal grøn fjernvarme. Brevet af 17. marts 2026 gik bl.a. til grundejerforeningerne Floraparken, Pilevang/Bregnevang, Granparken, Johansgade og Teknikum-området.", ["hsl_gr"]),
    ("<strong>Genberegning:</strong> værkets nyhedsside om godkendte projektforslag skriver, at projekterne genberegnes, fordi priserne på fjernvarmerør og ydelser er stærkt stigende, og at der ikke er en tidsplan. Siden er ikke dateret.", ["hsl_pf"]),
  ],
  "local_take": "Prisen i tabellen er Forsyningstilsynets standardhuspris for Haslev Fjernvarme, som er værket med postnummer 4690 i statistikken. Bor du i et projektområde, så spørg værket og kommunen om status, før du vælger varmepumpe. Bor du uden for et projektområde og fyrer med gas, er en luft til vand-varmepumpe det typiske alternativ.",
  "contact": ("Haslev Fjernvarme", "56 31 11 41 · post@haslev-fjernvarme.dk", "hsl_gr"),
  "faq": [
    ("Hvad koster fjernvarme fra Haslev Fjernvarme?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 21.199 kr. om året inkl. moms og varmeprisen til 861 kr. pr. MWh. En lejlighed på 75 m² kostede 16.679 kr.", ["ft_aug26"]),
    ("Er fjernvarmen i Haslev blevet dyrere?", "Ja. Ifølge statistikken er standardhuset 1.035 kr. (5,1 %) dyrere end i august 2025 og 4.253 kr. (25,1 %) dyrere end i august 2023.", ["ft_aug26"]),
    ("Hvornår kommer der fjernvarme til mit område i Haslev?", "Det kan værket ikke love. Det skriver, at et område kræver mindst 60 % tilslutning, at det i 2 områder ikke nåede det, og at de godkendte projekter genberegnes uden en meldt tidsplan.", ["hsl_gr", "hsl_pf"]),
  ],
}
SOL_REG["frederiksvaerk"] = {
  "kw": "solceller frederiksværk / byggetilladelse solceller halsnæs kommune / gebyr solceller halsnæs",
  "evidence": "Halsnæs Kommunes sider Skal du bygge, Klima- og energivalg og Vejledende sagsbehandlingstider og gebyrer (tjekket 10/12 2026).",
  "intro": "Halsnæs Kommune, hvor Frederiksværk ligger, lader dig sætte solceller op uden byggetilladelse, hvis de følger tagets hældning og holder afstand til skel. Står de oprejst på taget eller på jorden, skal du søge, og byggesagsbehandling af anlæg til vedvarende energi er gebyrfri. Her er de tre spørgsmål, du skal svare på, før du bestiller.",
  "sections": [
    ("Tre spørgsmål, før du bestiller", [
      ("ul", [
        ("<strong>Følger anlægget tagets hældning?</strong> Står det oprejst på taget, kræver det byggetilladelse, som søges via bygogmiljoe.dk.", ["fvk_klima"]),
        ("<strong>Er huset fredet eller bevaringsværdigt?</strong> Så kræver anlægget byggetilladelse. Undtagelsen gælder kun ikke-fredede og ikke-bevaringsværdige enfamiliehuse, stuehuse, dobbelthuse, rækkehuse og sommerhuse.", ["fvk_sol", "fvk_klima"]),
        ("<strong>Er afstanden til skel i orden?</strong> Kravet er 2,5 meter i byzone og 5,0 meter i sommerhusområder.", ["fvk_sol"]),
      ]),
    ]),
    ("Lokalplan og dispensation", [
      ("p", "Har din ejendom en lokalplan eller byplanvedtægt med bestemmelser om tagmaterialer eller forbud mod blanke og reflekterende tagoverflader, skal du søge dispensation uanset anlæggets størrelse. Ansøgningen sendes til mail@halsnaes.dk og skal indeholde en situationsplan, tegninger af placeringen og specifikationer på anlægget. Store anlæg, der producerer mere strøm end til eget forbrug, kræver som regel en lokalplan.", ["fvk_klima"]),
    ]),
    ("Hvad koster det?", [
      ("p", "Kommunen skriver, at byggesagsbehandling i forbindelse med godkendelse af anlæg til vedvarende energi er gebyrfri. Øvrige byggesager faktureres efter tidsforbruget, også ved afslag eller hvis ansøgningen trækkes tilbage.", ["fvk_gebyr", "fvk_sol"]),
    ]),
    ("Gode råd og registrering", [
      ("ul", [
        ("Anlægget bør følge tagfladen eller være integreret i den, have en mat overflade for at undgå refleksioner og have en ramme i samme farve som cellerne.", ["fvk_klima"]),
        ("Du skal indberette anlægget til Bygnings- og Boligregisteret (BBR).", ["fvk_klima"]),
      ]),
    ]),
  ],
  "faq": [
    ("Skal jeg have landzonetilladelse til solceller i Halsnæs Kommune?", "Kun hvis anlægget ligger i landzone. Kommunen skriver, at det så kræver en landzonetilladelse ud over eventuel byggetilladelse, og at den søges via mail@halsnaes.dk.", ["fvk_sol"]),
    ("Skal solcellerne indberettes, selv om de ikke kræver tilladelse?", "Ja. Halsnæs Kommune skriver, at du skal indberette solcelleanlægget til Bygnings- og Boligregisteret (BBR).", ["fvk_klima"]),
    ("Hvad gælder for et anlæg, der dækker under halvdelen af taget?", "Klima- og energivalg-siden nævner anlæg, der dækker under halvdelen af tagfladen, som eksempel på anlæg uden krav om byggetilladelse, mens siden Skal du bygge opstiller tre betingelser: ikke-fredet hus, følger tagets hældning og afstand til skel. Spørg Plan og Byg, hvis du er i tvivl.", ["fvk_klima", "fvk_sol"]),
  ],
}
FV_PAGE["frederiksvaerk"] = {
  "kw": "fjernvarme frederiksværk / halsnæs varme pris / varmepumpe frederiksværk",
  "evidence": "Forsyningstilsynets prisstatistik pr. 31. august 2026 for Halsnæs Varme, værkets prisblad for 2026 og Halsnæs Forsynings sider om projektområder, Unholtvej og pligt til fjernvarme (tjekket 10/12 2026).",
  "intro": "Næsten hvert andet parcel- og rækkehus i Halsnæs Kommune har fjernvarme, og Halsnæs Varme tager 18.949 kr. om året for et standardhus ifølge Forsyningstilsynets statistik pr. 31. august 2026, 8,1 % mindre end i august 2023. Nettet udvides ved Unholtvej, og tilmelder du dig senest 31. januar 2027, er tilslutningsbidraget 5.000 kr. Her er prisen, status og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynet opgjorde standardhuset til 18.949 kr. om året og 825 kr. pr. MWh inkl. moms, og en lejlighed til 15.006 kr. Standardhuset er 1.664 kr. (8,1 %) billigere end i august 2023 og 339 kr. (1,8 %) billigere end i august 2025. Regnet fra de billigste er værket nr. 236 af 375.", ["ft_aug26"]),
    ("<strong>Takster 2026 (inkl. moms):</strong> prisbladet har et variabelt bidrag på 0,83 kr. pr. kWh (0,66 kr. ekskl. moms). Det faste bidrag for et almindeligt enfamiliehus er 34,62 kr. pr. m² for de første 100 m² og 17,33 kr. pr. m² derefter, og unitordningen koster 250 kr. pr. måned.", ["fvk_pris"]),
    ("<strong>Tilslutning (2026, inkl. moms):</strong> investeringsbidraget under 35 kW er 40.436,54 kr., og stikledningen på privat grund koster 1.186,96 kr. pr. meter. Privatkunder kan afdrage tilslutningsbidrag og stikledning over 5 år.", ["fvk_pris"]),
    ("<strong>Unholtvej i Frederiksværk:</strong> der er åbent for tilmelding til fjernvarme, og tilmeldingen er uforpligtende. Tilmelder du dig senest 31. januar 2027, er tilslutningsbidraget 5.000 kr., og du betaler selv stikledningen fra skel. Arbejdet forventes at begynde i begyndelsen af foråret 2027.", ["fvk_unh"]),
    ("<strong>Resten af kommunen:</strong> Asserbo har kampagnepris på 5.000 kr. i tilslutningsbidrag, Lynæs 2.500 kr. i alt for tilslutning og stikledning, og Kregme Syd kan få fjernvarme, hvis tilmeldingerne rækker. Ølsted og Melby fremgår som områder med fjernvarme.", ["fvk_kan"]),
  ],
  "local_take": "Prisen i tabellen er Forsyningstilsynets standardhuspris for Halsnæs Varme, som er værket med postnummer 3300 i statistikken. Hundested Varme, som Halsnæs Forsyning overtog i oktober 2024, har en højere pris, men forsyner Hundested. Har du fjernvarme i Frederiksværk, er en varmepumpe sjældent økonomisk oplagt. Bor du uden for nettet, så tjek din adresse hos Halsnæs Forsyning, før du vælger.",
  "contact": ("Halsnæs Forsyning", "47 76 07 00 · forsyning@hnf.dk", "fvk_kan"),
  "faq": [
    ("Hvad koster fjernvarme fra Halsnæs Varme?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 18.949 kr. om året og varmeprisen til 825 kr. pr. MWh inkl. moms. Prisbladet for 2026 har et variabelt bidrag på 0,83 kr. pr. kWh og et fast bidrag på 34,62 kr. pr. m² for de første 100 m².", ["ft_aug26", "fvk_pris"]),
    ("Hvad koster det at blive tilsluttet fjernvarme i Frederiksværk?", "Investeringsbidraget under 35 kW er 40.436,54 kr. i 2026 inkl. moms, og stikledningen på privat grund koster 1.186,96 kr. pr. meter. I Unholtvej-området er tilslutningsbidraget 5.000 kr. ved tilmelding senest 31. januar 2027.", ["fvk_pris", "fvk_unh"]),
    ("Skal jeg tilsluttes, hvis der kommer fjernvarme på min vej?", "Ikke i områder, der får eller har fået fjernvarme efter 1. januar 2019, skriver Halsnæs Forsyning: dér er der hverken tilslutningspligt eller forblivelsespligt. Opsigelsesperioden er 18 måneder, og du betaler en udtrædelsesgodtgørelse.", ["fvk_tryg"]),
  ],
}

# ---------- 11. dec. 2026: Brønderslev og Dragør ----------
# Forsyningstilsynets CSV (aug. 2026, hentet 11/12 2026): Brønderslev Varme A/S (9700) er værket i Brønderslev; i Dragør Kommune er der intet værk i statistikken, så nabokommunens værk vises til sammenligning.
FV_PRICES["broenderslev"] = [("Brønderslev Varme (aug. 2026)", "9700", "17.028", "758"),
                             ("Hjallerup Fjernvarmeværk (aug. 2026)", "9320", "16.898", "737"),
                             ("Dronninglund Fjernvarme (aug. 2026)", "9330", "18.819", "818"),
                             ("Asaa Fjernvarme (aug. 2026)", "9340", "13.891", "471"),
                             ("Agersted Varmeværk (aug. 2026)", "9330", "14.735", "600"),
                             ("Hallund Kraftvarmeværk (aug. 2026)", "9700", "21.613", "835"),
                             ("Manna-Thise Kraftvarmeværk (aug. 2026)", "9700", "25.599", "1020")]
FV_PRICES["dragoer"] = [("Tårnbyforsyning Varme i nabokommunen Tårnby (aug. 2026, ikke et tilbud i Dragør)", "2770", "15.449", "478")]
SOL_REG["broenderslev"] = {
  "kw": "solceller brønderslev / byggetilladelse solceller brønderslev kommune / landzone solceller brønderslev",
  "evidence": "Brønderslev Kommunes sider om byggeri og byggetilladelse (inkl. takster 2026) og Energistyrelsens guide til solceller på tage (tjekket 11/12 2026).",
  "intro": "Brønderslev Kommune har ikke en egen vejledning om solceller på privathuse, som vi har kunnet finde. Her er de regler, kommunens byggeside og Energistyrelsen faktisk skriver, hvad det koster at få en sag behandlet, og hvad du skal tjekke, før du bestiller.",
  "sections": [
    ("Tjek først, hvad der gælder for din adresse", [
      ("ul", [
        ("<strong>Lokalplan eller byplanvedtægt:</strong> kommunen skriver, at du selv skal sikre, at byggeriet overholder den lokalplan, der gælder for din ejendom. Energistyrelsen nævner, at solceller fx kan kræve dispensation, hvis de ikke følger lokalplanens bestemmelser om tagmateriale.", ["bro_byg"]),
        ("<strong>Fredning, servitutter og beskyttelseslinjer:</strong> Energistyrelsen nævner byplanvedtægter, fredninger og tinglyste servitutter som forhold, der kan have indflydelse på, om du må sætte solceller på taget.", ["bro_ens"]),
        ("<strong>Tilbygget bygning:</strong> kommunen skriver, at en bygning, der ikke kræver tilladelse, alligevel skal registreres i BBR, når den er opført.", ["bro_byg"]),
      ]),
    ]),
    ("Kontakt kommunen før du bestiller", [
      ("p", "Energistyrelsen skriver, at du altid bør kontakte kommunen, før du sætter solceller på taget. Brønderslev Kommune tilbyder en forhåndsdialog med byggesagsafdelingen, før du søger. Kommunens byggeside nævner ikke solceller, så få svaret på, om dit anlæg kræver tilladelse, skriftligt for din adresse.", ["bro_ens", "bro_byg"]),
    ]),
    ("Sådan søger du, og hvad det koster", [
      ("p", "Ansøgninger om byggetilladelse sendes gennem Byg og Miljø, hvor du bliver guidet til den dokumentation, kommunen skal bruge. Byggesagsbehandling koster 1.011 kr. pr. time i 2026. Får du tilladelse, gælder den i et år, og du skal give kommunen besked, når du går i gang.", ["bro_byg"]),
    ]),
    ("Landzone", [
      ("p", "Bor du i landzone, skal du måske også bruge en landzonetilladelse. Kommunen skriver, at nyt byggeri som tommelfingerregel skal ligge højst ca. 20 m fra eksisterende bygninger, og at en landzonetilladelse ofte skal i 2 ugers nabohøring og derefter 4 ugers offentlig høring, før byggetilladelsen behandles.", ["bro_byg"]),
    ]),
  ],
  "faq": [
    ("Hvad koster en byggesag i Brønderslev Kommune?", "Kommunen tager 1.011 kr. pr. time for byggesagsbehandling i 2026. Der er ikke en fast pris på solceller på kommunens takstside, så spørg byggesagen, hvor mange timer din sag forventes at tage.", ["bro_byg"]),
    ("Gælder en byggetilladelse for evigt?", "Nej. Kommunen skriver, at en godkendt byggetilladelse gælder i et år, og at du skal give besked, når du går i gang med byggeprojektet.", ["bro_byg"]),
    ("Hvem kan jeg tale med inden jeg søger?", "Byggesagsafdelingen i Plan og Byg på Rådhusgade 5 i Dronninglund, telefon 99 45 46 85. Kommunen anbefaler en forhåndsdialog, hvis du har spørgsmål, inden du går i gang.", ["bro_byg"]),
  ],
}
FV_PAGE["broenderslev"] = {
  "kw": "fjernvarme brønderslev pris / brønderslev varme takster / varmepumpe brønderslev",
  "evidence": "Forsyningstilsynets prisstatistik pr. 31. august 2026 for fjernvarmeværkerne i Brønderslev Kommune, Brønderslev Forsynings takster for varme 2026 og 2027 og private værker samt kommunens varmeplan (tjekket 11/12 2026).",
  "intro": "Brønderslev Varme tager 17.028 kr. om året for et standardhus ifølge Forsyningstilsynets statistik pr. 31. august 2026, 7,9 % mindre end i august 2025. To ud af tre parcel- og rækkehuse i Brønderslev Kommune har fjernvarme, og priserne mellem kommunens værker spænder fra 13.891 til 25.599 kr. Her er prisen, tilslutningen og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynet opgjorde standardhuset hos Brønderslev Varme til 17.028 kr. om året og 758 kr. pr. MWh inkl. moms, og en lejlighed til 13.668 kr. Regnet fra de billigste er værket nr. 164 af 375 i statistikken.", ["ft_aug26"]),
    ("<strong>Prisudvikling:</strong> standardhuset er 1.462 kr. (7,9 %) billigere end i august 2025, men 4.013 kr. (30,8 %) dyrere end i august 2023.", ["ft_aug26"]),
    ("<strong>Takster 2026 (inkl. moms):</strong> varme koster 758,25 kr. pr. MWh, og arealbidraget for en boligenhed er 18,35 kr. pr. m². Den faste afgift inkl. målerbidrag er 918,75 kr. for den mindste måler og 1.560 kr. for en QP 2,5-måler. Forbrugere i Ø. Brønderslev, der blev tilsluttet før 1. december 2022, betaler desuden et kraftvarmetillæg på 3.997,50 kr. om året. Værket har allerede offentliggjort takster for 2027, og varmeprisen og de faste afgifter er uændrede.", ["bro_t26", "bro_t27"]),
    ("<strong>Tilslutning (2026, inkl. moms):</strong> 26.625 kr. for et parcelhus med stikledning op til 15 m fra skel, plus 875 kr. pr. påbegyndt meter derudover. To eller flere boligenheder pr. matrikel, rækkehuse og klyngehuse afregnes efter faktiske omkostninger.", ["bro_t26"]),
    ("<strong>Andre værker i kommunen:</strong> Brønderslev Forsyning afregner også for Hallund Kraftvarmeværk (fast afgift 6.500 kr. om året og 0,835 kr. pr. kWh inkl. moms) og Manna-Thise Kraftvarmeværk (1,02 kr. pr. kWh for de første 40.000 kWh). Hjallerup, Dronninglund, Asaa og Agersted fremgår som egne værker i Forsyningstilsynets statistik.", ["bro_pv", "ft_aug26"]),
  ],
  "local_take": "Den første række i tabellen er Brønderslev Varme, som forsyner Brønderslev og Ø. Brønderslev. Bor du i Hjallerup, Dronninglund, Asaa, Agersted, Hallund eller Tise, er det de andre rækker, der gælder, og prisforskellen er stor. Er du på et af de dyreste værker, er en luft til vand-varmepumpe værd at regne på, og tjek først din lokalplan og dit værks vilkår for udmelding.",
  "contact": ("Brønderslev Forsyning", "98 80 15 89 · forsyning@bronderslevforsyning.dk", "bro_bv"),
  "faq": [
    ("Hvad koster fjernvarme fra Brønderslev Varme?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 17.028 kr. om året inkl. moms og varmeprisen til 758 kr. pr. MWh. Værkets takstblad for 2026 har en varmepris på 758,25 kr. pr. MWh inkl. moms og et arealbidrag på 18,35 kr. pr. m² for en boligenhed.", ["ft_aug26", "bro_t26"]),
    ("Er fjernvarmen i Brønderslev blevet dyrere?", "Siden august 2025 er den blevet 1.462 kr. (7,9 %) billigere for standardhuset, men siden august 2023 er den 4.013 kr. (30,8 %) dyrere.", ["ft_aug26"]),
    ("Hvilke værker er der i Brønderslev Kommune?", "Forsyningstilsynets statistik viser bl.a. Brønderslev Varme, Hjallerup Fjernvarmeværk, Dronninglund Fjernvarme, Asaa Fjernvarme, Agersted Varmeværk, Hallund Kraftvarmeværk og Manna-Thise Kraftvarmeværk. Årspriserne spænder fra 13.891 til 25.599 kr. for standardhuset.", ["ft_aug26"]),
  ],
}
SOL_REG["dragoer"] = {
  "kw": "solceller dragør / byggetilladelse solceller dragør kommune / solceller bevarende lokalplan dragør / solceller lufthavn",
  "evidence": "Dragør Kommunes sider om solcelleanlæg og om at bygge, inkl. gebyrer og sagsbehandling 2026 (tjekket 11/12 2026).",
  "intro": "I Dragør Kommune kræver solceller på taget af din egen bolig ifølge kommunen ikke byggetilladelse, men et anlæg på stativ eller på jorden gør, og tre bevarende lokalplaner betyder, at du ikke kan regne med tilladelse i bl.a. den gamle by. Nærheden til Københavns Lufthavn giver desuden en særlig høringsregel. Her er reglerne og prisen.",
  "sections": [
    ("Hvornår kræver det byggetilladelse?", [
      ("ul", [
        ("<strong>Ikke byggetilladelse:</strong> solceller på taget af din egen bolig. Kommunen skriver dog, at du kan få brug for dispensation, hvis huset er fredet eller bevaringsværdigt, ligger inden for naturbeskyttelseslovens beskyttelseslinjer, eller en lokalplan stiller krav til materialer, konstruktioner eller højde.", ["dra_sol"]),
        ("<strong>Byggetilladelse som udgangspunkt:</strong> solceller på stativer på terræn og solceller på taget, der ikke følger tagets hældning. Det samme gælder etageejendomme, offentlige institutioner og erhvervsbyggeri, hvor kommunen vurderer tagets statik.", ["dra_sol"]),
        ("<strong>Konstruktionen:</strong> ændrer solcellerne bygningens højde eller afstand til skel, eller påvirker de tagets bærende evne, skal du kontakte kommunen på forhånd.", ["dra_sol"]),
      ]),
    ]),
    ("Bevarende lokalplaner og den gamle by", [
      ("p", "Dragør Kommune har tre bevarende lokalplaner: nr. 3, 25 og 42. Ligger din ejendom i en af dem, skriver kommunen, at du ikke kan forvente at få tilladelse til at opsætte solceller. Tjek lokalplanen for din adresse på kommunens hjemmeside, før du bestiller.", ["dra_sol"]),
    ]),
    ("Tæt på Københavns Lufthavn", [
      ("p", "Er dit solcelleanlæg større end 150 m² og ligger inden for 3 km fra lufthavnens område, skal det i høring hos Københavns Lufthavn. Alle anlæg inden for indflyvningsplanerne skal i høring, uanset størrelse. Kommunens side har et kort, hvor du kan indtaste adresse eller matrikel.", ["dra_sol"]),
    ]),
    ("Pris og sagsbehandling", [
      ("p", "En byggetilladelse eller anmeldelse koster 1.230 kr. i fast pris i 2026, og timeprisen er 725 kr. Gebyret er momsfrit og betales, når du får tilladelsen. Du kan få op til 30 minutters gratis sparring med en byggesagsbehandler. Kommunen forsøger at screene ansøgningen inden for 21 dage og har et servicemål på en afgørelse inden for 40 dage efter en komplet ansøgning.", ["dra_byg"]),
    ]),
  ],
  "faq": [
    ("Hvad koster byggetilladelsen til solceller i Dragør?", "Kun hvis du skal søge. Kommunen opkræver 1.230 kr. fast for en byggetilladelse eller anmeldelse i 2026, og timeprisen er 725 kr. Gebyret er momsfrit.", ["dra_byg"]),
    ("Hvor søger jeg om byggetilladelse i Dragør?", "Via portalen Byg og Miljø. Kommunen skriver, at den er den eneste måde at indsende en ansøgning på, og at du logger ind med MitID. Hvis du ikke ejer ejendommen, skal du have en fuldmagt fra ejeren.", ["dra_byg"]),
    ("Hvorfor skal solceller tæt på lufthavnen i høring?", "Kommunen skriver, at anlæg på over 150 m² inden for 3 km fra Københavns Lufthavns område skal i høring, og at alle anlæg inden for indflyvningsplanerne skal i høring uanset størrelse.", ["dra_sol"]),
  ],
}
FV_PAGE["dragoer"] = {
  "kw": "fjernvarme dragør / dragør fjernvarme projekt / varmepumpe dragør gasfyr",
  "evidence": "Dragør Kommunes sider om fjernvarmeprojektet, ophævelsen af fjernvarmeområderne og varmeforsyning samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 11/12 2026).",
  "intro": "Dragør Kommune har ikke et fjernvarmeværk i Forsyningstilsynets statistik, og kommunens fjernvarmeprojekt blev stoppet i juni 2025. Tabellen viser derfor til sammenligning nabokommunen Tårnbys værk, som ikke er et tilbud i Dragør. Her er, hvad kommunen skriver om projektet, og hvad det betyder for dig, der fyrer med gas.",
  "status": [
    ("<strong>Projektet blev stoppet:</strong> kommunalbestyrelsen besluttede 26. juni 2025 ikke at arbejde videre med fjernvarmeprojektet. Tilmeldingerne svarede til 35 % af varmebehovet i Dragør og Store Magleby mod et mål på mindst 65 %, og det var i høj grad store boligforeninger og kommunens egne institutioner, der havde tilmeldt sig, ud over godt 600 husstande.", ["dra_fv"]),
    ("<strong>Økonomien:</strong> en vurdering fra PwC viste, at selskabet Dragør Fjernvarme A/S var underfinansieret med ca. 25-50 %. En gennemsnitsbolig ville ifølge kommunen koste 25.000-31.000 kr. om året ekskl. abonnementsordning mod kampagneprisen på ca. 20.500 kr.", ["dra_st"]),
    ("<strong>Områderne er ophævet:</strong> kommunalbestyrelsen besluttede 28. august 2025, at de tidligere udpegede fjernvarmeområder er ophævet, og at Dragør Fjernvarme A/S er fritaget for at levere fjernvarme til kommunen.", ["dra_op"]),
    ("<strong>Regningen for projektet:</strong> kommunen opgør de afholdte udgifter til i alt 17,91 mio. kr., hvoraf 11,6 mio. kr. hos Dragør Fjernvarme, 4,7 mio. kr. til CTR's projektering og 1,41 mio. kr. til kommunens varmeplanlægning (foreløbig opgørelse).", ["dra_fv"]),
    ("<strong>Nogle huse har fjernvarme alligevel:</strong> Danmarks Statistik registrerer 196 af de beboede parcel- og rækkehuse i kommunen (4 %) med fjernvarme. Vi har ikke fundet en kilde til, hvilket anlæg der leverer til dem.", ["dst_bol102"]),
  ],
  "local_take": "Prisen i tabellen er Forsyningstilsynets standardhuspris for nabokommunen Tårnbys værk og er kun med som en pejling af, hvad fjernvarme kan koste i Storkøbenhavn. Den er ikke et tilbud i Dragør, hvor kommunen har opgivet projektet. Fyrer du med naturgas, er en luft til vand-varmepumpe det oplagte alternativ. Tjek først din lokalplan, især hvis du bor i den gamle by.",
  "contact": ("Dragør Kommune, Center for Plan, Teknik og Erhverv", "32 89 01 00", "dra_fv"),
  "faq": [
    ("Hvorfor blev fjernvarmeprojektet i Dragør stoppet?", "Kommunalbestyrelsen skriver, at der kun var tilmeldinger svarende til 35 % af varmebehovet mod et mål på 65 %, og at en vurdering fra PwC viste, at selskabsøkonomien ikke var bæredygtig, fordi varmeprisen skulle være 25-50 % højere.", ["dra_fv"]),
    ("Hvad koster fjernvarme i nabokommunen Tårnby?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset hos Tårnbyforsyning Varme til 15.449 kr. om året inkl. moms og 478 kr. pr. MWh. Det er et tal fra nabokommunen og ikke en pris, du kan få i Dragør.", ["ft_aug26"]),
    ("Kan jeg få tilskud til en varmepumpe i Dragør?", "Kommunen skrev 5. september 2025, at de tidligere fjernvarmeområder var ophævet, og at gasfyrsejere derfor kunne søge tilskud fra Energistyrelsens varmepumpepulje. Puljens vilkår og åbningstider ændrer sig, så tjek tilskudssiden.", ["dra_op"]),
  ],
}

# ---------- 12. dec. 2026: Jyllinge og Lystrup ----------
# Forsyningstilsynets CSV (pr. 31. aug. 2026, hentet 12/12 2026): Jyllinge har intet fjernvarmeværk (projektgodkendelsen bortfaldt 5/8 2026), så Roskilde Kommunes to værker vises til sammenligning.
# Lystrup Fjernvarme (8520) er værket i Lystrup; Kredsløb og Løgten-Skødstrup er naboværker i Aarhus Kommune.
FV_PRICES["jyllinge"] = [("Fors Varme Roskilde A/S (aug. 2026, Roskilde by – ikke et tilbud i Jyllinge)", "4000", "18.367", "704"),
                         ("Svogerslev Fjernvarmecentral (aug. 2026, Svogerslev – ikke et tilbud i Jyllinge)", "4000", "14.575", "735")]
FV_PRICES["lystrup"] = [("Lystrup Fjernvarme (aug. 2026)", "8520", "18.751", "825"),
                        ("Kredsløb Fjernvarme (aug. 2026)", "8220", "16.229", "667"),
                        ("Løgten-Skødstrup Fjernvarmeværk (aug. 2026)", "8541", "17.097", "787"),
                        ("Tranbjerg Varmeværk (aug. 2026)", "8310", "19.549", "921")]
SOL_REG["jyllinge"] = {
  "kw": "solceller jyllinge / byggetilladelse solceller jyllinge / solceller roskilde kommune jyllinge",
  "evidence": "Roskilde Kommunes byggeside med afsnittet om solceller/solfangere og kommunens side om gebyr for byggesagsbehandling (tjekket 12/12 2026).",
  "intro": "Bor du i Jyllinge, er det Roskilde Kommune, der behandler byggesager. Kommunen skriver, at solceller på det eksisterende tag på et enfamiliehus som udgangspunkt ikke kræver tilladelse efter byggeloven, men at lokale forhold kan kræve tilladelse eller dispensation. Her er, hvad du skal gennemgå, hvad en sag koster, og hvordan du søger.",
  "sections": [
    ("Taget på dit enfamiliehus", [
      ("ul", [
        ("<strong>Som udgangspunkt ingen tilladelse:</strong> opsætning af solceller eller solfangere på dit enfamiliehus kræver ifølge kommunen som udgangspunkt ikke tilladelse efter byggeloven, hvis de opsættes på det eksisterende bygningstag.", ["jyl_byg"]),
        ("<strong>Højde og afstand:</strong> anlægget må ikke være i strid med de bygningsregulerende bestemmelser om højde og afstandsforhold i bygningsreglementet.", ["jyl_byg"]),
        ("<strong>Erhvervsbygninger:</strong> anlæg på erhvervsbygninger kræver altid byggetilladelse. Solceller og solfangere betragtes i denne sammenhæng som det samme.", ["jyl_byg"]),
      ]),
    ]),
    ("Fire ting at gennemgå før opsætning", [
      ("p", "Kommunen beder dig gennemgå bestemmelser i eventuelle lokalplaner, bestemmelser i eventuelle tinglyste deklarationer, bestemmelser om eventuel fredning eller bevaring af bygninger og bestemmelser om eventuel naturbeskyttelse. Der kan være lokale forhold, der gør, at anlægget kræver tilladelse eller dispensation efter anden lovgivning. Er bygningen bevaringsværdig, skriver kommunen, at du skal søge om tilladelse til at udskifte taget, så spørg Byggesag, hvis du er i tvivl om dit hus.", ["jyl_byg"]),
    ]),
    ("Gebyr og forhåndsdialog", [
      ("p", "For sager modtaget efter 1. januar 2026 er gebyret for byggesagsbehandling af fritliggende enfamiliehuse, dobbelthuse mv. og sekundære bygninger fastsat til 1.233 kr. Gebyret dækker bl.a. byggetilladelser, dispensationer og helhedsvurderinger i sager, der ikke kræver tilladelse. Ejeren opkræves over den kommunale bidragsopgørelse. Kommunen anbefaler, at du aftaler en forhåndsdialog med Byggesag, når du overvejer at bygge.", ["jyl_geb", "jyl_byg"]),
    ]),
    ("Sådan søger du", [
      ("p", "Ansøgninger sendes gennem Byg og Miljø. Skal du søge om dispensation, er det ejerens pligt at søge de nødvendige dispensationer og dermed også at undersøge, om der skal søges. Kommunen kan forlange de oplysninger og tegninger, den finder nødvendige for at give dispensationen.", ["jyl_byg"]),
    ]),
  ],
  "faq": [
    ("Hvad koster en byggesag i Roskilde Kommune i 2026?", "Gebyret er fastsat til 1.233 kr. for sager om fritliggende enfamiliehuse og dobbelthuse modtaget efter 1. januar 2026. I 2025 var det 1.192 kr.", ["jyl_geb"]),
    ("Kan en lokalplan i Jyllinge forhindre solceller?", "Den kan kræve tilladelse eller dispensation. Roskilde Kommune skriver, at lokale forhold kan gøre, at anlægget kræver tilladelse eller dispensation efter anden lovgivning, og beder dig gennemgå lokalplaner og tinglyste deklarationer, før du sætter solceller op.", ["jyl_byg"]),
    ("Hvem behandler byggesager for Jyllinge?", "Roskilde Kommunes Byggesag, Rådhusbuen 1, 4000 Roskilde, telefon 46 31 30 00 på hverdage kl. 9-14 eller byggesag@roskilde.dk.", ["jyl_byg"]),
  ],
}
FV_PAGE["jyllinge"] = {
  "kw": "fjernvarme jyllinge / jyllinge fjernvarme aflyst / varmepumpe jyllinge gasfyr",
  "evidence": "Roskilde Kommunes afgørelse af 5. august 2026 om bortfald af projektgodkendelsen for fjernvarme i Jyllinge, kommunens side om varmeforsyning (opdateret 7/12 2026) og Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 12/12 2026).",
  "intro": "Jyllinge har ikke fjernvarme, og det får byen ikke efter de nuværende planer: Roskilde Kommune traf 5. august 2026 afgørelse om, at godkendelsen af fjernvarmeprojektet for Jyllinge er bortfaldet. Tabellen viser derfor kun til sammenligning de to værker i Roskilde Kommune, som ikke er et tilbud i Jyllinge. Her er, hvad afgørelsen betyder for dig.",
  "status": [
    ("<strong>Afgørelsen:</strong> Fors Varme Roskilde A/S bad 29. juni 2026 kommunen om at lade godkendelsen af fjernvarmeprojekterne for Jyllinge, Gadstrup/Snoldelev, Store Valby/Ågerup og Viby bortfalde. Kommunen traf 5. august 2026 afgørelse for Jyllinge om, at projektgodkendelsen af 8. november 2023 må anses for bortfaldet.", ["jyl_afg"]),
    ("<strong>Begrundelsen:</strong> projektforslaget forudsatte en tilslutning på 70 % af kunderne, og selskabet oplyste, at den ikke kan opnås. Kommunen vurderede derfor, at vilkåret for godkendelsen ikke længere var opfyldt.", ["jyl_afg"]),
    ("<strong>Tilbage til naturgas:</strong> områdets varmeforsyningsstatus falder tilbage til den status, der gjaldt før projektgodkendelsen, dvs. naturgas. Kommunen skriver, at områderne ikke længere er udlagt til planlagt fjernvarmeforsyning.", ["jyl_afg", "jyl_varme"]),
    ("<strong>Individuel varme:</strong> i områder uden fjernvarme skal boligejere ifølge kommunen som udgangspunkt vælge individuelle varmeløsninger, fx varmepumpe eller jordvarme. Kommunen skriver, at varmepumpe for de fleste vil være den oplagte løsning, og at opvarmning med gas og olie udfases.", ["jyl_varme"]),
    ("<strong>Kommunetal:</strong> i hele Roskilde Kommune har 44 % af de beboede parcel- og rækkehuse fjernvarme, 28 % naturgas og 16 % varmepumpe. Tallene gælder kommunen og ikke Jyllinge alene.", ["dst_bol102"]),
  ],
  "local_take": "Priserne i tabellen er Forsyningstilsynets standardhuspriser for Fors Varme Roskilde og Svogerslev Fjernvarmecentral. De viser, hvad fjernvarme koster andre steder i kommunen, men de er ikke et tilbud i Jyllinge, hvor fjernvarmeprojektet er bortfaldet. Fyrer du med naturgas i Jyllinge, er en luft til vand-varmepumpe det oplagte alternativ ifølge kommunen. Tjek først din lokalplan, og se tilskudssiden for Varmepumpepuljens aktuelle status.",
  "contact": ("Roskilde Kommune, Klima- og Energiteamet", "46 31 30 00 · klima@roskilde.dk", "jyl_varme"),
  "faq": [
    ("Hvorfor blev fjernvarmeprojektet i Jyllinge droppet?", "Fordi den forudsatte tilslutning på 70 % af kunderne ikke kunne opnås. Fors Varme Roskilde A/S oplyste, at tilslutningsprocenten i de fire projektområder kun havde ændret sig i nedadgående retning i 2026, og kommunen konstaterede derfor, at godkendelsen var bortfaldet.", ["jyl_afg"]),
    ("Hvad koster fjernvarme i Roskilde by?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset hos Fors Varme Roskilde A/S til 18.367 kr. om året inkl. moms og 704 kr. pr. MWh, og hos Svogerslev Fjernvarmecentral til 14.575 kr. Det er priser fra andre byer i kommunen og ikke et tilbud i Jyllinge.", ["ft_aug26"]),
    ("Kan jeg få tilskud til varmepumpe i Jyllinge?", "Kommunen skriver, at borgere i de berørte områder kan søge om tilskud til varmepumpe gennem Varmepumpepuljen, hvis de i øvrigt opfylder puljens betingelser. Varmepumpepuljen 2026 er lukket og forlænges i 2027.", ["jyl_varme", "se_vpp_luk", "kefm_vpp27"]),
  ],
}
SOL_REG["lystrup"] = {
  "kw": "solceller lystrup / byggetilladelse solceller lystrup / solceller aarhus kommune regler",
  "evidence": "Aarhus Kommunes vejledning om solceller på grunde med énfamiliehus og rækkehuse og kommunens side om byggesagsgebyr (tjekket 12/12 2026).",
  "intro": "Lystrup ligger i Aarhus Kommune, og kommunens solcellevejledning gælder derfor også her. Som ejer har du selv ansvaret for at overholde reglerne, og selv om anlægget ikke kræver byggetilladelse, kan lokalplaner, servitutter, naturbeskyttelse og fredninger gælde. Her er grænserne for tag, terræn og landzone, og hvad en sag koster.",
  "sections": [
    ("Solceller på huset", [
      ("ul", [
        ("<strong>Afstand til skel:</strong> solcelleanlæg må ikke placeres på bygninger tættere på skel end 2,5 meter (5,0 meter i sommerhusområder ved nabo- og stiskel). Ønsker du at komme tættere på, skal der ansøges om byggetilladelse.", ["lys_sol"]),
        ("<strong>Flade tage:</strong> anlæg på flade tage, der er højere end 1 meter over den eksisterende tagflade, vurderes som en bygningslignende konstruktion og kræver byggetilladelse.", ["lys_sol"]),
        ("<strong>Tagets bæreevne:</strong> du skal være sikker på, at tagkonstruktionen kan bære den ekstra vægt, og anbringe og fastgøre solcellerne, så konstruktionen er sikkerhedsmæssigt forsvarlig.", ["lys_sol"]),
      ]),
    ]),
    ("Solceller på terræn og i landzone", [
      ("p", "Solcelleanlæg på terræn kræver som udgangspunkt byggetilladelse. Undtaget er anlæg i byzone og sommerhuszone med en højde på maksimalt 1,8 meter. Ligger ejendommen i landzone, kræver et anlæg på terræn både byggetilladelse og landzonetilladelse. Kommunen giver ofte tilladelse, hvis anlægget placeres i tilknytning til ejendommens bygninger, som tommelfingerregel inden for ca. 20 meter fra stuehuset, men sjældent i det åbne land.", ["lys_sol"]),
    ]),
    ("Lokalplan, fredning og bevaring", [
      ("ul", [
        ("<strong>Lokalplan:</strong> står der, at anlæg til indvinding af solenergi skal indgå som en del af tagfladen, skal solcellerne eftermonteres parallelt med tagfladen og højst 15 cm over den på eksisterende byggeri. Kommunen betragter ikke solceller som reflekterende materialer.", ["lys_sol"]),
        ("<strong>Fredning og beskyttelseslinjer:</strong> ligger ejendommen i et fredet område eller inden for naturbeskyttelseslovens beskyttelseslinjer, fx ved sø, å, skov eller strand, kan det kræve dispensation.", ["lys_sol"]),
        ("<strong>Bevaringsværdi:</strong> er ejendommen optaget i kommuneplanen med bevaringsværdi 1-4, kan du ikke forvente at få tilladelse, og på fredede bygninger må der som udgangspunkt ikke opsættes solceller.", ["lys_sol"]),
      ]),
    ]),
    ("Gebyr, BBR og ansøgning", [
      ("p", "Du søger om tilladelse via Byg og Miljø. Søger du om solceller på et eksisterende byggeri eller på terræn, opkræver Aarhus Kommune et selvstændigt gebyr, mens der ikke er et selvstændigt gebyr, hvis du søger sammen med byggetilladelsen til et nyt hus. Byggesager afregnes efter tidsforbrug, og timeprisen er 1.065 kr. pr. 1. januar 2026. Solcelleanlæg skal altid anmeldes til BBR med adresse, areal og samlet effekt i kW.", ["lys_sol", "lys_geb"]),
    ]),
  ],
  "faq": [
    ("Hvad koster en byggesag om solceller i Aarhus Kommune?", "Byggesager afregnes efter tidsforbrug til 1.065 kr. i timen pr. 1. januar 2026. Kommunen opkræver et selvstændigt gebyr for solceller på et eksisterende byggeri eller på terræn, men ikke hvis du søger sammen med byggetilladelsen til et nyt hus.", ["lys_geb", "lys_sol"]),
    ("Må jeg stille solceller op i haven i Lystrup?", "I byzone kræver et anlæg på terræn ikke byggetilladelse, hvis det er højst 1,8 meter højt og står mindst 2,5 meter fra skel. I landzone kræver det både byggetilladelse og landzonetilladelse.", ["lys_sol"]),
    ("Skal solceller anmeldes til BBR i Lystrup?", "Ja. Aarhus Kommune skriver, at du ved opførelse af solcelleanlæg altid skal anmelde det til BBR med ejendommens adresse, anlæggets areal og den samlede effekt i kW.", ["lys_sol"]),
  ],
}
FV_PAGE["lystrup"] = {
  "kw": "fjernvarme lystrup pris / lystrup fjernvarme prisblad / varmepumpe lystrup",
  "evidence": "Lystrup Fjernvarmes prisblad pr. 1. januar 2026, fjernvarmedeklaration 2025 og historie, Forsyningstilsynets prisstatistik pr. 31. august 2026 og Aarhus Kommunes sider om fjernvarme og Energiplan 2026-2046 (tjekket 12/12 2026).",
  "intro": "Lystrup Fjernvarme leverer fjernvarme i Lystrup, og Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 18.751 kr. om året inkl. moms, 792 kr. mindre end året før. I hele Aarhus Kommune har 93 % af de beboede parcel- og rækkehuse fjernvarme; det er kommunetal, ikke tal for Lystrup alene. Her er prisen, varmen bag og hvornår en varmepumpe giver mening.",
  "status": [
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynet opgjorde standardhuset hos Lystrup Fjernvarme til 18.751 kr. om året og 825 kr. pr. MWh inkl. moms, og en standardlejlighed til 15.093 kr. Regnet fra de billigste er værket nr. 230 af 375 i statistikken.", ["ft_aug26"]),
    ("<strong>Prisudvikling:</strong> standardhuset er 792 kr. (4,1 %) billigere end i august 2025, men 3.507 kr. (23,0 %) dyrere end i august 2023.", ["ft_aug26"]),
    ("<strong>Prisblad 2026 (inkl. moms):</strong> varmen koster 825 kr. pr. MWh, abonnementsbidraget er 1.218,75 kr. om året, og effektbidraget er 20 kr. pr. m² boligareal efter BBR (10 kr. pr. m² kælder). For lavenergibyggeri efter bygningsreglementets energiramme reduceres effektbidraget med 50 %.", ["lys_pris"]),
    ("<strong>Tilslutning (2026, inkl. moms):</strong> tilslutningsafgiften er 22.500 kr. for et fritliggende parcelhus, 15.000 kr. for kæde- og rækkehuse og 11.250 kr. pr. bolig i etageboliger. Dertil kommer stikledning med et grundbeløb på 3.125 kr. og 1.062,50 kr. pr. kanalmeter samt en måler til 3.750 kr.", ["lys_pris"]),
    ("<strong>Varmen bag:</strong> Lystrup Fjernvarme blev i 1984 tilsluttet det overordnede ledningsnet fra Studstrupværket. Fjernvarmedeklarationen for 2025 angiver 38 % træpiller, 24 % affald og biogas, 21 % halm, 10 % el, 4 % andet (brændselsfrit), 2 % træflis og 1 % olie og vurderer CO2-udledningen som grøn, dvs. mindre end fra en luft til vand-varmepumpe.", ["lys_hist", "lys_dek"]),
    ("<strong>Planlægning:</strong> Aarhus Kommunes Energiplan 2026-2046 beskriver, hvor og hvordan fjernvarmen skal udbygges i kommunen. Kommunen skriver, at du i dag frit kan vælge andre opvarmningsformer end fjernvarme.", ["lys_ep", "lys_fv"]),
  ],
  "local_take": "Første række i tabellen er Lystrup Fjernvarme, som forsyner Lystrup. De andre rækker er naboværker i Aarhus Kommune til sammenligning. Lystrup ligger 2.522 kr. over Kredsløb for et standardhus, men har stadig fjernvarme i langt de fleste huse i kommunen, og værkets deklaration vurderer CO2-udledningen som lavere end fra en luft til vand-varmepumpe. En varmepumpe er derfor mest relevant, hvis dit hus ikke har fjernvarmestik. Tallene for opvarmning er kommunetal for Aarhus Kommune.",
  "contact": ("Lystrup Fjernvarme A.m.b.A.", "86 22 16 99 · lystrupfjernvarme.dk", "lys_kont"),
  "faq": [
    ("Hvad koster fjernvarme fra Lystrup Fjernvarme?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 18.751 kr. om året inkl. moms og 825 kr. pr. MWh. Prisbladet pr. 1. januar 2026 har samme varmepris, 825 kr. pr. MWh inkl. moms, plus 1.218,75 kr. i abonnement og 20 kr. pr. m² i effektbidrag.", ["ft_aug26", "lys_pris"]),
    ("Hvad koster det at blive tilsluttet Lystrup Fjernvarme?", "Tilslutningsafgiften er 22.500 kr. inkl. moms for et fritliggende parcelhus og 15.000 kr. for et kæde- eller rækkehus. Stikledningen koster 3.125 kr. i grundbeløb plus 1.062,50 kr. pr. kanalmeter, målt fra skel til indføringen i huset.", ["lys_pris"]),
    ("Hvor kommer varmen i Lystrup fra?", "Lystrup Fjernvarme har siden 1984 købt varme fra det overordnede ledningsnet fra Studstrupværket. Deklarationen for 2025 fordeler brændslerne på 38 % træpiller, 24 % affald og biogas, 21 % halm, 10 % el og mindre andele andet, træflis og olie.", ["lys_hist", "lys_dek"]),
  ],
}

# ---------- 13. dec. 2026: Struer og Støvring ----------
# Forsyningstilsynets CSV (pr. 31. aug. 2026, hentet 13/12 2026): Struer Energi Fjernvarme (7600) forsyner Struer; Søndbjerg Fjernvarme ligger også i Struer Kommune (Thyholm). Hvidbjerg Fjernvarme har ingen pris i statistikken.
# Støvring Kraftvarmeværk (9530) forsyner Støvring; Øster Hornum Varmeværk (9530), Skørping Varmeværk og Terndrup Fjernvarme er andre værker i Rebild Kommune.
FV_PRICES["struer"] = [("Struer Energi Fjernvarme (aug. 2026)", "7600", "15.787", "725"),
                       ("Søndbjerg Fjernvarme (aug. 2026, Thyholm)", "7790", "23.156", "812")]
FV_PRICES["stoevring"] = [("Støvring Kraftvarmeværk (aug. 2026)", "9530", "13.253", "468"),
                          ("Skørping Varmeværk (aug. 2026)", "9520", "18.275", "750"),
                          ("Terndrup Fjernvarme (aug. 2026)", "9575", "18.401", "710"),
                          ("Øster Hornum Varmeværk (aug. 2026)", "9530", "19.118", "562")]
SOL_REG["struer"] = {
  "kw": "solceller struer / byggetilladelse solceller struer / solceller struer kommune regler",
  "evidence": "Struer Kommunes vejledning om solceller på taget, kommunens side om byggetilladelse og kommunens side om dispensation fra lokalplan (tjekket 13/12 2026).",
  "intro": "I Struer Kommune må du som ejer af et enfamiliehus eller rækkehus sætte solceller på taget uden byggetilladelse, når de følger taghældningen. Men byggeretten, lokalplaner og deklarationer kan stille krav. Her er kommunens regler, og hvem du spørger.",
  "sections": [
    ("Taget på dit hus", [
      ("ul", [
        ("<strong>Skrå tage:</strong> ejer du et énfamiliehus, rækkehus, sommerhus og lignende, må du sætte solfangere eller solceller op uden at søge byggetilladelse, når de monteres på taget, så de følger taghældningen.", ["str_sol"]),
        ("<strong>Flade tage:</strong> solceller placeret på stativ på flade tage må monteres uden byggetilladelse, hvis højden på anlægget ikke overstiger 1,5 meter.", ["str_sol"]),
        ("<strong>Teknisk anlæg:</strong> kommunen betragter ikke solceller som et tagmateriale, men som et teknisk anlæg, der monteres oven på tagmaterialet. Kommunen beder dig tage hensyn til naboer og have respekt for husets arkitektur og landskabet.", ["str_sol"]),
      ]),
    ]),
    ("Byggeretten sætter grænsen", [
      ("p", "Solfangere og solcelleanlæg må ikke overskride byggeretten, fx det skrå højdegrænseplan, placering mindst 2,5 meter fra skel og den maksimale bygningshøjde. Kan du ikke overholde byggeretten, kræver anlægget en byggetilladelse. Det gælder også, selv om anlægget ellers ville være uden for kravet om tilladelse.", ["str_sol", "str_byg"]),
    ]),
    ("Lokalplan, deklaration og bevaring", [
      ("p", "Ligger huset i byen eller i et sommerhusområde, skal du være opmærksom på, om du er omfattet af en lokalplan med regler om solfangere eller solcelleanlæg. En lokalplan eller deklaration kan have regler, der tilsidesætter de generelle regler, og der kan være fastsat regler om maksimal bygningshøjde. Der kan også gælde særlige regler for ejendomme omfattet af naturbeskyttelsesloven og for fredede og bevaringsværdige bygninger. Strider projektet mod lokalplanen, skal du søge dispensation, og du må ikke gå i gang, før den er givet.", ["str_sol", "str_disp"]),
    ]),
    ("BBR og ansøgning", [
      ("p", "Kommunen skriver, at du skal registrere dit byggeri i BBR, selv om det ikke kræver tilladelse, og at du sender tegning og beskrivelse til BBR på mail. Ansøgninger om byggeri sendes via Byg og Miljø. Er du i tvivl om dit anlæg, skriver kommunen: Er du i tvivl, så spørg os.", ["str_byg", "str_disp", "str_sol"]),
    ]),
  ],
  "faq": [
    ("Hvor højt må solceller på et fladt tag være i Struer uden byggetilladelse?", "Højst 1,5 meter. Struer Kommune skriver, at solfangere og solceller på stativ på flade tage må monteres uden byggetilladelse, hvis anlægget ikke er højere end 1,5 meter, og byggeretten er overholdt.", ["str_sol"]),
    ("Kan en lokalplan i Struer kræve noget særligt af solceller?", "Ja. Kommunen skriver, at en lokalplan eller deklaration kan have regler om solfangere og solcelleanlæg, som tilsidesætter de generelle regler. Strider projektet mod lokalplanen, skal du søge om dispensation.", ["str_sol", "str_disp"]),
    ("Hvem behandler byggesager i Struer?", "Struer Kommunes Byggekontor, telefon 96 84 84 48 eller byggesag@struer.dk. Planafdelingen kan kontaktes på 96 84 84 07 eller pm@struer.dk.", ["str_byg", "str_sol"]),
  ],
}
FV_PAGE["struer"] = {
  "kw": "fjernvarme struer pris / struer energi fjernvarme pris / varmepumpe struer",
  "evidence": "Struer Kommunes side om varmeplan og Varmeplan 2024 (PDF), Struer Energi Fjernvarmes tarifblad 2026 og fjernvarmedeklaration 2025 samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 13/12 2026).",
  "intro": "Struer har fjernvarme fra Struer Energi, som også forsyner Hjerm, Bremdal, Vejrum og Humlum. I Struer Kommune har 69 % af de beboede parcel- og rækkehuse fjernvarme. Her er priserne, hvad varmen laves af, og hvad kommunen anbefaler, hvis du ikke kan få fjernvarme.",
  "status": [
    ("<strong>Forsyningsområde:</strong> Struer Energi oplyser, at selskabet leverer fjernvarme til Struer by, Hjerm, Bremdal, Vejrum og Humlum, og at fjernvarme i dag er langt den mest udbredte opvarmning i området.", ["str_fv"]),
    ("<strong>Varmeplan 2024:</strong> planen blev godkendt 18. juni 2024. Den fastholder Asp som potentielt fjernvarmeområde og udlægger havneområdet i Struer som potentielt fjernvarmeområde, mens størstedelen af kommunens areal er udlagt til individuel forsyning med fx varmepumpe eller jordvarme.", ["str_vp", "str_vp24"]),
    ("<strong>Nye leverancer:</strong> Struer Kommune godkendte i november 2026 et projekt om varmeleverance fra Ausumgaard Biogen A/S til Struer Energi Fjernvarme, og Struer Energi har planlagt en ny 3 MW varmepumpe på Struergårdvej.", ["str_godk", "str_vp3"]),
    ("<strong>Uden fjernvarme:</strong> kommunen skriver, at en varmepumpe er en nem, billig og miljøvenlig varmekilde, som er billigere og lettere at installere end jordvarme, hvis du ikke kan få fjernvarme, og at jordvarme kræver et grundareal på mindst 300 m². I landsbyer langt fra fjernvarme kan et fælles jordvarmeanlæg, et termonet, være en mulighed.", ["str_vp"]),
  ],
  "local_take": "Første række i tabellen er Struer Energi Fjernvarme, der forsyner Struer. Anden række er Søndbjerg Fjernvarme på Thyholm, som også ligger i Struer Kommune. Hvidbjerg Fjernvarme har ingen pris i Forsyningstilsynets statistik for august 2026. Har du fjernvarme i Struer, er spørgsmålet om varmepumpe mest relevant, hvis du overvejer at skifte, mens huse uden for fjernvarmenettet ifølge kommunen typisk kan bruge en varmepumpe.",
  "contact": ("Struer Energi Fjernvarme A/S", "96 84 22 30 · kundeservice@struerenergi.dk", "str_dek"),
  "faq": [
    ("Hvad koster fjernvarme fra Struer Energi?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 15.787 kr. om året inkl. moms og 725 kr. pr. MWh. Tarifbladet for 2026 har en energipris på 0,725 kr. pr. kWh inkl. moms, et måler- og administrationsbidrag på 975 kr. pr. måler og et abonnementsbidrag på 10,25 kr. pr. m² bolig for standardisoleret byggeri.", ["ft_aug26", "str_pris"]),
    ("Hvad koster det at blive tilsluttet fjernvarmen i Struer?", "For et enfamiliehus i en udstykning er byggemodningsbidraget 25.000 kr. inkl. moms og stikledningsbidraget 15.000 kr. inkl. moms, som omfatter op til 10 meter stikledning.", ["str_pris"]),
    ("Hvor kommer fjernvarmen i Struer fra?", "Ifølge fjernvarmedeklarationen for 2025 kom 58,9 % af varmen fra affald, 12,7 % fra træflis, 11,8 % fra naturgas, 7,9 % fra halm, 4,4 % fra elektricitet, 3,7 % fra biogas og 0,6 % fra biobrændsler. Andelen af vedvarende energi var 67 %.", ["str_dek"]),
  ],
}
SOL_REG["stoevring"] = {
  "kw": "solceller støvring / byggetilladelse solceller støvring / solceller rebild kommune regler",
  "evidence": "Rebild Kommunes sider om byggesager, byggesagsgebyr og servicemål for byggesager, takstbladet for byggesagsbehandling 2026 og kommunens praksis for landzoneadministration (tjekket 13/12 2026).",
  "intro": "Støvring ligger i Rebild Kommune, så det er Rebild Kommune, der behandler byggesager her. Kommunen har ikke en særskilt vejledning om solceller på boligtage, men beskriver gebyr, sagsbehandlingstid og regler for landzone. Her er, hvad kommunen oplyser, og hvem du spørger.",
  "sections": [
    ("Sådan søger du", [
      ("p", "I Rebild Kommune skal du bruge selvbetjeningsløsningen Byg og Miljø, når du vil bygge nyt, bygge til, bygge om eller søge om miljøtilladelser. En eventuel ansøgning om landzonetilladelse skal søges via kommunens hjemmeside. Kommunen anbefaler, at du inden byggeriet er opmærksom på lokalplaner, fredninger og tinglysninger, og at du altid sørger for, at de generelle regler i bygningsreglementet er overholdt.", ["stv_byg"]),
    ]),
    ("Solceller i landzone", [
      ("ul", [
        ("<strong>På taget:</strong> kommunens praksis for landzoneadministration nævner, at opsætning af solenergianlæg, der er nedfældet eller monteret på tag med samme hældning som taget, ikke kræver landzonetilladelse.", ["stv_lz"]),
        ("<strong>På terræn:</strong> der meddeles normalt landzonetilladelse til mindre solenergianlæg på terræn til privat brug i umiddelbar tilknytning til eksisterende bebyggelse, og anlægget må maksimalt være 25 meter fra eksisterende bygninger.", ["stv_lz"]),
        ("<strong>Uden tilknytning:</strong> der meddeles normalt ikke landzonetilladelse til solenergianlæg på jorden uden tilknytning til eksisterende bebyggelse eller til anlæg, der strider mod natur-, miljø-, planmæssige, kulturhistoriske og landskabelige hensyn.", ["stv_lz"]),
      ]),
    ]),
    ("Gebyr", [
      ("p", "Rebild Kommune opkræver et fast timegebyr for alle typer byggesager, dog med undtagelse af klagesager, afviste ansøgninger og forhåndsdialoger, hvor den første time er gratis. Timesatsen er 676 kr. i 2026. Gebyret opkræves som udgangspunkt hos den tinglyste ejer, og der opkræves ikke gebyr for sagsbehandling efter anden lovgivning end byggeloven.", ["stv_geb", "stv_takst"]),
    ]),
    ("Sagsbehandlingstid", [
      ("p", "Kommunens servicemål for fritliggende enfamiliehuse, rækkehuse, dobbelthuse og sommerhuse er 4 uger, regnet fra modtagelse af fyldestgørende materiale. Behandlingstiden forlænges, hvis sagen skal behandles efter anden lovgivning, fx hvis projektet kræver dispensation, naboorientering eller landzonetilladelse.", ["stv_serv", "stv_byg"]),
    ]),
  ],
  "faq": [
    ("Hvad koster en byggesag i Rebild Kommune i 2026?", "Timesatsen er 676 kr. i 2026. Kommunen opkræver gebyret for alle typer byggesager undtagen bl.a. klagesager og afviste ansøgninger, og den første time i en forhåndsdialog er gratis.", ["stv_geb"]),
    ("Kræver solceller på taget landzonetilladelse i Rebild Kommune?", "Ikke hvis de er nedfældet eller monteret på taget med samme hældning som taget, ifølge kommunens praksis for landzoneadministration. Solceller på terræn i landzone vurderes efter, om de står i tilknytning til eksisterende bebyggelse.", ["stv_lz"]),
    ("Hvor lang tid tager en byggesag i Rebild Kommune?", "Servicemålet er 4 uger for fritliggende enfamiliehuse, rækkehuse, dobbelthuse og sommerhuse, regnet fra modtagelse af fyldestgørende materiale. Tiden kan blive længere, hvis sagen kræver dispensation eller landzonetilladelse.", ["stv_serv"]),
  ],
}
FV_PAGE["stoevring"] = {
  "kw": "fjernvarme støvring pris / støvring kraftvarmeværk pris 2026 / varmepumpe støvring",
  "evidence": "Støvring Kraftvarmeværks takstblad 2026, fjernvarmedeklaration 2025 og varsling om prisstigninger fra 2027, Rebild Kommunes klimaplan samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 13/12 2026).",
  "intro": "Støvring har fjernvarme fra Støvring Kraftvarmeværk, og Forsyningstilsynet opgjorde standardhuset til 13.253 kr. om året i august 2026, under landsmedianen på 17.758 kr. Værket har dog varslet prisstigninger fra 1. januar 2027. Her er priserne, hvad varmen laves af, og hvornår en varmepumpe er relevant.",
  "status": [
    ("<strong>Pris 2026:</strong> takstbladet for 2026 har en forbrugspris på 468,75 kr. pr. MWh inkl. moms, et abonnementsbidrag på 1.250 kr. om året og et effektbidrag på 27,50 kr. pr. m² for de første 120 m². Forsyningstilsynet opgjorde standardhuset til 13.253 kr. om året pr. 31. august 2026.", ["stv_pris", "ft_aug26"]),
    ("<strong>Prisstigning 2027:</strong> værket har varslet, at forbrugsprisen stiger fra 468,75 til 575,00 kr. pr. MWh fra 1. januar 2027, og at effektbidraget stiger 15,0 %. For et standardhus svarer det ifølge værket til 1.935,63 kr. eller 17,7 % mere om året. Det endelige takstblad for 2027 offentliggøres ved udgangen af december 2026.", ["stv_2027"]),
    ("<strong>Varmekilder:</strong> fjernvarmedeklarationen 2025 bygger på data fra 2024 og fordeler brændslerne på 38,8 % elektricitet, 31,3 % brændselsfrit, 18,5 % naturgas og 11,4 % biogas. Klima Rebild skriver, at Støvring har tre store varmepumper.", ["stv_dek", "stv_net"]),
    ("<strong>Varmeplan:</strong> Rebild Kommunes klimaplan fra 2023 nævner, at en ny varmeplan blev godkendt ultimo 2022 med fokus på at udvide de eksisterende fjernvarmeområder i samarbejde med fjernvarmeværkerne og understøtte fossilfri initiativer som solceller og varmepumper.", ["stv_klima"]),
    ("<strong>Opvarmning i kommunen:</strong> i hele Rebild Kommune har 62 % af de beboede parcel- og rækkehuse fjernvarme, 13 % varmepumpe og 13 % centralvarme fra anden kilde. Tallene er kommunetal og ikke tal for Støvring alene.", ["dst_bol102"]),
  ],
  "local_take": "Første række i tabellen er Støvring Kraftvarmeværk, som forsyner Støvring. De andre rækker er Skørping, Terndrup og Øster Hornum, som er andre værker i Rebild Kommune. Støvring ligger 5.022 kr. under Skørping for et standardhus i august 2026, men den varslede stigning fra 2027 betyder, at regnestykket ændrer sig. En varmepumpe er mest relevant, hvis dit hus ikke har fjernvarme.",
  "contact": ("Støvring Kraftvarmeværk a.m.b.a.", "98 37 21 71 · stoevring-varme.dk", "stv_kont"),
  "faq": [
    ("Hvad koster fjernvarme fra Støvring Kraftvarmeværk?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 13.253 kr. om året inkl. moms og 468 kr. pr. MWh. Takstbladet for 2026 har en forbrugspris på 468,75 kr. pr. MWh inkl. moms.", ["ft_aug26", "stv_pris"]),
    ("Stiger fjernvarmeprisen i Støvring i 2027?", "Ja, ifølge værkets varsling. Fra 1. januar 2027 stiger forbrugsprisen fra 468,75 til 575,00 kr. pr. MWh inkl. moms, og effektbidraget stiger 15,0 %. Værket begrunder det med væsentlige prisstigninger på el og naturgas.", ["stv_2027"]),
    ("Hvad koster det at blive tilsluttet fjernvarmen i Støvring?", "Takstbladet for 2026 angiver et grundbeløb på 5.625 kr. inkl. moms for stikledningen samt 1.218,75 kr. pr. meter kanal i dimension til og med 26 mm, og et investeringsbidrag på 161,25 kr. pr. m² bruttoetageareal.", ["stv_pris"]),
  ],
}

# ---------- 14. dec. 2026: Humlebæk og Grindsted ----------
# Forsyningstilsynets CSV (pr. 31. aug. 2026, hentet 14/12 2026): Norfors forsyner Humlebæk. GEV Varme A/S (7200) er værket i Grindsted; Billund, Hejnsvig og Sdr. Omme er andre værker i Billund Kommune.
FV_PRICES["humlebaek"] = [("I/S Norfors - Norfors Fjernvarme (aug. 2026)", "2970", "25.084", "937")]
FV_PRICES["grindsted"] = [("GEV Varme A/S (aug. 2026)", "7200", "9.709", "290"),
                          ("Billund Varmeværk (aug. 2026)", "7190", "10.022", "525"),
                          ("Hejnsvig Varmeværk (aug. 2026)", "7250", "14.655", "550"),
                          ("Sdr. Omme Varmeværk (aug. 2026)", "7260", "18.408", "530")]
SOL_REG["humlebaek"] = {
  "kw": "solceller humlebæk / byggetilladelse solceller humlebæk / solceller fredensborg kommune humlebæk",
  "evidence": "Fredensborg Kommunes side om solceller (tilladelse, dispensation, bevaringsværdige bygninger og landzone) og kommunens gebyrinstruks for byggesager (tjekket 14/12 2026).",
  "intro": "Bor du i Humlebæk, er det Fredensborg Kommune, der behandler byggesager. Kommunen skriver, at solceller på dit private tag som udgangspunkt ikke kræver byggetilladelse, men at lokalplaner, beskyttelseslinjer og bevaringsværdi kan kræve dispensation. Her er reglerne, hvad en sag koster, og hvordan du søger.",
  "sections": [
    ("Taget på dit private hus", [
      ("ul", [
        ("<strong>Som udgangspunkt ingen byggetilladelse:</strong> et solcelleanlæg på dit private tag kræver ifølge kommunen som udgangspunkt ikke byggetilladelse.", ["hum_sol"]),
        ("<strong>Afstand til skel:</strong> uanset om du bor i et område med lokalplan, skal anlægget overholde bygningsreglementets krav om afstande til skel (BR18 § 179).", ["hum_sol"]),
        ("<strong>Egnethed:</strong> kommunen nævner, at huset skal have egnede tagflader, der ikke vender mod nord og ikke ligger i for meget skygge, og at taget skal være stort nok til den ønskede produktion.", ["hum_sol"]),
      ]),
    ]),
    ("Hvornår kan dispensation være nødvendig?", [
      ("p", "På mange ejendomme kan der opføres solceller uden ansøgning, men lokalplaner, byplanvedtægter eller tinglyste deklarationer kan indeholde bestemmelser, der kræver dispensation. Det kan være nødvendigt, hvis ejendommen er omfattet af en bevarende lokalplan, af bestemmelser om tagmaterialer eller anlæg til vedvarende energi eller af naturbeskyttelseslovens beskyttelseslinjer ved sø, å, skov og strand. Kommunen skriver, at den som udgangspunkt er positivt indstillet over for solceller, og at mange dispensationsansøgninger imødekommes, så vidt det er muligt, hvis det ikke strider mod lokalplanens principper.", ["hum_sol"]),
    ]),
    ("Bevaringsværdige og fredede bygninger", [
      ("p", "På bevaringsværdige bygninger (SAVE 1-4) gives der som udgangspunkt ikke tilladelse til solceller på taget; bygningerne kan ses på kommunens kort. Ved dispensationer lægges der vægt på, at solcellerne tilpasses bygningen eller kvarteret og ikke generer naboerne, og kommunen anbefaler matte, antirefleksbehandlede paneler, der er sorte eller har tagets farve og følger tagfladens hældning. Er ejendommen fredet, kan kommunen ikke give dispensation; det kræver tilladelse fra Slots- og Kulturstyrelsen.", ["hum_sol"]),
    ]),
    ("Gebyr fra 23. juni 2026", [
      ("p", "Fredensborg Kommunes gebyrinstruks gennemfører byrådets beslutning af 22. juni 2026. For ansøgninger indsendt fra 23. juni 2026 opkræves gebyr for sager, hvor der træffes afgørelse efter byggeloven, efter faktisk anvendt tid pr. færdiggjort kvarter. Timeprisen er 768,00 kr. for ansøgninger i 2026 og 791,00 kr. i 2027. Gebyret faktureres i to rater, første ved afgørelse om byggetilladelse og anden ved færdigmelding. Der opkræves ikke gebyr for sagsbehandling efter planloven, fx en dispensation fra en lokalplan, men screening af gældende regler er en del af byggesagsbehandlingen.", ["hum_geb"]),
    ]),
    ("Landzone, ansøgning og BBR", [
      ("p", "Solceller på terræn eller driftsbygninger i landzone kræver landzonetilladelse og derefter byggetilladelse. Ansøgninger om dispensation, landzone- og byggetilladelse sendes via Byg og Miljø. Når anlægget er sat op, skal du skrive til kommunen på byggesager@fredensborg.dk og oplyse anlæggets størrelse i m², effekten i kW og årstallet for opsætningen, så det kan registreres i BBR.", ["hum_sol"]),
    ]),
  ],
  "faq": [
    ("Hvad koster en byggesag i Fredensborg Kommune?", "For ansøgninger indsendt fra 23. juni 2026 betaler du efter den tid, kommunen bruger, med 768,00 kr. i timen i 2026 og 791,00 kr. i 2027. Tiden opgøres pr. færdiggjort kvarter, og der opkræves ikke gebyr ved helt afslag eller i klagesager.", ["hum_geb"]),
    ("Må jeg sætte solceller på et bevaringsværdigt hus i Humlebæk?", "Som udgangspunkt ikke. Fredensborg Kommune giver som udgangspunkt ikke tilladelse til solceller på tagene af bevaringsværdige bygninger (SAVE 1-4). Se husets bevaringsværdi på kommunens kort, før du bestiller.", ["hum_sol"]),
    ("Hvem behandler byggesager for Humlebæk?", "Fredensborg Kommunes afdeling Byg, som kan kontaktes på byggesager@fredensborg.dk. Kommunens hovednummer er 72 56 50 00, og adressen er Egevangen 3 B, 2980 Kokkedal.", ["hum_sol", "hum_byg"]),
  ],
}
FV_PAGE["humlebaek"] = {
  "kw": "fjernvarme humlebæk / norfors humlebæk / fjernvarme eller varmepumpe humlebæk",
  "evidence": "Fredensborg Kommunes godkendelse af projektforslaget for fjernvarme i Humlebæk, kommunens sider om fjernvarme og varmepumper, orienteringen til udvalget 11/11 2025, TjekFredensborg 1/6 2026, Fredensborg Dagblad 10/12 2026, Norfors' takstblade for 2026 og 2027 og Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 14/12 2026).",
  "intro": "Dele af Humlebæk har fjernvarme fra Norfors, men de fem nye områder, som kommunen godkendte til fjernvarme, venter stadig på kapacitet. I hele Fredensborg Kommune har 35,7 % af de beboede parcel- og rækkehuse fjernvarme og 38,6 % naturgas; tallene er kommunetal. Her er status, prisen og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Projektforslaget:</strong> Norfors søgte om at konvertere fem nye områder i Humlebæk fra naturgas til fjernvarme. Ved 75 % tilslutning svarer det til 990 kunder og ca. 22.000 MWh om året.", ["hum_proj"]),
    ("<strong>Varmen:</strong> de første 15.000 MWh om året antages leveret via transmissionsledningen fra Helsingør Kraftvarmeværk, der løber gennem Humlebæk, og resten forventes produceret af en ny varmepumpe.", ["hum_proj"]),
    ("<strong>Status november 2025:</strong> kommunen oplyste, at de nye fjernvarmeområder i Humlebæk, der blev godkendt i 2024, vil blive forsynet med varme fra Helsingør, og at Norfors forventede at kontakte boligejerne i 2026.", ["hum_monrad"]),
    ("<strong>Status juni 2026:</strong> TjekFredensborg skrev 1. juni 2026, at projekterne til op mod 1.000 boliger i Humlebæk og knap 400 i Kokkedal afventer yderligere produktionskapacitet hos Norfors. Norfors oplyste, at det var kendt ved godkendelsen, at der skulle findes kapacitet uden for Usserødværket, men at planerne for den kapacitet ikke er gennemført.", ["hum_tjek"]),
    ("<strong>Fremtidig produktion:</strong> Fredensborg Dagblad skrev 10. december 2026, at kunderne i Humlebæk og Nivå i dag får varme fra HØK, og at en analyse af, hvordan Norfors' varme kan produceres, når affaldsforbrændingen på Usserødværket ikke kan fortsætte, ventes afsluttet i begyndelsen af 2028.", ["hum_fd"]),
    ("<strong>Tilslutning:</strong> kommunen skriver, at der ikke længere kan pålægges ny tilslutningspligt til fjernvarme, men at enkelte områder, der allerede er udlagt til fjernvarme, kan have tilslutningspligt i lokalplanen.", ["hum_fv"]),
  ],
  "local_take": "Norfors er blandt de dyreste værker i Forsyningstilsynets statistik: et standardhus koster 25.084 kr. om året inkl. moms, og fra 2027 stiger den variable energiafgift til 993,84 kr. pr. MWh. Bor du i et af de nye områder i Humlebæk, er der ingen tidsplan for fjernvarmen, så fyrer du med gas, er en luft til vand-varmepumpe værd at regne på nu. Tjek støjgrænsen på 35 dB om natten i skel og afstanden på mindst 2,5 m til skel.",
  "contact": ("Norfors", "45 16 05 00 · norfors@norfors.dk", "hum_nf"),
  "faq": [
    ("Hvad koster fjernvarme fra Norfors i 2026 og 2027?", "Takstbladet for 2026 har en variabel energiafgift på 937,58 kr. pr. MWh inkl. moms, en fast målerafgift på 1.269,35 kr. om året og en fast arealafgift på 52,66 kr. pr. m² op til 800 m². Fra 1. januar 2027 er tallene 993,84 kr. pr. MWh, 1.345,51 kr. og 55,81 kr. pr. m².", ["hum_takst26", "hum_takst27"]),
    ("Hvad koster det at blive tilsluttet Norfors?", "Tilslutningstakstbladet for 2027 har en grundafgift på 1.345,51 kr. inkl. moms og en arealafgift på 55,81 kr. pr. m² op til 800 m². Stikledningen betales efter aktuelle omkostninger.", ["hum_tils27"]),
    ("Hvornår får de nye områder i Humlebæk fjernvarme?", "Der er ingen tidsplan. I juni 2026 oplyste Norfors, at projekterne afventer yderligere produktionskapacitet, og at planerne for kapacitet uden for Usserødværket ikke er gennemført. Spørg Norfors om status for din adresse.", ["hum_tjek", "hum_nf"]),
  ],
}
SOL_REG["grindsted"] = {
  "kw": "solceller grindsted / byggetilladelse solceller grindsted / solceller billund kommune",
  "evidence": "Billund Kommunes side 'Sol og vind' og kommunens side 'Skal du bygge eller rive ned?' (tjekket 14/12 2026).",
  "intro": "Billund Kommune, der har rådhus i Grindsted, skriver, at solceller som udgangspunkt kræver tilladelse, men at anlæg i plan med taget på et enfamiliehus eller stuehus kan sættes op uden byggetilladelse, hvis de ikke strider mod en servitut eller lokalplan. Her er reglerne, og hvordan du søger.",
  "sections": [
    ("Udgangspunkt og undtagelse", [
      ("ul", [
        ("<strong>Som udgangspunkt tilladelse:</strong> når du ønsker at sætte solceller, solfangere eller vindmøller op, kræver det ifølge kommunen som udgangspunkt en tilladelse.", ["gri_sol"]),
        ("<strong>Servitut og lokalplan:</strong> der kan også være krav i en servitut eller lokalplan, som betyder, at du skal søge tilladelse eller dispensation.", ["gri_sol"]),
        ("<strong>I plan med taget:</strong> placerer du solcellerne eller solfangeranlægget i plan med taget på dit enfamiliehus eller stuehus, og er placeringen ikke i strid med en servitut eller lokalplan, kan anlægget sættes op uden byggetilladelse eller dispensation.", ["gri_sol"]),
      ]),
    ]),
    ("BBR og ansøgning", [
      ("p", "Kommunen beder dig huske at indberette det færdige anlæg til BBR, når det ikke kræver tilladelse, og henviser til tinglysning.dk for servitutter. Skal du søge tilladelse, sker det på bygogmiljoe.dk, og kommunen skriver, at det er gratis at få en tilladelse. Når ansøgningen er sendt, foregår al korrespondance via Byg og Miljø.", ["gri_sol", "gri_byg"]),
    ]),
    ("Hvis byggeriet er undtaget", [
      ("p", "Kommunen skriver, at du stadig skal sikre dig, at projektet overholder bygningsreglementet, og at det ikke er omfattet af anden lovgivning, selv om det er undtaget fra tilladelse. Er du i tvivl om dit tag eller din lokalplan, så spørg kommunen på 79 72 72 00.", ["gri_byg"]),
    ]),
  ],
  "faq": [
    ("Må jeg sætte solceller op uden tilladelse i Grindsted?", "Ja, hvis de ligger i plan med taget på dit enfamiliehus eller stuehus, og placeringen ikke strider mod en servitut eller lokalplan. Ellers kræver anlægget som udgangspunkt tilladelse eller dispensation.", ["gri_sol"]),
    ("Hvad koster en byggetilladelse i Billund Kommune?", "Billund Kommune skriver, at det er gratis at få en tilladelse. Du søger via bygogmiljoe.dk.", ["gri_byg"]),
    ("Skal solceller registreres i BBR?", "Ja. Billund Kommune minder om, at du skal indberette det færdige anlæg til Bygnings- og boligregistret, også når det er sat op uden tilladelse.", ["gri_sol"]),
  ],
}
FV_PAGE["grindsted"] = {
  "kw": "fjernvarme grindsted / gev fjernvarme pris / fjernvarme eller varmepumpe grindsted",
  "evidence": "Billund Kommunes Varmeplan 2022, GEV's sider om fjernvarme og priser, GEV's takstblade fra 1. november 2026 og 1. marts 2027, Billund Kommunes side om jordvarme og Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 14/12 2026).",
  "intro": "Grindsted har fjernvarme fra GEV Varme, som også forsyner Stenderup-Krogager og Vorbasse, og fjernvarmen bygger i høj grad på overskudsvarme fra IFF. I Billund Kommune har 72,2 % af de beboede parcel- og rækkehuse fjernvarme. Her er status, priserne og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Forsyningen:</strong> GEV leverer fjernvarme til Grindsted, Stenderup-Krogager og Vorbasse og leverede i 2025 varme til ca. 4.000 målere. Fjernvarmen baserer sig primært på varme fra IFF, hvoraf en stor andel er overskudsvarme fra produktionen.", ["gri_gev"]),
    ("<strong>Varmekilder:</strong> GEV har restvarmen fra IFF, et flisværk, gaskedler, biogas, gasolie og elpatron, og i Stenderup-Krogager supplerer en varmepumpe. 81 % af fjernvarmen blev i 2025 leveret fra vedvarende energi.", ["gri_gev"]),
    ("<strong>Varmeplan 2022:</strong> i Grindsted er der både fjernvarme og individuel gas. Alle ejendomme med olie- eller gasfyr i fjernvarmeområdet kan blive tilsluttet, også i Morsbøl. Af de to gasområder er det ene IFF's arealer uden individuelt gasopvarmede boliger, og det andet et industriområde med et godkendt projektforslag.", ["gri_vp22"]),
    ("<strong>Pris 2026 og 2027:</strong> takstbladet fra 1. november 2026 har en energipris på 316,18 kr. pr. MWh inkl. moms. Fra 1. marts 2027 stiger den til 480,29 kr., og GEV skriver, at prisen for et standardhus stiger 24,6 % på grund af højere el- og gaspriser.", ["gri_nov26", "gri_mar27", "gri_stiger"]),
    ("<strong>Jordvarme:</strong> kan du ikke få fjernvarme, kan jordvarme være en mulighed. Vandrette anlæg til en privat bolig skal anmeldes, mens boringer og anlæg i områder med natur eller særlige drikkevandsinteresser kræver tilladelse.", ["gri_jord"]),
  ],
  "local_take": "Første række i tabellen er GEV Varme, som forsyner Grindsted. De andre rækker er andre værker i Billund Kommune. Selv efter prisstigningen 1. november 2026 er GEV's energipris på 316,18 kr. pr. MWh lav, og Forsyningstilsynet opgjorde i august 2026 standardhuset til 9.709 kr. om året. Har dit hus adgang til fjernvarme, er den derfor svær at slå på pris. En varmepumpe er mest relevant uden for nettet, fx i det åbne land.",
  "contact": ("GEV Varme A/S", "75 32 11 66 · kundeservice@gev.dk", "gri_gev"),
  "faq": [
    ("Hvad koster fjernvarme fra GEV i Grindsted?", "Takstbladet fra 1. november 2026 har en energipris på 316,18 kr. pr. MWh inkl. moms, en flowpris på 2,86 kr. pr. m³, et abonnement på 1.691,42 kr. om året og et belastningsbidrag på 25,36 kr. pr. opvarmet m². Fra 1. marts 2027 er energiprisen 480,29 kr. pr. MWh og abonnementet 1.641,58 kr.", ["gri_nov26", "gri_mar27"]),
    ("Hvad koster det at blive tilsluttet GEV?", "Takstbladet fra 1. november 2026 har et tilslutningsbidrag inkl. stikledning til og med hovedhaner på 58.125,00 kr. inkl. moms for et eksisterende hus og 51.662,50 kr. for et nyt hus over 100 m².", ["gri_nov26"]),
    ("Hvor kommer varmen i Grindsted fra?", "Primært fra IFF, hvoraf en stor andel er overskudsvarme fra produktionen, suppleret af et flisværk, elpatron og kedler til spidslast. GEV oplyser, at 81 % af fjernvarmen i 2025 blev leveret fra vedvarende energi.", ["gri_gev"]),
  ],
}

# ---------- 15. dec. 2026: Beder-Malling og Galten ----------
# Forsyningstilsynets CSV (pr. 31. aug. 2026, hentet 15/12 2026): Malling Varmeværk (8340) forsyner Malling; Beder ligger i Kredsløbs forsyning. Galten Varmeværk (8464) forsyner Galten; Skanderborg-Hørning og Rye er andre værker i Skanderborg Kommune.
FV_PRICES["beder-malling"] = [("Malling Varmeværk (aug. 2026)", "8340", "17.297", "745"),
                              ("Kredsløb Fjernvarme (aug. 2026)", "8220", "16.229", "667"),
                              ("Tranbjerg Varmeværk (aug. 2026)", "8310", "19.549", "921"),
                              ("Lystrup Fjernvarme (aug. 2026)", "8520", "18.751", "825")]
FV_PRICES["galten"] = [("Galten Varmeværk (aug. 2026)", "8464", "13.613", "450"),
                       ("Skanderborg-Hørning Fjernvarme (aug. 2026)", "8660", "13.493", "582"),
                       ("Rye Varmeværk (aug. 2026)", "8680", "13.404", "455")]
SOL_REG["beder-malling"] = {
  "kw": "solceller beder-malling / byggetilladelse solceller beder / solceller malling aarhus kommune",
  "evidence": "Aarhus Kommunes vejledning om solceller på grunde med énfamiliehus og rækkehuse og kommunens side om byggesagsgebyr (tjekket 15/12 2026).",
  "intro": "Skal der solceller på et hus i Beder eller Malling, er det Aarhus Kommune, der er myndighed. Kommunens vejledning lægger ansvaret hos ejeren og minder om, at lokalplaner, tinglyste servitutter, naturbeskyttelse og fredninger kan gælde, også når selve anlægget ikke kræver byggetilladelse. Nedenfor gennemgår vi reglerne emne for emne og slutter med gebyr og BBR.",
  "sections": [
    ("Planer og servitutter først", [
      ("p", "Kommunen anbefaler, at du starter med at finde ud af, om ejendommen er omfattet af en lokalplan, en byplanvedtægt eller tinglyste servitutter. Sådanne bestemmelser kan regulere, hvor solcellerne må sidde, hvilke materialer der må bruges, og hvordan anlægget skal se ud. Vil du fravige dem, skal du have en tilladelse. Planerne kan ses på kommunens planportal, og servitutter på tinglysning.dk.", ["bm_sol"]),
    ]),
    ("Afstand, højde og tagets bæreevne", [
      ("p", "To mål går igen i vejledningen. Det første er afstanden til skel: står bygningen tættere end 2,5 meter på skel, kræver solcellerne byggetilladelse; i sommerhusområder gælder 5,0 meter ved nabo- og stiskel. Det andet er højden: bygningsreglementets højdebestemmelser skal overholdes, og på flade tage bliver et anlæg, der rager mere end 1 meter op over taget, betragtet som en bygningslignende konstruktion med krav om byggetilladelse. Endelig skal taget kunne bære den ekstra vægt, og solcellerne skal fastgøres forsvarligt; er du i tvivl, foreslår kommunen en professionel rådgiver. De samme regler gælder for garager, carporte og udhuse i områder med enfamiliehuse, rækkehuse eller sommerhuse.", ["bm_sol"]),
    ]),
    ("Anlæg på jorden", [
      ("ul", [
        ("<strong>Byzone og sommerhuszone:</strong> solceller på terræn er som udgangspunkt omfattet af krav om byggetilladelse, men anlæg på højst 1,8 meter er undtaget, fordi de ikke vurderes at være bygningslignende.", ["bm_sol"]),
        ("<strong>Afstand:</strong> også anlæg på terræn skal holde 2,5 meter til skel, ellers skal der søges.", ["bm_sol"]),
        ("<strong>Landzone:</strong> her kræves både byggetilladelse og landzonetilladelse. Kommunen giver ofte lov, når anlægget står tæt ved ejendommens bygninger, som tommelfingerregel inden for ca. 20 meter fra stuehuset, men sjældent ude i det åbne land.", ["bm_sol"]),
      ]),
    ]),
    ("Når huset eller området er beskyttet", [
      ("p", "Solceller regnes ikke som reflekterende materialer i Aarhus Kommune. Til gengæld kan en lokalplan kræve, at solenergianlæg indgår som en del af tagfladen; så skal de ved eftermontering ligge parallelt med taget og højst 15 cm over det. Ligger ejendommen i et fredet område, kan fredningsnævnet skulle give dispensation, og beskyttelseslinjer efter naturbeskyttelsesloven ved fx sø, å, skov eller strand kan også udløse et krav om dispensation. For huse, der i kommuneplanen har bevaringsværdi 1-4, kan du ikke forvente tilladelse, og fredede bygninger må som udgangspunkt ikke få solceller; ændringer af dem skal godkendes af Slots- og Kulturstyrelsen.", ["bm_sol"]),
    ]),
    ("Hvad koster det, og hvad skal meldes?", [
      ("p", "Ansøgninger sendes gennem Byg og Miljø. Gebyret afhænger af, hvor sagen hører til: kommer solcellerne på et nyt hus sammen med byggetilladelsen til huset, tager kommunen ikke et selvstændigt gebyr, men ved eksisterende byggeri og ved anlæg på terræn opkræves der et selvstændigt gebyr. Afregningen sker efter tidsforbrug med en timepris på 1.065 kr. pr. 1. januar 2026, og spørger du om en konkret ejendom, opretter kommunen en sag, som også koster gebyr. Til sidst skal solcelleanlæg altid anmeldes til BBR med adresse, areal og samlet effekt i kW.", ["bm_sol", "bm_geb"]),
    ]),
  ],
  "faq": [
    ("Hvad koster en byggesag i Aarhus Kommune?", "Du betaler for den tid, kommunen bruger, til 1.065 kr. i timen pr. 1. januar 2026. For solceller på eksisterende byggeri eller på terræn opkræves et selvstændigt gebyr, men ikke når du søger sammen med byggetilladelsen til et nyt hus.", ["bm_geb", "bm_sol"]),
    ("Må jeg stille solceller op på grunden i Beder-Malling?", "Ja, men i byzone kun uden byggetilladelse, hvis anlægget er højst 1,8 meter højt og står mindst 2,5 meter fra skel. Ligger grunden i landzone, skal du have både byggetilladelse og landzonetilladelse.", ["bm_sol"]),
    ("Hvem behandler byggesager for Beder-Malling?", "Det gør Aarhus Kommune, Byggeri, på Karen Blixens Boulevard 7, 8220 Brabrand. Telefonen 89 40 22 13 er åben hverdage kl. 9.30-11.30, og du kan skrive til byggesag@mtm.aarhus.dk.", ["bm_sol"]),
  ],
}
FV_PAGE["beder-malling"] = {
  "kw": "fjernvarme beder malling / malling varmeværk pris / fjernvarme eller varmepumpe beder-malling",
  "evidence": "Malling Varmeværks prisblad for 2026, tekniske oplysninger og nyhed om prisstigning i 2027, Kredsløbs priser, miljødata for 2025 og oversigt over lokale varmeværker, Forsyningstilsynets prisstatistik pr. 31. august 2026 og Aarhus Kommunes sider om fjernvarme og Energiplan 2026-2046 (tjekket 15/12 2026).",
  "intro": "Beder-Malling har fjernvarme fra to selskaber: Malling Varmeværk i Malling og Kredsløb i Beder. Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 17.297 kr. om året inkl. moms hos Malling Varmeværk og 16.229 kr. hos Kredsløb. I hele Aarhus Kommune har 93 % af de beboede parcel- og rækkehuse fjernvarme; det er kommunetal. Her er priserne, varmen bag og hvornår en varmepumpe giver mening.",
  "status": [
    ("<strong>To selskaber:</strong> Kredsløb nævner Malling Varmeværk a.m.b.a. på Dampmøllevej 1A i 8340 Malling blandt de lokale varmeværker i Aarhus-området. Bor du i Beder, er du kunde hos Kredsløb; bor du i Malling, er du kunde hos Malling Varmeværk.", ["bm_lok"]),
    ("<strong>Malling Varmeværk (aug. 2026):</strong> Forsyningstilsynet opgjorde standardhuset til 17.297 kr. om året og 745 kr. pr. MWh inkl. moms, og en standardlejlighed til 13.612 kr. Standardhuset er 678 kr. (3,8 %) billigere end i august 2025.", ["ft_aug26"]),
    ("<strong>Prisblad 2026 for Malling (inkl. moms):</strong> varmen koster 745,00 kr. pr. MWh, målerabonnementet 562,50 kr. om året og effektbidraget 25,00 kr. pr. m² efter BBR. Tilslutningsbidraget er 15.000,00 kr. for et fritliggende enfamiliehus og 12.500,00 kr. for kæde- og rækkehuse plus 2.500,00 kr. i grundbidrag pr. måler.", ["bm_mal_pris"]),
    ("<strong>Prisstigning i 2027:</strong> Malling Varmeværk skriver, at den samlede pris stiger 6,8 % i 2027 fra 1.1.2027, fordi en reparation på Studstrupværket har fået prisen på køb af fjernvarme til at stige. For et enfamiliehus svarer det til 929 kr. om året.", ["bm_mal_2027"]),
    ("<strong>Kredsløb (Beder):</strong> Kredsløbs prisside angiver priser gældende fra 1. januar til 31. december 2027: forbrugsbidrag 717,50 kr. pr. MWh inkl. moms, effektbidrag 26,00 kr. pr. m² og abonnement 1.150 kr. for den mindste måler. Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset hos Kredsløb til 16.229 kr. om året.", ["bm_kred_pris", "ft_aug26"]),
    ("<strong>Frit valg og planlægning:</strong> Aarhus Kommune skriver, at du i dag frit kan vælge andre opvarmningsformer end fjernvarme. Energiplan 2026-2046 beskriver, hvor og hvordan fjernvarmen skal udbygges i kommunen.", ["bm_fv", "bm_ep"]),
  ],
  "local_take": "Første række i tabellen er Malling Varmeværk, som forsyner Malling. Anden række er Kredsløb, som forsyner Beder, og de øvrige rækker er andre værker i Aarhus Kommune. Kredsløb er 1.068 kr. billigere end Malling Varmeværk for et standardhus, og begge ligger under medianen på 17.758 kr. Malling Varmeværk har dog varslet en stigning på 6,8 % i 2027. Med fjernvarme i langt de fleste huse i kommunen er en varmepumpe mest relevant, hvis dit hus ikke har fjernvarmestik. Opvarmningstallene er kommunetal for Aarhus Kommune.",
  "contact": ("Malling Varmeværk a.m.b.a.", "86 93 00 00 · malling-varmevaerk.dk", "bm_mal_kont"),
  "faq": [
    ("Hvad koster fjernvarme fra Malling Varmeværk?", "Prisbladet for 2026 har 745,00 kr. pr. MWh, 562,50 kr. i målerabonnement om året og 25,00 kr. pr. m² i effektbidrag, alle inkl. moms. Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 17.297 kr. om året. I 2027 stiger den samlede pris 6,8 %.", ["bm_mal_pris", "ft_aug26", "bm_mal_2027"]),
    ("Hvad koster det at blive tilsluttet Malling Varmeværk?", "Tilslutningsbidraget er 15.000,00 kr. inkl. moms for et fritliggende enfamiliehus og 12.500,00 kr. for kæde- og rækkehuse, plus 2.500,00 kr. i grundbidrag pr. måler. Stikledningen koster 875,00 kr. pr. løbende meter inkl. moms.", ["bm_mal_pris"]),
    ("Hvor kommer varmen i Malling fra?", "Ved normal drift leveres varmen fra Studstrupværket og affaldsforbrændingen via transmissionsnettet til værkets to vekslerstationer. Værkets tre oliefyrede kedler er kun i drift ved spids- eller reservelast.", ["bm_mal_tek"]),
  ],
}
SOL_REG["galten"] = {
  "kw": "solceller galten / byggetilladelse solceller galten / solceller skanderborg kommune",
  "evidence": "Skanderborg Kommunes side om solcelleanlæg og kommunens side om byggesagsgebyr (tjekket 15/12 2026).",
  "intro": "Galten ligger i Skanderborg Kommune, og kommunens regler for solceller gælder derfor også her. Kommunen skriver, at du ofte kan etablere solceller uden godkendelse, men at du først bør undersøge lokalplaner, fredning og tagets bæreevne. Her er, hvornår anlægget kræver tilladelse, hvad en sag koster, og hvordan du søger.",
  "sections": [
    ("Før du går i gang", [
      ("ul", [
        ("<strong>Planer og deklarationer:</strong> tjek, om ejendommen er omfattet af en lokalplan, byplanvedtægt eller deklaration med bestemmelser, der strider mod solceller eller solfangere.", ["gal_sol"]),
        ("<strong>Fredning og bevaring:</strong> undersøg, om huset er fredet eller bevaringsværdigt, eller om der gælder særlige fredningsbestemmelser i området.", ["gal_sol"]),
        ("<strong>Refleksioner og bæreevne:</strong> overvej, om refleksioner kan genere naboerne, og om tagkonstruktionen kan klare den øgede belastning og eventuel øget snelast.", ["gal_sol"]),
      ]),
    ]),
    ("Hvornår kræver anlægget ikke byggetilladelse?", [
      ("p", "På enfamiliehuse, dobbelthuse og sommerhuse kan du sætte solcelle- og solfangeranlæg op uden at ansøge, når anlægget følger tagets hældning på tage med hældning, på flade tage højst hæves 1 m over tagfladen, følger lokalplaner, byplanvedtægter og tinglyste deklarationer og overholder bygningsreglementets afstands- og højdebestemmelser samt regler om konstruktion. Kommunen gør opmærksom på, at lokalplaner kan have bestemmelser om forbud mod eller regulering af anlæggets størrelse, udseende eller farve.", ["gal_sol"]),
    ]),
    ("Hvornår kræves tilladelse eller dispensation?", [
      ("p", "Tilladelse eller dispensation kræves, når lokalplan, byplanvedtægt eller deklaration forbyder blanke og reflekterende overflader, har særlige bevaringsbestemmelser eller kræver, at anlægget indbygges i taget. Byggetilladelse kræves også, hvis anlægget er fritstående på terræn og over 1,8 m højt, ikke følger taghældningen, hæves mere end 1 m over flade tage, opsættes på fredede eller bevaringsværdige bygninger eller på en ejendom omfattet af naturbeskyttelseslovens beskyttelseslinjer. På terræn skal solceller som udgangspunkt holdes 2,5 m fra skel.", ["gal_sol"]),
    ]),
    ("Gebyr, ansøgning og BBR", [
      ("p", "Byggesagsgebyret er 767 kr. pr. time, kommunen bruger på sagsbehandling; taksten er godkendt af byrådet 17. december 2025. Kommunen tager også gebyr for telefonsamtaler og mails, men første forhåndsmøde er uden gebyr. Ansøgningen sendes via Byg og Miljø med beskrivelse af anlægget, situationsplan med afstand til skel, facadetegning og produktblad. Kan du sætte anlægget op uden byggetilladelse, skal du selv melde det til BBR med adresse, bygning, størrelse i m² og effekt i kW, fx på ejendom@skanderborg.dk.", ["gal_geb", "gal_sol"]),
    ]),
  ],
  "faq": [
    ("Hvad koster en byggesag i Skanderborg Kommune?", "Gebyret er 767 kr. pr. time sagsbehandling. Gebyret bliver mindre, hvis du sender korrekt materiale, og første forhåndsmøde er gratis. Der er også gebyr på annullerede sager.", ["gal_geb"]),
    ("Skal solceller meldes til BBR i Galten?", "Ja. Sætter du anlægget op uden byggetilladelse, skal du selv meddele det til BBR med adressen, hvilken bygning anlægget sidder på, størrelsen i m² og effekten i kW. Kræver anlægget byggetilladelse, registrerer kommunen det ved færdigmeldingen.", ["gal_sol"]),
    ("Hvem behandler byggesager for Galten?", "Skanderborg Kommunes Byggesag på byggesag@skanderborg.dk eller telefon 87 94 77 03. Kommunen ligger på Skanderborg Fælled 1, 8660 Skanderborg.", ["gal_sol", "gal_geb"]),
  ],
}
FV_PAGE["galten"] = {
  "kw": "fjernvarme galten / galten varmeværk pris / fjernvarme eller varmepumpe galten",
  "evidence": "Skanderborg Kommunes side om varme i boligen og strategisk varmeplan, Galten Varmeværks takstblade for 2026 og 2027, fjernvarmedeklaration 2025, grønne omstillingsplan og side om værket samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 15/12 2026).",
  "intro": "Galten Varmeværk leverer fjernvarme i Galten, og Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 13.613 kr. om året inkl. moms, hvilket er blandt de billigste i landet. Kommunen oplyser dog, at fjernvarmen til Galten syd er stoppet på grund af for få tilmeldinger. I hele Skanderborg Kommune har 68 % af de beboede parcel- og rækkehuse fjernvarme; det er kommunetal. Her er status, priser og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Galten nord og syd:</strong> Skanderborg Kommune skriver, at Galten nord har fået fjernvarme, mens projekterne for Låsby og Galten syd og for Skovby syd og Galten syd er stoppet på grund af for få tilmeldinger.", ["gal_varme"]),
    ("<strong>Pris (aug. 2026):</strong> Forsyningstilsynet opgjorde standardhuset hos Galten Varmeværk til 13.613 kr. om året og 450 kr. pr. MWh inkl. moms, og en standardlejlighed til 11.645 kr. Regnet fra de billigste er værket nr. 45 af 375, og standardhuset er 296 kr. (2,2 %) dyrere end i august 2025.", ["ft_aug26"]),
    ("<strong>Takster 2026 (inkl. moms):</strong> fra 1. juli 2026 er forbrugsbidraget 468,75 kr. pr. MWh, bidraget til produktionsomkostninger 3.900,00 kr. pr. enhed, effektbidraget 4,44 kr. pr. m³ opvarmet rum og målerbidraget 351,25 kr.", ["gal_rev26"]),
    ("<strong>Takster 2027 (inkl. moms):</strong> fra 1. januar til 28. februar 2027 er forbrugsbidraget 515,00 kr. pr. MWh, og fra 1. marts til 31. december 2027 er det 750,00 kr. pr. MWh. De faste bidrag er uændrede.", ["gal_2027a", "gal_2027b"]),
    ("<strong>Tilslutning:</strong> grundtaksten er 41.810,00 kr. inkl. moms pr. måler inkl. 15 m stikledning og indtil 300 m³ opvarmet rum, og investeringsbidraget er 13.340,00 kr.", ["gal_rev26"]),
    ("<strong>Jordvarme:</strong> vil du have jordvarme, skal du søge om tilladelse først, fordi der kan være hensyn til grundvandet. Kommunen opfordrer til at vælge en støjsvag varmepumpe.", ["gal_varme"]),
  ],
  "local_take": "Første række i tabellen er Galten Varmeværk, som forsyner Galten. De andre rækker er andre værker i Skanderborg Kommune. Galten Varmeværk er blandt de billigste værker i landet, så har dit hus fjernvarme, er den svær at slå på pris. Fra 1. marts 2027 stiger forbrugsbidraget dog til 750,00 kr. pr. MWh. Bor du i Galten syd, hvor fjernvarmeprojektet er stoppet, er en luft til vand-varmepumpe det oplagte alternativ. Opvarmningstallene er kommunetal for Skanderborg Kommune.",
  "contact": ("Galten Varmeværk", "86 94 34 66 · galten-varmevaerk.dk", "gal_om"),
  "faq": [
    ("Hvad koster fjernvarme fra Galten Varmeværk?", "Fra 1. juli 2026 er forbrugsbidraget 468,75 kr. pr. MWh inkl. moms, og dertil kommer 3.900,00 kr. pr. enhed til produktionsomkostninger, 4,44 kr. pr. m³ opvarmet rum og 351,25 kr. i målerbidrag. Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 13.613 kr. om året.", ["gal_rev26", "ft_aug26"]),
    ("Stiger fjernvarmeprisen i Galten i 2027?", "Ja, forbrugsbidraget stiger. Det er 515,00 kr. pr. MWh inkl. moms fra 1. januar til 28. februar 2027 og 750,00 kr. pr. MWh fra 1. marts 2027, mens de faste bidrag er uændrede.", ["gal_2027a", "gal_2027b"]),
    ("Hvor kommer varmen i Galten fra?", "Fra træflis og varmepumper; gasfyr tages kun i brug ved fx reparationer. Fjernvarmedeklarationen for 2025 opgør brændselsinputtet til 65 % træflis, 23 % brændselsfrit (omgivelsesenergi) og 12 % el, og andelen af vedvarende energi var 97,2 %.", ["gal_om", "gal_dek"]),
  ],
}

# ---------- 16. dec. 2026: Sæby og Nykøbing Mors ----------
# Forsyningstilsynets CSV (pr. 31. aug. 2026, hentet 16/12 2026): Sæby Varmeværk (9300) forsyner Sæby; Hørby og Voerså har også postnr. 9300 og er andre værker i Frederikshavn Kommune. Nykøbing M Fjernvarmeværk (7900) forsyner midtbyen og den nordlige del af Nykøbing; Morsø Varme (7900) er et lille værk med 147 forbrugere.
FV_PRICES["saeby"] = [("Sæby Varmeværk (aug. 2026)", "9300", "14.032", "520"),
                      ("Skagen Varmeværk (aug. 2026)", "9990", "12.635", "450"),
                      ("Østervrå Varmeværk (aug. 2026)", "9750", "17.476", "637"),
                      ("Frederikshavn Varme (aug. 2026)", "9900", "18.419", "798"),
                      ("Strandby Varmeværk (aug. 2026)", "9970", "18.887", "750"),
                      ("Voerså Kraftvarmeværk (aug. 2026)", "9300", "20.212", "875"),
                      ("Hørby Varmeværk (aug. 2026)", "9300", "21.600", "812"),
                      ("Dybvad Varmeværk (aug. 2026)", "9352", "26.097", "1.100")]
FV_PRICES["nykoebing-mors"] = [("Nykøbing M Fjernvarmeværk (aug. 2026)", "7900", "16.815", "650"),
                              ("Morsø Varme (aug. 2026)", "7900", "21.271", "968")]
SOL_REG["saeby"] = {
  "kw": "solceller sæby / byggetilladelse solceller sæby / solceller frederikshavn kommune sæby",
  "evidence": "Frederikshavn Kommunes side 'Grøn energi' om solcelleanlæg og solfangere og kommunens side om sagsbehandlingstider og byggesagsgebyr (tjekket 16/12 2026).",
  "intro": "Bor du i Sæby og overvejer solceller, er Frederikshavn Kommune den myndighed, der vurderer sagen. Kommunen deler solcelleanlæg op i dem, der kræver byggetilladelse, og dem, hvor en lokalplan eller deklaration kan kræve dispensation. Her er opdelingen, og hvad det koster, hvis du skal søge.",
  "sections": [
    ("Taganlæg på et almindeligt hus", [
      ("p", "Kommunen skriver, at solceller og solfangere på taget som udgangspunkt ikke kræver byggetilladelse, når anlægget overholder højde- og afstandskravene i bygningsreglementet. Som eksempel på anlæg, der ikke gør det, nævner kommunen stativer eller bærebeslag, der vinkler solcellerne op fra tagfladen. Ansvaret for at overholde reglerne og leverandørens forskrifter ligger hos dig som ejer.", ["sae_sol"]),
    ]),
    ("Her skal du søge byggetilladelse", [
      ("ul", [
        ("<strong>Stativer på jorden:</strong> anlæg på stativer på jorden kræver som udgangspunkt byggetilladelse.", ["sae_sol"]),
        ("<strong>Højde og afstand:</strong> anlæg, der ikke overholder bygningsreglementets højde- og afstandskrav.", ["sae_sol"]),
        ("<strong>Andre bygninger:</strong> anlæg på etageboliger, erhvervsbygninger og landbrugets avls- og driftsbygninger med dyrehold.", ["sae_sol"]),
        ("<strong>Bevaring og beskyttelse:</strong> anlæg på bevaringsværdige eller fredede ejendomme og på ejendomme omfattet af bygge- og naturbeskyttelseslinjer.", ["sae_sol"]),
      ]),
      ("p", "Ansøgningen sendes via Byg og Miljø med ansøgningstypen 'Faste konstruktioner, som ikke er en bygning'. Om din ejendom har bevaringsværdi, kan du undersøge på kulturarv.dk.", ["sae_sol"]),
    ]),
    ("Lokalplan, deklaration og naboer", [
      ("p", "Er huset omfattet af en lokalplan, byplanvedtægt eller tinglyst deklaration med bestemmelser om, hvordan solceller må sættes op, eller om tagmaterialer eller refleksioner, kan det kræve dispensation eller byggetilladelse. Kommunen skriver også, at nogle bestemmelser kan gøre det umuligt at sætte solceller op. Her bruges ansøgningstypen 'Planmæssig forespørgsel'. Lokalplaner finder du på Planportalen og servitutter på tinglysning.dk.", ["sae_sol"]),
      ("p", "Anlægget må ikke skærme eller genere naboer eller trafikanter, fx ved spejling eller blænding.", ["sae_sol"]),
    ]),
    ("Gebyr, sagsbehandlingstid og BBR", [
      ("p", "Byggesagsgebyret i Frederikshavn Kommune er 750 kr. pr. time i 2026 og opkræves efter medgået tid. Forhåndsdialog om byggesager er gebyrfri. Kommunen oplyser, at sagsbehandlingstiden på grund af ekstraordinært stort pres er 12 uger fra modtagelse af en fyldestgørende ansøgning, og at den typisk forlænges med 4-5 uger ved dispensationer og høringer. Et anlæg, der ikke kræver tilladelse, skal stadig meldes til BBR med areal og ydelse, når det er sat op.", ["sae_geb", "sae_sol"]),
    ]),
  ],
  "faq": [
    ("Hvad koster en byggesag i Frederikshavn Kommune?", "750 kr. pr. time i 2026 efter medgået tid. Forhåndsdialog, generel vejledning og klagesagsbehandling er gebyrfri.", ["sae_geb"]),
    ("Hvor lang er sagsbehandlingstiden i Frederikshavn Kommune?", "Kommunen oplyser aktuelt 12 uger fra modtagelse af en fyldestgørende ansøgning, og typisk 4-5 uger mere ved komplekse ansøgninger, dispensationer og høringer.", ["sae_geb"]),
    ("Må jeg stille solceller på jorden i Sæby?", "Anlæg på stativer på jorden kræver som udgangspunkt byggetilladelse i Frederikshavn Kommune. Du søger via Byg og Miljø.", ["sae_sol"]),
    ("Hvem behandler byggesager for Sæby?", "Frederikshavn Kommune, Center for Teknik og Miljø, Byg, på telefon 98 45 63 98.", ["sae_sol"]),
  ],
}
FV_PAGE["saeby"] = {
  "kw": "fjernvarme sæby / sæby varmeværk pris / fjernvarme eller varmepumpe sæby",
  "evidence": "Sæby Varmeværks tariffer for 2026, varsel om prisstigning fra 1. januar 2027, historik, fjernvarmedeklaration 2025 og plan for grøn omstilling samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 16/12 2026).",
  "intro": "Sæby Varmeværk leverer fjernvarme i Sæby til en pris, der i 2026 ligger blandt de laveste i landet: Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 14.032 kr. om året inkl. moms. Fra 1. januar 2027 har værket dog varslet en prisstigning på op mod 18 %. I hele Frederikshavn Kommune har 64 % af de beboede parcel- og rækkehuse fjernvarme; det er kommunetal. Her er priserne, varmen bag og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Tarif 2026:</strong> 520,00 kr. pr. MWh, fast afgift 24,00 kr. pr. m² efter BBR og abonnement 1.500,00 kr. om året, alt inkl. moms. Værket opgør et standardhus på 125 m² med 13,4 MWh til 11.468 kr.", ["sae_tarif"]),
    ("<strong>Forsyningstilsynet (aug. 2026):</strong> standardhuset er opgjort til 14.032 kr. om året og 520 kr. pr. MWh inkl. moms, og en standardlejlighed til 11.100 kr. Standardhuset er 1.464 kr. (9,4 %) billigere end i august 2025.", ["ft_aug26"]),
    ("<strong>Varsel for 2027:</strong> den variable varmepris stiger fra 520,00 til 667,00 kr. pr. MWh, arealbidraget fra 24,00 til 24,50 kr. pr. m² og abonnementet fra 1.500,00 til 1.530,00 kr. For et standardhus på 125 m² er det 2.062,00 kr. eller 18,0 % mere om året. Værket begrunder det med stigende priser på el og naturgas og et havari på en gasmotor. Det endelige takstblad for 2027 offentliggøres ved udgangen af december 2026.", ["sae_2027"]),
    ("<strong>Tilslutning:</strong> investeringsbidraget for et fritliggende enfamiliehus er 25.000,00 kr. inkl. moms inkl. op til 15 meter stikledning på egen grund, og 21.250,00 kr. for kæde-, række- og klyngehuse.", ["sae_tilslut"]),
  ],
  "local_take": "Første række i tabellen er Sæby Varmeværk, som forsyner Sæby. De andre rækker er andre værker i Frederikshavn Kommune. Med nr. 54 af 375 værker har Sæby i 2026 en af de lavere fjernvarmepriser, men den varslede stigning i 2027 gør regnestykket mod en varmepumpe mindre entydigt. Har dit hus gas- eller oliefyr uden for fjernvarmenettet, er en varmepumpe det oplagte alternativ. Opvarmningstallene er kommunetal for Frederikshavn Kommune.",
  "contact": ("Sæby Varmeværk A.m.b.a.", "98 46 13 13 · saebyvarmevaerk.dk", "sae_kont"),
  "faq": [
    ("Hvad koster fjernvarme fra Sæby Varmeværk i 2026?", "520,00 kr. pr. MWh inkl. moms, 24,00 kr. pr. m² i fast afgift og 1.500,00 kr. i abonnement om året. Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 14.032 kr. om året.", ["sae_tarif", "ft_aug26"]),
    ("Stiger fjernvarmeprisen i Sæby i 2027?", "Ja. Sæby Varmeværk har varslet, at varmeprisen stiger til 667,00 kr. pr. MWh fra 1. januar 2027, og at et standardhus på 125 m² får en årlig prisstigning på 2.062,00 kr. inkl. moms (18,0 %).", ["sae_2027"]),
    ("Hvor kommer varmen i Sæby fra?", "Fra solvarme, en elkedel, en luft til vand-varmepumpe, gasmotorer og en absorptionsvarmepumpe. Fjernvarmedeklarationen for 2025 opgør 29,3 % elektricitet, 22,5 % brændselsfrit, 17,7 % solenergi, 16,5 % naturgas og 14 % biogas.", ["sae_groen", "sae_dek"]),
  ],
}
SOL_REG["nykoebing-mors"] = {
  "kw": "solceller nykøbing mors / byggetilladelse solceller morsø kommune / solceller mors",
  "evidence": "Morsø Kommunes sider om bolig og tilbygning, dispensation fra byggebestemmelser, BBR og gebyr og servicemål for byggesager samt kommunens takstblad for byggesager 2026 (tjekket 16/12 2026).",
  "intro": "Morsø Kommune har ingen særskilt side om solceller på boliger. Kommunens byggesider beskriver dog, hvad der gælder for byggeri i almindelighed: bygningsreglementet, lokalplaner og deklarationer, hvordan man søger dispensation, og at solcelleanlæg skal stå i BBR. Her er det, kommunen skriver, og hvad en byggesag koster.",
  "sections": [
    ("Bygningsreglement, lokalplan og deklaration", [
      ("p", "Morsø Kommune skriver, at bygningsreglementet indeholder bestemmelser om bl.a. højde, afstand til skel og størrelse, og at der også kan være en lokalplan, byplanvedtægt eller tinglyst deklaration med bestemmelser om bebyggelsens placering, ydre fremtræden og materialevalg. Det er ejerens eget ansvar, at byggeri på egen grund opføres i overensstemmelse med bygningsreglement, kommuneplan og lokalplan.", ["nkm_bolig", "nkm_bbr"]),
    ]),
    ("Dispensation og naboorientering", [
      ("p", "Skal du fravige en lokalplan eller byplan, kan du søge dispensation via Byg og Miljø med en skriftlig begrundelse. Dispensation er altid en individuel vurdering, og der skal oftest foretages naboorientering, hvor naboerne har 14 dage til at vurdere det ansøgte. Har naboer bemærkninger imod det ansøgte, behandles sagen politisk i Udvalget for Teknik og Miljø.", ["nkm_disp", "nkm_bolig"]),
    ]),
    ("BBR", [
      ("p", "Kommunen nævner tekniske anlæg som solcelleanlæg, jordvarmeanlæg og husstandsvindmøller som væsentlige oplysninger i BBR. BBR skal vise de faktiske forhold, og det er ejerens ansvar. Rettelser kan laves på BBR.dk med MitID.", ["nkm_bbr"]),
    ]),
    ("Gebyr og sagsbehandlingstid", [
      ("p", "Byggesager efter BR18 afregnes efter timepris, 650 kr. i 2026, og gebyret opkræves også for dispensationer, afslag og forhåndsdialog. Kommunens mål er at behandle sager inden for 14 dage, når ansøgningen er fyldestgørende, og det ansøgte ikke kræver dispensation. Kommunen oplyser dog, at flere ansøgninger end sædvanligt i en periode kan give længere ventetid.", ["nkm_takst", "nkm_gebyr"]),
    ]),
  ],
  "faq": [
    ("Hvad koster en byggesag i Morsø Kommune?", "650 kr. pr. time i 2026. Gebyret opkræves for tilladelser, dispensationer, afslag og forhåndsdialog.", ["nkm_takst"]),
    ("Hvor lang er sagsbehandlingstiden i Morsø Kommune?", "Kommunens mål er at behandle sager inden for 14 dage, hvis materialet er fyldestgørende, og sagen ikke kræver dispensation, helhedsvurdering eller tilladelser fra andre myndigheder.", ["nkm_gebyr"]),
    ("Skal solceller registreres i BBR i Nykøbing Mors?", "Ja. Morsø Kommune nævner solcelleanlæg blandt de tekniske anlæg, der er væsentlige oplysninger i BBR, og det er ejerens ansvar, at BBR viser de faktiske forhold.", ["nkm_bbr"]),
    ("Hvem behandler byggesager for Nykøbing Mors?", "Morsø Kommune, Plan og Byg, Jernbanevej 7, 7900 Nykøbing Mors, telefon 99 70 70 00 eller byggesag@morsoe.dk.", ["nkm_gebyr"]),
  ],
}
FV_PAGE["nykoebing-mors"] = {
  "kw": "fjernvarme nykøbing mors / nykøbing m fjernvarmeværk pris / fjernvarme eller varmepumpe mors",
  "evidence": "Nykøbing Mors Fjernvarmeværks prisblade for 2026 og 2027, side om værket og orientering om overtagelsen af Morsø Varme, Morsø Varmes orientering om prisloft (2/12 2026), Morsø Kommunes side om varmeforsyning og Økonomiudvalgets sag om revision af den strategiske varmeplan (9/12 2026) samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 16/12 2026).",
  "intro": "Fjernvarme er ikke den dominerende opvarmning på Mors: i Morsø Kommune har 24 % af de beboede parcel- og rækkehuse fjernvarme, mens 28 % har naturgas. Nykøbing Mors Fjernvarmeværk forsyner midtbyen og den nordlige del af Nykøbing og sænker varmeprisen i 2027. Her er status, priser og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Pris 2026:</strong> varmepris 650,00 kr. pr. MWh, fast bidrag 35,00 kr. pr. m² og abonnement 500,00 kr. om året, alt inkl. moms.", ["nkm_p26"]),
    ("<strong>Pris 2027:</strong> varmeprisen falder til 522,50 kr. pr. MWh og det faste bidrag til 33,75 kr. pr. m² inkl. moms, mens abonnementet forbliver 500,00 kr.", ["nkm_p27", "nkm_2027"]),
    ("<strong>Forsyningstilsynet (aug. 2026):</strong> standardhuset er opgjort til 16.815 kr. om året hos Nykøbing M Fjernvarmeværk, 2.262 kr. (11,9 %) mindre end i august 2025, og til 21.271 kr. hos Morsø Varme.", ["ft_aug26"]),
    ("<strong>Overtagelse:</strong> Nykøbing Mors Fjernvarmeværk er i gang med at overtage Morsø Varme, som har stået for udrulning af fjernvarme i de dele af Nykøbing, der har individuel varmeforsyning. Høringsprocessen forventes afsluttet i april 2027.", ["nkm_orient", "nkm_mv_pris"]),
    ("<strong>Varmeplan:</strong> Økonomiudvalget tiltrådte 9. december 2026 revisionen af den strategiske varmeplan, etape 1, hvor Sundby, Solbjerg, Tødsø, Fredsø-Lødderup og Bjergby udtages som fjernvarmeområder, og Vils, Øster Jølby, Erslev og Erslev Industri aflyses. Kommunen kræver projektforslag i 2027 for de naturgasforsynede områder i Nykøbing.", ["nkm_sv"]),
  ],
  "local_take": "Første række i tabellen er Nykøbing M Fjernvarmeværk, som forsyner midtbyen og den nordlige del af Nykøbing. Har du fjernvarme derfra, falder prisen i 2027. Bor du i et af de områder i Nykøbing, der stadig har naturgas, er der endnu ingen tidsplan for fjernvarme, og så er en varmepumpe det oplagte alternativ. Morsø Kommune har regler for både jordvarme og støj fra varmepumper.",
  "contact": ("Nykøbing Mors Fjernvarmeværk A.m.b.a.", "97 72 13 44 · nykoebingmfjernvarme.dk", "nkm_kont"),
  "faq": [
    ("Hvad koster fjernvarme i Nykøbing Mors i 2026 og 2027?", "I 2026 er varmeprisen 650,00 kr. pr. MWh, det faste bidrag 35,00 kr. pr. m² og abonnementet 500,00 kr. inkl. moms. I 2027 er varmeprisen 522,50 kr. pr. MWh og det faste bidrag 33,75 kr. pr. m². Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 16.815 kr. om året.", ["nkm_p26", "nkm_p27", "ft_aug26"]),
    ("Hvad koster det at blive tilsluttet fjernvarme i Nykøbing Mors?", "Investeringsbidraget er 125,00 kr. pr. m² bolig- og erhvervsareal, og stikledningsbidraget er 1.250,00 kr. pr. meter med mindst 4 meter, inkl. moms.", ["nkm_p26"]),
    ("Hvor kommer varmen i Nykøbing Mors fra?", "Ifølge værket kommer 24 % af varmen fra naturgasdrevne motorer, 27 % fra en elkedel og op til 15 % fra solvarmeanlægget på Færøvej i gode solår. Resten kommer fra et 9 MW halmværk.", ["nkm_om"]),
    ("Må jeg etablere jordvarme på Mors?", "Etablering eller ændring af jordvarmeanlæg kræver tilladelse efter miljøbeskyttelseslovens § 19, men et terrænnært anlæg kan i nogle tilfælde nøjes med en anmeldelse. Har du ikke hørt fra kommunen 4 uger efter anmeldelsen, har du automatisk fået accept.", ["nkm_jord"]),
  ],
}

# ---------- 17. dec. 2026: Nivå og Aars ----------
# Forsyningstilsynets CSV (pr. 31. aug. 2026, hentet 17/12 2026): I/S Norfors - Norfors Fjernvarme (2970) forsyner bl.a. Nivå. Aars Fjernvarme Amba (9600) forsyner Aars, Hornum, Suldrup og Haverslev. Øvrige rækker er andre værker i Vesthimmerlands Kommune.
FV_PRICES["nivaa"] = [("I/S Norfors - Norfors Fjernvarme (aug. 2026)", "2970", "25.084", "937")]
FV_PRICES["aars"] = [("Aars Fjernvarme Amba (aug. 2026)", "9600", "14.686", "612"),
                     ("Aalestrup-Nørager Energi (aug. 2026)", "9620", "12.049", "477"),
                     ("Farsø Varmeværk (aug. 2026)", "9640", "13.112", "500"),
                     ("Hvalpsund Kraftvarmeværk (aug. 2026)", "9640", "18.133", "587"),
                     ("Gedsted Varmeværk (aug. 2026)", "9631", "18.177", "812"),
                     ("Løgstør Fjernvarmeværk (aug. 2026)", "9670", "19.529", "803")]
SOL_REG["nivaa"] = {
  "kw": "solceller nivå / byggetilladelse solceller nivå / solceller fredensborg kommune nivå",
  "evidence": "Fredensborg Kommunes side om solceller (egnethed, dispensation, bevaringsværdige og fredede bygninger, landzone og BBR) og kommunens gebyrinstruks for byggesager (tjekket 17/12 2026).",
  "intro": "I Nivå er det Fredensborg Kommune, der står for byggesagerne. Kommunen prioriterer klimaindsatsen og vil understøtte solceller til grøn strøm, og den skriver, at det i mange tilfælde er relativt enkelt at etablere et anlæg. Alligevel er der forhold, du skal undersøge først. Her gennemgår vi dem, og hvad en eventuel sag koster.",
  "sections": [
    ("Er huset egnet?", [
      ("p", "Du kan overveje solceller, hvis huset har egnede tagflader, herunder egnet tagmateriale, der ikke vender mod nord og ikke ligger i for meget skygge. Taget skal også være stort nok til den ønskede elproduktion. Kommunen anbefaler desuden, at anlægget projekteres, så det matcher bygningens elforbrug, og nævner, at et batterianlæg kan lagre strømmen, til den skal bruges.", ["niv_sol"]),
    ]),
    ("Tilladelse eller ej", [
      ("p", "Etablering af et solcelleanlæg på dit private tag kræver som udgangspunkt ikke en byggetilladelse. Bor du i et område med en lokalplan, som ikke godkender solceller, kan der være brug for at søge om dispensation, mens det ikke er relevant, hvis du bor i et område uden lokalplan. Kommunen går gerne i dialog med grundejerforeninger i områder, hvor der opleves barrierer for opsætning af solceller. Uanset lokalplan skal anlægget overholde bygningsreglementets krav om afstande til skel (BR18 § 179).", ["niv_sol"]),
    ]),
    ("Dispensation og udseende", [
      ("p", "Det kan være nødvendigt at søge dispensation, hvis ejendommen ligger i en bevarende lokalplan, hvor bevaring indgår i formålsbestemmelsen, hvis den er omfattet af bestemmelser om tagmaterialer eller anlæg til vedvarende energi, eller hvis den ligger inden for naturbeskyttelseslovens beskyttelseslinjer ved sø, å, skov eller strand. Ved dispensationer lægges der vægt på den arkitektoniske helhed, og at solcellerne ikke er til gene for naboer. Ansøgningen sendes via Byg og Miljø som 'Planmæssig forespørgsel'.", ["niv_sol"]),
      ("p", "På bevaringsværdige bygninger (SAVE 1-4) gives der som udgangspunkt ikke tilladelse til solceller. Er huset fredet, er det Slots- og Kulturstyrelsen og ikke kommunen, der kan give tilladelse.", ["niv_sol"]),
    ]),
    ("Prisen på sagsbehandlingen", [
      ("p", "Siden 23. juni 2026 har Fredensborg Kommune opkrævet byggesagsgebyr efter den tid, sagen faktisk tager, opgjort pr. færdiggjort kvarter. Timesatsen er 768,00 kr. for ansøgninger i 2026 og 791,00 kr. i 2027. Regningen kommer i to rater. Du betaler ikke for klagesager, for sager der ender med helt afslag, eller for behandling efter planloven, fx en lokalplandispensation.", ["niv_geb"]),
    ]),
    ("Efter montering", [
      ("p", "Når anlægget er sat op, skal det registreres i BBR. Kommunen beder dig skrive til byggesager@fredensborg.dk med størrelsen i kvadratmeter, effekten i kW og året, hvor anlægget blev sat op. Ligger huset i landzone, og skal solcellerne stå på terræn eller på en driftsbygning, kræves først landzonetilladelse og derefter byggetilladelse.", ["niv_sol"]),
    ]),
  ],
  "faq": [
    ("Hvad koster det at få behandlet en byggesag i Fredensborg Kommune?", "Gebyret afhænger af tidsforbruget: 768,00 kr. pr. time for ansøgninger i 2026 og 791,00 kr. i 2027, opgjort pr. færdiggjort kvarter. En dispensation fra en lokalplan behandles efter planloven og er ikke gebyrpålagt.", ["niv_geb"]),
    ("Kan jeg få solceller på et hus i Nivå, der er registreret som bevaringsværdigt?", "Som udgangspunkt ikke på taget. Kommunen giver som udgangspunkt ikke tilladelse til solceller på bevaringsværdige bygninger i kategorierne SAVE 1-4.", ["niv_sol"]),
    ("Hvordan får jeg mine solceller registreret i BBR?", "Skriv til Fredensborg Kommune på byggesager@fredensborg.dk og oplys anlæggets størrelse i m², effekten i kW og årstallet for opsætningen.", ["niv_sol"]),
    ("Hvem behandler byggesager for Nivå?", "Afdeling Byg i Fredensborg Kommune, Egevangen 3 B, 2980 Kokkedal, på byggesager@fredensborg.dk eller kommunens hovednummer 72 56 50 00.", ["niv_sol"]),
  ],
}
FV_PAGE["nivaa"] = {
  "kw": "fjernvarme nivå / norfors nivå / fjernvarme eller varmepumpe nivå",
  "evidence": "Norfors' artikel om fjernvarme i Nivå Bymidte (2/2 2026), Fredensborg Kommunes side om Nivå bymidte og kommunens sider om fjernvarme og varmepumper, TjekFredensborg 1/6 2026, Fredensborg Dagblad 10/12 2026, Norfors' takstblade for 2026 og 2027 og tilslutningstakstblad for 2027 samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 17/12 2026).",
  "intro": "Fjernvarmen i Nivå er i bevægelse ved stationen: Norfors har lagt nye rør til den nye bymidte, og den første sektion blev taget i brug 26. januar 2026. Rørene er udlagt til lavtemperaturdrift med 60 grader. Ser man på hele Fredensborg Kommune, har godt en tredjedel af de beboede parcel- og rækkehuse fjernvarme (35,7 %), mens 38,6 % fyrer med naturgas – det er kommunetal. Nedenfor er status, priser og en sammenligning med varmepumpe.",
  "status": [
    ("<strong>Lavtemperatur i bymidten:</strong> i sammenhæng med udviklingen af den stationsnære bydel 'Nivå Ny Bymidte' etableres fjernvarme som varmeforsyning til bydelen. Hele det nye system udlægges til i fremtiden at kunne driftes med 60 grader, lavere end de fremløbstemperaturer, der i dag kan være op mod 100 grader.", ["niv_nfby"]),
    ("<strong>Nivå Varmecentral:</strong> for at kunne sænke temperaturen i fjernvarmerørene i Nivå Bymidte og andre dele af Nivå har Norfors lavet tilføjelser i Nivå Varmecentral, så temperaturen bedre kan styres hen over året.", ["niv_nfby"]),
    ("<strong>Tidsplan for ledningerne:</strong> Fredensborg Kommune skriver, at sidste etape af arbejdet med vand-, kloak- og fjernvarmeledninger i Nivå Bymidte forventes afsluttet i april 2027, og at i alt 113 lejligheder forventes taget i brug i bymidten inden udgangen af 2026.", ["niv_bymidte"]),
    ("<strong>Ingen udvidelse andre steder:</strong> TjekFredensborg skrev 1. juni 2026, at Nivå i den nye bymidte var det eneste bysamfund, der fik udvidet fjernvarmekapaciteten, og at projekterne i Humlebæk og Kokkedal afventer yderligere produktionskapacitet hos Norfors.", ["niv_tjek"]),
    ("<strong>Produktionen fremover:</strong> varmen til kunderne i Nivå kommer i dag fra HØK, skrev Fredensborg Dagblad 10. december 2026. Fordi affaldsforbrændingen på Usserødværket ikke kan fortsætte, skal der findes en ny produktionsform, og en analyse af løsningerne ventes færdig i begyndelsen af 2028.", ["niv_fd"]),
    ("<strong>Frit valg:</strong> når Norfors udruller fjernvarme i nye områder i kommunen, kan du frit vælge, om du vil tilsluttes eller ej, fordi der ikke længere kan pålægges ny tilslutningspligt. Tjek dog lokalplanen, for enkelte områder kan have tilslutningspligt.", ["niv_fv"]),
  ],
  "local_take": "Prisen hos Norfors er høj: 25.084 kr. om året for et standardhus inkl. moms ifølge Forsyningstilsynet, hvilket placerer værket som nr. 362 af 375, når man starter med det billigste. Næste år stiger energiafgiften til 993,84 kr. pr. MWh. For et gashus i Nivå uden for fjernvarmenettet er det derfor oplagt at sammenligne med en varmepumpe. Husk, at udedelen skal stå mindst 2,5 meter fra skel og højst må give 35 dB i skel om natten. Opvarmningstallene på siden er kommunetal for Fredensborg Kommune.",
  "contact": ("Norfors", "45 16 05 00 · norfors@norfors.dk", "niv_nf"),
  "faq": [
    ("Hvad betaler man pr. MWh hos Norfors?", "I 2026 er den variable energiafgift 937,58 kr. pr. MWh inkl. moms, og dertil kommer en fast målerafgift på 1.269,35 kr. om året og en arealafgift på 52,66 kr. pr. m² op til 800 m². I 2027 bliver de tre beløb 993,84 kr., 1.345,51 kr. og 55,81 kr.", ["niv_takst26", "niv_takst27"]),
    ("Hvad koster en ny tilslutning til Norfors i 2027?", "Tilslutningsafgiften består af en grundafgift på 1.345,51 kr. inkl. moms plus 55,81 kr. pr. m² op til 800 m². For stikledningen betaler du de aktuelle omkostninger.", ["niv_tils27"]),
    ("Får flere kvarterer i Nivå fjernvarme?", "Det er uvist. I juni 2026 blev fjernvarmen kun udvidet i Nivå Bymidte, og det var uvist, hvornår Norfors kan udbygge nettet yderligere. Norfors kan svare på, hvad der gælder for din adresse.", ["niv_tjek", "niv_nf"]),
  ],
}
SOL_REG["aars"] = {
  "kw": "solceller aars / byggetilladelse solceller aars / solceller vesthimmerlands kommune",
  "evidence": "Vesthimmerlands Kommunes sider 'Søg om byggetilladelse – for private' (kontakt til Team Byg, hvornår der skal søges, BBR og gebyr), 'Lokalplaner' og 'Boligstatus og boligændringer' (tjekket 17/12 2026).",
  "intro": "Vesthimmerlands Kommune har hovedsæde i Aars, men har ingen særskilt side om solceller på private boliger. Kommunens byggesider fortæller dog, hvornår der skal søges byggetilladelse, hvad lokalplaner kan regulere, at ændringer skal i BBR, og hvad sagsbehandlingen koster. Her er det, kommunen skriver.",
  "sections": [
    ("Hvornår skal der søges byggetilladelse?", [
      ("p", "Kommunen skriver, at du skal søge byggetilladelse, inden du opfører en ny bygning, bygger til eller om, helt eller delvist nedriver en bygning eller ændrer en bygnings anvendelse. Har du flere byggeprojekter på én gang, skal du søge for hvert projekt. Selvom et byggeri ikke kræver tilladelse, skal du stadig indberette eventuelle ændringer til BBR.", ["aars_byg"]),
    ]),
    ("Lokalplanen for dit område", [
      ("p", "En lokalplan er ifølge kommunen sigende for, hvad du må i området, og den kan indeholde bestemmelser om bl.a. anvendelse, bebyggelse, omfang, placering og arkitektur. Aktuelle lokalplaner kan ses i kommunens lokalplanportal, og har du brug for hjælp, kan du kontakte Teknik og Miljø på plan@vesthimmerland.dk.", ["aars_lp"]),
    ]),
    ("Forhåndsdialog med Team Byg", [
      ("p", "Inden du sender en ansøgning, kan du booke et møde med en byggesagsbehandler, telefonisk eller fysisk i Farsø. Formålet er at afklare spørgsmål om fx en lokalplan, bygningsreglementet eller byggeretten. Kommunen anbefaler at booke 1 til 2 uger før. Telefonvagten for Team Byg er åben tirsdage kl. 12.30-15.00 og torsdage kl. 12.30-17.00.", ["aars_byg"]),
    ]),
    ("Gebyr for byggesager i 2026", [
      ("p", "Kommunen opkræver i nogle tilfælde gebyr for den tid, den har brugt på byggesagen, så en grundig ansøgning med relevant dokumentation kræver mindre tid. Der opkræves bl.a. gebyr for tilladelser og afslag, dispensationer fra bygningsreglementet og påbud, men ikke for sagsbehandling efter anden lovgivning, fx dispensationer fra lokalplaner og generel vejledning. Timeprisen er 708,50 kr. i 2026 uanset sagstype, og forhåndsdialog på maks. 1 time er gratis. Gebyret opkræves i 2 rater.", ["aars_byg"]),
    ]),
  ],
  "faq": [
    ("Hvad koster en byggesag i Vesthimmerlands Kommune?", "Timeprisen er 708,50 kr. i 2026 uanset sagstype. Forhåndsdialog på maks. 1 time er gratis, og dispensationer fra lokalplaner og generel vejledning er ikke gebyrpålagt.", ["aars_byg"]),
    ("Skal ændringer på huset meldes til BBR i Aars?", "Ja. Vesthimmerlands Kommune skriver, at du stadig skal indberette eventuelle ændringer til BBR, selvom et byggeri ikke kræver tilladelse.", ["aars_byg"]),
    ("Hvem behandler byggesager for Aars?", "Vesthimmerlands Kommune, Team Byg, på telefonvagten 99 66 82 27 tirsdage kl. 12.30-15.00 og torsdage kl. 12.30-17.00 eller på byggesag@vesthimmerland.dk.", ["aars_byg"]),
  ],
}
FV_PAGE["aars"] = {
  "kw": "fjernvarme aars / aars fjernvarme pris / fjernvarme eller varmepumpe aars",
  "evidence": "Aars Fjernvarmes tarifblad 2026, nyhed om uændret pris i 2027, fjernvarmedeklaration 2026 og grøn omstillingsplan (21/1 2026), Vesthimmerlands Kommunes Varmeplan 2022, Vesthimmerlands Dagblad 7/11 og 20/11 2026, Dansk Fjernvarme 24/1 2025 samt Forsyningstilsynets prisstatistik pr. 31. august 2026 (tjekket 17/12 2026).",
  "intro": "Aars Fjernvarme leverer fjernvarme i Aars og har meddelt, at varmeprisen er uændret i 2027. Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 14.686 kr. om året inkl. moms, under medianen på 17.758 kr. I Vesthimmerlands Kommune har 61,4 % af de beboede parcel- og rækkehuse fjernvarme. Her er priserne, varmen bag og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Tarif 2026:</strong> forbrugsbidrag 612,50 kr. pr. MWh, abonnement 1.000,00 kr. om året for hovedmålere op til 1,5 m³ og effektbidrag 20,00 kr. pr. m² for øvrige bygninger, alt inkl. moms. Den vægtede årlige returtemperatur må ikke overstige 35 °C; ellers tillægges varmeforbruget efter motivationstariffen.", ["aars_tarif"]),
    ("<strong>Uændret pris i 2027:</strong> værket meddeler, at prisen for varme i indeværende år også holder i 2027, hovedsagelig på grund af en stabil produktion af affaldsvarme og et godt salg af strøm fra værkets turbine. Det gælder de 6.100 forbrugere i Aars, Hornum, Haverslev og Suldrup.", ["aars_2027"]),
    ("<strong>Forsyningstilsynet (aug. 2026):</strong> standardhuset er opgjort til 14.686 kr. om året og 612 kr. pr. MWh inkl. moms, 1.520 kr. (11,5 %) mere end i august 2025.", ["ft_aug26"]),
    ("<strong>Tilslutning:</strong> investeringsbidraget er 93,75 kr. pr. m² for de første 0-300 m² inkl. moms. Stikledningen ved enfamiliehuse koster 1.125,00 kr. pr. kanalmeter i ubefæstet areal og 1.875,00 kr. i befæstet areal inkl. moms.", ["aars_tarif"]),
    ("<strong>Kapacitet i den vestlige del af Aars:</strong> varmebehovet i den vestlige del af Aars er steget markant de seneste 5 år, og i vinteren kunne fjernvarmen ikke følge med. Aars Fjernvarme vil derfor bygge en varmepumpe på 3 MW og en varmetank på 3 millioner liter på Industrivej. Økonomiudvalget anbefalede 20. november 2026 byrådet at godkende projektet, og byrådet havde sidste ord 26. november.", ["aars_vp38", "aars_vp_tmk"]),
  ],
  "local_take": "Første række i tabellen er Aars Fjernvarme, som forsyner Aars, Hornum, Suldrup og Haverslev. De andre rækker er andre værker i Vesthimmerlands Kommune. Med nr. 71 af 375 værker og en uændret pris i 2027 er fjernvarmen i Aars blandt de billigere, hvis dit hus allerede ligger i nettet. Har dit hus gas- eller oliefyr uden for fjernvarmenettet, er en varmepumpe det oplagte alternativ. Vil du etablere jordvarme, skal du søge kommunen om tilladelse.",
  "contact": ("Aars Fjernvarme a.m.b.a.", "99 98 80 70 · aarsfjv.dk", "aars_kont"),
  "faq": [
    ("Hvad koster fjernvarme fra Aars Fjernvarme i 2026?", "612,50 kr. pr. MWh inkl. moms, 20,00 kr. pr. m² i effektbidrag og 1.000,00 kr. i abonnement om året for hovedmålere op til 1,5 m³. Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 14.686 kr. om året.", ["aars_tarif", "ft_aug26"]),
    ("Stiger fjernvarmeprisen i Aars i 2027?", "Nej, ifølge værket. Aars Fjernvarme har meddelt, at prisen for varme i 2026 også holder i 2027.", ["aars_2027"]),
    ("Hvor kommer varmen i Aars fra?", "Fjernvarmedeklarationen for 2026 (data fra 2025) opgør brændselsfordelingen til 65,7 % affald, 14,9 % brændselsfrit, 7,1 % elektricitet, 5,6 % træpiller, 4,7 % træ- og biomasseaffald, 1,2 % naturgas, 0,8 % biogas og 0,1 % olie. Andelen af vedvarende energi var 59,44 %.", ["aars_dek"]),
    ("Skal jeg søge tilladelse til jordvarme i Vesthimmerlands Kommune?", "Ja. Kommunen skriver, at du skal søge om tilladelse ved kommunen, hvis du vil etablere et jordvarmeanlæg i din bolig, og at anlægget skal færdigmeldes med et kort over placeringen og en tæthedsprøvning.", ["aars_jord"]),
  ],
}

# ---------- 18. dec. 2026: Løgten og Hundested ----------
# Forsyningstilsynets CSV (pr. 31. aug. 2026, hentet 18/12 2026): LØGTEN-SKØDSTRUP FJERNVARMEVÆRK A M B A (8541) forsyner Løgten og Skødstrup; Kredsløb, Lystrup, Tranbjerg og Malling er andre værker i Aarhus Kommune. Hundested Varmeværk ApS (3390) forsyner Hundested; Halsnæs Varme A/S (3300) er det andet værk i Halsnæs Kommune.
FV_PRICES["loegten"] = [("Løgten-Skødstrup Fjernvarmeværk (aug. 2026)", "8541", "17.097", "787"),
                        ("Kredsløb Fjernvarme (aug. 2026)", "8220", "16.229", "667"),
                        ("Lystrup Fjernvarme (aug. 2026)", "8520", "18.751", "825"),
                        ("Tranbjerg Varmeværk (aug. 2026)", "8310", "19.549", "921"),
                        ("Malling Varmeværk (aug. 2026)", "8340", "17.297", "745")]
FV_PRICES["hundested"] = [("Hundested Varmeværk (aug. 2026)", "3390", "22.986", "1.000"),
                          ("Halsnæs Varme (aug. 2026)", "3300", "18.949", "825")]
SOL_REG["loegten"] = {
  "kw": "solceller løgten / byggetilladelse solceller løgten / solceller aarhus kommune løgten",
  "evidence": "Aarhus Kommunes vejledning om solceller på grunde med énfamiliehus og rækkehuse og kommunens side om byggesagsgebyr (tjekket 18/12 2026).",
  "intro": "Vil du sætte solceller op i Løgten, skal du spørge Aarhus Kommune, hvis der overhovedet skal søges. Kommunen lægger ansvaret for at overholde reglerne hos dig som ejer. Selv et anlæg, der ikke kræver byggetilladelse, kan være begrænset af en lokalplan, en byplanvedtægt, en tinglyst servitut, naturbeskyttelsesloven eller en fredning. Her er svarene på de spørgsmål, husejere oftest står med.",
  "sections": [
    ("Hvilke planer gælder for min adresse i Løgten?", [
      ("p", "Start med at finde ud af, om der er en lokalplan eller byplanvedtægt for området, og om der er tinglyst servitutter på grunden. Sådanne bestemmelser kan fx stille krav til, hvor solcellerne må sidde, hvilket materiale der må bruges, eller hvordan de skal se ud. Vil du gå imod dem, skal du først have en tilladelse. Lokalplaner og byplanvedtægter kan du slå op på kommunens planportal, og servitutter finder du på tinglysning.dk.", ["lg_sol"]),
    ]),
    ("Hvornår skal jeg søge byggetilladelse til solceller på taget?", [
      ("ul", [
        ("<strong>Når huset står tæt på skel:</strong> bygningsreglementets § 179 betyder, at solceller ikke må sidde på en bygning, der er tættere end 2,5 meter på skel. Skal de alligevel sidde tættere, skal du søge om byggetilladelse.", ["lg_sol"]),
        ("<strong>Når anlægget er højt:</strong> anlægget skal holde sig inden for de højder, bygningsreglementet tillader (§ 176, 177 og 178 for huse).", ["lg_sol"]),
        ("<strong>Når taget er fladt:</strong> rager solcellerne mere end 1 meter op over det eksisterende flade tag, bliver anlægget betragtet som en bygningslignende konstruktion, og så kræves byggetilladelse.", ["lg_sol"]),
        ("<strong>Når taget ikke kan bære:</strong> det er ikke et spørgsmål om tilladelse, men om sikkerhed. Taget skal kunne bære vægten, og solcellerne skal fastgøres forsvarligt. Er du i tvivl, anbefaler kommunen, at du får en professionel rådgiver til at vurdere det.", ["lg_sol"]),
        ("<strong>Garage, carport og udhus:</strong> her gælder de samme krav om skel og højde. Det gælder også hønsehuse, drivhuse og overdækkede terrasser i områder med enfamiliehuse, rækkehuse eller sommerhuse.", ["lg_sol"]),
      ]),
    ]),
    ("Kan solcellerne stå på jorden i stedet?", [
      ("p", "Et solcelleanlæg på terræn er en selvstændig konstruktion og kræver som udgangspunkt byggetilladelse efter byggeloven. Undtagelsen er anlæg i byzone og sommerhuszone, der er højst 1,8 meter høje, fordi de ikke regnes som bygningslignende. Afstanden på 2,5 meter til skel gælder også her. Uden for byen, i landzone, skal du have både byggetilladelse og landzonetilladelse. Aarhus Kommune giver ofte lov, hvis anlægget står tæt ved husene på ejendommen, typisk inden for ca. 20 meter fra stuehuset, men sjældent, hvis det skal stå ude i det åbne land.", ["lg_sol"]),
    ]),
    ("Hvad hvis huset er bevaringsværdigt eller ligger i et fredet område?", [
      ("p", "Er huset registreret med bevaringsværdi 1-4 i kommuneplanen, kan du ikke regne med at få lov til solceller; du kan se bevaringsværdien på kulturarv.dk/fbb. På fredede bygninger må der som udgangspunkt ikke sættes solceller op, og ændringer skal godkendes af Slots- og Kulturstyrelsen. Ligger grunden i et fredet område, kan fredningsnævnet skulle give dispensation, og det samme kan gælde inden for naturbeskyttelseslovens beskyttelseslinjer ved sø, å, skov eller strand. Kræver lokalplanen, at solenergianlæg skal være en del af tagfladen, skal solceller på et eksisterende hus lægges parallelt med taget og højst 15 cm over det; ved nybyggeri skal de integreres i selve tagdækningen. Solceller bliver i Aarhus Kommune ikke betragtet som reflekterende materialer.", ["lg_sol"]),
    ]),
    ("Hvad koster det, og hvad skal jeg huske bagefter?", [
      ("p", "Ansøgningen sendes gennem selvbetjeningen Byg og Miljø, som guider dig gennem trinnene. Gebyret afhænger af sagen: sætter du solceller på et nyt hus og søger samtidig med byggetilladelsen til huset, betaler du ikke et særskilt gebyr for solcellerne. Til gengæld koster det et særskilt gebyr, hvis solcellerne skal på et eksisterende hus eller stå på jorden. Byggesager afregnes efter den tid, kommunen bruger, og en time koster 1.065 kr. pr. 1. januar 2026. Når anlægget er sat op, skal det altid anmeldes til BBR med adresse, areal og samlet effekt i kW; det gælder også solfangere, der varmer vand.", ["lg_sol", "lg_geb"]),
    ]),
  ],
  "faq": [
    ("Skal jeg betale gebyr for at spørge Aarhus Kommune om solceller på min grund i Løgten?", "Hvis kommunen opretter en sag, fordi du spørger om en konkret ejendom, koster det også gebyr. Selve byggesagerne afregnes efter tidsforbrug til 1.065 kr. i timen pr. 1. januar 2026.", ["lg_geb"]),
    ("Hvor tæt på skel må mit hus i Løgten stå, hvis jeg vil have solceller uden at søge?", "Mindst 2,5 meter fra skel. Står bygningen tættere, skal du søge om byggetilladelse til solcellerne.", ["lg_sol"]),
    ("Kan jeg få et møde med en sagsbehandler om solceller i Løgten?", "Kun efter aftale. Aarhus Kommune, Byggeri, skriver, at det ikke er muligt at få et møde med en sagsbehandler uden forudgående aftale. Byggeri ligger på Karen Blixens Boulevard 7, 8220 Brabrand, og kan kontaktes på 89 40 22 13 mandag-fredag kl. 9.30-11.30 eller på byggesag@mtm.aarhus.dk.", ["lg_sol"]),
  ],
}
FV_PAGE["loegten"] = {
  "kw": "fjernvarme løgten / løgten skødstrup fjernvarme pris / fjernvarme eller varmepumpe løgten",
  "evidence": "Forsyningstilsynets prisstatistik pr. 31. august 2026, Kredsløbs oversigt over lokale varmeværker og miljødata for 2025, Aarhus Kommunes sider om fjernvarme og Energiplan 2026-2046 samt 8541.dk 21/11 2025, 4/6 2026 og 4/10 2026 (tjekket 18/12 2026). Løgten-Skødstrup Fjernvarmes egen hjemmeside med takstblad 2026 kunne ikke hentes 18/12 2026.",
  "intro": "Løgten-Skødstrup Fjernvarme leverer fjernvarme i Løgten og Skødstrup. Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 17.097 kr. om året inkl. moms, lidt under medianen på 17.758 kr. I hele Aarhus Kommune har 92,9 % af de beboede parcel- og rækkehuse fjernvarme; det er kommunetal. Her er prisen, planerne for fremtidens varme ved Skødstrup og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Forsyningstilsynet (aug. 2026):</strong> standardhuset hos Løgten-Skødstrup Fjernvarmeværk er opgjort til 17.097 kr. om året og 787 kr. pr. MWh inkl. moms, og en lejlighed til 13.831 kr. Standardhuset er 407 kr. (2,3 %) billigere end i august 2025, men 3.842 kr. (29,0 %) dyrere end i august 2023. Regnet fra de billigste er værket nr. 170 af 375.", ["ft_aug26"]),
    ("<strong>Lokalt værk:</strong> Kredsløb opfører Løgten Skødstrup Varmeværk a.m.b.a., Bakketoften 7, 8541 Skødstrup, blandt de lokale varmeværker i Aarhus Kommune og omegn og skriver, at det samarbejder med dem alle om at levere fjernvarme.", ["lg_kred_lok"]),
    ("<strong>Frit valg af opvarmning:</strong> Aarhus Kommune skriver, at det tidligere var lovpligtigt at være tilsluttet fjernvarmen, når der var udlagt fjernvarme i boligområdet, men at du i dag frit kan vælge andre opvarmningsformer.", ["lg_fv"]),
    ("<strong>Energiplan 2026-2046:</strong> Aarhus Kommunes energiplan beskriver, hvor og hvordan fjernvarmen skal udbygges i kommunen frem mod 2046, og suppleres af Kredsløbs plan Fremtidens Fjernvarme om, hvordan fjernvarmen skal produceres.", ["lg_ep"]),
    ("<strong>Nyt varmepumpeanlæg ved Skødstrup:</strong> Kredsløb planlægger et luft til vand-varmepumpeanlæg på 60 MW syd for motorvejen over for Skødstrup Søndersø, som skal erstatte fjernvarmen fra Studstrupværket, når aftalen udløber i 2030. Anlægget skal kun køre i vinterhalvåret.", ["lg_vp25", "lg_nok"]),
    ("<strong>Tidsplan for anlægget:</strong> lokalplanen kan ifølge 8541.dk ventes godkendt i foråret 2027, og planen er, at byggeriet begynder i 2027, så anlægget kan stå klar til drift i 2030. Kredsløb har købt et areal på 11 hektar op ad motorvejen, og to akkumuleringstanke på hver 35 meters højde indgår i planerne.", ["lg_vp25", "lg_stort", "lg_nok"]),
  ],
  "local_take": "Første række i tabellen er Løgten-Skødstrup Fjernvarmeværk, og de andre rækker er andre værker i Aarhus Kommune. Med 17.097 kr. om året for et standardhus og en pris, der faldt 2,3 % fra august 2025 til august 2026, er fjernvarmen i Løgten tæt på midten af prisstatistikken. Har huset allerede fjernvarme, er det sjældent oplagt at skifte til en varmepumpe; varmepumpen er mest relevant, hvis huset ikke har fjernvarmestik. Opvarmningstallene er kommunetal for Aarhus Kommune.",
  "contact": ("Løgten-Skødstrup Fjernvarme", "70 10 85 41 · loegtenvarme.dk", "lg_kred_lok"),
  "faq": [
    ("Hvad koster fjernvarme i Løgten?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset hos Løgten-Skødstrup Fjernvarmeværk til 17.097 kr. om året og 787 kr. pr. MWh inkl. moms. Det er 661 kr. under medianen på 17.758 kr.", ["ft_aug26"]),
    ("Hvad sker der med fjernvarmen ved Løgten og Skødstrup frem mod 2030?", "Kredsløb planlægger et luft til vand-varmepumpeanlæg på 60 MW ved Skødstrup, som skal erstatte varmen fra Studstrupværket, når aftalen udløber i 2030. Lokalplanen ventes ifølge 8541.dk godkendt i foråret 2027.", ["lg_vp25", "lg_nok"]),
    ("Skal jeg være tilsluttet fjernvarme i Løgten?", "Nej, ikke efter Aarhus Kommunes oplysninger: det har tidligere været lovpligtigt at være tilsluttet, når der var udlagt fjernvarme i boligområdet, men i dag kan du frit vælge andre opvarmningsformer.", ["lg_fv"]),
  ],
}
SOL_REG["hundested"] = {
  "kw": "solceller hundested / byggetilladelse solceller hundested / solceller halsnæs kommune hundested",
  "evidence": "Halsnæs Kommunes sider Skal du bygge, Klima- og energivalg og Vejledende sagsbehandlingstider og gebyrer (tjekket 18/12 2026).",
  "intro": "I Hundested er det Halsnæs Kommune, der behandler byggesager. Kommunen deler solcelleanlæg op efter, om de følger taget, hvor tæt de står på skel, og om huset er fredet eller bevaringsværdigt, og den tager ikke gebyr for byggesagsbehandling af anlæg til vedvarende energi. Her er reglerne for et hus i Hundested.",
  "sections": [
    ("Hvornår kræves der ikke byggetilladelse?", [
      ("p", "Ifølge kommunens side Skal du bygge er de eneste anlæg, der ikke kræver byggetilladelse, anlæg på ikke-fredede eller bevaringsværdige enfamiliehuse, stuehuse, dobbelthuse, rækkehuse eller sommerhuse, som følger tagets hældning og overholder afstandskravet til skel på 2,5 meter i byzone og 5,0 meter i sommerhusområder. Det er dit ansvar at sikre, at anlægget overholder lokalplaner, bygningsreglement og tinglyste deklarationer.", ["hn_sol"]),
    ]),
    ("Anlæg, der kræver byggetilladelse", [
      ("ul", [
        ("<strong>På terræn:</strong> anlæg på jorden kræver byggetilladelse.", ["hn_klima"]),
        ("<strong>Oprejst på taget:</strong> står anlægget oprejst på taget, kræver det byggetilladelse.", ["hn_klima"]),
        ("<strong>Fredede eller bevaringsværdige bygninger:</strong> her kræver anlægget byggetilladelse.", ["hn_klima"]),
        ("<strong>Landzone:</strong> her kræves også en landzonetilladelse, som søges via mail@halsnaes.dk.", ["hn_sol"]),
      ]),
      ("p", "Byggetilladelsen søges via bygogmiljoe.dk. Har du spørgsmål, kan du ringe til Plan og Byg på 47 78 40 00.", ["hn_sol"]),
    ]),
    ("Lokalplaner og deklarationer", [
      ("p", "Er ejendommen omfattet af en lokalplan eller byplanvedtægt med bestemmelser om tagmaterialer eller forbud mod blanke og reflekterende tagoverflader, skal du søge dispensation uanset anlæggets størrelse og type. Ansøgningen sendes til mail@halsnaes.dk og skal indeholde en situationsplan, tegninger af placeringen og specifikationer på anlægget. Nogle steder skal du også have tilladelse i forhold til en tinglyst deklaration.", ["hn_sol", "hn_klima"]),
    ]),
    ("Gebyr og BBR", [
      ("p", "Kommunen skriver, at byggesagsbehandling i forbindelse med godkendelse af anlæg til vedvarende energi er gebyrfri. Andre byggesager faktureres efter den tid, der bruges på sagen, også ved afslag eller hvis ansøgningen trækkes tilbage. Når anlægget er sat op, skal det indberettes til Bygnings- og Boligregisteret (BBR).", ["hn_gebyr", "hn_sol", "hn_klima"]),
    ]),
    ("Kommunens gode råd", [
      ("ul", [
        ("Anlægget bør følge tagfladen eller være integreret i den.", ["hn_klima"]),
        ("Anlægget skal have en mat overflade for at undgå refleksioner, og rammen skal males i samme farve som solcellerne.", ["hn_klima"]),
        ("Placér anlægget så harmonisk som muligt i forhold til skorstene, tagvinduer og tagets konstruktion.", ["hn_sol"]),
      ]),
    ]),
  ],
  "faq": [
    ("Koster det gebyr at søge om solceller i Hundested?", "Ikke for vedvarende energi. Halsnæs Kommune skriver, at byggesagsbehandling i forbindelse med godkendelse af anlæg til vedvarende energi er gebyrfri.", ["hn_gebyr"]),
    ("Må jeg stille solceller på grunden i Hundested?", "Ja, men anlæg på terræn kræver byggetilladelse, som søges via bygogmiljoe.dk, og i landzone også en landzonetilladelse.", ["hn_klima", "hn_sol"]),
    ("Hvem behandler byggesager for Hundested?", "Plan og Byg i Halsnæs Kommune, Rådhuspladsen 1, 3300 Frederiksværk, telefon 47 78 40 00 eller mail@halsnaes.dk.", ["hn_sol"]),
  ],
}
FV_PAGE["hundested"] = {
  "kw": "fjernvarme hundested / hundested varme pris / fjernvarme eller varmepumpe hundested",
  "evidence": "Hundested Varme ApS' prislister for 2026 og 2027 og årsrapport 2025, Halsnæs Forsynings sider om fjernvarme i Lynæs og om muligheden for fjernvarme, Forsyningstilsynets prisstatistik pr. 31. august 2026, Halsnæs Kommunes side om støjsvage varmepumper og Udviklingsplan for Hundested (tjekket 18/12 2026).",
  "intro": "Hundested Varme ApS står for fjernvarmen i Hundested by og nærmeste omegn. Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 22.986 kr. om året inkl. moms, over medianen på 17.758 kr., og fra 2027 stiger det variable bidrag fra 1.000,00 til 1.025,00 kr. pr. MWh. I hele Halsnæs Kommune har 47,5 % af de beboede parcel- og rækkehuse fjernvarme; det er kommunetal. Her er priserne, varmen bag og regnestykket mod en varmepumpe.",
  "status": [
    ("<strong>Takster 2026 (inkl. moms):</strong> variabelt bidrag 1.000,00 kr. pr. MWh, fast bidrag 37,30 kr. pr. m² og aflæsningsbidrag 771,68 kr. pr. måler. Unitordningen under 35 kW koster 192,50 kr. pr. måned.", ["hnd_pris26"]),
    ("<strong>Takster 2027 (inkl. moms):</strong> variabelt bidrag 1.025,00 kr. pr. MWh og fast bidrag 41,14 kr. pr. m². Unitordningen under 35 kW stiger til 250,00 kr. pr. måned.", ["hnd_pris27"]),
    ("<strong>Forsyningstilsynet (aug. 2026):</strong> standardhuset hos Hundested Varmeværk er opgjort til 22.986 kr. om året og 1.000 kr. pr. MWh inkl. moms, 2.125 kr. (8,5 %) mindre end i august 2025. Regnet fra de billigste er værket nr. 343 af 375. Halsnæs Varme, det andet værk i kommunen, er opgjort til 18.949 kr.", ["ft_aug26"]),
    ("<strong>Tilslutning:</strong> i 2026 er investeringsbidraget under 35 kW 40.436,54 kr. og stikledningen 1.186,96 kr. pr. meter inkl. moms. I 2027 er tallene 40.958,18 kr. og 1.202,28 kr. pr. meter. Privatkunder kan afdrage over 5 år.", ["hnd_pris26", "hnd_pris27"]),
    ("<strong>Tilslutningspligt:</strong> i Hundested Varme ApS' forsyningsområde er der både områder med og uden tilslutningspligt til fjernvarme. I områder med tilslutningspligt betales de faste bidrag, uanset om man har en fjernvarmeaftale.", ["hnd_pris26", "hnd_pris27"]),
    ("<strong>Lynæs:</strong> den 25. november 2026 godkendte Udvalget for Klima, Natur og Demokrati det endelige projektforslag for fjernvarme i Lynæs. Tilslutningen koster 2.500 kr. inkl. stikledning ved tilmelding i kampagneperioden, og de første husstande forventes tilsluttet i slutningen af 2027.", ["hnf_lynaes"]),
  ],
  "local_take": "Første række i tabellen er Hundested Varmeværk, som forsyner Hundested, og anden række er Halsnæs Varme, der forsyner bl.a. Frederiksværk. Med nr. 343 af 375 værker er Hundested blandt de dyreste i statistikken, så bor du i Hundested uden fjernvarme, er en luft til vand-varmepumpe værd at regne på. Tjek først din adresse hos Halsnæs Forsyning, og husk støjgrænsen på 35 dB(A) om natten i skel. Opvarmningstallene er kommunetal for Halsnæs Kommune.",
  "contact": ("Halsnæs Forsyning (Hundested Varme ApS)", "47 76 07 00 · hnf.dk", "hnf_kan"),
  "faq": [
    ("Hvad koster fjernvarme fra Hundested Varme i 2026?", "1.000,00 kr. pr. MWh, 37,30 kr. pr. m² i fast bidrag og 771,68 kr. i aflæsningsbidrag pr. måler, alt inkl. moms. Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset til 22.986 kr. om året.", ["hnd_pris26", "ft_aug26"]),
    ("Stiger prisen i Hundested i 2027?", "Ja. Prislisten for 2027 har et variabelt bidrag på 1.025,00 kr. pr. MWh mod 1.000,00 kr. i 2026 og et fast bidrag på 41,14 kr. pr. m² mod 37,30 kr., alt inkl. moms.", ["hnd_pris26", "hnd_pris27"]),
    ("Hvor kommer varmen i Hundested fra?", "Hundested Varme ApS' årsrapport for 2025 nævner varmepumper, naturgas, flis og solvarme: produktionen med varmepumpe steg 82 % i 2025, mens naturgas faldt 54 % og flis 13 %. Selskabet har også aftalt at købe 500-900 MWh overskudsvarme om året fra et varehus i Hundested.", ["hnd_aars25"]),
    ("Kommer der fjernvarme til Lynæs?", "Ja. Det endelige projektforslag blev godkendt 25. november 2026, og de første husstande forventes tilsluttet i slutningen af 2027.", ["hnf_lynaes"]),
  ],
}


# ---------- daglig by-rutine 19. dec. 2026: Hørning og Hadsten ----------
FV_PRICES["hoerning"] = [("Skanderborg-Hørning Fjernvarme (aug. 2026)", "8660", "13.493", "582"),
                         ("Galten Varmeværk (aug. 2026)", "8464", "13.613", "450"),
                         ("Rye Varmeværk (aug. 2026)", "8680", "13.404", "455")]
FV_PRICES["hadsten"] = [("Hadsten Varmeværk (aug. 2026)", "8370", "17.848", "737"),
                        ("Hinnerup Fjernvarme (aug. 2026)", "8382", "13.326", "528"),
                        ("Hammel Fjernvarme (aug. 2026)", "8450", "15.859", "593")]
SOL_REG["hoerning"] = {
  "kw": "solceller hørning / byggetilladelse solceller hørning / solceller skanderborg kommune hørning",
  "evidence": "Skanderborg Kommunes sider om solcelleanlæg og byggesagsgebyr (læst 19/12 2026).",
  "intro": "I Hørning er det Skanderborg Kommune, der er byggemyndighed. Mange parcel- og rækkehusejere kan opsætte solceller uden at søge byggetilladelse først, men der er klare grænser for taghældning, højde på flade tage, afstand til skel og lokalplaner. Her er hvad du bør undersøge, før panelerne bestilles.",
  "sections": [
    ("Hvornår slipper du for byggetilladelse på huset?", [
      ("p", "På enfamiliehuse, dobbelthuse og sommerhuse kræver solceller og solfangere ikke byggetilladelse, når fem vilkår er opfyldt: på skrå tage skal panelerne følge tagets hældning; på flade tage må de højst hæves 1 meter over tagfladen; lokalplaner, byplanvedtægter og tinglyste deklarationer skal overholdes; bygningsreglementets afstand- og højdekrav skal holdes; og tagkonstruktionen skal kunne bære den ekstra last og snelast.", ["hoer_sol"]),
      ("p", "Kommunen minder desuden om at vurdere, om refleksioner fra anlægget kan genere naboer, og om bygningen er fredet, bevaringsværdig eller ligger i et fredet område.", ["hoer_sol"]),
    ]),
    ("Terrænanlæg og afstand til skel", [
      ("p", "Skal solcellerne placeres på stativ på jorden i stedet for på taget, er udgangspunktet mindst 2,5 meter til skel i byzone og 5,0 meter i sommerhusområder. Ønsker du at placere et terrænanlæg nærmere skel, skal der søges byggetilladelse, så kommunen kan vurdere placeringen konkret.", ["hoer_sol"]),
    ]),
    ("Lokalplaner, netkort og byggesagsgebyr", [
      ("p", "På Skanderborg Kommunes netkort kan du slå din adresse op og se, om ejendommen er omfattet af lokalplan, byplanvedtægt, deklaration eller fredning. Regulerer en lokalplan tagmaterialer, farver eller anlægsstørrelse, kan opsætningen kræve dispensation.", ["hoer_sol"]),
      ("p", "Skal kommunen behandle en byggesag, er timeprisen 767 kr. pr. forbrugt time, godkendt i byrådet 17. december 2025. Kontakt Byggesag på byggesag@skanderborg.dk eller 87 94 77 03 ved tvivl.", ["hoer_geb", "hoer_sol"]),
    ]),
  ],
  "faq": [
    ("Hvor højt må solceller rage op på et fladt tag i Hørning?", "Op til 1 meter over tagfladen på enfamilie-, dobbelt- og sommerhuse uden byggetilladelse, forudsat at lokalplaner, deklarationer, konstruktionskrav og bygningsreglementets højde- og afstandskrav overholdes.", ["hoer_sol"]),
    ("Hvor tæt på skel må solceller på jorden stå i Hørning?", "Som udgangspunkt mindst 2,5 meter fra skel i byzone og 5,0 meter i sommerhusområder. Tættere placering kræver en ansøgning om byggetilladelse.", ["hoer_sol"]),
    ("Hvad er timeprisen for en byggesag i Skanderborg Kommune?", "767 kr. pr. time efter den takst, byrådet godkendte 17. december 2025.", ["hoer_geb"]),
  ],
}
FV_PAGE["hoerning"] = {
  "kw": "fjernvarme hørning / skanderborg-hørning fjernvarme pris / fjernvarme eller varmepumpe hørning",
  "evidence": "Forsyningstilsynets statistik for august 2026 samt Skanderborg-Hørning Fjernvarmes takstblad nr. 160 (2027), fjernvarmedeklaration 2025 og nyheder om ny varmecentral på Hvidkildevej 3 (læst 19/12 2026).",
  "intro": "Hørning hører under Skanderborg-Hørning Fjernvarme Amba, som i Forsyningstilsynets statistik pr. 31. august 2026 ligger markant under landsgennemsnittet med 13.493 kr. om året for et standardhus. Fra 1. januar 2027 stiger priserne beskedne 2,5 %, samtidig med at værket opfører en ny varmecentral på Hvidkildevej 3 til Hørning og Stilling.",
  "status": [
    ("<strong>Pris 2026:</strong> i Forsyningstilsynets statistik pr. 31. august 2026 koster et standardhus (130 m², 18,1 MWh) 13.493 kr. om året inkl. moms hos Skanderborg-Hørning Fjernvarme – uændret siden august 2025 og blandt de 45 billigste værker i Danmark. Enhedsprisen er 582 kr. pr. MWh.", ["ft_aug26"]),
    ("<strong>Pris 2027:</strong> pr. 1. januar 2027 stiger priserne med 2,5 % på grund af kapacitetsomkostninger og energipriser. Takstblad nr. 160 fastsætter forbrugsbidraget til 597,00 kr. pr. MWh inkl. moms og effektbidraget til 15,63 kr. pr. m² inkl. moms.", ["hoer_p27", "hoer_takst27"]),
    ("<strong>Motivationstarif:</strong> ved fremløbstemperatur over 65 °C gives 1 % fradrag i forbrugsregningen pr. °C returløbstemperaturen ligger under 30 °C, og 1 % tillæg pr. °C over 36 °C. Værket tilbyder også Fjernvarme Plus som unitordning til 178 kr. om måneden uden engangsbetaling.", ["hoer_takst27", "hoer_skfj"]),
    ("<strong>Ny varmecentral til Hørning og Stilling:</strong> på Hvidkildevej 3 bygges en varmecentral med 30 MW elkedel, 6 MW varmepumpe og 10.000 m³ akkumuleringstank, hvor ca. halvdelen af elforbruget er afbrydeligt.", ["hoer_vc"]),
  ],
  "local_take": "Første række i tabellen er Skanderborg-Hørning Fjernvarme, som forsyner Hørning; Galten og Rye er taget med som sammenligning i Skanderborg Kommune. Med 13.493 kr. om året i august 2026 og blot 2,5 % stigning i 2027 er fjernvarmen i Hørning svær at slå på driftsøkonomi, hvis der allerede er adgang til nettet på din vej. Bor du uden for fjernvarmeområdet, er luft til vand-varmepumpe eller jordvarme det oplagte alternativ. Opvarmningstallene på siden er kommunetal for Skanderborg Kommune.",
  "contact": ("Skanderborg-Hørning Fjernvarme", "87 93 29 29 · info@skfj.dk", "hoer_skfj"),
  "faq": [
    ("Hvad koster fjernvarme i Hørning i 2026?", "13.493 kr. om året inkl. moms for et standardhus (130 m², 18,1 MWh) ifølge Forsyningstilsynet pr. 31. august 2026, med en enhedspris på 582 kr. pr. MWh.", ["ft_aug26"]),
    ("Stiger fjernvarmeprisen i Hørning i 2027?", "Ja, med 2,5 % fra 1. januar 2027. Ifølge takstblad nr. 160 bliver forbrugsbidraget 597,00 kr. pr. MWh inkl. moms og effektbidraget 15,63 kr. pr. m² inkl. moms.", ["hoer_p27", "hoer_takst27"]),
    ("Hvad betyder den nye varmecentral på Hvidkildevej 3 for Hørning?", "Den styrker forsyningen til Hørning og Stilling med en 30 MW elkedel, en 6 MW varmepumpe og en 10.000 m³ akkumuleringstank, så værket kan udnytte billig strøm og lagre varmen til spidsbelastning.", ["hoer_vc"]),
    ("Hvor grøn er fjernvarmen i Hørning?", "Ifølge Skanderborg-Hørning Fjernvarmes deklaration for 2025 kom 86,20 % af varmen fra vedvarende energi, primært lokalt produceret flis og en stor eldrevet varmepumpe, med grøn CO2-rangering.", ["hoer_dek25", "hoer_fakta"]),
  ],
}

SOL_REG["hadsten"] = {
  "kw": "solceller hadsten / byggetilladelse solceller hadsten / solceller favrskov kommune hadsten",
  "evidence": "Favrskov Kommunes sider om byggeri, skift af varmekilde og landzonetilladelser (læst 19/12 2026).",
  "intro": "Planlægger du solceller på huset i Hadsten, er Favrskov Kommune myndighed. Ud over selve spørgsmålet om byggetilladelse og eventuelle lokalplaner skal du huske at melde anlægget til BBR, og bor du uden for byzonen, kan landzonereglerne spille ind. Her er de konkrete krav.",
  "sections": [
    ("Meld solceller til BBR i Favrskov Kommune", [
      ("p", "Favrskov Kommune gør det klart, at det er ejerens eget ansvar at holde BBR-meddelelsen ajour. Når du etablerer solceller eller solvarme på ejendommen, skal du give kommunen besked via portalen Byg og Miljø eller ved at sende en besked med Digital Post, så anlægget bliver registreret korrekt.", ["had_skift"]),
    ]),
    ("Byggetilladelse via Byg og Miljø", [
      ("p", "Kræver opsætningen byggetilladelse – for eksempel ved særlige konstruktioner, fredede bygninger eller afvigelser fra lokalplanen – søges tilladelsen digitalt i Byg og Miljø. Portalen guider dig gennem den nødvendige dokumentation, og projektet må ikke sættes i gang, før tilladelsen ligger klar.", ["had_byg"]),
    ]),
    ("Landzone i oplandet omkring Hadsten", [
      ("p", "Ejendomme i landzone kan kræve landzonetilladelse fra kommunalbestyrelsen ved nyt byggeri eller ændret anvendelse. Er landzonetilladelsen en del af et byggeprojekt med byggetilladelse, søges begge dele samlet gennem Byg og Miljø.", ["had_land"]),
    ]),
  ],
  "faq": [
    ("Skal solceller i Hadsten registreres i BBR?", "Ja. Favrskov Kommune oplyser, at etablering af solceller eller solvarme skal meldes til kommunen via Byg og Miljø eller Digital Post, så BBR bliver rettet.", ["had_skift"]),
    ("Hvor søger jeg, hvis mit solcelleanlæg kræver tilladelse i Hadsten?", "Ansøgning om byggetilladelse og eventuel tilhørende landzonetilladelse indsendes digitalt gennem Byg og Miljø.", ["had_byg", "had_land"]),
    ("Hvem kontakter jeg i Favrskov Kommune om byggeri?", "Favrskov Kommune kan kontaktes på telefon 89 64 10 10 eller via favrskov.dk.", ["had_byg"]),
  ],
}
FV_PAGE["hadsten"] = {
  "kw": "fjernvarme hadsten / hadsten varmeværk pris / fjernvarme eller varmepumpe hadsten",
  "evidence": "Forsyningstilsynets statistik for august 2026 samt Hadsten Varmeværks nyheder om varmeprisen 2026, prisstigning i 2027 og byggegodkendelse til 8 MW varmepumpe (læst 19/12 2026).",
  "intro": "Hadsten forsynes af Hadsten Varmeværk a.m.b.a., hvor prisen steg kraftigt i 2026 og er varslet til at stige igen pr. 1. januar 2027 på grund af høje gaspriser i spidsbelastning. Samtidig er værket i gang med første etape af sin masterplan med en ny 8 MW varmepumpe, som skal i drift i april 2027.",
  "status": [
    ("<strong>Pris 2026:</strong> i Forsyningstilsynets statistik pr. 31. august 2026 koster et standardhus (130 m², 18,1 MWh) 17.848 kr. om året inkl. moms hos Hadsten Varmeværk – en stigning på 3.200 kr. (+21,9 %) siden august 2025 og 48,8 % siden august 2023. Forbrugsbidraget er 737,50 kr. pr. MWh inkl. moms og afkølingskravet er 26 °C.", ["ft_aug26", "had_p26"]),
    ("<strong>Varslet prisstigning pr. 1. januar 2027:</strong> forbrugsprisen stiger fra 737,50 til 826,25 kr. pr. MWh inkl. moms. For et hus på 125 m² (13,4 MWh) svarer det til +1.189,25 kr. om året inkl. moms, og for en 80 m² lejlighed (7,8 MWh) +692,25 kr. om året.", ["had_p27"]),
    ("<strong>Årsagen til gasforbruget:</strong> halm er værkets primære brændsel, men en nedslidt halmkedel og kapacitetsbegrænsning på ledningen under jernbanen mod Hadbjerg og Selling har krævet mere gas i de kolde måneder, hvor spotprisen på gas er steget markant.", ["had_p26", "had_p27"]),
    ("<strong>8 MW varmepumpe og ny halmkedel:</strong> den 28. august 2026 fik værket byggegodkendelse til en 8 MW varmepumpe på Toftegårdsvej 30b, som planlægges sat i drift i april 2027. I 2028 forventes desuden et nyt halmkedelanlæg og en ny elkedel.", ["had_vp", "had_p27"]),
  ],
  "local_take": "Første række i tabellen er Hadsten Varmeværk, der forsyner Hadsten, mens Hinnerup og Hammel viser prisniveauet hos naboværkerne i Favrskov Kommune. Med 17.848 kr. om året i august 2026 og yderligere stigning til 826,25 kr. pr. MWh fra januar 2027 ligger Hadsten væsentligt over Hinnerup, så husejere uden tilslutningspligt har god grund til at sammenligne totaløkonomien med en luft til vand-varmepumpe – men også følge effekten af den nye 8 MW varmepumpe fra april 2027. Opvarmningstallene er kommunetal for Favrskov Kommune.",
  "contact": ("Hadsten Varmeværk a.m.b.a.", "86 98 11 55 · info@hadstenvarme.dk", "had_p27"),
  "faq": [
    ("Hvad koster fjernvarme i Hadsten i 2026?", "Forsyningstilsynet opgjorde pr. 31. august 2026 standardhuset (130 m², 18,1 MWh) hos Hadsten Varmeværk til 17.848 kr. om året inkl. moms, med en forbrugspris på 737,50 kr. pr. MWh inkl. moms.", ["ft_aug26", "had_p26"]),
    ("Hvor meget stiger fjernvarmen i Hadsten i 2027?", "Fra 1. januar 2027 stiger forbrugsprisen fra 737,50 til 826,25 kr. pr. MWh inkl. moms, svarende til 1.189,25 kr. ekstra om året for et standardhus på 125 m² (13,4 MWh).", ["had_p27"]),
    ("Hvornår kommer den nye varmepumpe i Hadsten i drift?", "Hadsten Varmeværk fik byggegodkendelse 28. august 2026 til en 8 MW varmepumpe på Toftegårdsvej 30b, som planlægges at levere el-baseret varme fra april 2027.", ["had_vp"]),
    ("Kan jeg skifte fra fjernvarme til varmepumpe i Favrskov Kommune?", "Favrskov Kommune oplyser, at du kan skifte til individuel varme, hvis ejendommen ikke har tilslutningspligt, hvis du får dispensation, eller hvis du bygger et nyt lavenergihus. En jordvarmetilladelse fritager ikke i sig selv for tilslutningspligt.", ["had_skift", "had_jord"]),
  ],
}


# ---------- daglig by-rutine 20. dec. 2026: Sorø og Ribe ----------
FV_PRICES["soroe"] = [("Sorø Fjernvarme A/S (aug. 2026)", "4700", "22.448", "980")]
FV_PRICES["ribe"] = [("Ribe Fjernvarme AMBA (aug. 2026)", "6760", "15.327", "627"),
                     ("Bramming Fjernvarme (aug. 2026)", "6740", "16.232", "662"),
                     ("DIN Forsyning Varme, Esbjerg (aug. 2026)", "6715", "18.249", "817")]

SOL_REG["soroe"] = {
  "kw": "solceller sorø / byggetilladelse solceller sorø / solceller sorø kommune regler",
  "evidence": "Sorø Kommunes vejledning om solcelle- og solfangeranlæg (læst 20/12 2026).",
  "intro": "I Sorø Kommune afhænger kravet om byggetilladelse først og fremmest af, om solcellerne lægges direkte på tagfladen uden stativ eller rejses på stativ på et fladt tag eller på jorden – og om ejendommen er ramt af fredning, lokalplan eller kulturmiljø. Uanset om du skal søge eller ej, skal anlægget altid registreres i BBR.",
  "sections": [
    ("Hvornår kræves der byggetilladelse i Sorø Kommune?", [
      ("p", "Sætter du solcelle- eller solfangeranlægget direkte på taget uden stativ, kræver det som udgangspunkt ikke byggetilladelse. Opstilles anlægget derimod på et stativ på et fladt tag eller på jorden, eller gælder der fredninger eller særlige bestemmelser for ejendommen, kan det kræve byggetilladelse.", ["sor_sol"]),
      ("p", "En ansøgning om taganlæg skal vedlægges målfaste tegninger af placeringen på tagfladen, dimensioner (længde, bredde, højde) samt produktblad med overflade og farver. Ved terrænanlæg skal der også medfølge kort eller tegning med afstande til bygninger og skel.", ["sor_sol"]),
    ]),
    ("BBR-registrering og landzone", [
      ("p", "Når solenergianlægget er etableret, skal du melde det til kommunen på byg@soroe.dk og oplyse tre ting: anlæggets størrelse i m², antallet af paneler og den samlede ydelse i kW.", ["sor_sol"]),
      ("p", "Ligger ejendommen i landzone, og ønsker du et anlæg på terræn, kræves både byggetilladelse og landzonetilladelse – du søger dog kun ét sted i Byg og Miljø. Skal anlægget stå uden tilknytning til boligen, fx på et markareal, sendes forespørgsel til landzone@soroe.dk.", ["sor_sol"]),
    ]),
    ("Hvad skal du tjekke på Sorøkortet før montering?", [
      ("p", "Kommunen beder dig gennemgå syv forhold før opsætning: fredede eller bevaringsværdige bygninger, udpegede kulturmiljøer, tinglyste deklarationer og servitutter, kommuneplanrammer og lokalplaner, beskyttelseslinjer efter naturbeskyttelseslovens §§ 15-19 (sø-, fortidsminde- og skovbyggelinje), bygningsreglementet (BR18) samt evt. vedtægter i en grundejerforening.", ["sor_sol"]),
    ]),
  ],
  "faq": [
    ("Skal solceller direkte på taget have byggetilladelse i Sorø?", "Som udgangspunkt nej, når panelerne monteres direkte på taget uden stativ og overholder lokalplan, servitutter, fredninger og BR18.", ["sor_sol"]),
    ("Hvilke oplysninger skal Sorø Kommune have til BBR?", "Send mail til byg@soroe.dk med anlæggets areal i m², antal paneler og ydelse i kW.", ["sor_sol"]),
    ("Hvor tjekker jeg lokalplan, kulturmiljø og byggelinjer i Sorø?", "På Sorøkortet via Sorø Kommunes hjemmeside; fredninger tjekkes hos Slots- og Kulturstyrelsen og servitutter hos Tinglysningsretten.", ["sor_sol"]),
  ],
}

FV_PAGE["soroe"] = {
  "kw": "fjernvarme sorø / sorø fjernvarme pris / fjernvarme eller varmepumpe sorø",
  "evidence": "Forsyningstilsynets statistik for august 2026 samt Sorø Fjernvarmes (AffaldPlus) prisoversigt for 2026 og 2027 og Sorø Kommunes varmeplan (læst 20/12 2026).",
  "intro": "Sorø Fjernvarme A/S (drevet af AffaldPlus) forsyner dele af Sorø by, men kun 18,8 % af parcel- og rækkehusene i Sorø Kommune har fjernvarme – over halvdelen bruger naturgas eller varmepumpe. Samtidig ligger Sorø Fjernvarme i den dyre ende af landsstatistikken og hæver prisen med ca. 5 % fra 1. januar 2027.",
  "status": [
    ("<strong>Pris 2026:</strong> i Forsyningstilsynets statistik pr. 31. august 2026 koster et standardhus (130 m², 18,1 MWh) 22.448 kr. om året inkl. moms hos Sorø Fjernvarme A/S – 980 kr. pr. MWh og +1,9 % siden august 2025. På værkets egen takstoversigt er variabelt bidrag 0,981 kr./kWh og fast bidrag 35,96 kr./m² (0-300 m²) inkl. moms.", ["ft_aug26", "sfv_priser"]),
    ("<strong>Pris 2027 (+ca. 5 %):</strong> fra 1. januar 2027 sænkes det variable bidrag til 948,75 kr. pr. MWh inkl. moms, mens det faste bidrag for 0-300 m² stiger fra 35,96 til 46,82 kr. pr. m² inkl. moms. For et 125 m² standardhus (13,4 MWh) stiger årsregningen fra 17.640 til 18.566 kr. (+77 kr./md.).", ["sfv_p27"]),
    ("<strong>Motivationstarif:</strong> det variable bidrag reduceres med 1 % pr. grad under 35 °C i gennemsnitlig returtemperatur og forhøjes med 1 % pr. grad over 45 °C.", ["sfv_priser"]),
    ("<strong>Varmeplan og individuel varme:</strong> Sorø Kommune oplyser på sin varmeplanside, at fjernvarme udbygges i etaper i Sorø by, mens store dele af kommunen er udlagt til individuel forsyning, hvor luft til vand-varmepumpe eller vandret jordvarme er alternativet til gas- og oliefyr.", ["sor_vplan", "sfv_priser"]),
  ],
  "local_take": "Med 22.448 kr. om året for et standardhus i august 2026 og yderligere ca. 5 % stigning i 2027 hører Sorø Fjernvarme til de dyrere værker i Danmark. Bor du i et af de mange gas- eller olieområder i Sorø Kommune uden tilslutningspligt, er en luft til vand-varmepumpe derfor et meget konkurrencedygtigt alternativ – husk blot kommunens støjgrænse på 35 dB i naboskel og at vertikale jordvarmeboringer som udgangspunkt ikke tillades.",
  "contact": ("Sorø Fjernvarme (AffaldPlus)", "affaldplus.dk/soroe-fjernvarme", "sfv_priser"),
  "faq": [
    ("Hvad koster fjernvarme i Sorø i 2026 og 2027?", "Forsyningstilsynet opgjorde pr. 31. august 2026 et standardhus (130 m², 18,1 MWh) til 22.448 kr. om året inkl. moms. I 2027 bliver det variable bidrag 948,75 kr. pr. MWh og det faste bidrag 46,82 kr. pr. m² (0-300 m²), svarende til 18.566 kr./år for et 125 m² hus med 13,4 MWh.", ["ft_aug26", "sfv_p27"]),
    ("Hvorfor stiger Sorø Fjernvarme i 2027?", "Bestyrelsen har godkendt en samlet stigning på ca. 5 % pr. 1. januar 2027 (varslet 23. november 2026) som følge af øgede rente- og administrationsomkostninger samt generel inflation.", ["sfv_p27"]),
    ("Hvad er reglerne for jordvarme i Sorø Kommune?", "Jordvarme kræver kommunens tilladelse (op til ca. 4 ugers sagsbehandling), og kommunen giver som udgangspunkt ikke tilladelse til vertikale jordvarmeanlæg af hensyn til drikkevandet.", ["sor_skift"]),
    ("Hvor stor en del af husene i Sorø Kommune har fjernvarme?", "18,8 % af de beboede parcel- og rækkehuse (2.176 boliger) ifølge Danmarks Statistik 2026, mens 32,3 % har naturgas og 22,3 % har varmepumpe.", ["dst_bol102"]),
  ],
}

SOL_REG["ribe"] = {
  "kw": "solceller ribe / byggetilladelse solceller ribe / solceller esbjerg kommune ribe",
  "evidence": "Esbjerg Kommunes kommuneplan, afsnittet om vedvarende energi og solceller på bygninger (læst 20/12 2026).",
  "intro": "I Ribe er det Esbjerg Kommune, der fastsætter retningslinjerne for solceller på tage. Særligt for Ribe spiller kulturmiljø og bevaringsværdi en stor rolle, og kommuneplanen opstiller klare krav til anlæggets form, afstand til tagkanter og hensynet til naboer.",
  "sections": [
    ("Placering, form og frie tagkanter", [
      ("p", "Efter Esbjerg Kommunes kommuneplan skal solceller på bygninger samles i én rektangulær eller kvadratisk flade – helst samlet på én tagflade – og følge tagets egen hældning.", ["rib_ve"]),
      ("p", "På tegl- og skifertage bør der holdes to rækker tagsten fri ved tagryg og tagfod samt tre rækker langs gavle og sider. På øvrige tagmaterialer bør afstanden til top, bund og sider være mindst 50 cm. Stråtage, kviste og valme skal holdes helt fri for solceller.", ["rib_ve"]),
    ]),
    ("Bevaringsværdige bygninger og kulturmiljøer i Ribe", [
      ("p", "På ejendomme med en bevarende lokalplan eller tinglyst deklaration kan der som udgangspunkt ikke opsættes solenergianlæg. Det samme gælder bygninger med høj bevaringsværdi (SAVE 1-3) i et udpeget kulturmiljø – et hensyn, der især skal afklares i Ribes ældre bydele.", ["rib_ve"]),
    ]),
    ("Genskin og kontakt til kommunen", [
      ("p", "Hvis der er risiko for, at refleksioner fra solcellerne generer naboer eller trafikanter, kræver kommunen antirefleksbehandling af panelerne. Ved tvivl om lokalplan eller bevaringsstatus kan du kontakte Teknik & Miljø i Esbjerg Kommune på 76 16 16 16.", ["rib_ve"]),
    ]),
  ],
  "faq": [
    ("Må man sætte solceller op i Ribes gamle bymidte?", "Ejendomme under bevarende lokalplan, deklaration eller med SAVE 1-3 i et udpeget kulturmiljø kan som udgangspunkt ikke få solceller efter Esbjerg Kommunes kommuneplan. Afklar altid ejendommens konkrete status hos kommunen.", ["rib_ve"]),
    ("Hvor meget fri tagflade skal der være rundt om solceller i Esbjerg Kommune?", "På tegl- og skifertage bør to rækker tagsten i top og bund og tre rækker langs siderne være fri; på andre tage mindst 50 cm til alle kanter.", ["rib_ve"]),
    ("Skal solceller i Ribe være antirefleksbehandlede?", "Ja, hvis der er risiko for genskin over for naboer eller trafikanter.", ["rib_ve"]),
  ],
}

FV_PAGE["ribe"] = {
  "kw": "fjernvarme ribe / ribe fjernvarme pris / fjernvarme eller varmepumpe ribe",
  "evidence": "Forsyningstilsynets statistik for august 2026 samt Ribe Fjernvarme Ambas tarifblade for 2026 og 2027, miljøside og nyhed om Egebæk-Hviding/Vester Vedsted (læst 20/12 2026).",
  "intro": "Ribe har sit eget andelsejede fjernvarmeværk, Ribe Fjernvarme Amba, som både ligger under landsgennemsnittet og næsten 3.000 kr. under DIN Forsyning i Esbjerg. Forbrugsprisen er uændret i 2027, mens udbygningsprojektet til Egebæk-Hviding og Vester Vedsted blev stoppet i december 2025.",
  "status": [
    ("<strong>Pris 2026:</strong> i Forsyningstilsynets statistik pr. 31. august 2026 koster et standardhus (130 m², 18,1 MWh) 15.327 kr. om året inkl. moms hos Ribe Fjernvarme Amba – uændret siden august 2025 og ca. 2.922 kr. billigere end DIN Forsyning i Esbjerg. Forbrugsbidraget er 627,50 kr. pr. MWh inkl. moms.", ["ft_aug26", "rib_t26"]),
    ("<strong>Takster 2027:</strong> tarifbladet for 2027 fastholder forbrugsbidraget på uændret 627,50 kr. pr. MWh (62,75 øre/kWh) inkl. moms. Abonnementsbidraget stiger fra 1.843,75 til 1.906,25 kr. pr. installation, og effektbidraget (0-30 kW målt spidsbelastning) stiger fra 590,63 til 649,69 kr. pr. kW inkl. moms.", ["rib_t26", "rib_t27"]),
    ("<strong>Spidseffekt og motivationstarif:</strong> effektbidraget beregnes ud fra årets højeste døgnspidseffekt (nulstilles 10. december), og motivationstariffen giver 1 % rabat pr. grad returtemperatur under forventet og 1 % tillæg pr. grad over.", ["rib_priser"]),
    ("<strong>Egebæk-Hviding og Vester Vedsted:</strong> efter EU-udbud i 2025 besluttede bestyrelsen den 9. december 2025 at stoppe fjernvarmeprojektet, fordi økonomien ikke hang sammen trods 6 mio. kr. i tilskud, så området kan ophæves som udpeget fjernvarmeområde.", ["rib_ehv"]),
  ],
  "local_take": "Første række i tabellen er Ribe Fjernvarme Amba, som forsyner Ribe, mens Bramming og DIN Forsyning (Esbjerg) viser prisniveauet i resten af Esbjerg Kommune. Med 15.327 kr. om året i august 2026 og uændret MWh-pris i 2027 er fjernvarmen i Ribe konkurrencedygtig, når røret allerede ligger i vejen. Bor du derimod i Egebæk-Hviding, Vester Vedsted eller landzonen omkring Ribe uden fjernvarme, er en luft til vand-varmepumpe eller jordvarme det oplagte alternativ. Opvarmningstallene er kommunetal for hele Esbjerg Kommune.",
  "contact": ("Ribe Fjernvarme Amba", "75 42 58 88 · info@ribe-fjernvarme.dk", "rib_home"),
  "faq": [
    ("Hvad koster fjernvarme i Ribe i 2026 og 2027?", "I Forsyningstilsynets statistik for august 2026 er standardhuset 15.327 kr. om året inkl. moms. Tarifbladet for 2027 holder forbrugsbidraget uændret på 627,50 kr. pr. MWh inkl. moms, mens abonnementet stiger til 1.906,25 kr. og effektbidraget til 649,69 kr. pr. kW.", ["ft_aug26", "rib_t26", "rib_t27"]),
    ("Hvordan fungerer effektbidrag og motivationstarif hos Ribe Fjernvarme?", "Effektbidraget afregnes ud fra boligens højeste gennemsnitlige døgn-spidseffekt (nulstilles 10. december), og motivationstariffen giver ±1 % pr. grad returtemperaturen afviger fra forventet.", ["rib_priser"]),
    ("Hvor kommer varmen hos Ribe Fjernvarme fra?", "Værket kombinerer biomasse, vindstrøm, industriel overskudsvarme (bl.a. fra lokal træemballageproduktion) og naturgas.", ["rib_dek"]),
    ("Hvorfor blev fjernvarmen til Egebæk-Hviding og Vester Vedsted stoppet?", "Efter et EU-udbud i 2025 vurderede bestyrelsen 9. december 2025, at den samlede økonomi og risiko for eksisterende og kommende kunder ikke hang sammen trods 6 mio. kr. i tilskud.", ["rib_ehv"]),
  ],
}
