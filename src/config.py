# -*- coding: utf-8 -*-
"""ÉT sted at ændre brand, domæne og virksomhedsoplysninger. Kør derefter: python3 build.py"""
BRAND = "Energitjekket"
BRAND_TAGLINE = "Uafhængig formidling af tilbud på solceller og varmepumper"
SITE_URL = "https://energitjekket.dk"   # uden afsluttende skråstreg
CONTACT_EMAIL = "kontakt@energitjekket.dk"   # godkendt af Casper 25/10 2026 (domænet er endnu ikke købt)
CONTACT_PHONE = "29 72 84 48"               # vises ikke på datacvr.virk.dk (25/10 2026); stammer fra cvrdb.dk/estatistik.dk. OBS: sandsynligvis privat nummer – overvej et dedikeret
COMPANY_NAME = "ANGU ApS"                   # juridisk navn på den dataansvarlige virksomhed (CVR-opslag 23/10 2026)
CVR = "40086560"
COMPANY_STREET = "Prins Christians Vænge 16"
COMPANY_ZIP = "8660"
COMPANY_CITY = "Skanderborg"
COMPANY_ADDRESS = f"{COMPANY_STREET}, {COMPANY_ZIP} {COMPANY_CITY}"   # registreret adresse i CVR
COMPANY_WEBSITE = "www.casperlarsen.dk"     # registreret hjemmeside i CVR (bruges ikke på sitet)
# Officiel kilde, tjekket 25/10 2026: https://datacvr.virk.dk/enhed/virksomhed/40086560 (ANGU ApS, Prins Christians Vænge 16, Skanderborg Bakker, 8660 Skanderborg, ApS, startdato 10.12.2018, status Normal)
# Tidligere kilder: https://cvrdb.dk/virksomhed/dk/angu-aps/40086560 · https://estatistik.dk/virksomhed/angu-aps/40086560 · https://datacvrapi.dk/virksomhed/angu-aps-40086560
TRUST_TEXT = "Vi kender markedet for solceller og varmepumper, og vi arbejder kun sammen med installatører, der lever op til en række krav og har positiv feedback fra tidligere kunder."
LAST_CHECKED = "23. oktober 2026"           # dato for seneste faktatjek af tal og regler
LAST_CHECKED_ISO = "2026-10-23"
LAST_UPDATED = "25. oktober 2026"           # standard "Opdateret"-dato (synlig + dateModified). Per side: "updated" i NATIONAL/CITIES
LAST_UPDATED_ISO = "2026-10-25"
COMPANY_FOUNDED = "2018-12-10"              # startdato i CVR
CVR_URL = "https://datacvr.virk.dk/enhed/virksomhed/40086560"

# Supabase (projekt "energitjekket", ref ckdrjxjdxprezsvfdpet, eu-west-1). Publishable key er offentlig og må ligge i browseren;
# RLS tillader kun INSERT i public.leads. Brug ALDRIG service_role/secret key her.
SUPABASE_URL = "https://ckdrjxjdxprezsvfdpet.supabase.co"
SUPABASE_PUBLISHABLE_KEY = "sb_publishable_aRI1q3wllbs5kT-nIaYp1w_VtVo_mJR"
CONSENT_VERSION = "2026-10-25-v2"

# Vercel-statistik (Web Analytics slået til i dashboardet 25.10.2026 af Casper).
WEB_ANALYTICS = True
SPEED_INSIGHTS = True

# Egen cookiefri førstepartsstatistik -> CRM-Supabase (casper-crm, eu-central-1), edge-funktionen "track".
# Ingen nøgler i browseren; funktionen er offentlig, men tillader kun disse origins. Slå fra her eller med TRACK_ENABLED=false.
FIRST_PARTY_ANALYTICS = True
FP_ANALYTICS_ENDPOINT = "https://zogqspzdxddaxtlotfgn.supabase.co/functions/v1/track"
FP_ANALYTICS_SITE = "energitjekket.dk"

# Krydslinks til administratortjekket.dk (samme ejer). Kun bysider, der svarede 200 live uden noindex (curl), tjekket 27/10 2026.
# Bruges som én inline-tekstlink i "boliger"-afsnittet på solcelle-bysiden. Tilføj en by først, når siden er live.
CROSS_SITE_URL = "https://administratortjekket.dk"
CROSS_CITY_LINKS = {"loegten": "/ejendomsadministration/aarhus/", "hundested": "/ejendomsadministration/halsnaes/",  # 18/12 2026 (AT-siderne live 200 uden noindex, curl; Løgten peger på Aarhus-siden og Hundested på Halsnæs-siden, samme kommune)
                   "nivaa": "/ejendomsadministration/fredensborg/", "aars": "/ejendomsadministration/vesthimmerlands/",  # 17/12 2026 (AT-siderne live 200 uden noindex, curl; Nivå peger på Fredensborg-siden, samme kommune, og Aars på Vesthimmerlands-siden)
                   "saeby": "/ejendomsadministration/frederikshavn/", "nykoebing-mors": "/ejendomsadministration/morsoe/",  # 16/12 2026 (AT-siderne live 200 uden noindex, curl; Sæby peger på Frederikshavn-siden, samme kommune, og Nykøbing Mors på Morsø-siden)
                   "beder-malling": "/ejendomsadministration/aarhus/", "galten": "/ejendomsadministration/skanderborg/",  # 15/12 2026 (AT-siderne live 200 uden noindex, curl; Beder-Malling peger på Aarhus-siden og Galten på Skanderborg-siden, samme kommune)
                   "humlebaek": "/ejendomsadministration/fredensborg/", "grindsted": "/ejendomsadministration/billund/",  # 14/12 2026 (AT-siderne live 200 uden noindex, curl; Humlebæk peger på Fredensborg-siden og Grindsted på Billund-siden, samme kommune)
                   "struer": "/ejendomsadministration/struer/",  # 13/12 2026 (AT Struer live 200 uden noindex, curl)
                   "stoevring": "/ejendomsadministration/rebild/",  # 13/12 2026 (AT Rebild live 200 uden noindex, curl; Støvring ligger i Rebild Kommune).
    "jyllinge": "/ejendomsadministration/roskilde/", "lystrup": "/ejendomsadministration/aarhus/",  # 12/12 2026 (live 200 uden noindex, curl; Jyllinge peger på Roskilde-siden og Lystrup på Aarhus-siden, samme kommune)
    "solroed-strand": "/ejendomsadministration/solroed/", "odder": "/ejendomsadministration/odder/",  # 11/12 2026 (AT-siderne live 200 uden noindex, curl; Solrød Strand peger på Solrød-siden, samme kommune)
    "broenderslev": "/ejendomsadministration/broenderslev/", "haslev": "/ejendomsadministration/faxe/", "frederiksvaerk": "/ejendomsadministration/halsnaes/",  # 10/12 2026 (live 200 uden noindex, curl; Haslev peger på Faxe-siden, samme kommune; Frederiksværk på Halsnæs-siden)
    "vaerloese": "/ejendomsadministration/furesoe/", "lilleroed": "/ejendomsadministration/alleroed/",  # 09/12 2026 (live 200 uden noindex, curl; Værløse peger på Furesø-siden, samme kommune som Farum; Lillerød peger på Allerød-siden, live 9/12; Odder: AT-siden gik live 11/12)
    "korsoer": "/ejendomsadministration/slagelse/", "grenaa": "/ejendomsadministration/norddjurs/",  # 08/12 2026 (live 200 uden noindex, curl; Korsør peger på Slagelse-siden, samme kommune)
    "ikast": "/ejendomsadministration/ikast-brande/",  # 07/12 2026 (live 200 uden noindex, curl; Lillerød: Allerød-siden på administratortjekket.dk er ikke live endnu, så intet link)
    "nyborg": "/ejendomsadministration/nyborg/", "hedehusene": "/ejendomsadministration/hoeje-taastrup/",  # 06/12 2026 (live 200 uden noindex, curl; Hedehusene peger på Høje-Taastrup-siden, samme kommune)
    "hilleroed": "/ejendomsadministration/hilleroed/",  # 30/11 2026 (Herlev: målsiden på administratortjekket.dk er ikke live endnu)
    "broendby": "/ejendomsadministration/broendby/", "taastrup": "/ejendomsadministration/hoeje-taastrup/",  # 29/11 2026
    "taarnby": "/ejendomsadministration/taarnby/", "fredericia": "/ejendomsadministration/fredericia/",  # 28/11 2026
    "roedovre": "/ejendomsadministration/roedovre/", "ballerup": "/ejendomsadministration/ballerup/",  # 27/11 2026
    "hvidovre": "/ejendomsadministration/hvidovre/",  # 26/11 2026
    "frederiksberg": "/ejendomsadministration/frederiksberg/", "gentofte": "/ejendomsadministration/gentofte/",  # 25/11 2026
    "vejen": "/ejendomsadministration/vejen/", "middelfart": "/ejendomsadministration/middelfart/",  # 23/11 2026
    "skive": "/ejendomsadministration/skive/",  # 20/11 2026
    "stenloese": "/ejendomsadministration/egedal/", "varde": "/ejendomsadministration/varde/",  # 19/11 2026
    "kalundborg": "/ejendomsadministration/kalundborg/", "frederikssund": "/ejendomsadministration/frederikssund/",  # 18/11 2026
                    "hedensted": "/ejendomsadministration/hedensted/",  # 17/11 2026
                    "holstebro": "/ejendomsadministration/holstebro/", "haderslev": "/ejendomsadministration/haderslev/", "faaborg": "/ejendomsadministration/faaborg-midtfyn/",  # 16/11 2026
                    "frederikshavn": "/ejendomsadministration/frederikshavn/", "ringkoebing": "/ejendomsadministration/ringkoebing-skjern/", "gladsaxe": "/ejendomsadministration/gladsaxe/", "kongens-lyngby": "/ejendomsadministration/lyngby/",  # 13/11 2026
                    "aabenraa": "/ejendomsadministration/aabenraa/", "nykoebing-falster": "/ejendomsadministration/guldborgsund/", "aarhus": "/ejendomsadministration/aarhus/", "koege": "/ejendomsadministration/koege/", "odense": "/ejendomsadministration/odense/", "aalborg": "/ejendomsadministration/aalborg/",
                    "randers": "/ejendomsadministration/randers/", "naestved": "/ejendomsadministration/naestved/",
                    "kolding": "/ejendomsadministration/kolding/", "vejle": "/ejendomsadministration/vejle/",
                    "silkeborg": "/ejendomsadministration/silkeborg/",
                    "viborg": "/ejendomsadministration/viborg/", "roskilde": "/ejendomsadministration/roskilde/",
                    "holbaek": "/ejendomsadministration/holbaek/",
                    "esbjerg": "/ejendomsadministration/esbjerg/", "horsens": "/ejendomsadministration/horsens/",
                    "holte": "/ejendomsadministration/rudersdal/",
                    "herning": "/ejendomsadministration/herning/", "slagelse": "/ejendomsadministration/slagelse/",
                    "soenderborg": "/ejendomsadministration/soenderborg/",
                    "helsingoer": "/ejendomsadministration/helsingoer/",
                    "svendborg": "/ejendomsadministration/svendborg/",
                    "greve": "/ejendomsadministration/greve/",
                    "koebenhavn": "/ejendomsadministration/koebenhavn/",
                    "vordingborg": "/ejendomsadministration/vordingborg/",
                    "skanderborg": "/ejendomsadministration/skanderborg/",
                    "hjoerring": "/ejendomsadministration/hjoerring/",
                    "noerresundby": "/ejendomsadministration/aalborg/",  # 2/12 2026 (samme kommune som Aalborg; Ringsted-målsiden er ikke live endnu)
                    "smoerumnedre": "/ejendomsadministration/egedal/",  # 3/12 2026 (samme kommune som Stenløse/Egedal)
                    "ringsted": "/ejendomsadministration/ringsted/",  # 4/12 2026 (AT-siden live siden 2/12, 200 uden noindex)
                    "toender": "/ejendomsadministration/toender/",  # 4/12 2026 (AT-siden live siden 3/12, 200 uden noindex)
                    "herlev": "/ejendomsadministration/herlev/",  # 4/12 2026 (AT-siden live 4/12, 200 uden noindex)
                    "birkeroed": "/ejendomsadministration/rudersdal/",  # 4/12 2026 (samme kommune som Holte/Rudersdal)
                    "farum": "/ejendomsadministration/furesoe/",  # 4/12 2026 (AT-siden live, 200 uden noindex)
    "hoerning": "/ejendomsadministration/skanderborg/",  # 19/12 2026 (samme kommune som Skanderborg/Galten; AT-siden 200 uden noindex)
    "hadsten": "/ejendomsadministration/favrskov/",  # 19/12 2026 (samme kommune som Hinnerup/Favrskov; AT-siden 200 uden noindex)
    "soroe": "/ejendomsadministration/soroe/",  # 20/12 2026 (AT-siden 200 uden noindex)
    "ribe": "/ejendomsadministration/esbjerg/",  # 20/12 2026 (samme kommune som Esbjerg; AT-siden 200 uden noindex)
}
