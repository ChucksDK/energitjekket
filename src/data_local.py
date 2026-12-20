# -*- coding: utf-8 -*-
"""v4: ekstra lokalt indhold pr. by. Tal kommer fra data_local_gen.py (PVGIS + Danmarks Statistik, hentet 24/10 2026),
tekster er skrevet pr. by. Alle fakta har en kilde i LOCAL_S (flettes ind i S i build.py)."""
from data_local_gen import PV, HEAT, STOCK, ROOF, ROOF_LABELS, TOWNS

def tal(n): return f"{int(round(n)):,}".replace(",", ".")
def pct(part, whole, d=0):
    v = 100 * part / whole
    return (f"{v:.{d}f}".replace(".", ",")) + " %"
def hs(c): return sum(HEAT[c].values())            # beboede parcel- og rækkehuse i alt
def hp(c, k, d=0): return pct(HEAT[c][k], hs(c), d)
def rp(c, k, d=0): return pct(ROOF[c]["T"][k], ROOF[c]["tot"], d)
def town(c, name): return dict(TOWNS[c])[name]
_NUMW = {6: "seks", 7: "syv", 8: "otte", 9: "ni", 10: "ti", 11: "elleve", 12: "tolv", 13: "tretten", 14: "fjorten", 15: "femten", 16: "seksten", 17: "sytten", 18: "atten", 19: "nitten", 20: "tyve", 21: "enogtyve", 22: "toogtyve", 23: "treogtyve", 24: "fireogtyve", 25: "femogtyve", 26: "seksogtyve", 27: "syvogtyve", 28: "otteogtyve", 29: "niogtyve", 30: "tredive", 31: "enogtredive", 32: "toogtredive", 33: "treogtredive", 34: "fireogtredive", 35: "femogtredive", 36: "seksogtredive", 37: "syvogtredive", 38: "otteogtredive", 39: "niogtredive", 40: "fyrre", 41: "enogfyrre", 42: "toogfyrre", 43: "treogfyrre", 44: "fireogfyrre", 45: "femogfyrre", 46: "seksogfyrre", 47: "syvogfyrre", 48: "otteogfyrre", 49: "niogfyrre", 50: "halvtreds", 51: "enoghalvtreds", 52: "tooghalvtreds", 53: "treoghalvtreds", 54: "fireoghalvtreds", 55: "femoghalvtreds", 56: "seksoghalvtreds", 57: "syvoghalvtreds", 58: "otteoghalvtreds", 59: "nioghalvtreds", 60: "tres", 61: "enogtres", 62: "toogtres", 63: "treogtres", 64: "fireogtres", 65: "femogtres", 66: "seksogtres", 67: "syvogtres", 68: "otteogtres", 69: "niogtres", 70: "halvfjerds", 71: "enoghalvfjerds", 72: "tooghalvfjerds", 73: "treoghalvfjerds", 74: "fireoghalvfjerds", 75: "femoghalvfjerds", 76: "seksoghalvfjerds", 77: "syvoghalvfjerds", 78: "otteoghalvfjerds", 79: "nioghalvfjerds", 80: "firs", 81: "enogfirs", 82: "toogfirs", 83: "treogfirs", 84: "fireogfirs", 85: "femogfirs", 86: "seksogfirs", 87: "syvogfirs", 88: "otteogfirs", 89: "niogfirs", 90: "halvfems", 91: "enoghalvfems", 92: "tooghalvfems", 93: "treoghalvfems", 94: "fireoghalvfems", 95: "femoghalvfems", 96: "seksoghalvfems", 97: "syvoghalvfems", 98: "otteoghalvfems", 99: "nioghalvfems", 100: "hundrede", 101: "ethundredeogen", 102: "ethundredeogto", 103: "ethundredeogtre", 104: "ethundredeogfire", 105: "ethundredeogfem"}
def nw(k=0): return _NUMW[len(NAMES) - k]          # "ni" for 9 byer, nw(1) = "otte" (de andre)
def top(f, rev=False):
    """By med højeste (eller laveste, rev=True) værdi blandt sitets byer. Bruges til at tjekke sammenlignende udsagn."""
    return sorted(NAMES, key=f, reverse=not rev)[0]
def rank(f, c): return sorted(NAMES, key=f, reverse=True).index(c) + 1
_ORDP = {1: "", 2: "næst", 3: "tredje", 4: "fjerde", 5: "femte", 6: "sjette", 7: "syvende", 8: "ottende", 9: "niende", 10: "tiende", 11: "ellevte", 12: "tolvte", 13: "trettende", 14: "fjortende", 15: "femtende", 16: "sekstende", 17: "syttende", 18: "attende", 19: "nittende", 20: "tyvende", 21: "enogtyvende", 22: "toogtyvende", 23: "treogtyvende", 24: "fireogtyvende", 25: "femogtyvende", 26: "seksogtyvende", 27: "syvogtyvende", 28: "otteogtyvende", 29: "niogtyvende", 30: "tredivte", 31: "enogtredivte", 32: "toogtredivte", 33: "treogtredivte", 34: "fireogtredivte", 35: "femogtredivte", 36: "seksogtredivte", 37: "syvogtredivte", 38: "otteogtredivte", 39: "niogtredivte", 40: "fyrretyvende", 41: "enogfyrretyvende", 42: "toogfyrretyvende", 43: "treogfyrretyvende", 44: "fireogfyrretyvende", 45: "femogfyrretyvende", 46: "seksogfyrretyvende", 47: "syvogfyrretyvende", 48: "otteogfyrretyvende", 49: "niogfyrretyvende", 50: "halvtredsindstyvende", 51: "enoghalvtredsindstyvende", 52: "tooghalvtredsindstyvende", 53: "treoghalvtredsindstyvende", 54: "fireoghalvtredsindstyvende", 55: "femoghalvtredsindstyvende", 56: "seksoghalvtredsindstyvende", 57: "syvoghalvtredsindstyvende", 58: "otteoghalvtredsindstyvende", 59: "nioghalvtredsindstyvende", 60: "tresindstyvende", 61: "enogtresindstyvende", 62: "toogtresindstyvende", 63: "treogtresindstyvende", 64: "fireogtresindstyvende", 65: "femogtresindstyvende", 66: "seksogtresindstyvende", 67: "syvogtresindstyvende", 68: "otteogtresindstyvende", 69: "niogtresindstyvende", 70: "halvfjerdsindstyvende", 71: "enoghalvfjerdsindstyvende", 72: "tooghalvfjerdsindstyvende", 73: "treoghalvfjerdsindstyvende", 74: "fireoghalvfjerdsindstyvende", 75: "femoghalvfjerdsindstyvende", 76: "seksoghalvfjerdsindstyvende", 77: "syvoghalvfjerdsindstyvende", 78: "otteoghalvfjerdsindstyvende", 79: "nioghalvfjerdsindstyvende", 80: "firsindstyvende", 81: "enogfirsindstyvende", 82: "toogfirsindstyvende", 83: "treogfirsindstyvende", 84: "fireogfirsindstyvende", 85: "femogfirsindstyvende", 86: "seksogfirsindstyvende", 87: "syvogfirsindstyvende", 88: "otteogfirsindstyvende", 89: "niogfirsindstyvende", 90: "halvfemsindstyvende", 91: "enoghalvfemsindstyvende", 92: "tooghalvfemsindstyvende", 93: "treoghalvfemsindstyvende", 94: "fireoghalvfemsindstyvende", 95: "femoghalvfemsindstyvende", 96: "seksoghalvfemsindstyvende", 97: "syvoghalvfemsindstyvende", 98: "otteoghalvfemsindstyvende", 99: "nioghalvfemsindstyvende", 100: "hundredende", 101: "ethundredeogførste", 102: "ethundredeoganden", 103: "ethundredeogtredje", 104: "ethundredeogfjerde", 105: "ethundredeogfemte"}
def rk(f, c, word, art="den", rev=False):
    """Rangord, fx 'den højeste', 'den næsthøjeste' (rev=True tæller fra bunden). Holder sammenlignende udsagn sande, når nye byer kommer til."""
    r = sorted(NAMES, key=f, reverse=not rev).index(c) + 1
    return f"{art} {_ORDP[r]}{word}"
_EJ = lambda x: STOCK[x]["ejer"] / STOCK[x]["tot"]
def above(f, c):
    """Navne på byer med højere værdi end c (til 'Kun X og Y har en højere andel')."""
    a = [NAMES[x] for x in sorted(NAMES, key=f, reverse=True)[:rank(f, c) - 1]]
    return a[0] if len(a) == 1 else ", ".join(a[:-1]) + " og " + a[-1]

NAMES = {"kolding": "Kolding", "vejle": "Vejle", "esbjerg": "Esbjerg", "odense": "Odense", "aalborg": "Aalborg", "randers": "Randers", "horsens": "Horsens", "aarhus": "Aarhus", "viborg": "Viborg", "naestved": "Næstved", "silkeborg": "Silkeborg", "holbaek": "Holbæk", "slagelse": "Slagelse", "roskilde": "Roskilde", "soenderborg": "Sønderborg", "koege": "Køge", "svendborg": "Svendborg", "faaborg": "Faaborg", "aabenraa": "Aabenraa", "herning": "Herning", "greve": "Greve", "hjoerring": "Hjørring", "holte": "Holte", "nykoebing-falster": "Nykøbing Falster", "haderslev": "Haderslev", "frederikshavn": "Frederikshavn", "hedensted": "Hedensted", "ringkoebing": "Ringkøbing", "helsingoer": "Helsingør", "stenloese": "Stenløse", "frederikssund": "Frederikssund", "skanderborg": "Skanderborg", "vordingborg": "Vordingborg", "koebenhavn": "København", "vejen": "Vejen", "varde": "Varde", "faxe": "Faxe", "kalundborg": "Kalundborg", "skive": "Skive", "gladsaxe": "Gladsaxe", "kongens-lyngby": "Kongens Lyngby", "holstebro": "Holstebro", "fredensborg": "Fredensborg", "nakskov": "Nakskov", "assens": "Assens", "hinnerup": "Hinnerup", "helsinge": "Helsinge", "middelfart": "Middelfart", "toender": "Tønder", "roenne": "Rønne", "hobro": "Hobro", "ebeltoft": "Ebeltoft", "thisted": "Thisted", "frederiksberg": "Frederiksberg", "gentofte": "Gentofte", "hvidovre": "Hvidovre", "hoersholm": "Hørsholm", "roedovre": "Rødovre", "ballerup": "Ballerup", "taarnby": "Tårnby", "fredericia": "Fredericia", "broendby": "Brøndby", "taastrup": "Taastrup", "hilleroed": "Hillerød", "herlev": "Herlev", "albertslund": "Albertslund", "glostrup": "Glostrup", "noerresundby": "Nørresundby", "ringsted": "Ringsted", "ishoej": "Ishøj", "smoerumnedre": "Smørumnedre", "birkeroed": "Birkerød", "farum": "Farum", "vallensbaek": "Vallensbæk", "solroed-strand": "Solrød Strand", "hedehusene": "Hedehusene", "nyborg": "Nyborg", "ikast": "Ikast", "lilleroed": "Lillerød", "korsoer": "Korsør", "grenaa": "Grenaa", "odder": "Odder", "vaerloese": "Værløse", "haslev": "Haslev", "frederiksvaerk": "Frederiksværk", "broenderslev": "Brønderslev", "dragoer": "Dragør", "jyllinge": "Jyllinge", "lystrup": "Lystrup", "struer": "Struer", "stoevring": "Støvring", "humlebaek": "Humlebæk", "grindsted": "Grindsted", "beder-malling": "Beder-Malling", "galten": "Galten", "saeby": "Sæby", "nykoebing-mors": "Nykøbing Mors", "nivaa": "Nivå", "aars": "Aars", "loegten": "Løgten", "hundested": "Hundested", "hoerning": "Hørning", "hadsten": "Hadsten", "soroe": "Sorø", "ribe": "Ribe"}
LOCAL_S = {
 "dst_bol102": ("Danmarks Statistik: BOL102, boliger efter område og opvarmning (2026)", "https://www.statistikbanken.dk/BOL102"),
 "dst_bol101": ("Danmarks Statistik: BOL101, boliger efter opførelsesår og udlejningsforhold (2026)", "https://www.statistikbanken.dk/BOL101"),
 "dst_bygb50": ("Danmarks Statistik: BYGB50, bygninger efter tagdækningsmateriale (2026)", "https://www.statistikbanken.dk/BYGB50"),
 "dst_by3": ("Danmarks Statistik: BY3, folketal i byområder 1. januar 2026", "https://www.statistikbanken.dk/BY3"),
 "pvgis": ("PVGIS 5.3, EU-Kommissionens Joint Research Centre", "https://re.jrc.ec.europa.eu/pvg_tools/en/"),
 "bolius_mont": ("Bolius: placering og montering af solceller", "https://www.bolius.dk/placering-og-montering-af-solceller-27566"),
 "bolius_asb": ("Bolius: pas på asbest i taget (ajourført 10/2 2025)", "https://www.bolius.dk/pas-paa-asbest-i-taget-3412"),
 "se_moeder": ("SparEnergi: gratis rådgivning om varmepumper, efteråret 2026 (opdateret 22/10 2026)", "https://sparenergi.dk/privat/overvejer-du-skifte-dit-gamle-fyr-ud-med-en-varmepumpe"),
 "vej_elm": ("Vejle Kommune: energivenlig bolig, lån en elmåler (opdateret 9/10 2026)", "https://www.vejle.dk/da/groent-liv/dine-groenne-valg/energivenlig-bolig/"),
 "vej_varme": ("Vejle Kommune: varme (9 fjernvarmeværker og 1 naturgasselskab)", "https://www.vejle.dk/da/service-og-selvbetjening/borger/bolig-byggeri-og-forsyning/forsyning-og-energi/varme/"),
 "ran_bolig": ("Randers Kommune: bæredygtige boliger (BedreBolig-rådgivere)", "https://www.randers.dk/udvikling-by-og-land/klima-og-energi/klimaliga/borgere-i-klimaliga/baeredygtige-boliger/"),
 "trefor_v": ("TREFOR/EWII: fjernvarme i Kolding", "https://www.trefor.dk/varme"),
 "tvis_kol": ("TVIS: fjernvarmeprojekt i Kolding (Almind, Vester Nebel, Viuf m.fl.)", "https://www.tvis.net/kolding/"),
 "ffyn_kul": ("Dansk Fjernvarme 23/4 2024: Fjernvarme Fyn lukker et af landets sidste kulværker", "https://danskfjernvarme.dk/aktuelt/nyheder/2024/fjernvarme-fyn-lukker-et-af-landets-sidste-kulvaerker"),
 "ramboll_meta": ("Rambøll: overskudsvarme fra Metas datacenter i Odense", "https://www.ramboll.com/da-dk/projekter/energi/meta-surplus-heat-to-district-heating"),
 "verdo_fv": ("Verdo: fjernvarme i Randers og Herning", "https://www.verdo.com/dk/privat/fjernvarme/"),
 "fjho": ("Fjernvarme Horsens: nøgletal", "https://fjernvarmehorsens.dk/"),
}
for c, p in PV.items():
    LOCAL_S[f"pv_{c}"] = (f"PVGIS 5.3-beregning for {NAMES[c]} (syd, 35°, 14 % tab)", p["url_syd"])
    LOCAL_S[f"pvo_{c}"] = (f"PVGIS 5.3-beregning for {NAMES[c]} (øst, 35°)", p["url_oest"])
    LOCAL_S[f"pvv_{c}"] = (f"PVGIS 5.3-beregning for {NAMES[c]} (vest, 35°)", p["url_vest"])

# Rækkefølge af sektioner pr. by (varieres, så siderne ikke er bygget ens)
SOL_ORDER = {
 "kolding": ["lokalt", "produktion", "tage", "boliger", "guides", "faq"],
 "vejle":   ["lokalt", "boliger", "produktion", "tage", "guides", "faq"],
 "esbjerg": ["lokalt", "tage", "produktion", "boliger", "faq", "guides"],
 "odense":  ["lokalt", "boliger", "tage", "produktion", "faq", "guides"],
 "aalborg": ["tage", "lokalt", "produktion", "boliger", "guides", "faq"],
 "randers": ["lokalt", "tage", "boliger", "produktion", "faq", "guides"],
 "horsens": ["produktion", "lokalt", "tage", "boliger", "guides", "faq"],
}
VP_ORDER = {
 "kolding": ["lokalt", "opvarmning", "lokale-byer", "pris", "guides", "faq"],
 "vejle":   ["lokalt", "lokale-byer", "opvarmning", "pris", "faq", "guides"],
 "esbjerg": ["opvarmning", "lokalt", "pris", "lokale-byer", "guides", "faq"],
 "odense":  ["opvarmning", "lokalt", "lokale-byer", "pris", "faq", "guides"],
 "aalborg": ["lokalt", "pris", "opvarmning", "lokale-byer", "guides", "faq"],
 "randers": ["lokale-byer", "lokalt", "opvarmning", "pris", "faq", "guides"],
 "horsens": ["pris", "opvarmning", "lokalt", "lokale-byer", "guides", "faq"],
}
FV_ORDER = {
 "kolding": ["status", "varmekilder", "priser", "andel", "billigst", "faq"],
 "vejle":   ["status", "andel", "priser", "billigst", "varmekilder", "faq"],
 "esbjerg": ["varmekilder", "status", "priser", "billigst", "andel", "faq"],
 "odense":  ["andel", "varmekilder", "priser", "status", "billigst", "faq"],
 "aalborg": ["status", "priser", "varmekilder", "billigst", "andel", "faq"],
 "randers": ["status", "priser", "billigst", "andel", "varmekilder", "faq"],
 "horsens": ["priser", "billigst", "varmekilder", "andel", "status", "faq"],
}

# ---------- solceller: produktion (PVGIS) ----------
def _pv(c):
    p = PV[c]; return p, p["syd"] * 6, p["months"][5] * 6, p["months"][11] * 6
SOL_PROD = {
 "kolding": ("Så meget strøm giver solceller i Kolding",
   lambda: f"Ved Kolding Fjord giver et sydvendt anlæg med 35° hældning ca. <strong>{tal(PV['kolding']['syd'])} kWh pr. kWp om året</strong> ifølge PVGIS. Et typisk 6 kWp-anlæg på et parcelhus i Kolding ender dermed på omkring {tal(PV['kolding']['syd']*6)} kWh, så længe taget ikke ligger i skygge."),
 "vejle": ("Solceller i Vejle: syd, øst eller vest?",
   lambda: f"Vender dit tag ikke mod syd? PVGIS viser, hvad retningen betyder i Vejle: syd giver ca. {tal(PV['vejle']['syd'])} kWh pr. kWp om året, mens øst og vest giver omkring {tal(PV['vejle']['oest'])}-{tal(PV['vejle']['vest'])} kWh. Det er en nedgang på ca. {round(100*(1-PV['vejle']['oest']/PV['vejle']['syd']))} %, men øst-vest fordeler til gengæld produktionen over flere timer af dagen."),
 "esbjerg": ("Mere sol ved Vestkysten: produktion i Esbjerg",
   lambda: f"Esbjerg har {rk(lambda x: PV[x]['syd'], 'esbjerg', 'højeste')} beregnede produktion af de {nw()} byer på dette site: ca. <strong>{tal(PV['esbjerg']['syd'])} kWh pr. kWp om året</strong> for et sydvendt anlæg på 35° (PVGIS). For et 6 kWp-anlæg svarer det til ca. {tal(PV['esbjerg']['syd']*6)} kWh. Husk dog Esbjerg Kommunes krav til, hvordan anlægget skal ligge på taget."),
 "odense": ("Solcellernes produktion i Odense måned for måned",
   lambda: f"I Odense beregner PVGIS ca. {tal(PV['odense']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning. Men fordelingen over året er skæv: et 6 kWp-anlæg giver ca. <strong>{tal(PV['odense']['months'][5]*6)} kWh i juni</strong>, men kun ca. {tal(PV['odense']['months'][11]*6)} kWh i december. Med fjernvarme, som næsten alle i Odense har, bruges solstrømmen ikke til varme, men til husholdning, elbil eller et batteri."),
 "aalborg": ("Giver solceller mindre strøm i Aalborg end sydpå?",
   lambda: f"Nej, ikke målbart. PVGIS giver Aalborg ca. {tal(PV['aalborg']['syd'])} kWh pr. kWp om året for et sydvendt anlæg på 35°. Det er mere end i Kolding ({tal(PV['kolding']['syd'])} kWh) og Vejle ({tal(PV['vejle']['syd'])} kWh). Nordjylland har lange sommerdage, og juni giver her {rk(lambda x: PV[x]['months'][5], 'aalborg', 'højeste')} månedsproduktion af de {nw()} byer: ca. {tal(PV['aalborg']['months'][5]*6)} kWh fra 6 kWp."),
 "randers": ("Forventet elproduktion fra solceller i Randers",
   lambda: f"For et sydvendt tag i Randers beregner PVGIS ca. {tal(PV['randers']['syd'])} kWh pr. kWp om året. PVGIS' optimale hældning i Randers er {PV['randers']['opt_angle']}°, men den giver kun {PV['randers']['opt']-PV['randers']['syd']} kWh mere pr. kWp end 35°. Det er altså ikke værd at vinkle panelerne op på stativer for at jagte de sidste kilowatttimer."),
 "horsens": ("Hvad producerer 6 kWp i Horsens om året?",
   lambda: f"Ca. <strong>{tal(PV['horsens']['syd']*6)} kWh</strong>, hvis taget vender mod syd med 35° hældning. Det viser en PVGIS-beregning for Horsens ({tal(PV['horsens']['syd'])} kWh pr. kWp). Vender taget mod øst, er tallet ca. {tal(PV['horsens']['oest']*6)} kWh. Brug Horsens Kommunes gratis SolarSim til at regne på netop dit tag, før du sammenligner tilbud."),
}

# ---------- solceller: tage (DST BYGB50 + Bolius) ----------
SOL_ROOF = {
 "kolding": ("Tagene i Kolding: betontagsten er mest udbredt",
   lambda: f"Betontagsten (cementsten) ligger på {rp('kolding','08')} af parcel- og rækkehusene i Kolding Kommune mod {rp('dk','08')} i hele landet. Bolius beskriver, at beslag på tegl- og betontegltage fastgøres i lægter eller spær med ansatsskruer eller tagkroge, og at stenene skal tilpasses, så taget forbliver tæt.",
   ["dst_bygb50", "bolius_mont"]),
 "vejle": ("Hvilke tage har husene i Vejle?",
   lambda: f"Hvert tredje parcel- og rækkehus i Vejle Kommune har betontagsten ({rp('vejle','08')}), og kun {rp('vejle','10')} har tegl, mod {rp('dk','10')} på landsplan. Bolius anbefaler at få vurderet tagets stand og bæreevne, før panelerne kommer op.",
   ["dst_bygb50", "dst_bol101", "bolius_mont"]),
 "esbjerg": ("Tegl, beton og eternit: tagene i Esbjerg",
   lambda: f"Tre tagtyper deler næsten husene i Esbjerg Kommune mellem sig: tegl ({rp('esbjerg','10')}), betontagsten ({rp('esbjerg','08')}) og fibercement/eternit ({rp('esbjerg','06')}). På tegl og skifer kræver kommuneplanen, at rækker af sten ved top, bund og sider holdes fri, så kend din tagtype, før du får tilbud.",
   ["dst_bygb50", "esb_sol"]),
 "odense": ("Tegltage dominerer i Odense",
   lambda: f"{rp('odense','10')} af parcel- og rækkehusene i Odense Kommune har tegltag. Det er {rk(lambda x: ROOF[x]['T']['10'] / ROOF[x]['tot'], 'odense', 'højeste')} andel af de {nw()} byer og langt over landsgennemsnittet på {rp('dk','10')}. Bolius beskriver to måder at montere på tegl: tagkroge, der går ind under stenene, eller ansatsskruer gennem tagbeklædningen. Tagkroge tager længere tid, fordi teglene skal tilpasses for at holde tæt.",
   ["dst_bygb50", "bolius_mont"]),
 "aalborg": ("Eternittage i Aalborg: det skal du vide før solceller",
   lambda: f"Aalborg Kommune har {rk(lambda x: ROOF[x]['T']['06'] / ROOF[x]['tot'], 'aalborg', 'største')} andel af fibercementtage blandt de {nw()} byer: {rp('aalborg','06')} af parcel- og rækkehusene har et tag, som Danmarks Statistik registrerer som fibercement inkl. asbest. Dansk Eternit havde fabrik i Aalborg, og ifølge Bolius indeholder bølge- og kunstskiferplader fra før 1984 næsten altid asbest. Det er tilladt at montere solceller på et asbesttag, hvis monteringen kun kræver, at der bores huller i pladerne.",
   ["dst_bygb50", "bolius_asb"]),
 "randers": ("Fibercement er det mest almindelige tag i Randers",
   lambda: f"{rp('randers','06')} af parcel- og rækkehusene i Randers Kommune har tag af fibercement (eternit), mod {rp('dk','06')} i hele landet. Bølgetage er lette konstruktioner, og Bolius skriver, at lægter og spær derfor måske skal forstærkes. Få leverandøren eller en ingeniør til at regne på det, og husk, at plader fra før 1984 næsten altid indeholder asbest.",
   ["dst_bygb50", "bolius_mont", "bolius_asb"]),
 "horsens": ("Tagene i Horsens Kommune",
   lambda: f"I Horsens Kommune er fibercement ({rp('horsens','06')}), betontagsten ({rp('horsens','08')}) og tegl ({rp('horsens','10')}) de tre store tagtyper. Har dit hus tagpap med hældning, som {rp('horsens','04')} har, skal gennembrydningerne tætnes ekstra omhyggeligt ifølge Bolius. Skal taget alligevel skiftes inden for 10-15 år, anbefaler Bolius at overveje at gøre det først.",
   ["dst_bygb50", "bolius_mont"]),
}

# ---------- solceller: boligerne (DST BOL101/BY3) ----------
def _st(c): return STOCK[c]
SOL_HOMES = {
 "kolding": lambda: f"I Kolding Kommune er der {tal(STOCK['kolding']['parcel'])} beboede parcel- og stuehuse og {tal(STOCK['kolding']['raekke'])} række-, kæde- og dobbelthuse. {pct(STOCK['kolding']['ejer'],STOCK['kolding']['tot'])} bebos af ejeren. Ud over Kolding by gælder siden også Vamdrup, Christiansfeld, Lunderskov, Sønder Bjert og Vester Nebel, der alle hører under Kolding Kommunes regler for solceller.",
 "vejle": lambda: f"Vejle Kommune har {tal(STOCK['vejle']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['vejle']['B']['2000+'],STOCK['vejle']['tot'])} er bygget i 2000 eller senere. Kun {above(lambda x: STOCK[x]['B']['2000+'] / STOCK[x]['tot'], 'vejle')} har en højere andel af nyere huse blandt de {nw()} byer på dette site. Kommunens regler gælder også i Børkop, Give, Jelling, Brejning og Egtved.",
 "esbjerg": lambda: f"{pct(STOCK['esbjerg']['B']['1960-1979'],STOCK['esbjerg']['tot'])} af de {tal(STOCK['esbjerg']['tot'])} beboede parcel- og rækkehuse i Esbjerg Kommune er opført 1960-1979, {rk(lambda x: STOCK[x]['B']['1960-1979'] / STOCK[x]['tot'], 'esbjerg', 'største')} andel af de {nw()} byer. Bolius anbefaler at sikre, at taget har tilstrækkelig restlevetid, før solcellerne monteres. Siden gælder også Ribe, Bramming, Tjæreborg, Gørding og Tarp.",
 "odense": lambda: f"Odense skiller sig ud ved de mange rækkehuse: {tal(STOCK['odense']['raekke'])} af kommunens {tal(STOCK['odense']['tot'])} beboede parcel- og rækkehuse er række-, kæde- eller dobbelthuse ({pct(STOCK['odense']['raekke'],STOCK['odense']['tot'])}). Odense Kommune kræver tilladelse eller dispensation, hvis en lokalplan, byplanvedtægt eller servitut regulerer solceller eller tagets udseende. Siden gælder også Bellinge, Sankt Klemens, Fraugde og Over Holluf.",
 "aalborg": lambda: f"Aalborg Kommune har {tal(STOCK['aalborg']['tot'])} beboede parcel- og rækkehuse, kun overgået af Aarhus blandt kommunerne på dette site. Siden gælder hele kommunen: Aalborg og Nørresundby ({tal(town('aalborg','Nørresundby'))} indbyggere) og forstæder som Svenstrup, Klarup, Vodskov og Gistrup samt Nibe.",
 "randers": lambda: f"I Randers Kommune er {pct(STOCK['randers']['ejer'],STOCK['randers']['tot'])} af de {tal(STOCK['randers']['tot'])} beboede parcel- og rækkehuse ejerboliger, og {pct(STOCK['randers']['B']['før 1960'],STOCK['randers']['tot'])} er bygget før 1960. Har huset bevaringsværdi 1-3 i et kulturmiljø, giver Randers Kommune som udgangspunkt ikke tilladelse til solceller. Siden gælder også Assentoft, Langå, Stevnstrup og Spentrup.",
 "horsens": lambda: f"Horsens har {rk(_EJ, 'horsens', 'højeste')} andel ejerboliger af de {nw()} kommuner: {pct(STOCK['horsens']['ejer'],STOCK['horsens']['tot'])} af de {tal(STOCK['horsens']['tot'])} beboede parcel- og rækkehuse bebos af ejeren. {pct(STOCK['horsens']['B']['2000+'],STOCK['horsens']['tot'])} er bygget i 2000 eller senere. Siden gælder også Brædstrup, Lund, Egebjerg, Østbirk og Gedved.",
}
SOL_HOMES_H = {
 "kolding": "Boliger og byer i Kolding Kommune", "vejle": "Nyere huse i Vejle Kommune", "esbjerg": "Huse fra 60'erne og 70'erne i Esbjerg",
 "odense": "Rækkehuse og parcelhuse i Odense", "aalborg": "Fra Nørresundby til Nibe", "randers": "Ejerboliger i Randers Kommune", "horsens": "Ejerboliger i Horsens Kommune",
}
# ekstra, datadrevne FAQ (solceller)
SOL_XFAQ = {
 "kolding": [("Hvor meget strøm giver et 6 kWp-anlæg i Kolding?", lambda: f"Ca. {tal(PV['kolding']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS. På et øst- eller vestvendt tag er det ca. {tal(PV['kolding']['oest']*6)}-{tal(PV['kolding']['vest']*6)} kWh.", ["pv_kolding", "pvo_kolding"]),
             ("Kan man sætte solceller på betontagsten?", lambda: "Ja. Bolius beskriver, at beslag på tegl- og betontegltage fastgøres i taglægter eller spær med ansatsskruer eller tagkroge. Det er det mest udbredte tag i Kolding Kommune.", ["bolius_mont", "dst_bygb50"])],
 "vejle": [("Kan det betale sig med solceller på et øst-vest-tag i Vejle?", lambda: f"Øst og vest giver ca. {tal(PV['vejle']['oest'])}-{tal(PV['vejle']['vest'])} kWh pr. kWp om året i Vejle mod {tal(PV['vejle']['syd'])} kWh mod syd (PVGIS). Bolius skriver, at øst- eller vestvendt kan gå an, mens nordvendt er udelukket.", ["pvo_vejle", "pv_vejle", "bolius_mont"])],
 "esbjerg": [("Hvor meget producerer solceller i Esbjerg?", lambda: f"PVGIS beregner ca. {tal(PV['esbjerg']['syd'])} kWh pr. kWp om året for et sydvendt anlæg på 35°, svarende til ca. {tal(PV['esbjerg']['syd']*6)} kWh for 6 kWp.", ["pv_esbjerg"])],
 "odense": [("Hvor meget strøm giver solceller i Odense om vinteren?", lambda: f"Meget lidt. Et sydvendt 6 kWp-anlæg giver ca. {tal(PV['odense']['months'][11]*6)} kWh i december og ca. {tal(PV['odense']['months'][0]*6)} kWh i januar, mod ca. {tal(PV['odense']['months'][5]*6)} kWh i juni (PVGIS).", ["pv_odense"]),
            ("Kan man få solceller på et tegltag i Odense?", lambda: "Ja. Ifølge Bolius monteres beslagene med tagkroge under stenene eller med ansatsskruer, og teglene skal tilpasses, så taget holder tæt. Tjek også Odense Kommunes regler, hvis huset har bevaringsværdi.", ["bolius_mont", "ode_sol"])],
 "aalborg": [("Må jeg sætte solceller på et eternittag med asbest i Aalborg?", lambda: "Ja, hvis monteringen kun kræver, at der bores huller i pladerne. Du må ikke skære, ridse eller knække pladerne. Bølgetage kan desuden kræve, at lægter og spær forstærkes.", ["bolius_asb", "bolius_mont"])],
 "randers": [("Hvordan ved jeg, om mit eternittag i Randers indeholder asbest?", lambda: "Bolius skriver, at plader fra før 1984 næsten altid indeholder asbest, at plader fra 1984-1990 kan gøre det, og at plader fra efter 1990 er asbestfri. Nummeret på pladens yderside kan også afsløre det.", ["bolius_asb"])],
 "horsens": [("Hvor meget strøm giver solceller i Horsens?", lambda: f"PVGIS beregner ca. {tal(PV['horsens']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning. Et 6 kWp-anlæg giver dermed omkring {tal(PV['horsens']['syd']*6)} kWh.", ["pv_horsens"])],
}

# ---------- varmepumpe: opvarmning (DST BOL102) ----------
VP_HEAT = {
 "kolding": ("Sådan varmes husene op i Kolding Kommune",
   lambda: f"{hp('kolding','FJ')} af de beboede parcel- og rækkehuse i Kolding Kommune har fjernvarme. Naturgas er næststørst med {tal(HEAT['kolding']['CN'])} huse ({hp('kolding','CN',1)}). I Christiansfeld er udvidelsen af fjernvarmen til naturgaskunderne opgivet. {tal(HEAT['kolding']['VP'])} huse har allerede en varmepumpe."),
 "vejle": ("Mange varmepumper i Vejle Kommune",
   lambda: f"{tal(HEAT['vejle']['VP'])} beboede parcel- og rækkehuse i Vejle Kommune varmes op med varmepumpe. Det er {hp('vejle','VP',1)} og {rk(lambda x: HEAT[x]['VP'] / hs(x), 'vejle', 'højeste')} andel af de {nw()} byer, mod {hp('dk','VP',1)} på landsplan. Samtidig har {tal(HEAT['vejle']['CN']+HEAT['vejle']['CO'])} huse stadig gas- eller oliefyr, og det er dem, kommunens fjernvarmeudrulning frem mod 2028 handler om."),
 "esbjerg": ("Fire ud af fem huse har fjernvarme i Esbjerg Kommune",
   lambda: f"{hp('esbjerg','FJ')} af de beboede parcel- og rækkehuse i Esbjerg Kommune har fjernvarme. Tilbage står ca. {tal(HEAT['esbjerg']['CO']+HEAT['esbjerg']['CN']+HEAT['esbjerg']['ELV'])} huse med olie, naturgas eller elvarme. Det er dem, en luft til vand-varmepumpe og Varmepumpepuljen er relevant for."),
 "odense": ("Luft til vand-varmepumpe i Odense: kun få huse uden fjernvarme",
   lambda: f"I Odense Kommune har {hp('odense','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, {rk(lambda x: HEAT[x]['FJ'] / hs(x), 'odense', 'højeste')} andel af de {nw()} byer. Kun {tal(HEAT['odense']['CO'])} huse har oliefyr, {tal(HEAT['odense']['CN'])} har naturgas, og {tal(HEAT['odense']['VP'])} har varmepumpe. En luft til vand-varmepumpe er derfor kun aktuel for få huse i Odense, primært uden for fjernvarmenettet."),
 "aalborg": ("Opvarmning i Aalborg Kommune i tal",
   lambda: f"{hp('aalborg','FJ')} af de beboede parcel- og rækkehuse i Aalborg Kommune har fjernvarme. {tal(HEAT['aalborg']['CO'])} huse har stadig oliefyr, flere end naturgas ({tal(HEAT['aalborg']['CN'])}). Kommunen udbygger ikke fjernvarmen yderligere lige nu og peger selv på varmepumper i områderne uden for nettet."),
 "randers": ("Randers har mange gas- og oliefyr tilbage",
   lambda: f"Kun {hp('randers','FJ')} af de beboede parcel- og rækkehuse i Randers Kommune har fjernvarme, {rk(lambda x: HEAT[x]['FJ'] / hs(x), 'randers', 'laveste', rev=True)} andel af de {nw()} byer. {tal(HEAT['randers']['CN'])} huse har naturgas, og {tal(HEAT['randers']['CO'])} har oliefyr ({hp('randers','CO',1)}, kun {above(lambda x: HEAT[x]['CO'] / hs(x), 'randers')} har en højere andel blandt byerne på sitet). Verdo udbygger lige nu i Assentoft, Harridslev, Stevnstrup og Spentrup. Uden for de byer er en varmepumpe alternativet."),
 "horsens": ("Opvarmningen af husene i Horsens Kommune",
   lambda: f"{hp('horsens','FJ')} af de beboede parcel- og rækkehuse i Horsens Kommune har fjernvarme efter Fjernvarme Horsens' store udbygning. {tal(HEAT['horsens']['VP'])} huse har varmepumpe, mens {tal(HEAT['horsens']['CN'])} stadig har naturgas og {tal(HEAT['horsens']['CO'])} oliefyr."),
}
VP_HEAT_ROWS = [("FJ", "Fjernvarme"), ("CN", "Naturgas (centralvarme)"), ("CO", "Oliefyr (centralvarme)"), ("VP", "Varmepumpe"), ("CA", "Centralvarme, anden kilde (fx træpiller)"), ("ELV", "Elvarme")]
# Lokale rådgivningstilbud, kun hvor kommunen eller Energistyrelsen har et konkret tilbud
VP_ADVICE = {
 "kolding": ("Energistyrelsens rådgivere holder et online møde om varmepumper for Kolding Kommune den <strong>3. november 2026</strong>. Tidspunkt og tilmelding offentliggøres på SparEnergi.", ["se_moeder"]),
 "vejle": ("Vejle Kommune låner en gratis elmåler ud (1 uge, 1 pr. husstand) hos Teknik og Miljø, så du kan måle dit forbrug, før du regner på en varmepumpe. Kommunen har 9 lokale fjernvarmeværker og 1 naturgasselskab.", ["vej_elm", "vej_varme"]),
 "randers": ("Randers Kommune henviser til Energistyrelsens BedreBolig-rådgivere, som kan gennemgå dit hus, før du vælger varmekilde. Foldere ligger på Randers Bibliotek og i Borgerservice.", ["ran_bolig"]),
}
# By for by: kun byer, hvor fjernvarmestatus står i en kilde. (by, status, kilder)
VP_TOWNS = {
 "kolding": [("Kolding", "Fjernvarme fra TREFOR Varme", ["trefor_v", "ft_pris"]),
             ("Vamdrup", "Eget værk: Vamdrup Fjernvarme", ["ft_pris"]),
             ("Christiansfeld", "Eget værk, men udvidelsen til naturgaskunderne er opgivet", ["kol_chr"]),
             ("Vester Nebel", "Fik fjernvarme via TVIS og TREFOR i 2024", ["tvis_kol"]),
             ("Almind", "Fik fjernvarme via TVIS og TREFOR i 2024", ["tvis_kol"]),
             ("Viuf", "Fik fjernvarme via TVIS og TREFOR i 2024", ["tvis_kol"])],
 "vejle":   [("Vejle", "Vejle Fjernvarme, primært overskudsvarme fra TVIS", ["vej_fv", "ft_pris"]),
             ("Give", "Eget værk: Give Fjernvarme", ["ft_pris"]),
             ("Jelling", "Eget værk: Jelling Varmeværk", ["ft_pris"]),
             ("Egtved", "Eget værk: Egtved Varmeværk", ["ft_pris"])],
 "esbjerg": [("Esbjerg", "DIN Forsyning", ["esb_fv"]),
             ("Ribe", "Eget værk: Ribe Fjernvarme", ["ft_pris"]),
             ("Bramming", "Eget værk: Bramming Fjernvarme", ["ft_pris"]),
             ("Tjæreborg", "DIN Forsyning", ["esb_fv"]),
             ("Gørding", "Eget værk: Gørding Varmeværk", ["ft_pris"]),
             ("Tarp", "DIN Forsyning", ["esb_fv"])],
 "odense":  [("Odense", "Fjernvarme Fyn", ["ode_fv", "ft_pris"])],
 "aalborg": [("Aalborg", "Aalborg Varme (Aalborg Forsyning)", ["aal_forsyning", "ft_pris"]),
             ("Nibe", "Eget værk: Nibe Varmeværk", ["ft_pris"])],
 "randers": [("Randers", "Verdo Varme", ["verdo_fv", "ft_pris"]),
             ("Assentoft", "Verdo udbygger, åben for tilmelding", ["verdo_omr"]),
             ("Langå", "Eget værk: Langå Varmeværk", ["ft_pris"]),
             ("Stevnstrup", "Verdo udbygger, åben for tilmelding", ["verdo_omr"]),
             ("Spentrup", "Under udbygning, over 580 tilmeldt", ["ran_fv", "verdo_omr"]),
             ("Harridslev", "Verdo udbygger, åben for tilmelding", ["verdo_omr"])],
 "horsens": [("Horsens", "Fjernvarme Horsens", ["fjho", "ft_pris"]),
             ("Brædstrup", "Eget værk: Brædstrup Fjernvarme", ["ft_pris"]),
             ("Østbirk", "Eget værk: Østbirk Varmeværk", ["ft_pris"]),
             ("Hovedgård", "Eget værk: Hovedgård Fjernvarme", ["ft_pris"])],
}
VP_TOWNS_NOTE = {
 "kolding": "Bor du i en af de mindre byer som Lunderskov eller Sønder Bjert, så tjek adressen på Kolding Kommunes kort over fjernvarme- og naturgasområder.",
 "vejle": "Bor du i fx Børkop, Brejning eller Bredsten, så tjek kommunens fjernvarmekort med de gule, blå og grønne områder.",
 "esbjerg": "Andrup og Egebæk ligger tæt på Esbjerg by. Tjek adressen hos DIN Forsyning eller på Plandata.dk.",
 "odense": "Bor du i Bellinge, Sankt Klemens, Fraugde eller en af landsbyerne, så tjek adressen hos Fjernvarme Fyn. Selskabet skriver, at de fleste store bebyggede områder er ved at være forbundne.",
 "aalborg": "I varmeplanen blev Hostrup, St. Restrup og Nr. Kongerslev screenet, men kun Ajstrup konverteres. Bor du i fx Svenstrup, Klarup eller Vodskov, så tjek adressen hos Aalborg Forsyning.",
 "randers": "Fårup, Øster Bjerregrav og de mindre landsbyer står ikke på Verdos liste over nye områder pr. oktober 2026.",
 "horsens": "Lund, Egebjerg, Gedved og Hatting: tjek adressen hos Fjernvarme Horsens eller på Plandata.dk.",
}
VP_XFAQ = {
 "kolding": [("Hvor mange huse i Kolding Kommune har stadig gasfyr?", lambda: f"Ifølge Danmarks Statistik havde {tal(HEAT['kolding']['CN'])} beboede parcel- og rækkehuse naturgas som opvarmning i 2026, og {tal(HEAT['kolding']['CO'])} havde oliefyr.", ["dst_bol102"])],
 "vejle": [("Hvor mange i Vejle har varmepumpe?", lambda: f"{tal(HEAT['vejle']['VP'])} beboede parcel- og rækkehuse i Vejle Kommune er registreret med varmepumpe ({hp('vejle','VP',1)}) ifølge Danmarks Statistik, 2026.", ["dst_bol102"])],
 "esbjerg": [("Hvor mange huse i Esbjerg Kommune har ikke fjernvarme?", lambda: f"Ca. {tal(hs('esbjerg')-HEAT['esbjerg']['FJ'])} af {tal(hs('esbjerg'))} beboede parcel- og rækkehuse ({pct(hs('esbjerg')-HEAT['esbjerg']['FJ'],hs('esbjerg'))}) ifølge Danmarks Statistik, 2026. Heraf har {tal(HEAT['esbjerg']['VP'])} allerede varmepumpe.", ["dst_bol102"])],
 "odense": [("Er der stadig oliefyr i Odense?", lambda: f"Kun få. Danmarks Statistik registrerer {tal(HEAT['odense']['CO'])} beboede parcel- og rækkehuse med oliefyr i Odense Kommune i 2026, ud af {tal(hs('odense'))}.", ["dst_bol102"]),
            ("Hvad koster en luft til vand-varmepumpe i Odense?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. Vi har ikke fundet kilder med en særlig Odense-pris. Med så høj fjernvarmeandel er en luft til vand-varmepumpe mest relevant uden for fjernvarmenettet; tjek Fjernvarme Fyns kort, før du køber.", ["se_vp", "es_vp", "ode_fv"])],
 "aalborg": [("Hvor mange huse i Aalborg Kommune har oliefyr?", lambda: f"{tal(HEAT['aalborg']['CO'])} beboede parcel- og rækkehuse ifølge Danmarks Statistik, 2026. {tal(HEAT['aalborg']['CN'])} har naturgas.", ["dst_bol102"])],
 "randers": [("Kan jeg skifte gas- eller oliefyret ud med fjernvarme i Randers?", lambda: f"Fjernvarmen dækker {hp('randers','FJ')} af husene i kommunen, mod {hp('dk','FJ')} på landsplan (Danmarks Statistik, 2026). Verdo har pr. oktober 2026 Assentoft, Harridslev, Stevnstrup og Spentrup åbne for tilmelding.", ["dst_bol102", "verdo_omr"])],
 "horsens": [("Hvor mange huse i Horsens Kommune har varmepumpe?", lambda: f"{tal(HEAT['horsens']['VP'])} beboede parcel- og rækkehuse ({hp('horsens','VP',1)}) ifølge Danmarks Statistik, 2026.", ["dst_bol102"])],
}

# ---------- fjernvarme-undersider ----------
FV_SOURCES = {
 "kolding": [("TREFOR Varme (i dag under EWII) leverer fjernvarmen i Kolding blandt andet ved at udnytte <strong>overskudsvarme fra raffinaderiet i Fredericia</strong> og varme fra affaldsforbrænding i Kolding.", ["trefor_v"]),
             ("I 2024 lagde TVIS en 4,7 km transmissionsledning fra Lyshøj Allé til Kokbjerg. Dermed kunne ca. <strong>1.900 boliger og virksomheder</strong> i Almind, Gravens, Ågård, Vester Nebel, Viuf og ved Kokbjerg få fjernvarme gennem TREFOR. Varmen blev leveret fra 10. september.", ["tvis_kol"])],
 "vejle": [("Den kollektive varme i Vejle Kommune leveres af <strong>9 lokale fjernvarmeværker</strong> og ét naturgasselskab.", ["vej_varme"]),
           ("Størstedelen af fjernvarmen er overskudsvarme leveret af TVIS, transmissionsselskabet i Trekantområdet.", ["vej_fv"])],
 "esbjerg": [("Det kulfyrede Esbjergværk blev taget ud af drift i sommeren 2024. Siden december 2024 har to <strong>havvandsvarmepumper</strong> på Esbjerg Havn (op til 70 MW) leveret grundlasten sammen med en elkedel og en fliskedel.", ["esb_fv"]),
             ("DIN Forsyning leverer til ca. 25.500 husstande i Esbjerg by, Varde, Alslev og Nordby på Fanø.", ["esb_fv"])],
 "odense": [("Fjernvarme Fyn slukkede for kullet på Fynsværket i <strong>april 2024</strong>. Blok 7 bygges om til gas og bruges kun på særligt kolde dage. Den fossile CO₂-udledning faldt fra ca. 900.000 tons i 2018 til ca. 400.000 tons i 2023.", ["ffyn_kul"]),
            ("En del af varmen kommer fra <strong>Metas datacenter i Tietgenbyen</strong>. Store ammoniakvarmepumper på ca. 45 MW hæver overskudsvarmen til 70-75 °C og sender den ud i Odenses fjernvarmenet.", ["ramboll_meta"])],
 "aalborg": [("Nordjyllandsværket skal udfases som kulfyret værk <strong>senest i 2028</strong>.", ["aal_ve"]),
             ("Aalborg Forsyning bygger derfor i Norbis Park en havvandsvarmepumpe, tre elkedler og et varmelager på 200.000 m³.", ["aal_forsyning"])],
 "randers": [("Verdo producerer fjernvarmen i Randers på <strong>Randers Kraftvarmeværk</strong>, der bruger certificeret bæredygtig biomasse i form af træflis og træpiller og laver el og varme på samme tid.", ["verdo_fv"]),
             ("I 2022 var produktionen i Randers baseret på 99,2 % vedvarende energi. Verdo undersøger blandt andet store varmepumper, overskudsvarme og geotermi til fremtiden.", ["verdo_fv"])],
 "horsens": [("Fjernvarme Horsens kalder sig Danmarks største forbrugerejede fjernvarmeselskab og producerede <strong>520.000 MWh varme i 2024</strong>.", ["fjho"]),
             ("Varmen kommer fra affaldsforbrænding og gasturbiner (45 MW varme), fire biomassekedler (60 MW), en elkedel og en varmepumpe (15 MW hver) samt overskudsvarme fra industri. Gascentraler dækker spids- og reservelast.", ["fjho"])],
}
FV_SHARE = {
 "kolding": lambda: f"{hp('kolding','FJ')} af de beboede parcel- og rækkehuse i Kolding Kommune har fjernvarme, mod {hp('dk','FJ')} i hele landet. Det efterlader {tal(hs('kolding')-HEAT['kolding']['FJ'])} huse med anden opvarmning, heraf {tal(HEAT['kolding']['CN'])} med naturgas.",
 "vejle": lambda: f"Vejle ligger præcis på landsgennemsnittet: {hp('vejle','FJ')} af de beboede parcel- og rækkehuse har fjernvarme. Til gengæld har {hp('vejle','VP',1)} varmepumpe, mere end i nogen af de andre {nw(1)} kommuner på dette site.",
 "esbjerg": lambda: f"{hp('esbjerg','FJ')} af husene i Esbjerg Kommune har fjernvarme. {tal(HEAT['esbjerg']['CO']+HEAT['esbjerg']['CN'])} huse har stadig olie- eller gasfyr, og {tal(HEAT['esbjerg']['VP'])} har varmepumpe.",
 "odense": lambda: f"I Odense Kommune har {hp('odense','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme. Kun {tal(hs('odense')-HEAT['odense']['FJ'])} huse i hele kommunen varmes op på anden måde, og {tal(HEAT['odense']['VP'])} af dem har varmepumpe.",
 "aalborg": lambda: f"{hp('aalborg','FJ')} af husene i Aalborg Kommune har fjernvarme. Når prisen hos Aalborg Varme er over gennemsnittet, rammer det derfor rigtig mange husstande.",
 "randers": lambda: f"Kun {hp('randers','FJ')} af husene i Randers Kommune har fjernvarme, {rk(lambda x: HEAT[x]['FJ'] / hs(x), 'randers', 'laveste', rev=True)} andel blandt de {nw()} byer på dette site. {tal(HEAT['randers']['CN']+HEAT['randers']['CO'])} huse har gas- eller oliefyr.",
 "horsens": lambda: f"{hp('horsens','FJ')} af de beboede parcel- og rækkehuse i Horsens Kommune har fjernvarme. {tal(HEAT['horsens']['VP'])} har varmepumpe, og {tal(HEAT['horsens']['CN']+HEAT['horsens']['CO'])} har stadig gas- eller oliefyr.",
}
FV_SOURCES_H = {
 "kolding": "Hvor kommer fjernvarmen i Kolding fra?", "vejle": "Vejles fjernvarme: TVIS og 9 lokale værker",
 "esbjerg": "Havvandsvarmepumper i stedet for kul", "odense": "Fra kul til datacentervarme i Odense",
 "aalborg": "Aalborgs fjernvarme efter kullet", "randers": "Biomasse fra Randers Kraftvarmeværk", "horsens": "Sådan laver Fjernvarme Horsens varmen",
}
# Hvilken bys reg-side får en note om ældre huse (DST BOL101)
def reg_age_note(c, kommune):
    """Returnerer (tekst, kildenøgler)."""
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    notes = {
        "kolding": (f"Godt hvert fjerde hus i kommunen ({pct(B['før 1960'], t)}) er fra før 1960. Står dit hus i en gammel bydel, så spørg om bevaringsværdi, før du bestiller.", []),
        "vejle": (f"{tal(B['2000+'])} af kommunens beboede huse er opført i 2000 eller senere. Bor du i en nyere udstykning, så tjek, om områdets lokalplan har krav til tage og facader.", []),
        "esbjerg": (f"Esbjerg Kommune har {tal(B['1960-1979'])} huse fra 1960-1979, {pct(B['1960-1979'], t)} af alle beboede parcel- og rækkehuse. Ifølge Bolius har mange parcelhuse fra 1960'erne og 1970'erne asbestholdige bølgeplade- eller kunstskifertage, så få taget vurderet, før panelerne skrues fast.", ["bolius_asb"]),
        "odense": (f"Odense har {tal(s['raekke'])} beboede række-, kæde- og dobbelthuse. Bor du i et af dem, så tjek også ejer- eller grundejerforeningens regler, ikke kun lokalplanen.", []),
        "aalborg": (f"Aalborg Kommune har {tal(t)} beboede parcel- og rækkehuse, og {pct(B['1960-1979'], t)} af dem er fra 1960-1979. Er dit tag fra den tid, så få det vurderet, før du bestiller.", []),
        "randers": (f"{pct(B['før 1960'], t)} af husene i Randers Kommune er bygget før 1960. Bor du i et ældre kvarter, så slå adressen op i kommunens lokalplaner.", []),
        "horsens": (f"Horsens har {rk(_EJ, 'horsens', 'største')} ejerandel blandt de {nw()} kommuner på sitet: {pct(s['ejer'], t)} af de beboede huse er ejerboliger. Som lejer skal du altid have udlejers accept først.", []),
    }
    return notes[c]

# ---------- daglig by-rutine 26. okt. 2026: Aarhus (93 % fjernvarme, ingen varmepumpe-byside) og Viborg ----------
SOL_ORDER.update({
 "aarhus": ["boliger", "lokalt", "tage", "produktion", "guides", "faq"],
 "viborg": ["lokalt", "produktion", "boliger", "tage", "faq", "guides"],
})
VP_ORDER.update({"viborg": ["lokale-byer", "opvarmning", "lokalt", "pris", "guides", "faq"]})
# Aarhus: varmepumpe-blokkene (lokalt, opvarmning, lokale-byer) bor på fjernvarmesiden
FV_ORDER.update({
 "aarhus": ["andel", "status", "priser", "lokalt", "opvarmning", "lokale-byer", "varmekilder", "billigst", "faq"],
 "viborg": ["status", "billigst", "priser", "varmekilder", "andel", "faq"],
})
def _flat(c): return ROOF[c]["T"]["02"] + ROOF[c]["T"]["04"]
SOL_PROD.update({
 "aarhus": ("Solceller i Aarhus: produktion fra forår til efterår",
   lambda: f"PVGIS beregner ca. {tal(PV['aarhus']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Aarhus. Fra april til august giver hvert kWp mindst {min(PV['aarhus']['months'][3:8])} kWh om måneden, mens november til februar tilsammen kun giver ca. {sum(PV['aarhus']['months'][i] for i in (10, 11, 0, 1))} kWh. Ligger panelerne på et fladt tag, må de ikke stå mere end 1 meter over tagfladen uden byggetilladelse."),
 "viborg": ("Giver solceller mindre i Viborg end ved kysten?",
   lambda: f"Lidt. Viborg får ca. {tal(PV['viborg']['syd'])} kWh pr. kWp om året for et sydvendt anlæg på 35° (PVGIS), {rk(lambda x: PV[x]['syd'], 'viborg', 'laveste', art='det', rev=True)} af de {nw()} byer på dette site. Esbjerg ved Vestkysten får {tal(PV['esbjerg']['syd'])} kWh. Forskellen er ca. {round(100*(1-PV['viborg']['syd']/PV['esbjerg']['syd']))} %, svarende til ca. {tal((PV['esbjerg']['syd']-PV['viborg']['syd'])*6)} kWh om året for et 6 kWp-anlæg. Tagets retning og skygge betyder mere end beliggenheden."),
})
SOL_PROD_SRC_NEW = {"aarhus": ["pv_aarhus", "aar_sol"], "viborg": ["pv_viborg", "pv_esbjerg"]}
SOL_ROOF.update({
 "aarhus": ("Mange flade tage og tagpaptage i Aarhus",
   lambda: f"Tegl er det mest udbredte tag i Aarhus Kommune ({rp('aarhus','10')}), men {pct(_flat('aarhus'), ROOF['aarhus']['tot'])} af parcel- og rækkehusene har fladt tag eller tagpap, mod {pct(_flat('dk'), ROOF['dk']['tot'])} på landsplan. På et fladt tag sættes panelerne typisk på stativ, og Aarhus Kommune kræver byggetilladelse, hvis anlægget står mere end 1 meter over tagfladen. Bolius skriver, at gennembrydninger i tagpap skal tætnes omhyggeligt.",
   ["dst_bygb50", "aar_sol", "bolius_mont"]),
 "viborg": ("Eternittage og ældre huse i Viborg",
   lambda: f"Fibercement (eternit) er det mest udbredte tag i Viborg Kommune: {rp('viborg','06')} af parcel- og rækkehusene mod {rp('dk','06')} i hele landet. {pct(STOCK['viborg']['B']['før 1960'] + STOCK['viborg']['B']['1960-1979'], STOCK['viborg']['tot'])} af husene er bygget før 1980, og ifølge Bolius indeholder bølge- og kunstskiferplader fra før 1984 næsten altid asbest. Få derfor tagets alder og stand vurderet, før leverandøren skruer beslagene fast.",
   ["dst_bygb50", "dst_bol101", "bolius_asb"]),
})
SOL_HOMES.update({
 "aarhus": lambda: f"Aarhus Kommune har {tal(STOCK['aarhus']['tot'])} beboede parcel- og rækkehuse, flest af de {nw()} kommuner på dette site, og {pct(STOCK['aarhus']['raekke'],STOCK['aarhus']['tot'])} af dem er række-, kæde- eller dobbelthuse. Bor du i et rækkehus, så tjek både lokalplanen og ejer- eller grundejerforeningens regler. Siden gælder hele kommunen, også Lystrup, Beder-Malling, Løgten, Mårslet og Solbjerg.",
 "viborg": lambda: f"{pct(STOCK['viborg']['B']['før 1960'],STOCK['viborg']['tot'])} af de {tal(STOCK['viborg']['tot'])} beboede parcel- og rækkehuse i Viborg Kommune er bygget før 1960, {rk(lambda x: STOCK[x]['B']['før 1960'] / STOCK[x]['tot'], 'viborg', 'største')} andel af de {nw()} byer. Er huset fredet eller registreret som bevaringsværdigt, skal du kontakte kommunen, før du går i gang. Siden gælder også Bjerringbro, Stoholm, Karup, Løgstrup og Frederiks.",
})
SOL_HOMES_SRC_NEW = {"viborg": ["vib_sol"]}
SOL_HOMES_H.update({"aarhus": "Rækkehuse og parcelhuse i Aarhus Kommune", "viborg": "Ældre huse i Viborg Kommune"})
SOL_XFAQ.update({
 "aarhus": [("Kan jeg sætte solceller på et fladt tag i Aarhus?", lambda: f"Ja. Står panelerne højst 1 meter over tagfladen, og overholder huset afstanden på 2,5 meter til skel, kræver det som udgangspunkt ikke byggetilladelse. {pct(_flat('aarhus'), ROOF['aarhus']['tot'])} af husene i kommunen har fladt tag eller tagpap.", ["aar_sol", "dst_bygb50"])],
 "viborg": [("Kan det betale sig med solceller på et øst-vest-tag i Viborg?", lambda: f"Et østvendt tag giver ca. {tal(PV['viborg']['oest'])} kWh pr. kWp om året i Viborg og et vestvendt ca. {tal(PV['viborg']['vest'])} kWh, mod {tal(PV['viborg']['syd'])} kWh mod syd (PVGIS). Det er ca. {round(100*(1-PV['viborg']['oest']/PV['viborg']['syd']))} % mindre, men produktionen fordeles over flere af dagens timer.", ["pvo_viborg", "pvv_viborg", "pv_viborg"])],
})
VP_HEAT.update({
 "aarhus": ("Fjernvarme dominerer i Aarhus Kommune",
   lambda: f"{hp('aarhus','FJ',1)} af de {tal(hs('aarhus'))} beboede parcel- og rækkehuse i Aarhus Kommune har fjernvarme. Kun {tal(HEAT['aarhus']['VP'])} har varmepumpe og {tal(HEAT['aarhus']['CO'])} oliefyr, og naturgas er stort set væk: Danmarks Statistik registrerer {tal(HEAT['aarhus']['CN'])} {'hus' if HEAT['aarhus']['CN'] == 1 else 'huse'} med naturgas."),
 "viborg": ("Mange oliefyr i Viborg: her passer en luft til vand-varmepumpe",
   lambda: f"{tal(HEAT['viborg']['CO'])} beboede parcel- og rækkehuse i Viborg Kommune ({hp('viborg','CO',1)}) varmes stadig op med oliefyr, {rk(lambda x: HEAT[x]['CO'] / hs(x), 'viborg', 'højeste')} andel af de {nw()} byer, og {tal(HEAT['viborg']['CN'])} ({hp('viborg','CN',1)}) har naturgas. {hp('viborg','FJ',1)} har fjernvarme, tæt på landsgennemsnittet på {hp('dk','FJ',1)}. Det er olie- og gasfyrene uden for fjernvarmeplanerne, som Varmepumpepuljen er rettet mod."),
})
VP_HEAT_SRC_NEW = {"viborg": ["se_vpp"]}
VP_ADVICE.update({
 "viborg": ("Energistyrelsens rådgivere holder et gratis møde om varmepumper i Viborg Kommune <strong>torsdag 29. oktober 2026 kl. 17-19</strong> i Østfjendshallen, Kalkværksvej 18, Mønsted.", ["se_moeder"]),
})
VP_TOWNS.update({
 "aarhus": [("Aarhus", "Kredsløb Fjernvarme", ["kredslob", "ft_pris"]),
            ("Lystrup", "Eget værk: Lystrup Fjernvarme", ["ft_pris"]),
            ("Løgten", "Eget værk: Løgten-Skødstrup Fjernvarmeværk", ["ft_pris"]),
            ("Sabro", "Ny transmissionsledning i Kredsløbs planforslag", ["aar_ff"]),
            ("Harlev", "Ny transmissionsledning i Kredsløbs planforslag", ["aar_ff"]),
            ("Lillering", "Undersøgt af Kredsløb, for lidt tilslutning: ikke varmeplansområde", ["aar_mr"]),
            ("Hørret", "Undersøgt af Kredsløb, for lidt tilslutning: ikke varmeplansområde", ["aar_mr"]),
            ("Fårup", "Undersøgt af Kredsløb, for lidt tilslutning: ikke varmeplansområde", ["aar_mr"])],
 "viborg": [("Viborg", "Viborg Varme, konverterer gasområder kvarter for kvarter", ["vib_slip", "ft_pris"]),
            ("Bjerringbro", "Gudenådalens Energiselskab", ["vib_strat", "ft_pris"]),
            ("Stoholm", "Eget værk: Stoholm Fjernvarmeværk", ["ft_pris"]),
            ("Karup", "Eget værk: Karup Varmeværk", ["ft_pris"]),
            ("Løgstrup", "Eget værk: Løgstrup Varmeværk", ["ft_pris"]),
            ("Ørum", "Eget værk: Ørum Varmeværk", ["ft_pris"]),
            ("Hammershøj", "Eget værk: Hammershøj Fjernvarmeværk", ["ft_pris"])],
})
VP_TOWNS_NOTE.update({
 "aarhus": "Bor du i Mårslet, Solbjerg, Hjortshøj eller Trige, så tjek adressen hos Kredsløb eller på Plandata.dk, før du søger tilskud.",
 "viborg": "Bor du i en mindre landsby uden eget værk, så tjek Viborg Kommunes varmeplan på Minimap og Viborg Varmes projektliste, før du vælger varmepumpe.",
})
VP_XFAQ.update({
 "aarhus": [("Hvor mange huse i Aarhus Kommune har ikke fjernvarme?", lambda: f"Ca. {tal(hs('aarhus')-HEAT['aarhus']['FJ'])} af {tal(hs('aarhus'))} beboede parcel- og rækkehuse ({pct(hs('aarhus')-HEAT['aarhus']['FJ'],hs('aarhus'),1)}) ifølge Danmarks Statistik, 2026. Heraf har {tal(HEAT['aarhus']['VP'])} allerede varmepumpe, og {tal(HEAT['aarhus']['CO'])} har oliefyr.", ["dst_bol102"])],
 "viborg": [("Hvor mange huse i Viborg Kommune har olie- eller gasfyr?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['viborg']['CO'])} beboede parcel- og rækkehuse med oliefyr og {tal(HEAT['viborg']['CN'])} med naturgas i 2026, ud af {tal(hs('viborg'))}. {tal(HEAT['viborg']['VP'])} har allerede varmepumpe.", ["dst_bol102"]),
  ("Hvad koster en luft til vand-varmepumpe i Viborg?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. Vi har ikke fundet kilder, der viser en særlig Viborg-pris. Skifter du olie, gas, el eller biokedel ud uden for fjernvarme og planlagt fjernvarme, gav Varmepumpepuljen 27.000 kr. i 2026. Puljen er lukket nu og forlænges i 2027.", ["se_vp", "es_vp", "vpp_faq", "se_vpp_luk", "kefm_vpp27"])],
})
FV_SOURCES.update({
 "aarhus": [("Aftalen om træpillevarme fra <strong>Studstrupværket</strong> udløber i 2030, og Kredsløb mister dermed 500 MW varmekapacitet. Kredsløbs eget halmfyrede kraftvarmeværk og affaldsforbrændingen skal fremover dække 45-50 % af varmen, resten skal være elbaseret.", ["aar_geo"]),
            ("Siden oktober 2025 har Kredsløb fået <strong>20 MW geotermisk varme</strong> fra Innargis anlæg i Skejby. I 2030 skal Innargi levere 111 MW fra tre anlæg: Skejby, Bautavej og Halmstadsgade.", ["aar_geo"]),
            ("Ved <strong>Egå Renseanlæg</strong> skal en spildevandsvarmepumpe på 8 MW anlægges fra november 2026 til februar 2028. En større spildevandsvarmepumpe på 23 MW ved Aarhus ReWater er udskudt til 2037.", ["aar_egaa", "aar_ff"])],
 "viborg": [("Viborg Varme har ca. 12.500 kunder. Varmen kommer i dag bl.a. fra en luft til vand-varmepumpe på 15 MW, en grundvands- og søvarmepumpe på 6 MW, en elkedel på 50 MW og gaskedler på 90 MW.", ["vib_df"]),
            ("Fra andet halvår 2027 begynder Viborg Varme at modtage <strong>overskudsvarme fra Apples datacenter</strong> og Energinets transformerstation i Tjele, først 12 MW og forventet 24,5 MW inden 2030. Varmen sendes 4,5 km til Taphede.", ["vib_df"])],
})
FV_SHARE.update({
 "aarhus": lambda: f"{hp('aarhus','FJ',1)} af de beboede parcel- og rækkehuse i Aarhus Kommune har fjernvarme. Kun {above(_hf('FJ'), 'aarhus')} har en højere andel blandt de {nw()} byer på dette site. Det efterlader ca. {tal(hs('aarhus')-HEAT['aarhus']['FJ'])} huse med anden opvarmning, heraf {tal(HEAT['aarhus']['VP'])} med varmepumpe.",
 "viborg": lambda: f"{hp('viborg','FJ',1)} af de beboede parcel- og rækkehuse i Viborg Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['viborg']['CN']+HEAT['viborg']['CO'])} huse har gas- eller oliefyr, og {tal(HEAT['viborg']['VP'])} har varmepumpe.",
})
FV_SOURCES_H.update({"aarhus": "Aarhus efter Studstrupværket: geotermi og varmepumper", "viborg": "Overskudsvarme fra Apple og Tjele til Viborg"})
_reg_age_old = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "aarhus":
        return (f"Aarhus Kommune har {tal(s['raekke'])} beboede række-, kæde- og dobbelthuse ({pct(s['raekke'], t)} af alle parcel- og rækkehuse). Bor du i et af dem, så tjek også bebyggelsens lokalplan og ejer- eller grundejerforeningens regler for tagene.", [])
    if c == "viborg":
        return (f"{pct(B['før 1960'], t)} af husene i Viborg Kommune er bygget før 1960, {rk(lambda x: STOCK[x]['B']['før 1960'] / STOCK[x]['tot'], 'viborg', 'største')} andel af de {nw()} byer på sitet. Er dit hus registreret som bevaringsværdigt, så kontakt kommunen, før du går i gang.", ["vib_sol"])
    return _reg_age_old(c, kommune)


# ---------- daglig by-rutine 27. okt. 2026: Næstved (første by øst for Storebælt, DK2) og Silkeborg ----------
_FJ = lambda x: HEAT[x]["FJ"] / hs(x); _CN = lambda x: HEAT[x]["CN"] / hs(x); _EL = lambda x: HEAT[x]["ELV"] / hs(x)
_PVY = lambda x: PV[x]["syd"]; _NEW = lambda x: STOCK[x]["B"]["2000+"] / STOCK[x]["tot"]; _OLD = lambda x: STOCK[x]["B"]["før 1960"] / STOCK[x]["tot"]
SOL_ORDER.update({
 "naestved": ["produktion", "lokalt", "boliger", "tage", "faq", "guides"],
 "silkeborg": ["lokalt", "tage", "boliger", "produktion", "guides", "faq"],
})
VP_ORDER.update({
 "naestved": ["opvarmning", "lokale-byer", "lokalt", "pris", "faq", "guides"],
 "silkeborg": ["lokale-byer", "lokalt", "pris", "opvarmning", "faq", "guides"],
})
FV_ORDER.update({
 "naestved": ["andel", "status", "billigst", "priser", "varmekilder", "faq"],
 "silkeborg": ["varmekilder", "status", "andel", "billigst", "priser", "faq"],
})
SOL_PROD.update({
 "naestved": ("Mere sol på Sydsjælland: produktion i Næstved",
   lambda: f"PVGIS beregner ca. <strong>{tal(PV['naestved']['syd'])} kWh pr. kWp om året</strong> for et sydvendt tag med 35° hældning i Næstved, {rk(_PVY, 'naestved', 'højeste')} af de {nw()} byer på dette site. Et 6 kWp-anlæg giver dermed ca. {tal(PV['naestved']['syd']*6)} kWh. Maj og juni giver hver ca. {tal(PV['naestved']['months'][5]*6)} kWh fra 6 kWp, mens december kun giver ca. {tal(PV['naestved']['months'][11]*6)} kWh."),
 "silkeborg": ("Søhøjlandet og solen: produktion i Silkeborg",
   lambda: f"For et sydvendt tag med 35° hældning i Silkeborg beregner PVGIS ca. {tal(PV['silkeborg']['syd'])} kWh pr. kWp om året, {rk(_PVY, 'silkeborg', 'laveste', rev=True)} af de {nw()} byer på dette site. Et 6 kWp-anlæg ender på omkring {tal(PV['silkeborg']['syd']*6)} kWh. Ligger huset ved skov eller skrænt, betyder skyggen mere end den beregnede forskel mellem byerne, så få installatøren til at måle på netop dit tag."),
})
SOL_PROD_SRC_NEW.update({"naestved": ["pv_naestved"], "silkeborg": ["pv_silkeborg"]})
SOL_ROOF.update({
 "naestved": ("Stråtage og eternit i Næstved Kommune",
   lambda: f"Fibercement er det mest udbredte tag på parcel- og rækkehusene i Næstved Kommune ({rp('naestved','06')} mod {rp('dk','06')} i hele landet). {tal(ROOF['naestved']['T']['14'])} huse har <strong>stråtag</strong> ({rp('naestved','14',1)}), {rk(lambda x: ROOF[x]['T']['14'] / ROOF[x]['tot'], 'naestved', 'højeste')} andel af de {nw()} kommuner på sitet. Står et stråtagshus i et bevaringsværdigt kulturmiljø, kan lokalplanen helt forbyde solceller: i Appenæs stadfæstede Planklagenævnet i 2026 et afslag på solcelletagsten i stedet for stråtag.",
   ["dst_bygb50", "nae_pkn102"]),
 "silkeborg": ("Betontagsten, eternit og flade tage i Silkeborg",
   lambda: f"I Silkeborg Kommune er betontagsten og fibercement næsten lige udbredt: {rp('silkeborg','08')} og {rp('silkeborg','06')} af parcel- og rækkehusene. {pct(_flat('silkeborg'), ROOF['silkeborg']['tot'])} har fladt tag eller tagpap, mod {pct(_flat('dk'), ROOF['dk']['tot'])} på landsplan. Kræver anlægget, at tagkonstruktionen forstærkes, fx på grund af øget last, skal du ifølge kommunen søge byggetilladelse.",
   ["dst_bygb50", "sil_byg"]),
})
SOL_HOMES.update({
 "naestved": lambda: f"{pct(STOCK['naestved']['B']['før 1960'],STOCK['naestved']['tot'])} af de {tal(STOCK['naestved']['tot'])} beboede parcel- og rækkehuse i Næstved Kommune er bygget før 1960, {rk(_OLD, 'naestved', 'største')} andel af de {nw()} byer. Næstved Kommune kræver altid byggetilladelse til solceller på fredede og bevaringsværdige bygninger. Siden gælder også Fensmark, Fuglebjerg, Glumsø, Mogenstrup og Karrebæksminde.",
 "silkeborg": lambda: f"Silkeborg Kommune har {tal(STOCK['silkeborg']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['silkeborg']['B']['2000+'],STOCK['silkeborg']['tot'])} er bygget i 2000 eller senere, {rk(_NEW, 'silkeborg', 'højeste')} andel af de {nw()} byer. I nyere udstykninger regulerer lokalplanen ofte tagene, så slå adressen op på Silkeborglokalplaner.dk. Siden gælder også Kjellerup, Sejs-Svejbæk, Virklund, Them og Bryrup.",
})
SOL_HOMES_SRC_NEW.update({"naestved": ["nae_byg"], "silkeborg": ["sil_byg"]})
SOL_HOMES_H.update({"naestved": "Gamle huse i Næstved Kommune", "silkeborg": "Nyere huse i Silkeborg Kommune"})
SOL_XFAQ.update({
 "naestved": [("Giver solceller mere i Næstved end i de jyske byer?", lambda: f"PVGIS' strålingsdata giver Næstved ca. {tal(PV['naestved']['syd'])} kWh pr. kWp om året mod fx {tal(PV['aarhus']['syd'])} kWh i Aarhus og {tal(PV['viborg']['syd'])} kWh i Viborg, for samme sydvendte tag på 35°. Forskellen er ca. {round(100*(PV['naestved']['syd']/PV['viborg']['syd']-1))} % i forhold til Viborg. Tagets retning og skygge betyder stadig mest.", ["pv_naestved", "pv_aarhus", "pv_viborg"])],
 "silkeborg": [("Hvor meget mindre giver et øst- eller vestvendt tag i Silkeborg?", lambda: f"Ca. {tal(PV['silkeborg']['oest'])} kWh pr. kWp om året mod øst og {tal(PV['silkeborg']['vest'])} kWh mod vest, mod {tal(PV['silkeborg']['syd'])} kWh mod syd (PVGIS, 35°). Det er ca. {round(100*(1-PV['silkeborg']['oest']/PV['silkeborg']['syd']))} % mindre, men produktionen fordeles over flere timer af dagen.", ["pvo_silkeborg", "pvv_silkeborg", "pv_silkeborg"])],
})
VP_HEAT.update({
 "naestved": ("Næsten lige så mange gasfyr som fjernvarme i Næstved",
   lambda: f"{tal(HEAT['naestved']['CN'])} beboede parcel- og rækkehuse i Næstved Kommune ({hp('naestved','CN',1)}) varmes op med naturgas, {rk(_CN, 'naestved', 'højeste')} andel af de {nw()} byer og næsten lige så mange som dem med fjernvarme ({hp('naestved','FJ',1)}, {rk(_FJ, 'naestved', 'laveste', rev=True)} andel). {tal(HEAT['naestved']['ELV'])} huse har elvarme ({hp('naestved','ELV',1)} mod {hp('dk','ELV',1)} på landsplan). Det er netop olie-, gas- og elvarme uden for fjernvarmen, som Varmepumpepuljen er rettet mod."),
 "silkeborg": ("Varmepumpe i Silkeborg: naturgas fylder stadig meget",
   lambda: f"{hp('silkeborg','FJ',1)} af de {tal(hs('silkeborg'))} beboede parcel- og rækkehuse i Silkeborg Kommune har fjernvarme, mens {tal(HEAT['silkeborg']['CN'])} ({hp('silkeborg','CN',1)}) har naturgas og {tal(HEAT['silkeborg']['VP'])} ({hp('silkeborg','VP',1)}) allerede har varmepumpe. Ifølge Silkeborg Forsyning har de fleste i Silkeborg Syd i dag gasfyr, og det er dér, fjernvarmen nu lægges ud."),
})
VP_HEAT_SRC_NEW.update({"naestved": ["se_vpp"], "silkeborg": ["sil_syd"]})
VP_TOWNS.update({
 "naestved": [("Næstved", "Næstved Fjernvarme. Godkendt i byen, men Holsted Vest og Syd er droppet, og Holsted Nord har frist 30/11 2026", ["nae_fv", "nae_vest", "nae_nord"]),
              ("Fensmark", "Eget værk. Godkendt i den sydlige del, to gasområder under afklaring", ["nae_fv", "ft_pris"]),
              ("Fuglebjerg", "Eget værk: Fuglebjerg Fjernvarmeværk", ["ft_pris", "nae_fv"]),
              ("Glumsø", "Fjernvarme er godkendt", ["nae_fv"]),
              ("Mogenstrup", "Fjernvarme er undersøgt og kan ikke lade sig gøre", ["nae_fv"]),
              ("Karrebæksminde", "Fjernvarme er godkendt (Karrebæk)", ["nae_fv"]),
              ("Sandved", "Eget værk: Sandved-Tornemark Kraftvarmeværk", ["ft_pris", "nae_fv"])],
 "silkeborg": [("Silkeborg", "Silkeborg Forsyning (Silkeborg Varme)", ["sil_faq", "ft_pris"]),
               ("Kjellerup", "Eget værk: Kjellerup Fjernvarme", ["ft_pris"]),
               ("Sejs-Svejbæk", "Silkeborg Syd: gravearbejde fra slutningen af 2026", ["sil_syd"]),
               ("Virklund", "Silkeborg Syd: gravearbejde fra slutningen af 2026", ["sil_syd"]),
               ("Them", "Silkeborg Syd: gravearbejde fra slutningen af 2026", ["sil_syd"]),
               ("Voel", "59 % tilmeldt, gravearbejde fra andet halvår 2026", ["sil_voel"]),
               ("Ans", "Eget værk: Ans Fjernvarmeværk", ["ft_pris"])],
})
VP_TOWNS_NOTE.update({
 "naestved": "Bor du i Tappernøje, Herlufmagle, Holme-Olstrup eller en af landsbyerne, så slå adressen op på Næstved Kommunes fjernvarmekort, før du søger tilskud.",
 "silkeborg": "Bor du i Bryrup, Gjern, Fårvang eller en mindre landsby, så tjek adressen hos Silkeborg Forsyning og på Plandata.dk. Resenbro og Skærbæk er også ved at få fjernvarme.",
})
VP_XFAQ.update({
 "naestved": [("Hvor mange huse i Næstved Kommune har gasfyr eller elvarme?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['naestved']['CN'])} beboede parcel- og rækkehuse med naturgas, {tal(HEAT['naestved']['ELV'])} med elvarme og {tal(HEAT['naestved']['CO'])} med oliefyr i 2026, ud af {tal(hs('naestved'))}. {tal(HEAT['naestved']['VP'])} har allerede varmepumpe.", ["dst_bol102"])],
 "silkeborg": [("Hvor mange i Silkeborg Kommune har allerede varmepumpe?", lambda: f"{tal(HEAT['silkeborg']['VP'])} beboede parcel- og rækkehuse ({hp('silkeborg','VP',1)}) ifølge Danmarks Statistik, 2026, mod {hp('dk','VP',1)} på landsplan. Ifølge Silkeborg Forsyning har kun 8 % af dem med varmepumpe i Silkeborg Syd tilmeldt sig fjernvarme.", ["dst_bol102", "sil_syd"])],
})
FV_SOURCES.update({
 "naestved": [("Ca. <strong>87 % af fjernvarmen</strong> fra Næstved Fjernvarme kommer fra affaldsforbrænding. Værket har fået overskudsvarme fra det fælleskommunale forbrændingsanlæg, i dag AffaldPlus, siden 1983.", ["nae_om"]),
              ("Næstved Fjernvarmes plan er, at <strong>99,5 % af varmen</strong> skal komme fra vedvarende energikilder i 2028. Værket blev stiftet i 1965 og er et andelsselskab ejet af kunderne.", ["nae_om"])],
 "silkeborg": [("Solvarmeanlægget på <strong>Sejling Hede</strong> kom i drift i slutningen af 2016 og dækker ca. 20 % af varmebehovet i Silkeborg. Siden 2019 har et røggaskøleanlæg udnyttet energien i naturgassen fra kraftværket bedre.", ["sil_faq"]),
               ("Et nyt <strong>varmepumpeanlæg</strong> og et <strong>biomasseanlæg</strong>, der bruger have- og parkaffald, blev taget i drift og officielt indviet 4. september 2026. Fra 2014 til 2024 faldt CO₂-udledningen fra varmen fra 196 til 66,6 kg pr. MWh.", ["sil_df"])],
})
FV_SHARE.update({
 "naestved": lambda: f"Kun {hp('naestved','FJ',1)} af de beboede parcel- og rækkehuse i Næstved Kommune har fjernvarme, {rk(_FJ, 'naestved', 'laveste', rev=True)} andel af de {nw()} byer på dette site, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['naestved']['CN']+HEAT['naestved']['CO']+HEAT['naestved']['ELV'])} huse har gas, olie eller elvarme.",
 "silkeborg": lambda: f"{hp('silkeborg','FJ',1)} af de beboede parcel- og rækkehuse i Silkeborg Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['silkeborg']['CN'])} huse har naturgas, {tal(HEAT['silkeborg']['CO'])} oliefyr og {tal(HEAT['silkeborg']['VP'])} varmepumpe.",
})
FV_SOURCES_H.update({"naestved": "Affaldsvarme fra AffaldPlus i Næstved", "silkeborg": "Solvarme, varmepumper og biomasse i Silkeborg"})
_reg_age_old2 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "naestved":
        return (f"{tal(B['før 1960'])} af de beboede huse i Næstved Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Er dit hus fredet eller bevaringsværdigt, skal du altid søge, uanset hvordan panelerne monteres.", ["nae_byg"])
    if c == "silkeborg":
        return (f"{tal(B['2000+'])} af kommunens beboede huse er opført i 2000 eller senere. Mange nyere udstykninger har lokalplaner med krav til tagene, så tjek Silkeborglokalplaner.dk, før du bestiller.", ["sil_byg"])
    return _reg_age_old2(c, kommune)

# ---------- daglig by-rutine 28. okt. 2026: Holbæk og Slagelse (DK2, Region Sjælland) ----------
_VP = lambda x: HEAT[x]["VP"] / hs(x); _TEGL = lambda x: ROOF[x]["T"]["10"] / ROOF[x]["tot"]
SOL_ORDER.update({
 "holbaek": ["lokalt", "boliger", "tage", "produktion", "faq", "guides"],
 "slagelse": ["produktion", "tage", "lokalt", "boliger", "guides", "faq"],
})
VP_ORDER.update({
 "holbaek": ["opvarmning", "lokalt", "lokale-byer", "pris", "guides", "faq"],
 "slagelse": ["lokalt", "lokale-byer", "opvarmning", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "holbaek": ["status", "andel", "priser", "billigst", "varmekilder", "faq"],
 "slagelse": ["status", "varmekilder", "andel", "priser", "billigst", "faq"],
})
SOL_PROD.update({
 "holbaek": ("Solproduktion ved Holbæk Fjord",
   lambda: f"For et sydvendt tag med 35° hældning i Holbæk beregner PVGIS ca. {tal(PV['holbaek']['syd'])} kWh pr. kWp om året, {rk(_PVY, 'holbaek', 'højeste')} af de {nw()} byer på dette site. Et 6 kWp-anlæg giver dermed ca. {tal(PV['holbaek']['syd']*6)} kWh. Vender taget mod øst eller vest, falder det til ca. {tal(PV['holbaek']['oest'])} og {tal(PV['holbaek']['vest'])} kWh pr. kWp."),
 "slagelse": ("Solceller i Slagelse: produktion på Vestsjælland",
   lambda: f"PVGIS beregner ca. <strong>{tal(PV['slagelse']['syd'])} kWh pr. kWp om året</strong> for et sydvendt tag med 35° hældning i Slagelse, {rk(_PVY, 'slagelse', 'højeste')} af de {nw()} byer på dette site. Et 6 kWp-anlæg giver ca. {tal(PV['slagelse']['syd']*6)} kWh om året, heraf ca. {tal(PV['slagelse']['months'][5]*6)} kWh i juni og kun ca. {tal(PV['slagelse']['months'][11]*6)} kWh i december."),
})
SOL_PROD_SRC_NEW.update({"holbaek": ["pv_holbaek", "pvo_holbaek", "pvv_holbaek"], "slagelse": ["pv_slagelse"]})
SOL_ROOF.update({
 "holbaek": ("Eternit, tegl og lokalplaner i Holbæk Kommune",
   lambda: f"Fibercement er det mest udbredte tag på parcel- og rækkehusene i Holbæk Kommune ({rp('holbaek','06')}), fulgt af tegl ({rp('holbaek','10')}) og cementsten ({rp('holbaek','08')}). Kræver lokalplanen matte tegl eller forbyder den reflekterende materialer, kan kommunen dispensere efter en konkret vurdering, evt. på betingelse af, at panelerne er antirefleksbehandlede.",
   ["dst_bygb50", "hol_disp"]),
 "slagelse": ("Tegl og eternit i Slagelse Kommune",
   lambda: f"{rp('slagelse','06')} af parcel- og rækkehusene i Slagelse Kommune har fibercement og {rp('slagelse','10')} tegl, {rk(_TEGL, 'slagelse', 'højeste')} tegl-andel af de {nw()} kommuner på sitet. Kræver lokalplanen røde teglsten, skal du søge dispensation, og kommunen vil have anlægget placeret, så tagmaterialet kan ses hele vejen rundt om det.",
   ["dst_bygb50", "slg_adm"]),
})
SOL_HOMES.update({
 "holbaek": lambda: f"Holbæk Kommune har {tal(STOCK['holbaek']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['holbaek']['B']['før 1960'],STOCK['holbaek']['tot'])} er bygget før 1960, {rk(_OLD, 'holbaek', 'største')} andel af de {nw()} byer. Søger du dispensation fra en lokalplan til solceller, orienterer kommunen naboerne, før den træffer afgørelse. Siden gælder også Jyderup, Tølløse, Svinninge, Vipperød og Mørkøv.",
 "slagelse": lambda: f"{pct(STOCK['slagelse']['B']['før 1960'],STOCK['slagelse']['tot'])} af de {tal(STOCK['slagelse']['tot'])} beboede parcel- og rækkehuse i Slagelse Kommune er bygget før 1960, {rk(_OLD, 'slagelse', 'største')} andel af de {nw()} byer. I de bevarende lokalplaner i Slagelse, Korsør og Skælskør vurderer kommunen hver solcellesag konkret. Siden gælder også Korsør, Skælskør, Forlev, Svenstrup og Dalmose.",
})
SOL_HOMES_SRC_NEW.update({"holbaek": ["hol_disp"], "slagelse": ["slg_adm"]})
SOL_HOMES_H.update({"holbaek": "Huse og lokalplaner i Holbæk Kommune", "slagelse": "Gamle bykerner i Slagelse, Korsør og Skælskør"})
SOL_XFAQ.update({
 "holbaek": [("Må solcellerne stå på stativ på mit tag i Holbæk?", lambda: f"Kun med byggetilladelse. Holbæk Kommune kræver altid tilladelse til anlæg på stativ på taget. Følger panelerne tagets hældning, giver et sydvendt tag ca. {tal(PV['holbaek']['syd'])} kWh pr. kWp om året og et østvendt ca. {tal(PV['holbaek']['oest'])} kWh (PVGIS, 35°).", ["hol_sol", "pv_holbaek", "pvo_holbaek"])],
 "slagelse": [("Hvor meget giver solceller i Slagelse om vinteren?", lambda: f"PVGIS beregner ca. {tal(PV['slagelse']['months'][11]*6)} kWh i december og {tal(PV['slagelse']['months'][0]*6)} kWh i januar fra et 6 kWp-anlæg mod syd, mod ca. {tal(PV['slagelse']['months'][5]*6)} kWh i juni. Over hele året giver det ca. {tal(PV['slagelse']['syd']*6)} kWh.", ["pv_slagelse"]),
            ("Hvad koster solceller i Slagelse?", lambda: "Energisparer.dk ser i 2026 ca. 12.500-16.000 kr. pr. kWp for et færdigmonteret anlæg, så et typisk 6 kWp-anlæg ligger omkring 75.000-96.000 kr. inkl. montering. Vi har ikke fundet en særlig Slagelse-pris. Kræver lokalplanen røde teglsten, kan dispensation og ekstra montage påvirke prisen.", ["es_sol", "slg_adm"])],
})
VP_HEAT.update({
 "holbaek": ("Mange gasfyr og meget lidt fjernvarme i Holbæk",
   lambda: f"{tal(HEAT['holbaek']['CN'])} beboede parcel- og rækkehuse i Holbæk Kommune ({hp('holbaek','CN',1)}) har naturgas, {rk(_CN, 'holbaek', 'højeste')} andel af de {nw()} byer, og kun {hp('holbaek','FJ',1)} har fjernvarme. Samtidig har {tal(HEAT['holbaek']['VP'])} huse ({hp('holbaek','VP',1)}) allerede varmepumpe, {rk(_VP, 'holbaek', 'højeste')} andel på sitet, mod {hp('dk','VP',1)} på landsplan."),
 "slagelse": ("Gas, olie og elvarme i Slagelse Kommune",
   lambda: f"{hp('slagelse','FJ',1)} af de {tal(hs('slagelse'))} beboede parcel- og rækkehuse i Slagelse Kommune har fjernvarme, mens {tal(HEAT['slagelse']['CN'])} ({hp('slagelse','CN',1)}) har naturgas, {tal(HEAT['slagelse']['CO'])} oliefyr og {tal(HEAT['slagelse']['ELV'])} elvarme. {tal(HEAT['slagelse']['VP'])} huse ({hp('slagelse','VP',1)}) har allerede varmepumpe, {rk(_VP, 'slagelse', 'højeste')} andel af de {nw()} byer."),
})
VP_HEAT_SRC_NEW.update({"holbaek": ["hol_fv"], "slagelse": ["slg_fv"]})
VP_TOWNS.update({
 "holbaek": [("Holbæk", "Etape 1 godkendt, men 12 % tilmeldt mod krav på 70 %. Afgøres senest 1/5 2027", ["fors_hol", "hol_ext"]),
             ("Jyderup", "Fors. Varmepumpeanlæg godkendt i 2023, tilslutningspligt", ["hol_fv", "ft_pris"]),
             ("Tølløse", "Ikke med i kommunens fjernvarmeplaner", ["hol_fv"]),
             ("Svinninge", "Ikke med i kommunens fjernvarmeplaner", ["hol_fv"]),
             ("Vipperød", "Ikke med i kommunens fjernvarmeplaner", ["hol_fv"]),
             ("Mørkøv", "Mørkøv Varmeværk. Ledningsnettet udvides", ["hol_fv", "ft_pris"]),
             ("Store Merløse", "Fors. Fjernvarme i dele af byen", ["hol_fv", "ft_pris"])],
 "slagelse": [("Slagelse", "SV realiseres (61 %), Øst planlagt til 2027, nordøst tidligst 2029/30", ["slg_fv"]),
              ("Korsør", "Fjernvarme. Halsskov udrullet, Svenstrup afgøres 2029/30", ["slg_fv"]),
              ("Skælskør", "Projektet annulleret i maj 2025", ["slg_fv"]),
              ("Forlev", "Projektet (Vemmelev-Forlev) annulleret i august 2025", ["slg_fv"]),
              ("Sørbymagle", "Ingen udsigt til fællesvarme", ["slg_fv"]),
              ("Slots Bjergby", "Planlagt fra Slagelse, men afventer pga. høj pris", ["slg_fv"]),
              ("Dalmose", "Eget værk: Hashøj Kraftvarmeforsyning", ["ft_pris", "slg_fv"])],
})
VP_TOWNS_NOTE.update({
 "holbaek": "Bor du i Ugerløse, Gislinge, Tuse, Regstrup eller en af landsbyerne, så slå adressen op på Plandata.dk, før du søger tilskud.",
 "slagelse": "Bor du i Vemmelev, Boeslunde, Kirke Stillinge eller en af landsbyerne, så tjek adressen på Slagelse Kommunes fjernvarmekort, før du søger tilskud.",
})
VP_XFAQ.update({
 "holbaek": [("Hvor mange huse i Holbæk Kommune har gasfyr?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['holbaek']['CN'])} beboede parcel- og rækkehuse med naturgas i 2026, ud af {tal(hs('holbaek'))}. {tal(HEAT['holbaek']['CO'])} har oliefyr og {tal(HEAT['holbaek']['ELV'])} elvarme, mens {tal(HEAT['holbaek']['FJ'])} har fjernvarme.", ["dst_bol102"])],
 "slagelse": [("Hvor mange i Slagelse Kommune har allerede varmepumpe?", lambda: f"{tal(HEAT['slagelse']['VP'])} beboede parcel- og rækkehuse ({hp('slagelse','VP',1)}) ifølge Danmarks Statistik, 2026, mod {hp('dk','VP',1)} på landsplan. {tal(HEAT['slagelse']['CN'] + HEAT['slagelse']['CO'])} har stadig gas- eller oliefyr.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "holbaek": [("Holbæk Kommune skriver, at fjernvarmen i kommunen primært kommer fra <strong>eldrevne varmepumper</strong>, og at størstedelen af strømmen til dem med tiden skal komme fra solceller og vindmøller.", ["hol_fv"]),
             ("Fjernvarmen til Holbæk by skal komme fra et stort varmepumpeanlæg ved Omfartsvejen, kaldet <strong>Energibyen</strong>. I Jyderup godkendte kommunen i november 2023 et anlæg med eldreven varmepumpe og solpaneler, der afløser naturgas.", ["hol_fv"])],
 "slagelse": [("Envafors skriver, at fjernvarmen i Slagelse og Korsør primært produceres på <strong>halm og flis</strong> samt solvarme, og at flere store varmepumper leverer en voksende del. Omkring <strong>95 %</strong> af varmen er vedvarende energi.", ["env_ve"]),
              ("Slagelse Kraftvarmeværk producerer 40-50 mio. kWh el om året, og en ny stor akkumuleringstank gør det muligt at lave varme med el, når elprisen er lav.", ["env_ve"])],
})
FV_SHARE.update({
 "holbaek": lambda: f"Kun {hp('holbaek','FJ',1)} af de beboede parcel- og rækkehuse i Holbæk Kommune har fjernvarme, {rk(_FJ, 'holbaek', 'laveste', rev=True)} andel af de {nw()} byer på dette site, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['holbaek']['CN']+HEAT['holbaek']['CO']+HEAT['holbaek']['ELV'])} huse har gas, olie eller elvarme.",
 "slagelse": lambda: f"{hp('slagelse','FJ',1)} af de beboede parcel- og rækkehuse i Slagelse Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['slagelse']['CN'])} huse har naturgas, {tal(HEAT['slagelse']['CO'])} oliefyr og {tal(HEAT['slagelse']['ELV'])} elvarme.",
})
FV_SOURCES_H.update({"holbaek": "Varmepumper i Holbæk, Jyderup og Energibyen", "slagelse": "Halm, flis og varmepumper i Slagelse og Korsør"})
_reg_age_old3 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "holbaek":
        return (f"{tal(B['før 1960'])} af de beboede huse i Holbæk Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Er huset fredet eller bevaringsværdigt, kan det kræve dispensation, også selv om panelerne følger taget.", ["hol_sol"])
    if c == "slagelse":
        return (f"{tal(B['før 1960'])} af kommunens beboede huse ({pct(B['før 1960'], t)}) er bygget før 1960. Ligger dit hus i en bevarende lokalplan, afhænger svaret af bygningens SAVE-værdi.", ["slg_adm"])
    return _reg_age_old3(c, kommune)

# ---------- daglig by-rutine 29. okt. 2026: Roskilde (DK2, Region Sjælland) og Sønderborg (DK1, Region Syddanmark) ----------
_FIB = lambda x: ROOF[x]["T"]["06"] / ROOF[x]["tot"]
SOL_ORDER.update({
 "roskilde": ["boliger", "produktion", "lokalt", "tage", "faq", "guides"],
 "soenderborg": ["tage", "lokalt", "produktion", "boliger", "faq", "guides"],
})
VP_ORDER.update({
 "roskilde": ["lokale-byer", "lokalt", "opvarmning", "pris", "guides", "faq"],
 "soenderborg": ["opvarmning", "lokale-byer", "lokalt", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "roskilde": ["status", "priser", "andel", "varmekilder", "billigst", "faq"],
 "soenderborg": ["andel", "status", "varmekilder", "priser", "billigst", "faq"],
})
SOL_PROD.update({
 "roskilde": ("Solproduktion ved Roskilde Fjord",
   lambda: f"PVGIS beregner ca. {tal(PV['roskilde']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Roskilde, {rk(_PVY, 'roskilde', 'højeste')} af de {nw()} byer på dette site. Ved den optimale hældning på {PV['roskilde']['opt_angle']}° bliver det ca. {tal(PV['roskilde']['opt'])} kWh. Et 6 kWp-anlæg mod syd giver ca. {tal(PV['roskilde']['syd']*6)} kWh om året."),
 "soenderborg": ("Sol over Als: produktion i Sønderborg",
   lambda: f"For et sydvendt tag med 35° hældning i Sønderborg beregner PVGIS ca. <strong>{tal(PV['soenderborg']['syd'])} kWh pr. kWp om året</strong>, {rk(_PVY, 'soenderborg', 'højeste')} af de {nw()} byer på dette site. Fra april til august giver et 6 kWp-anlæg ca. {tal(sum(PV['soenderborg']['months'][3:8])*6)} kWh, mens november, december og januar tilsammen kun giver ca. {tal((PV['soenderborg']['months'][10]+PV['soenderborg']['months'][11]+PV['soenderborg']['months'][0])*6)} kWh."),
})
SOL_PROD_SRC_NEW.update({"roskilde": ["pv_roskilde", "pvgis"], "soenderborg": ["pv_soenderborg"]})
SOL_ROOF.update({
 "roskilde": ("Tegl, eternit og cementsten i Roskilde Kommune",
   lambda: f"Tagene på parcel- og rækkehusene i Roskilde Kommune er ret ligeligt fordelt: {rp('roskilde','10')} har tegl, {rp('roskilde','06')} fibercement og {rp('roskilde','08')} cementsten. {rp('roskilde','04')} har tagpap med hældning og {rp('roskilde','02')} fladt tag. Sidder panelerne på det eksisterende tag, kræver det som udgangspunkt ikke tilladelse, hvis højde- og afstandsreglerne er overholdt.",
   ["dst_bygb50", "ros_byg"]),
 "soenderborg": ("Eternit og tegl i Sønderborg Kommune",
   lambda: f"{rp('soenderborg','06')} af parcel- og rækkehusene i Sønderborg Kommune har fibercement, og {rp('soenderborg','10')} har tegl. {rp('soenderborg','08')} har cementsten. Er taget af ældre fibercement, så få det vurderet, før panelerne skrues fast: ifølge Bolius kan det indeholde asbest.",
   ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "roskilde": lambda: f"{pct(STOCK['roskilde']['ejer'],STOCK['roskilde']['tot'])} af de {tal(STOCK['roskilde']['tot'])} beboede parcel- og rækkehuse i Roskilde Kommune er ejerboliger, {rk(_EJ, 'roskilde', 'højeste')} andel af de {nw()} kommuner på sitet, og {pct(STOCK['roskilde']['B']['1960-1979'],STOCK['roskilde']['tot'])} er bygget i 1960-1979. Siden gælder også Jyllinge, Viby, Svogerslev, Vindinge og Gundsømagle.",
 "soenderborg": lambda: f"{pct(STOCK['soenderborg']['B']['før 1960'],STOCK['soenderborg']['tot'])} af de {tal(STOCK['soenderborg']['tot'])} beboede parcel- og rækkehuse i Sønderborg Kommune er bygget før 1960, {rk(_OLD, 'soenderborg', 'største')} andel af de {nw()} byer. Er huset registreret som bevaringsværdigt, skal du kontakte kommunen, før du sætter solceller op. Siden gælder også Nordborg, Gråsten, Broager, Augustenborg og Høruphav.",
})
SOL_HOMES_SRC_NEW.update({"roskilde": [], "soenderborg": ["sk_sol"]})
SOL_HOMES_H.update({"roskilde": "Ejerboliger fra Roskilde til Jyllinge", "soenderborg": "Ældre huse fra Gråsten til Nordborg"})
SOL_XFAQ.update({
 "roskilde": [("Hvor meget giver solceller i Roskilde om sommeren?", lambda: f"PVGIS beregner ca. {tal(PV['roskilde']['months'][5]*6)} kWh i juni og {tal(PV['roskilde']['months'][6]*6)} kWh i juli fra et 6 kWp-anlæg mod syd. Over hele året giver det ca. {tal(PV['roskilde']['syd']*6)} kWh.", ["pv_roskilde"])],
 "soenderborg": [("Hvor meget mister jeg med et østvendt tag i Sønderborg?", lambda: f"PVGIS beregner ca. {tal(PV['soenderborg']['oest'])} kWh pr. kWp om året mod øst og {tal(PV['soenderborg']['vest'])} kWh mod vest, mod {tal(PV['soenderborg']['syd'])} kWh mod syd ved 35° hældning. Et østvendt 6 kWp-anlæg giver dermed ca. {tal((PV['soenderborg']['syd']-PV['soenderborg']['oest'])*6)} kWh mindre om året end et sydvendt.", ["pvo_soenderborg", "pvv_soenderborg", "pv_soenderborg"])],
})
VP_HEAT.update({
 "roskilde": ("Naturgas i mere end hvert fjerde hus i Roskilde Kommune",
   lambda: f"{tal(HEAT['roskilde']['CN'])} beboede parcel- og rækkehuse i Roskilde Kommune ({hp('roskilde','CN',1)}) har naturgas, {rk(_CN, 'roskilde', 'højeste')} andel af de {nw()} byer, mens {hp('roskilde','FJ',1)} har fjernvarme. {tal(HEAT['roskilde']['VP'])} huse ({hp('roskilde','VP',1)}) har allerede varmepumpe, mod {hp('dk','VP',1)} på landsplan."),
 "soenderborg": ("Tre ud af fem huse har fjernvarme i Sønderborg Kommune",
   lambda: f"{hp('soenderborg','FJ',1)} af de {tal(hs('soenderborg'))} beboede parcel- og rækkehuse i Sønderborg Kommune har fjernvarme, mod {hp('dk','FJ',1)} på landsplan. {tal(HEAT['soenderborg']['CN'])} har naturgas, {tal(HEAT['soenderborg']['CO'])} oliefyr og {tal(HEAT['soenderborg']['CA'])} anden centralvarme end olie og gas. Kun {hp('soenderborg','VP',1)} har varmepumpe, {rk(_VP, 'soenderborg', 'laveste', rev=True)} andel af de {nw()} byer."),
})
VP_HEAT_SRC_NEW.update({"roskilde": ["ros_varme"], "soenderborg": ["pz_varme"]})
VP_TOWNS.update({
 "roskilde": [("Roskilde", "Fjernvarme fra Fors. Himmelev afsluttes i 2026", ["ros_varme", "fors_aar"]),
              ("Jyllinge", "Fjernvarmeprojektet bortfaldet i 2026. Naturgasområde igen", ["ros_jyl", "ros_varme"]),
              ("Viby", "Projektet (Viby-Dåstrup) bortfaldet i 2026", ["ros_varme"]),
              ("Svogerslev", "Eget værk: Svogerslev Fjernvarmecentral", ["ros_varme", "ft_pris"]),
              ("Vindinge", "Fjernvarme under udrulning. Arbejdet genoptages med ny entreprenør", ["ros_varme"]),
              ("Gadstrup", "Projektet (Gadstrup-Snoldelev) bortfaldet i 2026", ["ros_varme"]),
              ("Veddelev", "Fjernvarme under etablering. Første tilkoblinger i 2026/27", ["fors_ved"])],
 "soenderborg": [("Sønderborg", "Fjernvarme fra Sønderborg Varme", ["pz_varme"]),
                 ("Nordborg", "Fjernvarme fra SONFOR (halm)", ["pz_varme", "sonfor_halm"]),
                 ("Gråsten", "Sønderborg Varme. Ny varmepumpe på 13 MW ventes i 2027", ["pz_varme", "df_sv29"]),
                 ("Augustenborg", "Fjernvarme fra Sønderborg Varme", ["pz_varme"]),
                 ("Guderup", "Fjernvarme fra SONFOR via ledning fra Nordborg", ["pz_varme", "sonfor_na"]),
                 ("Vester Sottrup", "Fjernvarme under udrulning. Sidste etape i 2026", ["sv_nyb"]),
                 ("Blans", "Fjernvarme på vej. Varme ventes i 2028", ["df_blans", "pz_varme"])],
})
VP_TOWNS_NOTE.update({
 "roskilde": "Bor du i Store Valby, Ågerup, Gundsømagle eller en af landsbyerne, så slå adressen op på kommunens varmeplankort eller Plandata.dk, før du søger tilskud.",
 "soenderborg": "Bor du i Oksbøl, Broballe, Mjels, Elstrup eller en anden landsby, så tjek din by på ProjectZeros kort, før du søger tilskud.",
})
VP_XFAQ.update({
 "roskilde": [("Hvor mange huse i Roskilde Kommune har allerede varmepumpe?", lambda: f"{tal(HEAT['roskilde']['VP'])} beboede parcel- og rækkehuse ({hp('roskilde','VP',1)}) ifølge Danmarks Statistik, 2026, mod {hp('dk','VP',1)} på landsplan. {tal(HEAT['roskilde']['CN'])} har stadig naturgas og {tal(HEAT['roskilde']['CO'])} oliefyr.", ["dst_bol102"])],
 "soenderborg": [("Hvor mange huse i Sønderborg Kommune har stadig olie- eller gasfyr?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['soenderborg']['CO'])} beboede parcel- og rækkehuse med oliefyr og {tal(HEAT['soenderborg']['CN'])} med naturgas i 2026, ud af {tal(hs('soenderborg'))}. {tal(HEAT['soenderborg']['ELV'])} har elvarme og {tal(HEAT['soenderborg']['VP'])} varmepumpe.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "roskilde": [("Fors Varme Roskilde får varmen fra <strong>VEKS</strong>, primært som overskudsvarme fra kraftvarmeværket i Avedøre og fra affaldsforbrændingen hos <strong>ARGO</strong> i Roskilde. I perioder med spidsbelastning suppleres med egen produktion.", ["fors_aar"]),
              ("Fors producerer selv fjernvarme på et <strong>varmepumpeanlæg</strong>, der udnytter overskudsvarme fra spildevand på Bjergmarken Renseanlæg. Selskabet har ca. 10.328 kunder i Roskilde by og omegn.", ["fors_aar"])],
 "soenderborg": [("Sønderborg Varme bygger et system med tre ben: <strong>elbaseret varme, biomasse og affaldsenergi</strong>. En elkedel på 25 MW ved kraftvarmeværket i Sønderborg ventes i drift i 2026, og værket i Gråsten får en luft-vand-varmepumpe på 13 MW i 2027.", ["df_sv29"]),
                 ("På Nordals fyrer SONFORs anlæg i Nordborg ifølge selskabet <strong>udelukkende med halm</strong>, og nettet løber fra Nordborg til Guderup.", ["sonfor_halm", "sonfor_na"])],
})
FV_SHARE.update({
 "roskilde": lambda: f"{hp('roskilde','FJ',1)} af de beboede parcel- og rækkehuse i Roskilde Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['roskilde']['CN'])} huse har naturgas, {tal(HEAT['roskilde']['ELV'])} elvarme og {tal(HEAT['roskilde']['CO'])} oliefyr.",
 "soenderborg": lambda: f"{hp('soenderborg','FJ',1)} af de beboede parcel- og rækkehuse i Sønderborg Kommune har fjernvarme, {rk(_FJ, 'soenderborg', 'højeste')} andel af de {nw()} byer på dette site, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['soenderborg']['CN']+HEAT['soenderborg']['CO']+HEAT['soenderborg']['ELV'])} huse har gas, olie eller elvarme.",
})
FV_SOURCES_H.update({"roskilde": "Avedøre, ARGO og spildevand i Roskilde", "soenderborg": "Elkedel, varmepumpe og halm i Sønderborg og på Nordals"})
_reg_age_old4 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "roskilde":
        return (f"{tal(B['1960-1979'])} af de beboede huse i Roskilde Kommune ({pct(B['1960-1979'], t)}) er bygget i 1960-1979. Uanset alder skal du tjekke lokalplan og tinglyste deklarationer, før du bestiller.", ["ros_byg"])
    if c == "soenderborg":
        return (f"{tal(B['før 1960'])} af kommunens beboede huse ({pct(B['før 1960'], t)}) er bygget før 1960. Er bygningen fredet, kræver solceller tilladelse fra Kulturstyrelsen, og normalt kan det ikke lade sig gøre.", ["sk_sol"])
    return _reg_age_old4(c, kommune)


# ---------- daglig by-rutine 30. okt. 2026: Køge (DK2, Region Sjælland) og Svendborg (DK1, Region Syddanmark) ----------
SOL_ORDER.update({
 "koege": ["lokalt", "boliger", "tage", "produktion", "faq", "guides"],
 "svendborg": ["produktion", "boliger", "lokalt", "tage", "guides", "faq"],
})
VP_ORDER.update({
 "koege": ["opvarmning", "lokalt", "lokale-byer", "pris", "guides", "faq"],
 "svendborg": ["lokale-byer", "opvarmning", "pris", "lokalt", "faq", "guides"],
})
FV_ORDER.update({
 "koege": ["andel", "status", "priser", "varmekilder", "billigst", "faq"],
 "svendborg": ["status", "varmekilder", "andel", "priser", "billigst", "faq"],
})
SOL_PROD.update({
 "koege": ("Solproduktion ved Køge Bugt",
   lambda: f"PVGIS beregner ca. {tal(PV['koege']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Køge. Et vestvendt tag giver ca. {tal(PV['koege']['vest'])} kWh og et østvendt ca. {tal(PV['koege']['oest'])} kWh pr. kWp. Med et 6 kWp-anlæg mod syd bliver det ca. {tal(PV['koege']['syd']*6)} kWh om året, heraf ca. {tal(PV['koege']['months'][4]*6)} kWh i maj alene."),
 "svendborg": ("Sydfyn har sol: produktion i Svendborg",
   lambda: f"For et sydvendt tag med 35° hældning i Svendborg beregner PVGIS ca. <strong>{tal(PV['svendborg']['syd'])} kWh pr. kWp om året</strong>, {rk(_PVY, 'svendborg', 'højeste')} af de {nw()} byer på dette site. Ved den optimale hældning på {PV['svendborg']['opt_angle']}° bliver det ca. {tal(PV['svendborg']['opt'])} kWh. Maj er den bedste måned med ca. {tal(PV['svendborg']['months'][4]*6)} kWh fra et 6 kWp-anlæg, december den svageste med ca. {tal(PV['svendborg']['months'][11]*6)} kWh."),
})
SOL_PROD_SRC_NEW.update({"koege": ["pv_koege", "pvo_koege", "pvv_koege"], "svendborg": ["pv_svendborg", "pvgis"]})
SOL_ROOF.update({
 "koege": ("Fibercement og tegl i Køge Kommune",
   lambda: f"{rp('koege','06')} af parcel- og rækkehusene i Køge Kommune har tag af fibercement, og {rp('koege','10')} har tegl. {rp('koege','08')} har cementsten og {rp('koege','02')} fladt tag. Sidder panelerne på taget af et enfamiliehus, kræver det som udgangspunkt ikke kommunens tilladelse, men lokalplanen kan stille krav.",
   ["dst_bygb50", "koe_energi"]),
 "svendborg": ("Stråtag og eternit i Svendborg Kommune",
   lambda: f"{rp('svendborg','06')} af parcel- og rækkehusene i Svendborg Kommune har fibercement og {rp('svendborg','10')} tegl. {tal(ROOF['svendborg']['T']['14'])} huse har <strong>stråtag</strong> ({rp('svendborg','14',1)}), mod {rp('dk','14',1)} i hele landet. Er taget af ældre fibercement, så få det vurderet, før panelerne skrues fast: ifølge Bolius kan det indeholde asbest.",
   ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "koege": lambda: f"Køge Kommune har {tal(STOCK['koege']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['koege']['ejer'],STOCK['koege']['tot'])} er ejerboliger. {pct(STOCK['koege']['B']['1960-1979'],STOCK['koege']['tot'])} er bygget i 1960-1979. Siden gælder også Borup ({tal(town('koege','Borup'))} indbyggere), Bjæverskov, Ejby, Lellinge og Lille Skensved.",
 "svendborg": lambda: f"{pct(STOCK['svendborg']['B']['før 1960'],STOCK['svendborg']['tot'])} af de {tal(STOCK['svendborg']['tot'])} beboede parcel- og rækkehuse i Svendborg Kommune er bygget før 1960, {rk(_OLD, 'svendborg', 'største')} andel af de {nw()} byer. Tjek lokalplan, byplanvedtægt og deklarationer, før du bestiller. Siden gælder også Thurø, Tåsinge (Vindeby og Troense), Stenstrup, Skårup og Gudme.",
})
SOL_HOMES_SRC_NEW.update({"koege": [], "svendborg": ["svb_sol"]})
SOL_HOMES_H.update({"koege": "Huse fra Køge til Borup og Bjæverskov", "svendborg": "Ældre huse på Sydfyn og Tåsinge"})
SOL_XFAQ.update({
 "koege": [("Hvor meget mindre giver et østvendt tag i Køge?", lambda: f"PVGIS beregner ca. {tal(PV['koege']['oest'])} kWh pr. kWp om året mod øst og {tal(PV['koege']['vest'])} kWh mod vest, mod {tal(PV['koege']['syd'])} kWh mod syd ved 35° hældning. Et østvendt 6 kWp-anlæg giver dermed ca. {tal((PV['koege']['syd']-PV['koege']['oest'])*6)} kWh mindre om året.", ["pvo_koege", "pvv_koege", "pv_koege"])],
 "svendborg": [("Hvor meget giver solceller i Svendborg om sommeren?", lambda: f"PVGIS beregner ca. {tal(PV['svendborg']['months'][5]*6)} kWh i juni og {tal(PV['svendborg']['months'][6]*6)} kWh i juli fra et 6 kWp-anlæg mod syd. Over hele året giver det ca. {tal(PV['svendborg']['syd']*6)} kWh.", ["pv_svendborg"])],
})
VP_HEAT.update({
 "koege": ("Halvdelen af husene i Køge Kommune har naturgas",
   lambda: f"{tal(HEAT['koege']['CN'])} beboede parcel- og rækkehuse i Køge Kommune ({hp('koege','CN',1)}) har naturgas, {rk(_CN, 'koege', 'højeste')} andel af de {nw()} byer, mod {hp('dk','CN',1)} på landsplan. Kun {hp('koege','FJ',1)} har fjernvarme. {tal(HEAT['koege']['VP'])} huse ({hp('koege','VP',1)}) har allerede varmepumpe, og {tal(HEAT['koege']['CO'])} har stadig oliefyr."),
 "svendborg": ("Gas, varmepumper og fjernvarme i Svendborg Kommune",
   lambda: f"{hp('svendborg','CN',1)} af de {tal(hs('svendborg'))} beboede parcel- og rækkehuse i Svendborg Kommune har naturgas, og {hp('svendborg','FJ',1)} har fjernvarme. {tal(HEAT['svendborg']['VP'])} huse ({hp('svendborg','VP',1)}) har allerede varmepumpe, {rk(_VP, 'svendborg', 'højeste')} andel af de {nw()} byer, mod {hp('dk','VP',1)} på landsplan."),
})
VP_HEAT_SRC_NEW.update({"koege": ["koe_energi"], "svendborg": ["svb_vp2030"]})
VP_TOWNS.update({
 "koege": [("Køge (Nylandsvej, K02)", "Fjernvarme under udbygning. Gravning ved Ølsemaglevej Øst og Strandlodsvej", ["kfv_grav"]),
           ("Køge (K05, K06, K08)", "Projektforslaget søges annulleret. Nyt forslag ventes i 2027", ["kfv_pm"]),
           ("Borup", "Eget værk: Borup Varmeværk", ["ft_pris", "koe_borup"]),
           ("Bjæverskov", "Nyt værk indviet 19/9 2026. Overskudsvarme fra Energinet", ["df_bjae"]),
           ("Ejby", "Tjek adressen i kommunens varmeplan", ["koe_energi"]),
           ("Lille Skensved", "Tjek adressen i kommunens varmeplan", ["koe_energi"])],
 "svendborg": [("Svendborg", "Svendborg Fjernvarme. Nye områder efter ny varmepumpe (2028)", ["sfv_ud", "df_svb"]),
               ("Stenstrup", "Eget værk: Stenstrup Fjernvarme", ["svb_fv", "ft_pris"]),
               ("Skårup", "Eget værk: Skårup Fjernvarme", ["svb_fv", "ft_pris"]),
               ("Ollerup", "Ikke længere fjernvarmeområde. Tilskud til varmepumpe muligt", ["svb_oll"]),
               ("Vester Skerninge", "Ikke længere fjernvarmeområde. Tilskud til varmepumpe muligt", ["svb_oll"]),
               ("Lundeborg", "Fjernvarmeprojektet annulleret 2025. Individuel varme", ["svb_lund"])],
})
VP_TOWNS_NOTE.update({
 "koege": "Bor du i Ejby, Lille Skensved, Vemmedrup eller en af landsbyerne, så slå adressen op i kommunens varmeplan, før du søger tilskud. Har du tilslutningspligt til naturgas, skal du søge dispensation hos Plan.",
 "svendborg": "Bor du på Thurø, Tåsinge eller i en landsby, så slå adressen op på kommunens varmeplanskort, før du søger tilskud. Kortet viser vedtaget fjernvarme, fjernvarmepotentiale og områder til individuel opvarmning.",
})
VP_XFAQ.update({
 "koege": [("Hvor mange huse i Køge Kommune har stadig gas- eller oliefyr?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['koege']['CN'])} beboede parcel- og rækkehuse med naturgas og {tal(HEAT['koege']['CO'])} med oliefyr i 2026, ud af {tal(hs('koege'))}. {tal(HEAT['koege']['ELV'])} har elvarme og {tal(HEAT['koege']['VP'])} varmepumpe.", ["dst_bol102"])],
 "svendborg": [("Hvor mange huse i Svendborg Kommune har allerede varmepumpe?", lambda: f"{tal(HEAT['svendborg']['VP'])} beboede parcel- og rækkehuse ({hp('svendborg','VP',1)}) ifølge Danmarks Statistik, 2026, mod {hp('dk','VP',1)} på landsplan. {tal(HEAT['svendborg']['CN'])} har stadig naturgas og {tal(HEAT['svendborg']['CO'])} oliefyr.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "koege": [("Det nye værk i <strong>Bjæverskov</strong> henter ca. 40 °C varmt vand fra kølingen af Energinets transformerstation vest for byen, og to varmepumper løfter det til ca. 70 °C. En gaskedel på 6 MW og et lager på 4.500 m³ er backup.", ["df_bjae"]),
           ("Til <strong>Borup Varmeværk</strong> er en ny elkedel ved værket på Bækgårdsvej VVM-screenet. Køge Kommune vurderede, at projektet ikke vil påvirke miljøet væsentligt.", ["koe_borup"])],
 "svendborg": [("<strong>Svendborg Fjernvarme</strong> har i dag en 16 MW ammoniak-varmepumpe, en 25 MW elkedel, tre gasmotorer og gaskedler. Cirka en tredjedel af varmen kommer fra gas, efter at affaldsforbrændingen lukkede i 2023.", ["df_svb"]),
               ("Med en ny 25 MW varmepumpe og en ny 25 MW elkedel skal gasandelen ned fra ca. 35 til ca. 5 %, og 80-90 % af varmen skal komme fra el. Anlæggene ventes i fuld drift fra midten af 2028.", ["df_svb"])],
})
FV_SHARE.update({
 "koege": lambda: f"Kun {hp('koege','FJ',1)} af de beboede parcel- og rækkehuse i Køge Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['koege']['CN'])} huse ({hp('koege','CN',1)}) har naturgas, {tal(HEAT['koege']['CO'])} oliefyr og {tal(HEAT['koege']['ELV'])} elvarme.",
 "svendborg": lambda: f"{hp('svendborg','FJ',1)} af de beboede parcel- og rækkehuse i Svendborg Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Svendborg Kommune opgør selv 7.757 gasopvarmede og 1.939 olieopvarmede bygninger og har som mål, at 90 % af oliefyrene og 65 % af gasfyrene er skiftet ud senest i 2030.",
})
FV_SOURCES_H.update({"koege": "Overskudsvarme i Bjæverskov og elkedel i Borup", "svendborg": "Varmepumper, elkedler og gas i Svendborg"})
_reg_age_old5 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "koege":
        return (f"{tal(B['1960-1979'])} af de beboede huse i Køge Kommune ({pct(B['1960-1979'], t)}) er bygget i 1960-1979. Tjek lokalplanen for dit kvarter, før du bestiller: kommunen kan kun i mindre grad dispensere.", ["koe_disp"])
    if c == "svendborg":
        return (f"{tal(B['før 1960'])} af kommunens beboede huse ({pct(B['før 1960'], t)}) er bygget før 1960. Bor du i et ældre kvarter, så tjek byplanvedtægt og deklarationer for regler om tagmateriale.", ["svb_sol"])
    return _reg_age_old5(c, kommune)

# ---------- daglig by-rutine 31. okt. 2026: Faaborg (DK1, Faaborg-Midtfyn Kommune) og Aabenraa (DK1, Region Syddanmark) ----------
_CA = lambda x: HEAT[x]["CA"] / hs(x); _STR = lambda x: ROOF[x]["T"]["14"] / ROOF[x]["tot"]; _MET = lambda x: ROOF[x]["T"]["12"] / ROOF[x]["tot"]
SOL_ORDER.update({
 "faaborg": ["boliger", "lokalt", "produktion", "tage", "faq", "guides"],
 "aabenraa": ["tage", "lokalt", "boliger", "produktion", "guides", "faq"],
})
VP_ORDER.update({
 "faaborg": ["lokale-byer", "lokalt", "opvarmning", "pris", "faq", "guides"],
 "aabenraa": ["lokalt", "opvarmning", "pris", "lokale-byer", "guides", "faq"],
})
FV_ORDER.update({
 "faaborg": ["status", "andel", "priser", "billigst", "varmekilder", "faq"],
 "aabenraa": ["priser", "status", "andel", "varmekilder", "billigst", "faq"],
})
SOL_PROD.update({
 "faaborg": ("Solproduktion på Sydfyn: Faaborg",
   lambda: f"PVGIS beregner ca. <strong>{tal(PV['faaborg']['syd'])} kWh pr. kWp om året</strong> for et sydvendt tag med 35° hældning i Faaborg, {rk(_PVY, 'faaborg', 'højeste')} af de {nw()} byer på dette site. Et 6 kWp-anlæg mod syd giver dermed ca. {tal(PV['faaborg']['syd']*6)} kWh om året. Maj er den bedste måned med ca. {tal(PV['faaborg']['months'][4]*6)} kWh, mens december kun giver ca. {tal(PV['faaborg']['months'][11]*6)} kWh."),
 "aabenraa": ("Øst, vest eller syd: produktion i Aabenraa",
   lambda: f"For et sydvendt tag med 35° hældning i Aabenraa beregner PVGIS ca. {tal(PV['aabenraa']['syd'])} kWh pr. kWp om året. Vender taget mod vest, bliver det ca. {tal(PV['aabenraa']['vest'])} kWh, og mod øst ca. {tal(PV['aabenraa']['oest'])} kWh pr. kWp. Ved den optimale hældning på {PV['aabenraa']['opt_angle']}° når et sydvendt anlæg ca. {tal(PV['aabenraa']['opt'])} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"faaborg": ["pv_faaborg", "pvgis"], "aabenraa": ["pv_aabenraa", "pvo_aabenraa", "pvv_aabenraa"]})
SOL_ROOF.update({
 "faaborg": ("Stråtag og cementsten i Faaborg-Midtfyn",
   lambda: f"{tal(ROOF['faaborg']['T']['14'])} parcel- og rækkehuse i Faaborg-Midtfyn Kommune har <strong>stråtag</strong> ({rp('faaborg','14',1)}), {rk(_STR, 'faaborg', 'største')} andel af de {nw()} byer og mod {rp('dk','14',1)} i hele landet. {rp('faaborg','08')} har cementsten, {rp('faaborg','06')} fibercement og {rp('faaborg','10')} tegl. Er taget af ældre fibercement, så få det vurderet, før panelerne skrues fast: ifølge Bolius kan det indeholde asbest.",
   ["dst_bygb50", "bolius_asb"]),
 "aabenraa": ("Metaltage, eternit og tegl i Aabenraa Kommune",
   lambda: f"{rp('aabenraa','12',1)} af parcel- og rækkehusene i Aabenraa Kommune har tag af <strong>metalplader</strong>, {rk(_MET, 'aabenraa', 'største')} andel af de {nw()} byer. {rp('aabenraa','06')} har fibercement, {rp('aabenraa','08')} cementsten og {rp('aabenraa','10')} tegl, mens {rp('aabenraa','02',1)} har fladt tag. Monteringen afhænger af tagtypen, så få installatøren til at se taget, før du får et tilbud.",
   ["dst_bygb50", "bolius_mont"]),
})
SOL_HOMES.update({
 "faaborg": lambda: f"{pct(STOCK['faaborg']['B']['før 1960'],STOCK['faaborg']['tot'])} af de {tal(STOCK['faaborg']['tot'])} beboede parcel- og rækkehuse i Faaborg-Midtfyn Kommune er bygget før 1960, {rk(_OLD, 'faaborg', 'største')} andel af de {nw()} byer. Kommunens største by er Ringe med {tal(town('faaborg','Ringe'))} indbyggere, tæt fulgt af Faaborg med {tal(town('faaborg','Faaborg'))}. Siden gælder også Årslev, Nørre Lyndelse, Ryslinge og Kværndrup.",
 "aabenraa": lambda: f"Aabenraa Kommune har {tal(STOCK['aabenraa']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['aabenraa']['ejer'],STOCK['aabenraa']['tot'])} er ejerboliger. {pct(STOCK['aabenraa']['B']['1960-1979'],STOCK['aabenraa']['tot'])} er bygget i 1960-1979. Siden gælder også Rødekro ({tal(town('aabenraa','Rødekro'))} indbyggere), Padborg, Tinglev, Løjt Kirkeby og Kruså.",
})
SOL_HOMES_SRC_NEW.update({"faaborg": ["fmk_elv"], "aabenraa": []})
SOL_HOMES_H.update({"faaborg": "Ældre huse fra Faaborg til Ringe", "aabenraa": "Huse fra Aabenraa til Padborg og Tinglev"})
SOL_XFAQ.update({
 "faaborg": [("Hvor meget giver solceller i Faaborg om sommeren?", lambda: f"PVGIS beregner ca. {tal(PV['faaborg']['months'][5]*6)} kWh i juni og {tal(PV['faaborg']['months'][6]*6)} kWh i juli fra et 6 kWp-anlæg mod syd. Over hele året giver det ca. {tal(PV['faaborg']['syd']*6)} kWh.", ["pv_faaborg"])],
 "aabenraa": [("Kan det betale sig med solceller på et vestvendt tag i Aabenraa?", lambda: f"Et vestvendt tag giver ifølge PVGIS ca. {tal(PV['aabenraa']['vest'])} kWh pr. kWp om året mod {tal(PV['aabenraa']['syd'])} kWh mod syd. Et vestvendt 6 kWp-anlæg giver dermed ca. {tal(PV['aabenraa']['vest']*6)} kWh om året, og mere af strømmen kommer sidst på eftermiddagen.", ["pvv_aabenraa", "pv_aabenraa"])],
})
VP_HEAT.update({
 "faaborg": ("Gas, træpiller og varmepumper i Faaborg-Midtfyn",
   lambda: f"Kun {hp('faaborg','FJ',1)} af de {tal(hs('faaborg'))} beboede parcel- og rækkehuse i Faaborg-Midtfyn Kommune har fjernvarme, mod {hp('dk','FJ',1)} på landsplan. {tal(HEAT['faaborg']['CN'])} ({hp('faaborg','CN',1)}) har naturgas, og {tal(HEAT['faaborg']['CA'])} ({hp('faaborg','CA',1)}) har centralvarme med en anden kilde end olie og gas, fx træpiller, {rk(_CA, 'faaborg', 'største')} andel af de {nw()} byer. {tal(HEAT['faaborg']['VP'])} huse ({hp('faaborg','VP',1)}) har allerede varmepumpe."),
 "aabenraa": ("Elvarme i hvert ellevte hus i Aabenraa Kommune",
   lambda: f"{tal(HEAT['aabenraa']['ELV'])} beboede parcel- og rækkehuse i Aabenraa Kommune ({hp('aabenraa','ELV',1)}) har elvarme, {rk(_EL, 'aabenraa', 'højeste')} andel af de {nw()} byer, mod {hp('dk','ELV',1)} på landsplan. {hp('aabenraa','FJ',1)} har fjernvarme, {tal(HEAT['aabenraa']['CN'])} naturgas og {tal(HEAT['aabenraa']['CO'])} oliefyr. Elvarme er en af de varmekilder, Varmepumpepuljen giver tilskud til at skifte ud."),
})
VP_HEAT_SRC_NEW.update({"faaborg": ["fmk_vp"], "aabenraa": ["se_vpp"]})
VP_TOWNS.update({
 "faaborg": [("Faaborg", "FFV Varme. Udvidelsen i Faaborg nordvest er sat på pause", ["ffv_proj"]),
             ("Ringe", "Midtfyns Fjernvarme", ["ft_pris", "df_mfe"]),
             ("Kværndrup", "Eget værk: Kværndrup Fjernvarme", ["fmk_elv", "ft_pris"]),
             ("Korinth", "Fjernvarmeprojektet aflyst 10/12 2025. Tilskud til varmepumpe muligt", ["fmk_kor"]),
             ("Espe", "Fjernvarmeprojektet afsluttet uden fjernvarme", ["ffv_proj"]),
             ("Brobyværk, Horne, Vester Åby", "Fjernvarmeprojekterne sat på pause i ca. et år", ["ffv_pause"])],
 "aabenraa": [("Aabenraa og Rødekro", "Aabenraa Fjernvarme", ["afv_pris", "ft_pris"]),
              ("Bolderslev", "Fjernvarme på vej. De første forbrugere ventes i 1. kvartal 2027", ["afv_bol"]),
              ("Varnæs og Bovrup", "Fjernvarme under udrulning. Konverteringsbidrag 3.700 kr. om året", ["afv_var", "afv_pris"]),
              ("Tinglev", "Aabenraa Fjernvarme med transmissionsbidrag", ["afv_pris"]),
              ("Padborg", "Eget værk: Padborg Fjernvarme", ["ft_pris"]),
              ("Tumbøl og Felsted", "Overskudsvarme fra en biogasgård i Tumbøl", ["afv_gylle"])],
})
VP_TOWNS_NOTE.update({
 "faaborg": "Bor du i en af de mange landsbyer uden for fjernvarmen, så tjek kommunens varmeplan, før du søger tilskud. Planen er kun vejledende, men tilskuddet bortfalder, når et konkret fjernvarmeprojekt er godkendt og sat i gang.",
 "aabenraa": "Bor du uden for byerne med fjernvarme, så slå adressen op i kommunens varmeplanlægning, før du søger tilskud. Områder, hvor fjernvarmen ikke kan nå ud, udpeges til individuel opvarmning.",
})
VP_XFAQ.update({
 "faaborg": [("Hvor mange huse i Faaborg-Midtfyn har stadig gas- eller oliefyr?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['faaborg']['CN'])} beboede parcel- og rækkehuse med naturgas og {tal(HEAT['faaborg']['CO'])} med oliefyr i 2026, ud af {tal(hs('faaborg'))}. {tal(HEAT['faaborg']['ELV'])} har elvarme og {tal(HEAT['faaborg']['VP'])} varmepumpe.", ["dst_bol102"])],
 "aabenraa": [("Hvor mange huse i Aabenraa Kommune har allerede varmepumpe?", lambda: f"{tal(HEAT['aabenraa']['VP'])} beboede parcel- og rækkehuse ({hp('aabenraa','VP',1)}) ifølge Danmarks Statistik, 2026, mod {hp('dk','VP',1)} på landsplan. {tal(HEAT['aabenraa']['ELV'])} har elvarme og {tal(HEAT['aabenraa']['CN'])} naturgas.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "faaborg": [("Faaborg-Midtfyn Kommune beskriver forsyningen som <strong>et net af små og mellemstore kraftvarmeværker</strong>, og den kollektive varmeforsyning dækkes af fjernvarmeselskaberne.", ["fmk_elv"]),
             ("Ifølge varmeplanen skal ny fjernvarme hovedsageligt bygge på <strong>lokal spildvarme og varmepumper</strong>. Hvor fjernvarme ikke er muligt, peger kommunen overvejende på individuelle varmepumper.", ["fmk_vp"])],
 "aabenraa": [("På en gård i <strong>Tumbøl</strong> kører gasmotorer på biogas fra gylle. Om sommeren ventes overskudsvarmen at kunne forsyne både Tumbøl og Felsted via Aabenraa Fjernvarmes net.", ["afv_gylle"]),
              ("Kommunens varmeplan fra 2022 åbner for <strong>ø-løsninger</strong>, hvor nye varmekilder forsyner et lukket net i byer langt fra det eksisterende fjernvarmenet.", ["abr_vp22"])],
})
FV_SHARE.update({
 "faaborg": lambda: f"{hp('faaborg','FJ',1)} af de beboede parcel- og rækkehuse i Faaborg-Midtfyn Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Kommunens varmeplan regnede med, at ca. 12.675 af kommunens 25.992 ejendomme ville have fjernvarme, når de besluttede udbygninger var færdige, og at 2.813 ejendomme allerede havde egen varmepumpe.",
 "aabenraa": lambda: f"{hp('aabenraa','FJ',1)} af de beboede parcel- og rækkehuse i Aabenraa Kommune har fjernvarme, tæt på landsgennemsnittet på {hp('dk','FJ',1)}. {tal(HEAT['aabenraa']['CN'])} huse ({hp('aabenraa','CN',1)}) har naturgas og {tal(HEAT['aabenraa']['ELV'])} ({hp('aabenraa','ELV',1)}) elvarme.",
})
FV_SOURCES_H.update({"faaborg": "Kraftvarme, spildvarme og varmepumper i Faaborg-Midtfyn", "aabenraa": "Biogas i Tumbøl og nye net i Aabenraa"})
_reg_age_old6 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "faaborg":
        return (f"{tal(B['før 1960'])} af kommunens beboede huse ({pct(B['før 1960'], t)}) er bygget før 1960. Ligger dit hus i en bevarende lokalplan eller byplanvedtægt, skal du søge dispensation, før du sætter solceller op.", ["fmk_elv"])
    if c == "aabenraa":
        return (f"{tal(B['1960-1979'])} af de beboede huse i Aabenraa Kommune ({pct(B['1960-1979'], t)}) er bygget i 1960-1979. Tjek fanen med lokal- og kommuneplaner i Byg og Miljø for dit kvarter, før du bestiller.", ["abr_bom"])
    return _reg_age_old6(c, kommune)

# ---------- daglig by-rutine 1. nov. 2026: Herning (DK1, Region Midtjylland) og Greve (DK2, Region Sjælland) ----------
_B6079 = lambda x: STOCK[x]["B"]["1960-1979"] / STOCK[x]["tot"]; _CEM = lambda x: ROOF[x]["T"]["08"] / ROOF[x]["tot"]; _FLAD = lambda x: ROOF[x]["T"]["02"] / ROOF[x]["tot"]
_GSTR = "Greve Strand (del af Hovedstadsområdet)"
SOL_ORDER.update({
 "herning": ["lokalt", "tage", "produktion", "boliger", "faq", "guides"],
 "greve": ["lokalt", "tage", "produktion", "boliger", "faq", "guides"],
})
VP_ORDER.update({
 "herning": ["opvarmning", "lokale-byer", "lokalt", "pris", "guides", "faq"],
 "greve": ["lokalt", "lokale-byer", "opvarmning", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "herning": ["andel", "priser", "status", "billigst", "varmekilder", "faq"],
 "greve": ["status", "priser", "andel", "billigst", "varmekilder", "faq"],
})
SOL_PROD.update({
 "herning": ("Sol i Midtjylland: juni vs. december i Herning",
   lambda: f"Et sydvendt 6 kWp-anlæg i Herning giver ifølge PVGIS ca. {tal(PV['herning']['months'][5]*6)} kWh i juni, men kun ca. {tal(PV['herning']['months'][11]*6)} kWh i december. Over hele året lander et anlæg med 35° hældning på ca. <strong>{tal(PV['herning']['syd']*6)} kWh</strong> ({tal(PV['herning']['syd'])} kWh pr. kWp) – {rk(_PVY, 'herning', 'laveste', rev=True)} blandt de {nw()} byer her på sitet. Ved optimal hældning ({PV['herning']['opt_angle']}°) stiger årsudbyttet til ca. {tal(PV['herning']['opt']*6)} kWh."),
 "greve": ("Syd, øst eller vest: produktion i Greve",
   lambda: f"For et sydvendt tag med 35° hældning i Greve beregner PVGIS ca. {tal(PV['greve']['syd'])} kWh pr. kWp om året. Et tag mod øst giver ca. {tal(PV['greve']['oest'])} kWh og mod vest ca. {tal(PV['greve']['vest'])} kWh pr. kWp, altså ca. {pct(PV['greve']['vest'], PV['greve']['syd'])} af et sydvendt tag. Maj og juni er de bedste måneder med ca. {tal(PV['greve']['months'][4]*6)} og {tal(PV['greve']['months'][5]*6)} kWh fra et 6 kWp-anlæg mod syd."),
})
SOL_PROD_SRC_NEW.update({"herning": ["pv_herning", "pvgis"], "greve": ["pv_greve", "pvo_greve", "pvv_greve"]})
SOL_ROOF.update({
 "herning": ("Få tegltage: cementsten dominerer i Herning",
   lambda: f"Danmarks Statistik viser, at {rp('herning','08',1)} af parcel- og rækkehusene i Herning Kommune har <strong>cementsten</strong> – {rk(_CEM, 'herning', 'største')} andel af de {nw()} byer. Fibercement dækker {rp('herning','06')}, mens tegl kun sidder på {rp('herning','10')} (landsplan {rp('dk','10')}). Bolius advarer om, at ældre fibercementplader fra før 1984 næsten altid indeholder asbest, så få taget tjekket før montage.",
   ["dst_bygb50", "bolius_asb"]),
 "greve": ("Flade tage og fibercement i Greve",
   lambda: f"{rp('greve','02',1)} af parcel- og rækkehusene i Greve Kommune har <strong>fladt tag</strong>, {rk(_FLAD, 'greve', 'højeste')} andel af de {nw()} byer, mod {rp('dk','02',1)} i hele landet. {rp('greve','06')} har fibercement, {rp('greve','08')} cementsten og {rp('greve','10')} tegl. Greve Kommunes tjekliste for anlæg uden byggetilladelse gælder kun tage, der ikke er flade, så har du fladt tag, så kontakt kommunen, før du bestiller.",
   ["dst_bygb50", "gre_tjek"]),
})
SOL_HOMES.update({
 "herning": lambda: f"Fra Herning by ({tal(town('herning','Herning'))} indbyggere) til Sunds ({tal(town('herning','Sunds'))}) og Vildbjerg ({tal(town('herning','Vildbjerg'))}) tæller kommunen {tal(STOCK['herning']['tot'])} beboede parcel- og rækkehuse. {pct(STOCK['herning']['B']['1960-1979'],STOCK['herning']['tot'])} er fra 1960-1979 – {rk(_B6079, 'herning', 'største')} andel blandt de {nw()} byer. Aulum, Kibæk og Sønder Felding er også dækket af siden.",
 "greve": lambda: f"{pct(STOCK['greve']['ejer'],STOCK['greve']['tot'])} af de {tal(STOCK['greve']['tot'])} beboede parcel- og rækkehuse i Greve Kommune er ejerboliger, {rk(_EJ, 'greve', 'højeste')} andel af de {nw()} kommuner, og {pct(STOCK['greve']['B']['1960-1979'],STOCK['greve']['tot'])} er bygget i 1960-1979, {rk(_B6079, 'greve', 'største')} andel på sitet. Byområdet Greve Strand har {tal(town('greve',_GSTR))} indbyggere ifølge Danmarks Statistik. Siden gælder også Tune ({tal(town('greve','Tune'))}), Greve Landsby og Kildebrønde.",
})
SOL_HOMES_SRC_NEW.update({"herning": [], "greve": []})
SOL_HOMES_H.update({"herning": "Fra Herning by til Sunds, Vildbjerg og Aulum", "greve": "Ejerboliger fra Greve Strand til Tune"})
SOL_XFAQ.update({
 "herning": [("Hvor meget giver solceller i Herning om vinteren?", lambda: f"PVGIS beregner ca. {tal(PV['herning']['months'][11]*6)} kWh i december og {tal(PV['herning']['months'][0]*6)} kWh i januar fra et 6 kWp-anlæg mod syd i Herning, mod ca. {tal(PV['herning']['months'][4]*6)} kWh i maj.", ["pv_herning"])],
 "greve": [("Kan solceller betale sig på et øst-vest-tag i Greve?", lambda: f"Et østvendt tag giver ifølge PVGIS ca. {tal(PV['greve']['oest'])} kWh og et vestvendt ca. {tal(PV['greve']['vest'])} kWh pr. kWp om året i Greve, mod {tal(PV['greve']['syd'])} kWh mod syd. Et 6 kWp-anlæg mod vest giver dermed ca. {tal(PV['greve']['vest']*6)} kWh om året, og mere af strømmen kommer sidst på dagen.", ["pvo_greve", "pvv_greve", "pv_greve"])],
})
VP_HEAT.update({
 "herning": ("Næsten fire ud af fem huse har fjernvarme i Herning Kommune",
   lambda: f"{hp('herning','FJ',1)} af de {tal(hs('herning'))} beboede parcel- og rækkehuse i Herning Kommune har fjernvarme, mod {hp('dk','FJ',1)} på landsplan. Kun {tal(HEAT['herning']['CN'])} ({hp('herning','CN',1)}) har naturgas og {tal(HEAT['herning']['CO'])} oliefyr, mens {tal(HEAT['herning']['CA'])} ({hp('herning','CA',1)}) har centralvarme med en anden kilde, fx træpiller, {rk(_CA, 'herning', 'største')} andel af de {nw()} byer. {tal(HEAT['herning']['VP'])} huse ({hp('herning','VP',1)}) har allerede varmepumpe."),
 "greve": ("Over halvdelen af husene i Greve har naturgas",
   lambda: f"{tal(HEAT['greve']['CN'])} beboede parcel- og rækkehuse i Greve Kommune ({hp('greve','CN',1)}) har naturgas, {rk(_CN, 'greve', 'højeste')} andel af de {nw()} byer, mod {hp('dk','CN',1)} på landsplan. Kun {hp('greve','FJ',1)} har fjernvarme. {tal(HEAT['greve']['VP'])} huse ({hp('greve','VP',1)}) har allerede varmepumpe, og {tal(HEAT['greve']['ELV'])} har elvarme."),
})
VP_HEAT_SRC_NEW.update({"herning": [], "greve": []})
VP_TOWNS.update({
 "herning": [("Herning", "Verdo. Tilslutning 25.000-40.000 kr. for et enfamiliehus", ["verdo_her_pris"]),
             ("Vildbjerg", "Eget værk: Vildbjerg Varme", ["ft_pris"]),
             ("Sunds", "Eget værk: Sunds Vand- og Varmeværk", ["ft_pris"]),
             ("Aulum", "Eget værk: Aulum Fjernvarme", ["ft_pris"]),
             ("Kibæk", "Eget værk: Kibæk Varmeværk", ["ft_pris"]),
             ("Landsbyer uden fjernvarme", "Kommunens pulje til rådgivning om fælles varmeløsninger", ["her_faelles"])],
 "greve": [("Greve Strand og Hundige", "Greve Fjernvarme. Udbygges i faser frem mod 2038", ["gfv_kan", "gre_vpl"]),
           ("Åsager, Firhøj m.fl.", "60 %-kravet nået. Gravearbejdet ventes at begynde i starten af 2027", ["gfv_kan"]),
           ("Mosede", "Mosede Fjernvarmeværk", ["gre_varme", "ft_pris"]),
           ("Tune", "Fjernvarmeprojektet aflyst i 2026. Tilskud til varmepumpe muligt igen", ["gre_tune"]),
           ("Greve Landsby og Kildebrønde", "Uden for Greve Fjernvarmes forsyningsområde", ["gfv_kan"]),
           ("Vest for motorvejen", "Tranegilde Fjernvarme", ["gfv_kan", "gre_varme"])],
})
VP_TOWNS_NOTE.update({
 "herning": "Bor du i en landsby uden fjernvarme, så tal med naboerne om en fælles varmeløsning. Kommunens pulje kræver mindst 10 boliger, hvoraf mindst halvdelen i dag har olie- eller gasfyr.",
 "greve": "Bor du øst for motorvejen, så tjek Greve Fjernvarmes udbygningsfaser, før du vælger varmepumpe. I Tune kan du igen søge tilskud fra statens varmepumpepulje, efter at fjernvarmeprojektet er aflyst.",
})
VP_XFAQ.update({
 "herning": [("Hvor mange huse i Herning Kommune har stadig olie- eller gasfyr?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['herning']['CO'])} beboede parcel- og rækkehuse med oliefyr og {tal(HEAT['herning']['CN'])} med naturgas i 2026, ud af {tal(hs('herning'))}. {tal(HEAT['herning']['ELV'])} har elvarme og {tal(HEAT['herning']['VP'])} varmepumpe.", ["dst_bol102"])],
 "greve": [("Hvor mange huse i Greve Kommune har allerede varmepumpe?", lambda: f"{tal(HEAT['greve']['VP'])} beboede parcel- og rækkehuse ({hp('greve','VP',1)}) ifølge Danmarks Statistik, 2026, mod {hp('dk','VP',1)} på landsplan. {tal(HEAT['greve']['CN'])} har stadig naturgas og {tal(HEAT['greve']['CO'])} oliefyr.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "herning": [("Verdo skriver, at 90 % af fjernvarmen til de 35.000 adresser i Herning og omegn produceres på vedvarende energi i form af <strong>biomasse</strong>.", ["verdo_her"]),
             ("Herning Kommunes pulje til <strong>fælles varmeløsninger</strong> betaler rådgivning om fx jordvarme eller en fælles luft-vand-varmepumpe i lokalområder uden fjernvarme, men ikke selve anlægget.", ["her_faelles"])],
 "greve": [("Fjernvarmen i Greve produceres i hovedtræk ved <strong>affaldsforbrænding og biomasse</strong> og en smule fossile brændsler i spidsbelastede perioder, og varmen kommer fra VEKS (Vestegnens Kraftvarmeselskab).", ["gre_varme"]),
           ("Greve er en del af <strong>hovedstadsområdets sammenhængende fjernvarmesystem</strong>, hvor varmen leveres via store transmissionsrør tæt ved Køge Bugt-motorvejen.", ["gfv_kan"])],
})
FV_SHARE.update({
 "herning": lambda: f"{hp('herning','FJ',1)} af de beboede parcel- og rækkehuse i Herning Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Kun {tal(HEAT['herning']['CN'])} huse ({hp('herning','CN',1)}) har naturgas og {tal(HEAT['herning']['CO'])} oliefyr.",
 "greve": lambda: f"Kun {hp('greve','FJ',1)} af de beboede parcel- og rækkehuse i Greve Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['greve']['CN'])} huse ({hp('greve','CN',1)}) har naturgas, {rk(_CN, 'greve', 'højeste')} andel af de {nw()} byer.",
})
FV_SOURCES_H.update({"herning": "Biomasse i Herning og fælles varme i landsbyerne", "greve": "Affald og biomasse fra VEKS i Greve"})
_reg_age_old7 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "herning":
        return (f"{tal(B['1960-1979'])} af de beboede huse i Herning Kommune ({pct(B['1960-1979'], t)}) er bygget i 1960-1979. Er du i tvivl om, hvad taget kan bære, så send skitser og en beregning af lasten via Byg og Miljø, som kommunen anbefaler.", ["her_sol"])
    if c == "greve":
        return (f"{tal(B['1960-1979'])} af de beboede huse i Greve Kommune ({pct(B['1960-1979'], t)}) er bygget i 1960-1979. Find lokalplanen for dit kvarter og tjek, om den forbyder blanke og reflekterende tagmaterialer: så skal panelerne være antirefleksbehandlede.", ["gre_tjek"])
    return _reg_age_old7(c, kommune)

# ---------- daglig by-rutine 2. nov. 2026: Hjørring (DK1, Region Nordjylland) og Holte (Rudersdal Kommune, DK2, Region Hovedstaden) ----------
_FIB = lambda x: ROOF[x]["T"]["06"] / ROOF[x]["tot"]; _TEGL = lambda x: ROOF[x]["T"]["10"] / ROOF[x]["tot"]; _CO = lambda x: HEAT[x]["CO"] / hs(x)
_RHOV = "Rudersdal (del af Hovedstadsområdet)"
SOL_ORDER.update({
 "hjoerring": ["tage", "produktion", "lokalt", "boliger", "faq", "guides"],
 "holte": ["boliger", "lokalt", "tage", "produktion", "guides", "faq"],
})
VP_ORDER.update({
 "hjoerring": ["lokale-byer", "opvarmning", "pris", "lokalt", "faq", "guides"],
 "holte": ["opvarmning", "lokalt", "pris", "lokale-byer", "guides", "faq"],
})
FV_ORDER.update({
 "hjoerring": ["priser", "status", "billigst", "andel", "faq", "varmekilder"],
 "holte": ["status", "andel", "varmekilder", "priser", "billigst", "faq"],
})
SOL_PROD.update({
 "hjoerring": ("Lyse sommernætter, mørk vinter: produktion i Hjørring",
   lambda: f"PVGIS beregner ca. {tal(PV['hjoerring']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Hjørring. Juni giver ca. {tal(PV['hjoerring']['months'][5]*6)} kWh fra et 6 kWp-anlæg mod syd, {rk(lambda x: PV[x]['months'][5], 'hjoerring', 'højeste')} junital af de {nw()} byer, mens december kun giver ca. {tal(PV['hjoerring']['months'][11]*6)} kWh. Ved den optimale hældning på {PV['hjoerring']['opt_angle']}° bliver det ca. {tal(PV['hjoerring']['opt']*6)} kWh om året."),
 "holte": ("Hvor meget giver solceller i Holte?",
   lambda: f"For et sydvendt tag med 35° hældning i Holte beregner PVGIS ca. <strong>{tal(PV['holte']['syd'])} kWh pr. kWp om året</strong>. Et 6 kWp-anlæg giver dermed ca. {tal(PV['holte']['syd']*6)} kWh om året mod syd og ca. {tal(PV['holte']['oest']*6)} kWh mod øst. Har du fladt tag, så husk, at stativer kan ændre husets udseende, og at ældre lokalplaner i Rudersdal kan regulere det."),
})
SOL_PROD_SRC_NEW.update({"hjoerring": ["pv_hjoerring", "pvgis"], "holte": ["pv_holte", "pvo_holte", "rud_solvp"]})
SOL_ROOF.update({
 "hjoerring": ("Næsten halvdelen af tagene i Hjørring er fibercement",
   lambda: f"{rp('hjoerring','06',1)} af parcel- og rækkehusene i Hjørring Kommune har tag af <strong>fibercement</strong>, {rk(_FIB, 'hjoerring', 'højeste')} andel af de {nw()} byer, mod {rp('dk','06',1)} i hele landet. {rp('hjoerring','10')} har tegl og {rp('hjoerring','08')} cementsten. Ifølge Bolius indeholder bølge- og kunstskiferplader fra før 1984 næsten altid asbest, så få taget vurderet, før panelerne skrues fast.",
   ["dst_bygb50", "bolius_asb"]),
 "holte": ("Tegl og flade tage i Rudersdal",
   lambda: f"{rp('holte','10')} af parcel- og rækkehusene i Rudersdal Kommune har <strong>tegltag</strong>, {rk(_TEGL, 'holte', 'højeste')} andel af de {nw()} byer, og {rp('holte','02',1)} har <strong>fladt tag</strong>, {rk(lambda x: ROOF[x]['T']['02'] / ROOF[x]['tot'], 'holte', 'højeste')} andel på sitet, mod {rp('dk','02',1)} i hele landet. Kun {rp('holte','06')} har fibercement. Kommunen beder dig oplyse, om panelerne ligger oven på taget, er indfældet eller står på stativ, hvis du skal søge dispensation.",
   ["dst_bygb50", "rud_solvp"]),
})
SOL_HOMES.update({
 "hjoerring": lambda: f"Hjørring Kommune har {tal(STOCK['hjoerring']['tot'])} beboede parcel- og rækkehuse, og kun {pct(STOCK['hjoerring']['B']['2000+'],STOCK['hjoerring']['tot'])} er bygget i 2000 eller senere, {rk(_NEW, 'hjoerring', 'laveste', rev=True)} andel af de {nw()} byer. {pct(STOCK['hjoerring']['B']['før 1960'],STOCK['hjoerring']['tot'])} er fra før 1960. Hjørring by har {tal(town('hjoerring','Hjørring'))} indbyggere, og siden gælder også Hirtshals ({tal(town('hjoerring','Hirtshals'))}), Sindal ({tal(town('hjoerring','Sindal'))}), Vrå, Tårs og Løkken.",
 "holte": lambda: f"{pct(STOCK['holte']['ejer'],STOCK['holte']['tot'])} af de {tal(STOCK['holte']['tot'])} beboede parcel- og rækkehuse i Rudersdal Kommune er ejerboliger, {rk(_EJ, 'holte', 'højeste')} andel af de {nw()} kommuner, og {pct(STOCK['holte']['B']['1960-1979'],STOCK['holte']['tot'])} er bygget i 1960-1979. Ifølge Danmarks Statistik bor {tal(town('holte',_RHOV))} i den del af Hovedstadsområdet, der ligger i kommunen, og {tal(town('holte','Birkerød'))} i Birkerød. Siden gælder hele Rudersdal Kommune, hvis rådhus ligger i Holte.",
})
SOL_HOMES_SRC_NEW.update({"hjoerring": [], "holte": ["rud_fjv"]})
SOL_HOMES_H.update({"hjoerring": "Ældre huse fra Hjørring til Hirtshals og Løkken", "holte": "Ejerboliger i Holte og resten af Rudersdal"})
SOL_XFAQ.update({
 "hjoerring": [("Hvor meget giver solceller i Hjørring om sommeren og vinteren?", lambda: f"PVGIS beregner ca. {tal(PV['hjoerring']['months'][5]*6)} kWh i juni og {tal(PV['hjoerring']['months'][6]*6)} kWh i juli fra et 6 kWp-anlæg mod syd i Hjørring, men kun ca. {tal(PV['hjoerring']['months'][11]*6)} kWh i december og {tal(PV['hjoerring']['months'][0]*6)} kWh i januar.", ["pv_hjoerring"])],
 "holte": [("Hvor meget giver et øst- eller vestvendt tag i Holte?", lambda: f"Ca. {tal(PV['holte']['oest'])} kWh pr. kWp om året mod øst og {tal(PV['holte']['vest'])} kWh mod vest, mod {tal(PV['holte']['syd'])} kWh mod syd (PVGIS, 35°). Et 6 kWp-anlæg mod vest giver dermed ca. {tal(PV['holte']['vest']*6)} kWh om året.", ["pvo_holte", "pvv_holte", "pv_holte"])],
})
VP_HEAT.update({
 "hjoerring": ("Næsten to ud af tre huse har fjernvarme i Hjørring Kommune",
   lambda: f"{hp('hjoerring','FJ',1)} af de {tal(hs('hjoerring'))} beboede parcel- og rækkehuse i Hjørring Kommune har fjernvarme, mod {hp('dk','FJ',1)} på landsplan. {tal(HEAT['hjoerring']['CO'])} huse ({hp('hjoerring','CO',1)}) har stadig oliefyr, {rk(_CO, 'hjoerring', 'højeste')} andel af de {nw()} byer, og {tal(HEAT['hjoerring']['CA'])} har centralvarme med en anden kilde, fx træpiller. Kun {tal(HEAT['hjoerring']['CN'])} har naturgas, og {tal(HEAT['hjoerring']['VP'])} ({hp('hjoerring','VP',1)}) har allerede varmepumpe."),
 "holte": ("Seks ud af ti huse i Rudersdal har naturgas",
   lambda: f"{tal(HEAT['holte']['CN'])} beboede parcel- og rækkehuse i Rudersdal Kommune ({hp('holte','CN',1)}) har naturgas, {rk(_CN, 'holte', 'højeste')} andel af de {nw()} byer, mod {hp('dk','CN',1)} på landsplan. Kun {hp('holte','FJ',1)} har fjernvarme. {tal(HEAT['holte']['VP'])} huse ({hp('holte','VP',1)}) har allerede varmepumpe, og {tal(HEAT['holte']['CO'])} har oliefyr."),
})
VP_HEAT_SRC_NEW.update({"hjoerring": [], "holte": []})
VP_TOWNS.update({
 "hjoerring": [("Hjørring", "Hjørring Varmeforsyning. Tilslutning 14.562,50 kr. + stikledning for et standardhus", ["hjv_tilslut"]),
               ("Hirtshals", "Eget værk: Hirtshals Fjernvarme", ["hjo_vpl", "ft_pris"]),
               ("Sindal", "Eget værk: Sindal Varmeforsyning", ["hjo_vpl", "ft_pris"]),
               ("Vrå", "Eget værk: Vrå Varmeværk", ["hjo_vpl", "ft_pris"]),
               ("Løkken", "Eget værk: Løkken Varmeværk", ["hjo_vpl", "ft_pris"]),
               ("Tornby, Horne, Bjergby m.fl.", "Hjørring Varmeforsyning har indstillet arbejdet med fjernvarme", ["hjv_status"])],
 "holte": [("Holte og Øverød", "Fjernvarmeprojektet aflyst i juni 2026", ["rud_fjv"]),
           ("Gl. Holte, Nærum, Trørød, Søllerød", "Fjernvarmeprojektet aflyst i juni 2026", ["rud_fjv"]),
           ("Skodsborg", "Med i det aflyste projekt for Gl. Holte m.fl.", ["rud_fjv"]),
           ("Birkerød", "Norfors' projekt for ca. 4.700 kunder i Birkerød og Bistrup fortsætter", ["rud_fjv"]),
           ("Vedbæk", "E.ON's projekt for ca. 530 kunder er forsinket", ["rud_fjv"]),
           ("Eksisterende net i Holte", "Holte Fjernvarme, ejet og drevet af Norfors siden 1. juli 2023", ["nf_holte"])],
})
VP_TOWNS_NOTE.update({
 "hjoerring": "Bor du i en af landsbyerne, hvor Hjørring Varmeforsyning har opgivet fjernvarmen, peger værket selv på varmepumpen som den billigste løsning for husejeren. Har du fået et varmebrev, så brug linket til boliganalysen i brevet.",
 "holte": "Bor du i Holte, Øverød, Gl. Holte, Nærum, Trørød, Søllerød eller Skodsborg, kommer fjernvarmen ikke foreløbig. Skifter du kun gasfyret ud med en varmepumpe, udløser det ikke tilslutningspligt, og du er ikke udelukket fra Varmepumpepuljen, der er lukket for 2026 og forlænges i 2027.",
})
VP_XFAQ.update({
 "hjoerring": [("Hvor mange huse i Hjørring Kommune har stadig oliefyr?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['hjoerring']['CO'])} beboede parcel- og rækkehuse med oliefyr og {tal(HEAT['hjoerring']['CN'])} med naturgas i 2026, ud af {tal(hs('hjoerring'))}. {tal(HEAT['hjoerring']['ELV'])} har elvarme og {tal(HEAT['hjoerring']['VP'])} varmepumpe.", ["dst_bol102"])],
 "holte": [("Hvor mange huse i Rudersdal Kommune har gasfyr?", lambda: f"{tal(HEAT['holte']['CN'])} af de {tal(hs('holte'))} beboede parcel- og rækkehuse ({hp('holte','CN',1)}) har naturgas ifølge Danmarks Statistik, 2026. {tal(HEAT['holte']['VP'])} har allerede varmepumpe, og {tal(HEAT['holte']['FJ'])} har fjernvarme.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "hjoerring": [("Affaldsvarme har i flere år udgjort ca. <strong>60 % af Hjørring Varmeforsynings</strong> varmeproduktion, og prisen på affaldsvarmen fra Nordværk er steget.", ["hjv_status", "df_hjv2026"]),
               ("Værket bygger en stor <strong>varmepumpe på overskudsvarme fra renseanlægget i Hæstrup</strong> til 2.500 husstande i Hjørring Syd, og næste skridt er en varmepumpe ved vandværket i Bagterp til ca. 200 huse.", ["df_haestrup"])],
 "holte": [("Norfors har <strong>ikke kapacitet</strong> til at levere mere varme fra Usserødværket til nye fjernvarmeområder i Rudersdal.", ["rud_fjv"]),
           ("I Vedbæk vil E.ON bruge <strong>overskudsvarme fra spildevandet</strong> fra en energicentral ved rensningsanlægget på Gøngehusvej, og kommunen undersøger fortsat geotermi.", ["rud_fjv"])],
})
FV_SHARE.update({
 "hjoerring": lambda: f"{hp('hjoerring','FJ',1)} af de beboede parcel- og rækkehuse i Hjørring Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['hjoerring']['CO'])} huse har oliefyr og {tal(HEAT['hjoerring']['CN'])} naturgas.",
 "holte": lambda: f"Kun {hp('holte','FJ',1)} af de beboede parcel- og rækkehuse i Rudersdal Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['holte']['CN'])} huse ({hp('holte','CN',1)}) har naturgas, {rk(_CN, 'holte', 'højeste')} andel af de {nw()} byer.",
})
FV_SOURCES_H.update({"hjoerring": "Affaldsvarme og overskudsvarme fra renseanlægget", "holte": "Usserødværket og overskudsvarme fra spildevand"})
_reg_age_old8 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "hjoerring":
        return (f"{tal(B['før 1960'])} af de beboede huse i Hjørring Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Tjek lokalplanen og eventuelle servitutter i Tingbogen for din grund, før du bestiller, som kommunen anbefaler.", ["hjo_sol"])
    if c == "holte":
        return (f"{tal(B['1960-1979'])} af de beboede huse i Rudersdal Kommune ({pct(B['1960-1979'], t)}) er bygget i 1960-1979. Er dit kvarter omfattet af en ældre lokalplan fra tidligere Søllerød eller Birkerød, så tjek reglerne for tag og solanlæg, før du bestiller.", ["rud_solvp"])
    return _reg_age_old8(c, kommune)

# ---------- daglig by-rutine 3. nov. 2026: Nykøbing Falster (Guldborgsund Kommune, DK2, Region Sjælland) og Haderslev (DK1, Region Syddanmark) ----------
_ELVs = lambda x: HEAT[x]["ELV"] / hs(x); _OLDs = lambda x: STOCK[x]["B"]["før 1960"] / STOCK[x]["tot"]; _CAs = lambda x: HEAT[x]["CA"] / hs(x)
SOL_ORDER.update({
 "nykoebing-falster": ["produktion", "boliger", "tage", "lokalt", "faq", "guides"],
 "haderslev": ["lokalt", "tage", "boliger", "produktion", "faq", "guides"],
})
VP_ORDER.update({
 "nykoebing-falster": ["opvarmning", "pris", "lokale-byer", "lokalt", "guides", "faq"],
 "haderslev": ["lokalt", "lokale-byer", "opvarmning", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "nykoebing-falster": ["andel", "varmekilder", "priser", "status", "faq", "billigst"],
 "haderslev": ["status", "priser", "andel", "billigst", "varmekilder", "faq"],
})
SOL_PROD.update({
 "nykoebing-falster": ("Blandt de solrigeste byer på sitet: produktion i Nykøbing Falster",
   lambda: f"PVGIS beregner ca. <strong>{tal(PV['nykoebing-falster']['syd'])} kWh pr. kWp om året</strong> for et sydvendt tag med 35° hældning i Nykøbing Falster, {rk(_PVY, 'nykoebing-falster', 'højeste')} af de {nw()} byer på dette site. Et 6 kWp-anlæg giver dermed ca. {tal(PV['nykoebing-falster']['syd']*6)} kWh om året mod syd, ca. {tal(PV['nykoebing-falster']['vest']*6)} kWh mod vest og ca. {tal(PV['nykoebing-falster']['oest']*6)} kWh mod øst. Maj er den bedste måned med ca. {tal(PV['nykoebing-falster']['months'][4]*6)} kWh, tæt fulgt af juni med ca. {tal(PV['nykoebing-falster']['months'][5]*6)} kWh."),
 "haderslev": ("Hvor meget giver solceller i Haderslev?",
   lambda: f"For et sydvendt tag med 35° hældning i Haderslev beregner PVGIS ca. {tal(PV['haderslev']['syd'])} kWh pr. kWp om året, og ved den optimale hældning på {PV['haderslev']['opt_angle']}° ca. {tal(PV['haderslev']['opt'])} kWh. Et 6 kWp-anlæg giver ca. {tal(PV['haderslev']['syd']*6)} kWh om året. Mod vest falder det til ca. {tal(PV['haderslev']['vest']*6)} kWh og mod øst til ca. {tal(PV['haderslev']['oest']*6)} kWh, ca. {round(100*(1-PV['haderslev']['oest']/PV['haderslev']['syd']))} % mindre end mod syd."),
})
SOL_PROD_SRC_NEW.update({"nykoebing-falster": ["pv_nykoebing-falster", "pvo_nykoebing-falster", "pvv_nykoebing-falster"], "haderslev": ["pv_haderslev", "pvo_haderslev", "pvv_haderslev"]})
SOL_ROOF.update({
 "nykoebing-falster": ("Fibercement og tegl dominerer tagene i Guldborgsund",
   lambda: f"{rp('nykoebing-falster','06')} af parcel- og rækkehusene i Guldborgsund Kommune har tag af <strong>fibercement</strong>, {rk(_FIB, 'nykoebing-falster', 'højeste')} andel af de {nw()} byer, og {rp('nykoebing-falster','10')} har <strong>tegl</strong>. Kun {rp('nykoebing-falster','02',1)} har fladt tag, og det er værd at vide, fordi Guldborgsund Kommune kræver byggetilladelse til solceller på fladt tag. Ifølge Bolius indeholder bølge- og kunstskiferplader fra før 1984 næsten altid asbest.",
   ["dst_bygb50", "gul_faq", "bolius_asb"]),
 "haderslev": ("Tre tagtyper deler husene i Haderslev",
   lambda: f"I Haderslev Kommune er tagene delt mellem <strong>fibercement</strong> ({rp('haderslev','06')}), <strong>tegl</strong> ({rp('haderslev','10')}) og <strong>cementsten</strong> ({rp('haderslev','08')}) af parcel- og rækkehusene, mod {rp('dk','08')} cementsten i hele landet. Haderslev Kommune anbefaler, at en rådgiver tjekker, om tagkonstruktionen kan bære den ekstra vægt, og hører taget til konstruktionsklasse 2 eller højere, skal en certificeret rådgiver med.",
   ["dst_bygb50", "had_sol"]),
})
SOL_HOMES.update({
 "nykoebing-falster": lambda: f"{pct(STOCK['nykoebing-falster']['B']['før 1960'],STOCK['nykoebing-falster']['tot'])} af de {tal(STOCK['nykoebing-falster']['tot'])} beboede parcel- og rækkehuse i Guldborgsund Kommune er bygget før 1960, {rk(_OLDs, 'nykoebing-falster', 'højeste')} andel af de {nw()} byer, og kun {pct(STOCK['nykoebing-falster']['B']['2000+'],STOCK['nykoebing-falster']['tot'])} er fra 2000 eller senere. Nykøbing F. har {tal(town('nykoebing-falster','Nykøbing F'))} indbyggere, og siden gælder også Sakskøbing ({tal(town('nykoebing-falster','Sakskøbing'))}), Sundby ({tal(town('nykoebing-falster','Sundby'))}), Nørre Alslev, Stubbekøbing og Nysted.",
 "haderslev": lambda: f"Haderslev Kommune har {tal(STOCK['haderslev']['tot'])} beboede parcel- og rækkehuse. {pct(STOCK['haderslev']['B']['før 1960'],STOCK['haderslev']['tot'])} er bygget før 1960 og {pct(STOCK['haderslev']['B']['1960-1979'],STOCK['haderslev']['tot'])} i 1960-1979, mens kun {pct(STOCK['haderslev']['B']['2000+'],STOCK['haderslev']['tot'])} er fra 2000 eller senere. Haderslev by har {tal(town('haderslev','Haderslev'))} indbyggere, og siden gælder også Vojens ({tal(town('haderslev','Vojens'))}), Starup ({tal(town('haderslev','Starup'))}), Gram ({tal(town('haderslev','Gram'))}) og Marstrup.",
})
SOL_HOMES_SRC_NEW.update({"nykoebing-falster": [], "haderslev": []})
SOL_HOMES_H.update({"nykoebing-falster": "Ældre huse fra Nykøbing F. til Sakskøbing og Nysted", "haderslev": "Huse i Haderslev, Vojens og Gram"})
SOL_XFAQ.update({
 "nykoebing-falster": [("Giver solceller mere i Nykøbing Falster end i Jylland?", lambda: f"Lidt. PVGIS giver Nykøbing Falster ca. {tal(PV['nykoebing-falster']['syd'])} kWh pr. kWp om året mod fx {tal(PV['aarhus']['syd'])} kWh i Aarhus og {tal(PV['herning']['syd'])} kWh i Herning, for samme sydvendte tag på 35°. For et 6 kWp-anlæg er forskellen til Herning ca. {tal((PV['nykoebing-falster']['syd']-PV['herning']['syd'])*6)} kWh om året. Tagets retning og skygge betyder stadig mest.", ["pv_nykoebing-falster", "pv_aarhus", "pv_herning"])],
 "haderslev": [("Hvor meget giver solceller i Haderslev om vinteren?", lambda: f"PVGIS beregner ca. {tal(PV['haderslev']['months'][11]*6)} kWh i december og {tal(PV['haderslev']['months'][0]*6)} kWh i januar fra et 6 kWp-anlæg mod syd i Haderslev, mod ca. {tal(PV['haderslev']['months'][4]*6)} kWh i maj.", ["pv_haderslev"])],
})
VP_HEAT.update({
 "nykoebing-falster": ("Ingen naturgas, men mange oliefyr og elvarme i Guldborgsund",
   lambda: f"Danmarks Statistik registrerer ingen beboede parcel- og rækkehuse med naturgas i Guldborgsund Kommune. {hp('nykoebing-falster','FJ',1)} har fjernvarme, men {tal(HEAT['nykoebing-falster']['ELV'])} huse ({hp('nykoebing-falster','ELV',1)}) har <strong>elvarme</strong> og {tal(HEAT['nykoebing-falster']['CO'])} ({hp('nykoebing-falster','CO',1)}) har <strong>oliefyr</strong> – {rk(_ELVs, 'nykoebing-falster', 'højeste')} elvarmeandel og {rk(_hf('CO'), 'nykoebing-falster', 'højeste')} olieandel af de {nw()} byer, mod {hp('dk','ELV',1)} og {hp('dk','CO',1)} på landsplan. {tal(HEAT['nykoebing-falster']['VP'])} huse har allerede varmepumpe."),
 "haderslev": ("Fire ud af ti huse har fjernvarme, og hvert fjerde har naturgas",
   lambda: f"{hp('haderslev','FJ',1)} af de {tal(hs('haderslev'))} beboede parcel- og rækkehuse i Haderslev Kommune har fjernvarme, mod {hp('dk','FJ',1)} på landsplan, og {tal(HEAT['haderslev']['CN'])} ({hp('haderslev','CN',1)}) har naturgas. {tal(HEAT['haderslev']['CA'])} huse ({hp('haderslev','CA',1)}) har centralvarme med en anden kilde, fx træpiller, {rk(_CAs, 'haderslev', 'højeste')} andel af de {nw()} byer. {tal(HEAT['haderslev']['VP'])} har allerede varmepumpe."),
})
VP_HEAT_SRC_NEW.update({"nykoebing-falster": [], "haderslev": []})
VP_TOWNS.update({
 "nykoebing-falster": [("Nykøbing F., Ønslev, Eskilstrup", "Guldborgsund Varme, ca. 7.000 kunder (også Ovstrup, Gundslevmagle, Systofte)", ["gfo_varme"]),
                       ("Sakskøbing", "Eget værk: Sakskøbing Fjernvarmeselskab", ["ft_pris"]),
                       ("Nysted", "Eget værk: Nysted Varmeværk", ["ft_pris"]),
                       ("Nørre Alslev", "Eget værk: Nr. Alslev Fjernvarmeværk", ["ft_pris"]),
                       ("Stubbekøbing, Horbelev, Gedser", "REFA's tre fjernvarmeværker", ["ft_pris"]),
                       ("Mindre landsbyer", "Varmeplanen åbner for lokale energifællesskaber, ellers individuelle grønne løsninger", ["gul_vpl"])],
 "haderslev": [("Haderslev", "Haderslev Fjernvarme: gravearbejdet i udvidelsesområderne er afsluttet", ["hfv_tid"]),
               ("Starup", "Med i Haderslev Fjernvarmes udvidelse, 81 % tilslutning", ["hfv_gf25"]),
               ("Marstrup", "Fjernvarme betinget af 85 % frivillig tilslutning", ["had_fjv", "hfv_gf25"]),
               ("Vojens", "Vojens Fjernvarme: ca. 867 forbrugere, udrulning inden udgangen af 2026", ["had_vpl"]),
               ("Gram", "Gram Fjernvarme: udrulning forventet inden udgangen af 2023", ["had_fjv"]),
               ("Øvrige lokalbyer med naturgas", "Ingen fjernvarme fra de tre selskaber", ["had_fjv"])],
})
VP_TOWNS_NOTE.update({
 "nykoebing-falster": "Har du oliefyr eller elvarme i en landsby uden fjernvarme, så hør først, om der er et energifællesskab på vej. Ellers anbefaler kommunen en individuel grøn løsning, og Varmepumpepuljen, der er lukket for 2026 og forlænges i 2027, giver tilskud til at skifte oliefyr eller elvarme ud.",
 "haderslev": "Bor du i en lokalby med gasfyr, kommer fjernvarmen ikke. Ligger du derimod i et af udvidelsesområderne i Haderslev, Vojens eller Gram, så tal med fjernvarmeselskabet, før du køber varmepumpe. Kommunen advarer om, at for mange varmepumper kan forhindre fjernvarmen.",
})
VP_XFAQ.update({
 "nykoebing-falster": [("Hvor mange huse i Guldborgsund Kommune har elvarme eller oliefyr?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['nykoebing-falster']['ELV'])} beboede parcel- og rækkehuse med elvarme og {tal(HEAT['nykoebing-falster']['CO'])} med oliefyr i 2026, ud af {tal(hs('nykoebing-falster'))}. {tal(HEAT['nykoebing-falster']['CA'])} har centralvarme med en anden kilde, og ingen har naturgas.", ["dst_bol102"])],
 "haderslev": [("Hvor mange huse i Haderslev Kommune har gasfyr?", lambda: f"{tal(HEAT['haderslev']['CN'])} af de {tal(hs('haderslev'))} beboede parcel- og rækkehuse ({hp('haderslev','CN',1)}) har naturgas ifølge Danmarks Statistik, 2026. {tal(HEAT['haderslev']['CO'])} har oliefyr, {tal(HEAT['haderslev']['ELV'])} elvarme og {tal(HEAT['haderslev']['VP'])} varmepumpe.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "nykoebing-falster": [("I 2025 kom <strong>47,5 % af Guldborgsund Varmes brændsel fra overskudsvarme</strong>, 47,4 % fra træ og 5,1 % fra bioolie.", ["gfo_dekl25"]),
                       ("Andelen af <strong>vedvarende energi inkl. el</strong> var 100 % ifølge værkets fjernvarmedeklaration for 2025.", ["gfo_dekl25"])],
 "haderslev": [("Haderslev Fjernvarme startede i slutningen af 2024 <strong>prøvedrift på en varmepumpe, elkedler og en varmeakkumuleringstank</strong> ved Industri Langkær.", ["hfv_gf25"]),
               ("Udvidelsesprojektet blev godkendt i 2021 sammen med en <strong>11 MW varmepumpe</strong>, og det oprindelige budget lå på 272,6 mio. kr. plus ca. 80 mio. kr. til varmepumpen.", ["had_vpl", "hfv_gf25"])],
})
FV_SHARE.update({
 "nykoebing-falster": lambda: f"{hp('nykoebing-falster','FJ',1)} af de beboede parcel- og rækkehuse i Guldborgsund Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Der er ingen huse med naturgas, men {tal(HEAT['nykoebing-falster']['ELV'])} har elvarme og {tal(HEAT['nykoebing-falster']['CO'])} oliefyr.",
 "haderslev": lambda: f"{hp('haderslev','FJ',1)} af de beboede parcel- og rækkehuse i Haderslev Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['haderslev']['CN'])} huse har naturgas og {tal(HEAT['haderslev']['CO'])} oliefyr.",
})
FV_SOURCES_H.update({"nykoebing-falster": "Overskudsvarme og træ", "haderslev": "Varmepumpe, elkedler og akkumuleringstank i Langkær"})
_reg_age_old9 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "nykoebing-falster":
        return (f"{tal(B['før 1960'])} af de beboede huse i Guldborgsund Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Har dit ældre hus fladt tag eller ligger det i landzone, kræver solcellerne tilladelse, så tjek det, før du bestiller.", ["gul_faq"])
    if c == "haderslev":
        return (f"{tal(B['1960-1979'])} af de beboede huse i Haderslev Kommune ({pct(B['1960-1979'], t)}) er bygget i 1960-1979. Tjek lokalplanen for dit kvarter, som fx kan bestemme tagets farve og materiale, før du bestiller.", ["had_sol"])
    return _reg_age_old9(c, kommune)

# ---------- daglig by-rutine 4. nov. 2026: Frederikshavn (DK1, Region Nordjylland) og Hedensted (DK1, Region Midtjylland) ----------
_CEMs = lambda x: ROOF[x]["T"]["08"] / ROOF[x]["tot"]; _VPs = lambda x: HEAT[x]["VP"] / hs(x); _S6079 = lambda x: STOCK[x]["B"]["1960-1979"] / STOCK[x]["tot"]
SOL_ORDER.update({
 "frederikshavn": ["tage", "lokalt", "produktion", "boliger", "guides", "faq"],
 "hedensted": ["boliger", "produktion", "lokalt", "tage", "faq", "guides"],
})
VP_ORDER.update({
 "frederikshavn": ["lokale-byer", "opvarmning", "lokalt", "pris", "faq", "guides"],
 "hedensted": ["opvarmning", "lokalt", "pris", "lokale-byer", "faq", "guides"],
})
FV_ORDER.update({
 "frederikshavn": ["priser", "billigst", "status", "andel", "varmekilder", "faq"],
 "hedensted": ["status", "andel", "priser", "varmekilder", "billigst", "faq"],
})
SOL_PROD.update({
 "frederikshavn": ("Solproduktion i Frederikshavn: maj, juni og juli næsten lige gode",
   lambda: f"PVGIS beregner ca. {tal(PV['frederikshavn']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Frederikshavn og ca. {tal(PV['frederikshavn']['opt'])} kWh ved den optimale hældning på {PV['frederikshavn']['opt_angle']}°. Et 6 kWp-anlæg giver ca. {tal(PV['frederikshavn']['syd']*6)} kWh om året. Maj, juni og juli giver ca. {tal(PV['frederikshavn']['months'][4]*6)}, {tal(PV['frederikshavn']['months'][5]*6)} og {tal(PV['frederikshavn']['months'][6]*6)} kWh, mens december kun giver ca. {tal(PV['frederikshavn']['months'][11]*6)} kWh."),
 "hedensted": ("Hvor meget giver solceller i Hedensted?",
   lambda: f"For et sydvendt tag med 35° hældning i Hedensted beregner PVGIS ca. {tal(PV['hedensted']['syd'])} kWh pr. kWp om året, og et 6 kWp-anlæg giver dermed ca. {tal(PV['hedensted']['syd']*6)} kWh. Vender taget mod øst eller vest, falder det til ca. {tal(PV['hedensted']['oest']*6)} og {tal(PV['hedensted']['vest']*6)} kWh, ca. {round(100*(1-PV['hedensted']['oest']/PV['hedensted']['syd']))} % mindre end mod syd. Den bedste måned er maj med ca. {tal(PV['hedensted']['months'][4]*6)} kWh."),
})
SOL_PROD_SRC_NEW.update({"frederikshavn": ["pv_frederikshavn", "pvo_frederikshavn", "pvv_frederikshavn"], "hedensted": ["pv_hedensted", "pvo_hedensted", "pvv_hedensted"]})
SOL_ROOF.update({
 "frederikshavn": ("Over fire ud af ti tage i Frederikshavn er fibercement",
   lambda: f"{rp('frederikshavn','06')} af parcel- og rækkehusene i Frederikshavn Kommune har tag af <strong>fibercement</strong>, {rk(_FIB, 'frederikshavn', 'højeste')} andel af de {nw()} byer, og {rp('frederikshavn','10')} har <strong>tegl</strong>. Ifølge Bolius indeholder bølge- og kunstskiferplader fra før 1984 næsten altid asbest, så få taget vurderet, før panelerne monteres. Har dit kvarter en lokalplan eller deklaration med regler om tagmaterialer eller refleksioner, kan solcellerne kræve dispensation.",
   ["dst_bygb50", "bolius_asb", "fre_sol"]),
 "hedensted": ("Cementsten er det mest udbredte tag i Hedensted",
   lambda: f"{rp('hedensted','08')} af parcel- og rækkehusene i Hedensted Kommune har tag af <strong>cementsten</strong>, {rk(_CEMs, 'hedensted', 'højeste')} andel af de {nw()} byer og mod {rp('dk','08')} i hele landet. {rp('hedensted','06')} har <strong>fibercement</strong> og {rp('hedensted','10')} <strong>tegl</strong>. Kommunen kræver, at panelerne følger tagets hældning og ikke er af reflekterende materiale, hvis du vil slippe for tilladelse.",
   ["dst_bygb50", "hed_sol"]),
})
SOL_HOMES.update({
 "frederikshavn": lambda: f"{pct(STOCK['frederikshavn']['B']['1960-1979'],STOCK['frederikshavn']['tot'])} af de {tal(STOCK['frederikshavn']['tot'])} beboede parcel- og rækkehuse i Frederikshavn Kommune er bygget i 1960-1979, {rk(_S6079, 'frederikshavn', 'højeste')} andel af de {nw()} byer, og kun {pct(STOCK['frederikshavn']['B']['2000+'],STOCK['frederikshavn']['tot'])} er fra 2000 eller senere. Frederikshavn by har {tal(town('frederikshavn','Frederikshavn'))} indbyggere, og siden gælder også Sæby ({tal(town('frederikshavn','Sæby'))}), Skagen ({tal(town('frederikshavn','Skagen'))}), Strandby ({tal(town('frederikshavn','Strandby'))}) og Ålbæk.",
 "hedensted": lambda: f"Hedensted Kommune har {tal(STOCK['hedensted']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['hedensted']['B']['2000+'],STOCK['hedensted']['tot'])} af dem er bygget i 2000 eller senere, {rk(_NEW, 'hedensted', 'højeste')} andel af de {nw()} byer, mod {pct(STOCK['dk']['B']['2000+'],STOCK['dk']['tot'])} i hele landet. Hedensted by har {tal(town('hedensted','Hedensted'))} indbyggere, og siden gælder også Juelsminde ({tal(town('hedensted','Juelsminde'))}), Tørring ({tal(town('hedensted','Tørring'))}), Hornsyld ({tal(town('hedensted','Hornsyld'))}) og Uldum.",
})
SOL_HOMES_SRC_NEW.update({"frederikshavn": [], "hedensted": []})
SOL_HOMES_H.update({"frederikshavn": "Huse fra 1960'erne og 70'erne fra Frederikshavn til Skagen og Sæby", "hedensted": "Mange nyere huse i Hedensted, Juelsminde og Tørring"})
SOL_XFAQ.update({
 "frederikshavn": [("Hvor meget giver solceller i Frederikshavn om vinteren?", lambda: f"PVGIS beregner ca. {tal(PV['frederikshavn']['months'][11]*6)} kWh i december og {tal(PV['frederikshavn']['months'][0]*6)} kWh i januar fra et 6 kWp-anlæg mod syd i Frederikshavn, mod ca. {tal(PV['frederikshavn']['months'][4]*6)} kWh i maj.", ["pv_frederikshavn"])],
 "hedensted": [("Kan et øst-vest-tag betale sig i Hedensted?", lambda: f"Det giver mindre end et sydvendt tag: PVGIS beregner ca. {tal(PV['hedensted']['oest'])} kWh pr. kWp mod øst og {tal(PV['hedensted']['vest'])} kWh mod vest i Hedensted, mod {tal(PV['hedensted']['syd'])} kWh mod syd. Øst og vest giver næsten det samme, så panelerne kan deles på begge tagflader.", ["pv_hedensted", "pvo_hedensted", "pvv_hedensted"])],
})
VP_HEAT.update({
 "frederikshavn": ("Næsten to ud af tre huse i Frederikshavn har fjernvarme",
   lambda: f"{hp('frederikshavn','FJ',1)} af de {tal(hs('frederikshavn'))} beboede parcel- og rækkehuse i Frederikshavn Kommune har fjernvarme, mod {hp('dk','FJ',1)} på landsplan. {tal(HEAT['frederikshavn']['CN'])} huse ({hp('frederikshavn','CN',1)}) har naturgas, især i de byer, kommunen har udlagt til naturgas, og {tal(HEAT['frederikshavn']['CO'])} ({hp('frederikshavn','CO',1)}) har oliefyr. {tal(HEAT['frederikshavn']['VP'])} har allerede varmepumpe."),
 "hedensted": ("Hvert femte hus har varmepumpe, og hvert femte har naturgas",
   lambda: f"{tal(HEAT['hedensted']['VP'])} af de {tal(hs('hedensted'))} beboede parcel- og rækkehuse i Hedensted Kommune ({hp('hedensted','VP',1)}) har allerede varmepumpe, {rk(_VPs, 'hedensted', 'højeste')} andel af de {nw()} byer, mod {hp('dk','VP',1)} på landsplan. {tal(HEAT['hedensted']['CN'])} ({hp('hedensted','CN',1)}) har naturgas og kun {hp('hedensted','FJ',1)} fjernvarme. {tal(HEAT['hedensted']['CA'])} huse har centralvarme med en anden kilde, fx træpiller."),
})
VP_HEAT_SRC_NEW.update({"frederikshavn": ["fre_scr"], "hedensted": []})
VP_TOWNS.update({
 "frederikshavn": [("Frederikshavn og Kilden", "Frederikshavn Varme; ringledningen kan også forsyne Gærum (drift ultimo 2026)", ["fre_scr", "ffv_aar25"]),
                   ("Skagen", "Skagen Varmeværk; havnen, Højen og en stor del af nordbyen var naturgasområder i 2022", ["fre_scr"]),
                   ("Sæby", "Sæby Varmeværk; hele byen er fjernvarmeområde undtagen et erhvervsområde", ["fre_scr"]),
                   ("Strandby og Elling", "Strandby Varmeværk; projektforslag om fjernvarme til Elling godkendt i 2022", ["fre_scr"]),
                   ("Østervrå, Thorshøj, Hørby, Dybvad, Voerså", "Egne varmeværker", ["fre_scr"]),
                   ("Ålbæk, Jerup, Kvissel, Ravnshøj", "Naturgas-byer uden fjernvarmeplaner i 2022; omstilling senest i 2035", ["fre_scr"])],
 "hedensted": [("Hedensted og Daugård", "Hedensted Fjernvarme; Daugård-projektet med 330 nye forbrugere", ["hed_fjv", "df_daug"]),
               ("Hornsyld", "Hornsyld Klimavarme", ["hed_fjv"]),
               ("Løsning", "Løsning Fjernvarme", ["hed_fjv"]),
               ("Rask Mølle og Uldum", "Rask Mølle Uldum Forsyning", ["hed_fjv"]),
               ("Tørring og Ølholm", "Tørring Kraftvarmeværk", ["hed_fjv", "ft_pris"]),
               ("Øvrige byer og landområder", "Tre af fire byområder fra varmeplanen 2022 er taget ud; borgerne kan selv arbejde for fjernvarme", ["hed_red"])],
})
VP_TOWNS_NOTE.update({
 "frederikshavn": "Bor du i en af naturgas-byerne som Ålbæk eller Jerup, kommer fjernvarmen efter kommunens screening ikke foreløbig, og gasfyret skal senest i 2035 erstattes. Bor du i Gærum, så hør Frederikshavn Forsyning om ringledningen, før du køber varmepumpe.",
 "hedensted": "Har du gasfyr i en by uden fjernvarmeprojekt, er en varmepumpe den løsning, flest i kommunen allerede har valgt. Bor du nær et af de fem fjernvarmeselskaber, så spørg først, om dit område er udlagt eller planlagt til fjernvarme, fordi det også afgør, om du kan få tilskud fra Varmepumpepuljen.",
})
VP_XFAQ.update({
 "frederikshavn": [("Hvor mange huse i Frederikshavn Kommune har gasfyr?", lambda: f"{tal(HEAT['frederikshavn']['CN'])} af de {tal(hs('frederikshavn'))} beboede parcel- og rækkehuse ({hp('frederikshavn','CN',1)}) har naturgas ifølge Danmarks Statistik, 2026. {tal(HEAT['frederikshavn']['CO'])} har oliefyr, {tal(HEAT['frederikshavn']['ELV'])} elvarme og {tal(HEAT['frederikshavn']['VP'])} varmepumpe.", ["dst_bol102"])],
 "hedensted": [("Hvor mange huse i Hedensted Kommune har varmepumpe?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['hedensted']['VP'])} beboede parcel- og rækkehuse med varmepumpe i 2026, ud af {tal(hs('hedensted'))}. {tal(HEAT['hedensted']['CN'])} har naturgas, {tal(HEAT['hedensted']['CO'])} oliefyr og {tal(HEAT['hedensted']['FJ'])} fjernvarme.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "frederikshavn": [("<strong>Affaldskraftvarmeværket</strong> står for ca. 30 % af varmen til Frederikshavn Varmes kunder og <strong>varmepumpen</strong> på Vendsysselvej for ca. 35 %.", ["ffv_varme"]),
                   ("I 2025 blev en <strong>20 MW elkedel</strong> og en akkumuleringstank på 7.400 m³ færdige, så billig strøm kan lagres som varme og naturgaskedlerne bruges mindre.", ["ffv_aar25"])],
 "hedensted": [("En <strong>4 MW spildevandsvarmepumpe</strong> skal fra 2027 levere ca. 20.000 MWh om året, mere end en fjerdedel af den varme, Hedensted Fjernvarme leverer.", ["hfj_spild"]),
               ("Træflis og træpiller skal komme fra <strong>ansvarligt skovbrug</strong> og overholde Energistyrelsens bæredygtighedskrav.", ["hfj_miljo"])],
})
FV_SHARE.update({
 "frederikshavn": lambda: f"{hp('frederikshavn','FJ',1)} af de beboede parcel- og rækkehuse i Frederikshavn Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['frederikshavn']['CN'])} huse har naturgas og {tal(HEAT['frederikshavn']['CO'])} oliefyr.",
 "hedensted": lambda: f"{hp('hedensted','FJ',1)} af de beboede parcel- og rækkehuse i Hedensted Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['hedensted']['CN'])} huse har naturgas, og {tal(HEAT['hedensted']['VP'])} har allerede varmepumpe.",
})
FV_SOURCES_H.update({"frederikshavn": "Affaldsvarme, varmepumpe og ny elkedel", "hedensted": "Spildevandsvarmepumpe fra 2027"})
_reg_age_old10 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "frederikshavn":
        return (f"{tal(B['1960-1979'])} af de beboede huse i Frederikshavn Kommune ({pct(B['1960-1979'], t)}) er bygget i 1960-1979. Tjek, om lokalplanen eller en tinglyst deklaration for dit kvarter har regler om tagmaterialer eller refleksioner, før du bestiller.", ["fre_sol"])
    if c == "hedensted":
        return (f"{tal(B['2000+'])} af de beboede huse i Hedensted Kommune ({pct(B['2000+'], t)}) er bygget i 2000 eller senere. Tjek servitutterne og lokalplanen for dit kvarter, før du bestiller, fordi de kan sætte andre regler end kommunens hovedregel.", ["hed_sol"])
    return _reg_age_old10(c, kommune)

# ---------- keyword-backlog 4. nov. 2026 (GSC 25.-31.10): 'luft til luft varmepumpe vejle' og 'varmepumpe horsens' ----------
VP_HEAT.update({
 "vejle": ("Varmepumpe i Vejle: luft til vand eller luft til luft?",
   lambda: f"{tal(HEAT['vejle']['VP'])} beboede parcel- og rækkehuse i Vejle Kommune varmes op med varmepumpe. Det er {hp('vejle','VP',1)} og {rk(lambda x: HEAT[x]['VP'] / hs(x), 'vejle', 'højeste')} andel af de {nw()} byer, mod {hp('dk','VP',1)} på landsplan. Samtidig har {tal(HEAT['vejle']['CN']+HEAT['vejle']['CO'])} huse stadig gas- eller oliefyr, og det er dem, kommunens fjernvarmeudrulning frem mod 2028 handler om. {tal(HEAT['vejle']['ELV'])} huse har elvarme: har du elpaneler og ingen radiatorer med vand, er en <a href=\"/varmepumpe/luft-til-luft/\">luft til luft-varmepumpe</a> det billigste sted at starte, ca. 12.000-25.000 kr. ifølge Energisparer.dk, men den giver ikke tilskud fra Varmepumpepuljen."),
 "horsens": ("Luft til vand-varmepumpe i Horsens: hvem står uden for fjernvarmen?",
   lambda: f"{hp('horsens','FJ')} af de beboede parcel- og rækkehuse i Horsens Kommune har fjernvarme efter Fjernvarme Horsens' store udbygning. {tal(HEAT['horsens']['VP'])} huse har allerede varmepumpe, mens {tal(HEAT['horsens']['CN'])} stadig har naturgas, {tal(HEAT['horsens']['CO'])} oliefyr og {tal(HEAT['horsens']['ELV'])} elvarme. Det er de ca. {tal(HEAT['horsens']['CN']+HEAT['horsens']['CO']+HEAT['horsens']['ELV'])} huse, en luft til vand-varmepumpe i Horsens er mest relevant for, hvis de ligger uden for fjernvarmeområdet."),
})
VP_HEAT_SRC_NEW.update({"vejle": ["es_vp", "se_l2l", "se_vpp"], "horsens": ["hor_fv"]})
VP_XFAQ["vejle"] = VP_XFAQ["vejle"] + [("Hvad koster en luft til luft-varmepumpe i Vejle?", lambda: "Vi har ikke fundet kilder med en særlig Vejle-pris. Energisparer.dk angiver ca. 12.000-25.000 kr. inkl. montering, og SparEnergi 15.000-30.000 kr. Prisen afhænger især af antallet af indedele. Der er ikke tilskud fra Varmepumpepuljen til luft til luft, men du kan få håndværkerfradrag for arbejdslønnen.", ["es_vp", "se_l2l", "se_vpp", "hvfradrag"])]
VP_XFAQ["horsens"] = VP_XFAQ["horsens"] + [("Hvornår giver en varmepumpe mening i Horsens?", lambda: f"Når huset ligger uden for fjernvarmeområdet og i dag varmes op med olie, gas eller elvarme. Det gælder ca. {tal(HEAT['horsens']['CN']+HEAT['horsens']['CO']+HEAT['horsens']['ELV'])} beboede parcel- og rækkehuse i Horsens Kommune ifølge Danmarks Statistik. Tjek først din adresse hos Fjernvarme Horsens eller på Plandata.dk.", ["dst_bol102", "hor_fv", "plandata"])]

# ---------- daglig by-rutine 5. nov. 2026: Ringkøbing (DK1, Ringkøbing-Skjern Kommune) og Helsingør (DK2, Region Hovedstaden) ----------
_COs = lambda x: HEAT[x]["CO"] / hs(x); _CNs = lambda x: HEAT[x]["CN"] / hs(x); _RKs = lambda x: STOCK[x]["raekke"] / STOCK[x]["tot"]; _FLs = lambda x: (ROOF[x]["T"]["02"] + ROOF[x]["T"]["04"]) / ROOF[x]["tot"]; _FIBs = lambda x: ROOF[x]["T"]["06"] / ROOF[x]["tot"]
SOL_ORDER.update({
 "ringkoebing": ["lokalt", "tage", "boliger", "produktion", "faq", "guides"],
 "helsingoer": ["boliger", "lokalt", "tage", "produktion", "guides", "faq"],
})
VP_ORDER.update({
 "ringkoebing": ["lokalt", "opvarmning", "lokale-byer", "pris", "guides", "faq"],
 "helsingoer": ["lokale-byer", "lokalt", "opvarmning", "faq", "pris", "guides"],
})
FV_ORDER.update({
 "ringkoebing": ["billigst", "priser", "varmekilder", "status", "andel", "faq"],
 "helsingoer": ["andel", "status", "billigst", "priser", "faq", "varmekilder"],
})
SOL_PROD.update({
 "ringkoebing": ("Vestkystsol: hvad giver et anlæg i Ringkøbing?",
   lambda: f"PVGIS beregner ca. {tal(PV['ringkoebing']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Ringkøbing og ca. {tal(PV['ringkoebing']['opt'])} kWh ved den optimale hældning på {PV['ringkoebing']['opt_angle']}°. Et 6 kWp-anlæg giver dermed ca. {tal(PV['ringkoebing']['syd']*6)} kWh om året, heraf ca. {tal(sum(PV['ringkoebing']['months'][3:8])*6)} kWh i april-august. Kommuneplanen kræver, at panelerne har samme hældning som taget, så det er tagets egen vinkel, der afgør produktionen."),
 "helsingoer": ("Hvor meget strøm giver solceller i Helsingør?",
   lambda: f"I Helsingør beregner PVGIS ca. {tal(PV['helsingoer']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning, så et 6 kWp-anlæg giver ca. {tal(PV['helsingoer']['syd']*6)} kWh. Mod øst giver det samme anlæg ca. {tal(PV['helsingoer']['oest']*6)} kWh og mod vest ca. {tal(PV['helsingoer']['vest']*6)} kWh. Fra november til januar falder produktionen til ca. {tal((PV['helsingoer']['months'][10]+PV['helsingoer']['months'][11]+PV['helsingoer']['months'][0])*6)} kWh i alt."),
})
SOL_PROD_SRC_NEW.update({"ringkoebing": ["pv_ringkoebing", "rks_kp"], "helsingoer": ["pv_helsingoer", "pvo_helsingoer", "pvv_helsingoer"]})
SOL_ROOF.update({
 "ringkoebing": ("Fibercement, cementsten og tegl: tagene i Ringkøbing-Skjern",
   lambda: f"{rp('ringkoebing','06')} af parcel- og rækkehusene i Ringkøbing-Skjern Kommune har tag af <strong>fibercement</strong>, {rk(_FIBs, 'ringkoebing', 'højeste')} andel af de {nw()} byer, mens {rp('ringkoebing','08')} har <strong>cementsten</strong> og {rp('ringkoebing','10')} <strong>tegl</strong>. Ifølge Bolius indeholder bølge- og kunstskiferplader fra før 1984 næsten altid asbest, så få taget vurderet, før panelerne skal nedfældes i tagfladen, som kommuneplanen kræver.",
   ["dst_bygb50", "bolius_asb", "rks_kp"]),
 "helsingoer": ("Mange flade tage og tagpap i Helsingør",
   lambda: f"{pct(ROOF['helsingoer']['T']['02'] + ROOF['helsingoer']['T']['04'], ROOF['helsingoer']['tot'])} af parcel- og rækkehusene i Helsingør Kommune har fladt tag eller tagpap, {rk(_FLs, 'helsingoer', 'højeste')} andel af de {nw()} byer, mod {pct(ROOF['dk']['T']['02'] + ROOF['dk']['T']['04'], ROOF['dk']['tot'])} på landsplan. {rp('helsingoer','10')} har <strong>tegl</strong> og {rp('helsingoer','06')} <strong>fibercement</strong>. På et fladt tag kommer panelerne typisk på stativ, og så skal anlægget stadig overholde byggerettens højde- og afstandsbestemmelser for at være undtaget for byggetilladelse.",
   ["dst_bygb50", "hel_sol"]),
})
SOL_HOMES.update({
 "ringkoebing": lambda: f"Ringkøbing-Skjern Kommune har {tal(STOCK['ringkoebing']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['ringkoebing']['B']['før 1960'],STOCK['ringkoebing']['tot'])} af dem er bygget før 1960, mod {pct(STOCK['dk']['B']['før 1960'],STOCK['dk']['tot'])} i hele landet. Byerne er spredt: Ringkøbing har {tal(town('ringkoebing','Ringkøbing'))} indbyggere, Skjern {tal(town('ringkoebing','Skjern'))}, Videbæk {tal(town('ringkoebing','Videbæk'))}, Tarm {tal(town('ringkoebing','Tarm'))} og Hvide Sande {tal(town('ringkoebing','Hvide Sande'))}, og siden gælder hele kommunen.",
 "helsingoer": lambda: f"{pct(STOCK['helsingoer']['raekke'],STOCK['helsingoer']['tot'])} af de {tal(STOCK['helsingoer']['tot'])} beboede parcel- og rækkehuse i Helsingør Kommune er række-, kæde- eller dobbelthuse, {rk(_RKs, 'helsingoer', 'højeste')} andel af de {nw()} byer, og {pct(STOCK['helsingoer']['ejer'],STOCK['helsingoer']['tot'])} bebos af ejeren. Helsingør-byområdet har {tal(town('helsingoer','Helsingør-byområdet (inkl. Espergærde)'))} indbyggere, og siden gælder også Hellebæk ({tal(town('helsingoer','Hellebæk'))}), Hornbæk-Dronningmølle ({tal(town('helsingoer','Hornbæk-Dronningmølle'))}), Saunte og Kvistgård.",
})
SOL_HOMES_SRC_NEW.update({"ringkoebing": [], "helsingoer": []})
SOL_HOMES_H.update({"ringkoebing": "Ældre huse fra Ringkøbing og Skjern til Hvide Sande", "helsingoer": "Mange rækkehuse i Helsingør, Espergærde og Hornbæk"})
SOL_XFAQ.update({
 "ringkoebing": [("Hvor meget giver solceller i Ringkøbing om sommeren?", lambda: f"PVGIS beregner ca. {tal(PV['ringkoebing']['months'][4]*6)} kWh i maj, {tal(PV['ringkoebing']['months'][5]*6)} kWh i juni og {tal(PV['ringkoebing']['months'][6]*6)} kWh i juli fra et 6 kWp-anlæg mod syd i Ringkøbing, mod ca. {tal(PV['ringkoebing']['months'][11]*6)} kWh i december.", ["pv_ringkoebing"])],
 "helsingoer": [("Kan solceller på et rækkehus i Helsingør kræve tilladelse?", lambda: "Rækkehuse er omfattet af samme undtagelse som enfamiliehuse, når byggerettens højde- og afstandsbestemmelser og de brandmæssige løsninger er overholdt. Ligger rækkehusene i en bebyggelse med lokalplan eller deklaration, kan den kræve ikke-reflekterende paneler, så tjek den først, og spørg evt. grundejerforeningen.", ["hel_sol"])],
})
VP_HEAT.update({
 "ringkoebing": ("Tre ud af fem huse har fjernvarme, men oliefyrene er mange",
   lambda: f"{hp('ringkoebing','FJ',1)} af de {tal(hs('ringkoebing'))} beboede parcel- og rækkehuse i Ringkøbing-Skjern Kommune har fjernvarme, mod {hp('dk','FJ',1)} på landsplan. {tal(HEAT['ringkoebing']['CO'])} huse ({hp('ringkoebing','CO',1)}) har stadig oliefyr, {rk(_COs, 'ringkoebing', 'højeste')} andel af de {nw()} byer, og {tal(HEAT['ringkoebing']['CN'])} har naturgas. {tal(HEAT['ringkoebing']['VP'])} har allerede varmepumpe, og {tal(HEAT['ringkoebing']['CA'])} har centralvarme med en anden kilde, fx træpiller."),
 "helsingoer": ("Flere huse har naturgas end fjernvarme i Helsingør",
   lambda: f"{tal(HEAT['helsingoer']['CN'])} af de {tal(hs('helsingoer'))} beboede parcel- og rækkehuse i Helsingør Kommune ({hp('helsingoer','CN',1)}) har naturgas, {rk(_CNs, 'helsingoer', 'højeste')} andel af de {nw()} byer og mod {hp('dk','CN',1)} på landsplan. Kun {hp('helsingoer','FJ',1)} har fjernvarme. {tal(HEAT['helsingoer']['ELV'])} huse har elvarme og {tal(HEAT['helsingoer']['VP'])} varmepumpe."),
})
VP_HEAT_SRC_NEW.update({"ringkoebing": [], "helsingoer": ["fh_nye"]})
VP_TOWNS.update({
 "ringkoebing": [("Ringkøbing", "Ringkøbing Fjernvarme; nyt flisværk med absorptionsvarmepumpe", ["df_rfv"]),
                 ("Hvide Sande", "Hvide Sande Fjernvarme; egne vindmøller, landets laveste varmepris", ["df_hsfv"]),
                 ("Skjern, Tarm, Videbæk, Lem, Spjald, Tim", "Egne værker med vidt forskellige priser", ["ft_pris"]),
                 ("Fjelstervang", "Taget ud som muligt fjernvarmeområde i juni 2026", ["rks_fjel"]),
                 ("Hee, Stauning, Ølstrup, No, Vorgod-Barde m.fl.", "Kommunens varmescreeninger af landsbyerne", ["rks_varme"]),
                 ("Det åbne land", "Ingen fjernvarme; individuelle løsninger eller små fællesanlæg", ["rks_svp"])],
 "helsingoer": [("Søhelte-kvarteret", "Konverteret fra gas til fjernvarme; færdigt", ["fh_status"]),
                ("Marienlyst-kvarteret", "Anlægsarbejdet under afslutning (sep. 2026)", ["fh_status"]),
                ("Helsingør Bykerne og Yderområder", "Anlæg i gang; Yderområde 3 projekteres, 4 har fået tilbud i 2026", ["fh_status"]),
                ("Espergærde C", "Udbygning 2023-2028, kræver mindst 60 % tilslutning", ["fh_esp"]),
                ("Hornbæk", "Hornbæk Fjernvarme", ["ft_pris"]),
                ("Snekkersten og øvrige dele af Helsingør og Espergærde", "Kommende planer, tidligst efter 2028", ["fh_nye"])],
})
VP_TOWNS_NOTE.update({
 "ringkoebing": "Har du oliefyr i en landsby eller i det åbne land, er en luft til vand-varmepumpe det typiske valg, fordi kommunens varmeplan ikke peger på fjernvarme dér. Bor du i en af de landsbyer, kommunen har screenet, så læs screeningen for din by og hør borgerforeningen, før du køber, fordi det også afgør, om du kan få tilskud fra Varmepumpepuljen.",
 "helsingoer": "Har du gasfyr i et af de fem godkendte områder, så tjek først tilbuddet fra Forsyning Helsingør. Ligger huset uden for både de godkendte og de kommende områder, er en luft til vand-varmepumpe det realistiske alternativ, når gasfyret skal skiftes.",
})
VP_XFAQ.update({
 "ringkoebing": [("Hvor mange huse i Ringkøbing-Skjern Kommune har oliefyr?", lambda: f"{tal(HEAT['ringkoebing']['CO'])} af de {tal(hs('ringkoebing'))} beboede parcel- og rækkehuse ({hp('ringkoebing','CO',1)}) har oliefyr ifølge Danmarks Statistik, 2026. {tal(HEAT['ringkoebing']['CN'])} har naturgas, {tal(HEAT['ringkoebing']['ELV'])} elvarme og {tal(HEAT['ringkoebing']['VP'])} varmepumpe.", ["dst_bol102"])],
 "helsingoer": [("Hvor mange huse i Helsingør Kommune har gasfyr?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['helsingoer']['CN'])} beboede parcel- og rækkehuse med naturgas i 2026, ud af {tal(hs('helsingoer'))}. {tal(HEAT['helsingoer']['FJ'])} har fjernvarme, {tal(HEAT['helsingoer']['ELV'])} elvarme og {tal(HEAT['helsingoer']['VP'])} varmepumpe.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "ringkoebing": [("Hvide Sande Fjernvarme laver <strong>95 % af varmen</strong> med solvarme, elkedler og varmepumper, og strømmen kommer det meste af tiden fra værkets tre egne vindmøller på havnen.", ["df_hsfv"]),
                 ("Ringkøbing Fjernvarmes nye <strong>fliskedel og absorptionsvarmepumpe</strong> skal ifølge værket få naturgassens andel af el- og varmeproduktionen ned på ca. 8 %. Om sommeren kører værket kun på solvarme.", ["df_rfv"])],
 "helsingoer": [("Forsyning Helsingør oplyser, at <strong>88 % af varmen</strong> kommer fra vedvarende energi.", ["fh_nye"]),
                ("Prisen hos Forsyning Helsingør er ifølge selskabet selv, med inflationen regnet med, <strong>lavere end for ti år siden</strong>.", ["fh_pris"])],
})
FV_SHARE.update({
 "ringkoebing": lambda: f"{hp('ringkoebing','FJ',1)} af de beboede parcel- og rækkehuse i Ringkøbing-Skjern Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {tal(HEAT['ringkoebing']['CO'])} huse har oliefyr og {tal(HEAT['ringkoebing']['CN'])} naturgas.",
 "helsingoer": lambda: f"Kun {hp('helsingoer','FJ',1)} af de beboede parcel- og rækkehuse i Helsingør Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet, mens {hp('helsingoer','CN',1)} har naturgas. Det er de huse, Forsyning Helsingørs udbygning handler om.",
})
FV_SOURCES_H.update({"ringkoebing": "Vindmøller, solvarme og nyt flisværk", "helsingoer": "88 % vedvarende energi"})
_reg_age_old11 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "ringkoebing":
        return (f"{tal(B['før 1960'])} af de beboede huse i Ringkøbing-Skjern Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Ligger dit hus i Ringkøbings indre by eller ved Vedersø Klit, så tjek den bevarende lokalplan, før du bestiller.", ["rks_kp"])
    if c == "helsingoer":
        return (f"{tal(s['raekke'])} af de beboede huse i Helsingør Kommune ({pct(s['raekke'], t)}) er række-, kæde- eller dobbelthuse. Tjek lokalplanen eller deklarationen for din bebyggelse, fordi den kan kræve ikke-reflekterende paneler.", ["hel_sol"])
    return _reg_age_old11(c, kommune)

# ---------- daglig by-rutine 6. nov. 2026: Stenløse (DK2, Egedal) og Frederikssund (DK2) ----------
SOL_ORDER.update({
 "stenloese": ["lokalt", "boliger", "tage", "produktion", "faq", "guides"],
 "frederikssund": ["produktion", "lokalt", "boliger", "tage", "guides", "faq"],
})
VP_ORDER.update({
 "stenloese": ["lokalt", "opvarmning", "lokale-byer", "pris", "faq", "guides"],
 "frederikssund": ["opvarmning", "lokalt", "lokale-byer", "pris", "guides", "faq"],
})
FV_ORDER.update({
 "stenloese": ["status", "priser", "andel", "billigst", "varmekilder", "faq"],
 "frederikssund": ["andel", "status", "priser", "billigst", "faq", "varmekilder"],
})
SOL_PROD.update({
 "stenloese": ("Hvor meget strøm giver solceller i Stenløse?",
   lambda: f"I Stenløse beregner PVGIS ca. {tal(PV['stenloese']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning, så et 6 kWp-anlæg giver ca. {tal(PV['stenloese']['syd']*6)} kWh. Mod øst giver det samme anlæg ca. {tal(PV['stenloese']['oest']*6)} kWh og mod vest ca. {tal(PV['stenloese']['vest']*6)} kWh. Fra november til januar falder produktionen til ca. {tal((PV['stenloese']['months'][10]+PV['stenloese']['months'][11]+PV['stenloese']['months'][0])*6)} kWh i alt."),
 "frederikssund": ("Solcellernes produktion i Frederikssund måned for måned",
   lambda: f"PVGIS beregner ca. {tal(PV['frederikssund']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Frederikssund. Et 6 kWp-anlæg giver ca. {tal(PV['frederikssund']['syd']*6)} kWh om året, heraf ca. {tal(PV['frederikssund']['months'][5]*6)} kWh i juni og kun ca. {tal(PV['frederikssund']['months'][11]*6)} kWh i december."),
})
SOL_PROD_SRC_NEW.update({"stenloese": ["pv_stenloese", "pvo_stenloese", "pvv_stenloese"], "frederikssund": ["pv_frederikssund", "pvgis"]})
SOL_ROOF.update({
 "stenloese": ("Fibercement og cementsten: tagene i Egedal",
   lambda: f"{rp('stenloese','06')} af parcel- og rækkehusene i Egedal Kommune har tag af <strong>fibercement</strong>, og {rp('stenloese','08')} har <strong>cementsten</strong> – de to største tagtyper. {rp('stenloese','10')} har tegl. Ifølge Bolius indeholder bølge- og kunstskiferplader fra før 1984 næsten altid asbest, så få taget vurderet, før panelerne monteres.",
   ["dst_bygb50", "bolius_asb"]),
 "frederikssund": ("Fibercement, cementsten og tegl i Frederikssund",
   lambda: f"{rp('frederikssund','06')} af parcel- og rækkehusene i Frederikssund Kommune har <strong>fibercement</strong>, {rp('frederikssund','08')} <strong>cementsten</strong> og {rp('frederikssund','10')} <strong>tegl</strong>. De tre typer dækker tilsammen over fire ud af fem tage. Få tagets restlevetid vurderet, før du monterer solceller.",
   ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "stenloese": lambda: f"Egedal Kommune har {tal(STOCK['stenloese']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['stenloese']['B']['1960-1979'],STOCK['stenloese']['tot'])} af dem er bygget 1960-1979 – mere end hvert andet hus. Ølstykke-Stenløse har {tal(town('stenloese','Ølstykke-Stenløse'))} indbyggere, Smørumnedre {tal(town('stenloese','Smørumnedre'))}, Ganløse {tal(town('stenloese','Ganløse'))} og Veksø {tal(town('stenloese','Veksø'))}. Siden gælder hele kommunen.",
 "frederikssund": lambda: f"Frederikssund Kommune har {tal(STOCK['frederikssund']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['frederikssund']['ejer'],STOCK['frederikssund']['tot'])} bebos af ejeren. Frederikssund by har {tal(town('frederikssund','Frederikssund'))} indbyggere, Slangerup {tal(town('frederikssund','Slangerup'))}, Jægerspris {tal(town('frederikssund','Jægerspris'))} og Skibby {tal(town('frederikssund','Skibby'))}. Siden gælder hele kommunen.",
})
SOL_HOMES_SRC_NEW.update({"stenloese": [], "frederikssund": []})
SOL_HOMES_H.update({"stenloese": "Mange huse fra 1960'erne og 1970'erne i Egedal", "frederikssund": "Fra Frederikssund by til Slangerup og Skibby"})
SOL_XFAQ.update({
 "stenloese": [("Hvor meget giver solceller i Stenløse om sommeren?", lambda: f"PVGIS beregner ca. {tal(PV['stenloese']['months'][4]*6)} kWh i maj, {tal(PV['stenloese']['months'][5]*6)} kWh i juni og {tal(PV['stenloese']['months'][6]*6)} kWh i juli fra et 6 kWp-anlæg mod syd, mod ca. {tal(PV['stenloese']['months'][11]*6)} kWh i december.", ["pv_stenloese"])],
 "frederikssund": [("Skal solceller på et hus i landzone ved Jægerspris have tilladelse?", lambda: "På hustaget gælder samme BR18-regler som i byen, men lokalplan, servitut og beskyttelseslinjer kan kræve dispensation. Fritstående anlæg i landzone kan også kræve landzonetilladelse. Tjek kommunens digitale kort.", ["frs_sol"])],
})
VP_HEAT.update({
 "stenloese": ("Flere huse har naturgas end fjernvarme i Egedal",
   lambda: f"{tal(HEAT['stenloese']['CN'])} af de {tal(hs('stenloese'))} beboede parcel- og rækkehuse i Egedal Kommune ({hp('stenloese','CN',1)}) har naturgas – flere end dem med fjernvarme ({hp('stenloese','FJ',1)}). {tal(HEAT['stenloese']['VP'])} har allerede varmepumpe, {tal(HEAT['stenloese']['ELV'])} elvarme og {tal(HEAT['stenloese']['CO'])} oliefyr."),
 "frederikssund": ("Næsten fire ud af ti huse har gasfyr i Frederikssund",
   lambda: f"{tal(HEAT['frederikssund']['CN'])} beboede parcel- og rækkehuse i Frederikssund Kommune ({hp('frederikssund','CN',1)}) har naturgas, mens kun {hp('frederikssund','FJ',1)} har fjernvarme. {tal(HEAT['frederikssund']['VP'])} har varmepumpe ({hp('frederikssund','VP',1)}), {tal(HEAT['frederikssund']['ELV'])} elvarme og {tal(HEAT['frederikssund']['CO'])} oliefyr."),
})
VP_HEAT_SRC_NEW.update({"stenloese": ["ege_fv"], "frederikssund": ["frs_klima"]})
VP_TOWNS.update({
 "stenloese": [("Ølstykke-Stenløse", "Egedal Fjernvarme udbygger i etape 11-20; kampagnepris ved tidlig tilmelding", ["ege_fv"]),
               ("Smørumnedre", "Smørum Kraftvarme blandt landets billigste værker", ["ft_pris"]),
               ("Slagslunde", "Eget fjernvarmeværk i Forsyningstilsynets statistik", ["ft_pris"]),
               ("Ganløse / Veksø", "Tjek om din adresse er med i udbygningen; ellers er varmepumpe alternativet", ["ege_fv"])],
 "frederikssund": [("Frederikssund by", "Vestforbrænding: fjernvarme forventet senest 2030; energicentral 2028", ["frs_klima", "vf_energi"]),
                   ("Græse Bakkeby / Vinge / St. Rørbæk", "Samme 2030-forventning som byen", ["frs_klima"]),
                   ("Jægerspris", "Eget kraftvarmeværk; allerede elkedler og varmepumper i produktionen", ["frs_klima"]),
                   ("Skibby / Slangerup", "Usikkert; tidligst 2032 hvis projekterne fortsætter", ["frs_klima"])],
})
VP_TOWNS_NOTE.update({
 "stenloese": "Har du gasfyr i et udvidelsesområde i Ølstykke eller Stenløse, så tjek Egedal Fjernvarmes kampagnepris, før du køber varmepumpe. Ligger huset uden for udbygningen, er en luft til vand-varmepumpe det typiske valg, når gasfyret skal skiftes.",
 "frederikssund": "Har du gasfyr i Frederikssund by, Græse Bakkeby, Vinge eller St. Rørbæk, så følg Vestforbrændings tidsplan. Bor du i Skibby, Slangerup eller uden for planerne, peger kommunen selv på individuelle varmepumper.",
})
VP_XFAQ.update({
 "stenloese": [("Hvor mange huse i Egedal Kommune har gasfyr?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['stenloese']['CN'])} beboede parcel- og rækkehuse med naturgas i 2026, ud af {tal(hs('stenloese'))}. {tal(HEAT['stenloese']['FJ'])} har fjernvarme, {tal(HEAT['stenloese']['VP'])} varmepumpe og {tal(HEAT['stenloese']['ELV'])} elvarme.", ["dst_bol102"])],
 "frederikssund": [("Hvor mange huse i Frederikssund Kommune har gasfyr?", lambda: f"{tal(HEAT['frederikssund']['CN'])} af de {tal(hs('frederikssund'))} beboede parcel- og rækkehuse ({hp('frederikssund','CN',1)}) har naturgas ifølge Danmarks Statistik, 2026. {tal(HEAT['frederikssund']['FJ'])} har fjernvarme og {tal(HEAT['frederikssund']['VP'])} varmepumpe.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "stenloese": [("Egedal Fjernvarme har solfangere og fliskedel ved Maglevad og forsyner kunder i Stenløse og Ølstykke. Udbygningen i etape 11-20 fortsætter i 2026-2027.", ["ege_fv"]),
               ("Smørum Kraftvarme er nr. 3 af 374 værker i Forsyningstilsynets statistik januar 2026.", ["ft_pris"])],
 "frederikssund": [("Vestforbrænding bygger energicentral med 19 MW elkedel i Frederikssund; drift forventes forår 2028.", ["vf_energi"]),
                   ("Jægerspris Kraftvarme har sat elkedler og varmepumper ind, så produktionen kan køre næsten gasfrit.", ["frs_klima"])],
})
FV_SHARE.update({
 "stenloese": lambda: f"Kun {hp('stenloese','FJ',1)} af de beboede parcel- og rækkehuse i Egedal Kommune har fjernvarme, mens {hp('stenloese','CN',1)} har naturgas. Det er de gasfyr, Egedal Fjernvarmes udbygning handler om.",
 "frederikssund": lambda: f"Kun {hp('frederikssund','FJ',1)} af de beboede parcel- og rækkehuse i Frederikssund Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet, mens {hp('frederikssund','CN',1)} har naturgas.",
})
FV_SOURCES_H.update({"stenloese": "Solfangere, flis og udbygning i Ølstykke-Stenløse", "frederikssund": "Energicentral og Vestforbrænding"})
_reg_age_old12 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "stenloese":
        return (f"{tal(B['1960-1979'])} af de beboede huse i Egedal Kommune ({pct(B['1960-1979'], t)}) er bygget 1960-1979. Tjek lokalplanen eller deklarationen for din ejendom, før du bestiller solceller.", ["ege_sol"])
    if c == "frederikssund":
        return (f"{tal(B['før 1960'])} af de beboede huse i Frederikssund Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Tjek lokalplan, servitut og evt. beskyttelseslinjer på kommunens digitale kort.", ["frs_sol"])
    return _reg_age_old12(c, kommune)

# ---------- daglig by-rutine 9. nov. 2026: Skanderborg (DK1) og Vordingborg (DK2) ----------
SOL_ORDER.update({
 "skanderborg": ["boliger", "lokalt", "produktion", "faq", "tage", "guides"],
 "vordingborg": ["produktion", "boliger", "lokalt", "tage", "faq", "guides"],
})
VP_ORDER.update({
 "skanderborg": ["lokale-byer", "lokalt", "opvarmning", "faq", "pris", "guides"],
 "vordingborg": ["opvarmning", "lokale-byer", "lokalt", "faq", "pris", "guides"],
})
FV_ORDER.update({
 "skanderborg": ["priser", "billigst", "status", "andel", "faq", "varmekilder"],
 "vordingborg": ["status", "andel", "varmekilder", "priser", "billigst", "faq"],
})
SOL_PROD.update({
 "skanderborg": ("Solceller i Skanderborg: produktion året rundt",
   lambda: f"For et sydvendt tag med 35° hældning i Skanderborg beregner PVGIS ca. {tal(PV['skanderborg']['syd'])} kWh pr. kWp om året; den bedste hældning er {PV['skanderborg']['opt_angle']}° med ca. {tal(PV['skanderborg']['opt'])} kWh. Et 6 kWp-anlæg giver ca. {tal(PV['skanderborg']['syd']*6)} kWh, heraf ca. {tal(sum(PV['skanderborg']['months'][3:8])*6)} kWh fra april til august. Mod øst eller vest falder det til ca. {tal(PV['skanderborg']['oest'])}-{tal(PV['skanderborg']['vest'])} kWh pr. kWp."),
 "vordingborg": ("Meget sol ved Storstrømmen: produktion i Vordingborg",
   lambda: f"PVGIS beregner ca. {tal(PV['vordingborg']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Vordingborg – {rk(_PVY, 'vordingborg', 'højeste')} af de {nw()} byer på dette site. Et 6 kWp-anlæg giver ca. {tal(PV['vordingborg']['syd']*6)} kWh om året og ca. {tal(PV['vordingborg']['months'][5]*6)} kWh i juni. Vender taget mod vest, giver det ca. {tal(PV['vordingborg']['vest'])} kWh pr. kWp, mod øst ca. {tal(PV['vordingborg']['oest'])}."),
})
SOL_PROD_SRC_NEW.update({"skanderborg": ["pv_skanderborg", "pvo_skanderborg", "pvv_skanderborg"], "vordingborg": ["pv_vordingborg", "pvv_vordingborg", "pvo_vordingborg"]})
SOL_ROOF.update({
 "skanderborg": ("Fibercement, tegl og cementsten i Skanderborg",
   lambda: f"Tagene i Skanderborg Kommune er delt næsten ligeligt: {rp('skanderborg','06')} af parcel- og rækkehusene har <strong>fibercement</strong>, {rp('skanderborg','10')} <strong>tegl</strong> og {rp('skanderborg','08')} <strong>cementsten</strong>. På et fladt tag må solcellerne højst hæves 1 m over tagfladen uden ansøgning. Bølge- og skiferplader fra før 1984 kan indeholde asbest, så få taget vurderet før montering.",
   ["dst_bygb50", "skb_sol", "bolius_asb"]),
 "vordingborg": ("Fire ud af ti tage er fibercement i Vordingborg",
   lambda: f"{rp('vordingborg','06')} af parcel- og rækkehusene i Vordingborg Kommune har tag af <strong>fibercement</strong>, mod {rp('dk','06')} på landsplan. {rp('vordingborg','10')} har tegl og {rp('vordingborg','08')} cementsten. Med mange ældre huse er det værd at få tagets alder og et evt. asbestindhold vurderet, før panelerne kommer op.",
   ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "skanderborg": lambda: f"Skanderborg Kommune har {tal(STOCK['skanderborg']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['skanderborg']['B']['2000+'],STOCK['skanderborg']['tot'])} er bygget i 2000 eller senere – {rk(lambda x: STOCK[x]['B']['2000+'] / STOCK[x]['tot'], 'skanderborg', 'højeste')} andel af de {nw()} byer, mod {pct(STOCK['dk']['B']['2000+'],STOCK['dk']['tot'])} på landsplan. {pct(STOCK['skanderborg']['ejer'],STOCK['skanderborg']['tot'])} bebos af ejeren. Skanderborg by har {tal(town('skanderborg','Skanderborg'))} indbyggere, Galten {tal(town('skanderborg','Galten'))}, Hørning {tal(town('skanderborg','Hørning'))} og Ry {tal(town('skanderborg','Ry'))}. Siden gælder hele kommunen.",
 "vordingborg": lambda: f"Vordingborg Kommune har {tal(STOCK['vordingborg']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['vordingborg']['B']['før 1960'],STOCK['vordingborg']['tot'])} er bygget før 1960 – næsten hvert andet hus og {rk(lambda x: STOCK[x]['B']['før 1960'] / STOCK[x]['tot'], 'vordingborg', 'højeste')} andel af de {nw()} byer. Vordingborg by har {tal(town('vordingborg','Vordingborg'))} indbyggere, Præstø {tal(town('vordingborg','Præstø'))}, Stege {tal(town('vordingborg','Stege'))} og Nyråd {tal(town('vordingborg','Nyråd'))}. Siden gælder hele kommunen, også Møn.",
})
SOL_HOMES_SRC_NEW.update({"skanderborg": [], "vordingborg": []})
SOL_HOMES_H.update({"skanderborg": "Mange nye huse fra Skanderborg til Galten, Hørning og Ry", "vordingborg": "Ældre huse fra Vordingborg til Præstø og Stege"})
SOL_XFAQ.update({
 "skanderborg": [("Må solceller stå på jorden i haven i Skanderborg?", lambda: "Ja, men de skal som udgangspunkt holde 2,5 m til skel (5 m i sommerhusområder), og er anlægget over 1,8 m højt, kræver det byggetilladelse.", ["skb_sol"])],
 "vordingborg": [("Hvor meget giver solceller i Vordingborg om vinteren?", lambda: f"PVGIS beregner ca. {tal((PV['vordingborg']['months'][10]+PV['vordingborg']['months'][11]+PV['vordingborg']['months'][0])*6)} kWh i alt fra november til januar for et 6 kWp-anlæg mod syd, mod ca. {tal(sum(PV['vordingborg']['months'][4:7])*6)} kWh fra maj til juli.", ["pv_vordingborg"])],
})
VP_HEAT.update({
 "skanderborg": ("To ud af tre huse har fjernvarme i Skanderborg",
   lambda: f"{hp('skanderborg','FJ')} af de {tal(hs('skanderborg'))} beboede parcel- og rækkehuse i Skanderborg Kommune har fjernvarme, mod {hp('dk','FJ')} på landsplan. {tal(HEAT['skanderborg']['VP'])} har allerede varmepumpe ({hp('skanderborg','VP',1)}), mens {tal(HEAT['skanderborg']['CN'])} har naturgas, {tal(HEAT['skanderborg']['CO'])} oliefyr og {tal(HEAT['skanderborg']['ELV'])} elvarme – de fleste i landsbyerne uden for nettet."),
 "vordingborg": ("Mange med elvarme og oliefyr: opvarmning i Vordingborg",
   lambda: f"{tal(HEAT['vordingborg']['CO'])} beboede parcel- og rækkehuse i Vordingborg Kommune ({hp('vordingborg','CO',1)}) har oliefyr – {rk(_hf('CO'), 'vordingborg', 'højeste')} andel – og {tal(HEAT['vordingborg']['ELV'])} ({hp('vordingborg','ELV',1)}) elvarme – {rk(_hf('ELV'), 'vordingborg', 'højeste')} andel af de {nw()} byer. {tal(HEAT['vordingborg']['VP'])} har allerede varmepumpe ({hp('vordingborg','VP',1)}), {rk(_hf('VP'), 'vordingborg', 'højeste')} andel, og kun {hp('vordingborg','FJ',1)} har fjernvarme."),
})
VP_HEAT_SRC_NEW.update({"skanderborg": ["skb_varme"], "vordingborg": ["vor_varme"]})
VP_TOWNS.update({
 "skanderborg": [("Skanderborg / Hørning", "Skanderborg-Hørning Fjernvarme; Mesing afventer vindmølle og tilskud", ["skb_varme", "skb_mesing"]),
                 ("Galten / Skovby / Stjær", "Galten Varmeværk og Kredsløb; Galten syd og Skovby syd stoppet", ["skb_varme"]),
                 ("Herskind / Låsby", "Fjernvarme forsøgt, stoppet pga. for få tilmeldinger", ["skb_varme"]),
                 ("Sjelle / Skjørring / Dørup", "Ikke potentielle til fjernvarme: varmepumpe eller fælles løsning", ["skb_varme"])],
 "vordingborg": [("Nyråd", "Fjernvarme omkring efteråret 2026; ingen varmepumpetilskud", ["vf_nyraad_faq"]),
                 ("Stensved / Præstø", "Forventet fjernvarmeudbygning frem mod 2028", ["vor_varme"]),
                 ("Ørslev", "Fjernvarme etableret 2021-2024", ["vf_oerslev"]),
                 ("Øvrige gas- og olieområder", "Forventes primært individuel opvarmning, fx varmepumpe", ["vor_varme"])],
})
VP_TOWNS_NOTE.update({
 "skanderborg": "Bor du i en landsby, hvor fjernvarmen er stoppet eller ikke er potentiel, er en luft til vand-varmepumpe det typiske valg, når olie- eller gasfyret skal skiftes. Kommunen har også en pulje til fælles varmeløsninger i landsbyer.",
 "vordingborg": "Bor du i Nyråd, Stensved eller Præstø, så tjek fjernvarmen først. I resten af kommunen forventer varmeplanen individuel opvarmning, og her er en luft til vand-varmepumpe det oplagte alternativ til olie, gas og elvarme.",
})
VP_XFAQ.update({
 "skanderborg": [("Hvor mange huse i Skanderborg Kommune har varmepumpe?", lambda: f"{tal(HEAT['skanderborg']['VP'])} af de {tal(hs('skanderborg'))} beboede parcel- og rækkehuse ({hp('skanderborg','VP',1)}) ifølge Danmarks Statistik, 2026. {tal(HEAT['skanderborg']['CN'])} har naturgas og {tal(HEAT['skanderborg']['CO'])} oliefyr.", ["dst_bol102"])],
 "vordingborg": [("Hvor mange huse i Vordingborg Kommune har elvarme eller oliefyr?", lambda: f"Danmarks Statistik registrerer {tal(HEAT['vordingborg']['ELV'])} beboede parcel- og rækkehuse med elvarme og {tal(HEAT['vordingborg']['CO'])} med oliefyr i 2026, ud af {tal(hs('vordingborg'))}. {tal(HEAT['vordingborg']['CN'])} har naturgas.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "skanderborg": [("Alle fjernvarmeselskaber i Skanderborg Kommune er forbrugerejede; kommunen har ikke sit eget selskab, men Kredsløb fra Aarhus forsyner bl.a. Galten nord og Skovby.", ["skb_varme"]),
                 ("Skanderborg-Hørning Fjernvarmes projekt i Mesing bygger på strøm fra en planlagt vindmølle på 4,5 MW med direkte linje til værket.", ["skb_mesing"])],
 "vordingborg": [("Vordingborg Fjernvarme har bl.a. halmfyr og en elkedel på 30 MW; Stege Fjernvarme halmfyr og solvarme.", ["vor_ep"]),
                 ("Præstø Fjernvarme har bl.a. varmepumpe, træpillekedel og solvarme.", ["vor_ep"])],
})
FV_SHARE.update({
 "skanderborg": lambda: f"{hp('skanderborg','FJ',1)} af de beboede parcel- og rækkehuse i Skanderborg Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Kun {hp('skanderborg','CN',1)} har naturgas.",
 "vordingborg": lambda: f"Kun {hp('vordingborg','FJ',1)} af de beboede parcel- og rækkehuse i Vordingborg Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Til gengæld har {hp('vordingborg','VP',1)} allerede varmepumpe.",
})
FV_SOURCES_H.update({"skanderborg": "Forbrugerejede værker og vindmølle ved Mesing", "vordingborg": "Halm, elkedel og solvarme"})
_reg_age_old13 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "skanderborg":
        return (f"{tal(B['2000+'])} af de beboede huse i Skanderborg Kommune ({pct(B['2000+'], t)}) er bygget i 2000 eller senere. I nyere udstykninger har lokalplanen ofte regler om tagets udseende, så tjek den i kommunens lokalplanportal.", ["skb_sol"])
    if c == "vordingborg":
        return (f"{tal(B['før 1960'])} af de beboede huse i Vordingborg Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Er huset fredet eller bevaringsværdigt, kræver solceller altid byggetilladelse.", ["vor_sol"])
    return _reg_age_old13(c, kommune)

# keyword-backlog 9/11 2026: 'energirenovering silkeborg' (GSC 12 visninger) -> FAQ på /varmepumpe/silkeborg/
VP_XFAQ["silkeborg"] = VP_XFAQ["silkeborg"] + [("Hvor får jeg hjælp til energirenovering i Silkeborg?", lambda: "Silkeborg Kommune peger på energirenoveringer af tag og loft, vinduer og døre, terrændæk og ydervægge og anbefaler at få en energirådgiver til at vurdere, hvad der giver mening for dit hus. Energistyrelsens gratis, uvildige rådgivning hos SparEnergi har telefon 31 15 90 00 og mail info@sparenergi.dk. Et hus med lavere varmetab kan klare sig med en mindre varmepumpe.", ["sil_groen", "se_raad"])]

# ---------- daglig by-rutine 10. nov. 2026: København (DK2, vp_page False) og Vejen (DK1) ----------
SOL_ORDER.update({
 "koebenhavn": ["boliger", "tage", "lokalt", "faq", "produktion", "guides"],
 "vejen": ["tage", "produktion", "boliger", "faq", "lokalt", "guides"],
})
VP_ORDER.update({
 "vejen": ["lokalt", "opvarmning", "faq", "lokale-byer", "pris", "guides"],
})
# København: varmepumpe-blokkene (lokalt, opvarmning, lokale-byer) bor på fjernvarmesiden
FV_ORDER.update({
 "koebenhavn": ["status", "opvarmning", "priser", "lokalt", "andel", "billigst", "lokale-byer", "faq", "varmekilder"],
 "vejen": ["billigst", "priser", "andel", "status", "faq", "varmekilder"],
})
SOL_PROD.update({
 "koebenhavn": ("Solceller i København: mod syd, øst eller vest",
   lambda: f"PVGIS beregner ca. {tal(PV['koebenhavn']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i København – {rk(_PVY, 'koebenhavn', 'højeste')} af de {nw()} byer på dette site. Et 6 kWp-anlæg giver ca. {tal(PV['koebenhavn']['syd']*6)} kWh om året. Mod øst giver det ca. {tal(PV['koebenhavn']['oest'])} og mod vest ca. {tal(PV['koebenhavn']['vest'])} kWh pr. kWp – værd at kende, fordi kommunen skriver, at solceller af hensyn til arkitekturen nogle gange kun kan sidde mod gård- eller bagsiden."),
 "vejen": ("Solceller i Vejen: sommer og vinter",
   lambda: f"PVGIS beregner ca. {tal(PV['vejen']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Vejen og ca. {tal(PV['vejen']['opt'])} kWh ved den bedste hældning på {PV['vejen']['opt_angle']}°. Et 6 kWp-anlæg giver ca. {tal(PV['vejen']['syd']*6)} kWh om året, men november til januar giver tilsammen kun ca. {tal((PV['vejen']['months'][10]+PV['vejen']['months'][11]+PV['vejen']['months'][0])*6)} kWh. Mod øst eller vest er det ca. {tal(PV['vejen']['oest'])}-{tal(PV['vejen']['vest'])} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"koebenhavn": ["pv_koebenhavn", "pvo_koebenhavn", "pvv_koebenhavn", "kbh_solret"], "vejen": ["pv_vejen", "pvo_vejen", "pvv_vejen"]})
SOL_ROOF.update({
 "koebenhavn": ("Tegl og flade tage i København",
   lambda: f"{rp('koebenhavn','10')} af parcel- og rækkehusene i Københavns Kommune har <strong>tegltag</strong>, mod {rp('dk','10')} på landsplan, og {pct(_flat('koebenhavn'), ROOF['koebenhavn']['tot'])} har fladt tag eller tagpap. Kommunens retningslinjer siger, at panelerne skal passe til tagets form og så vidt muligt have samme farve som tagmaterialet, og at inddækninger skal have samme farve som solcellerne.",
   ["dst_bygb50", "kbh_solret"]),
 "vejen": ("Fibercement og cementsten på tagene i Vejen",
   lambda: f"{rp('vejen','06')} af parcel- og rækkehusene i Vejen Kommune har tag af <strong>fibercement</strong> og {rp('vejen','08')} <strong>cementsten</strong> – {rk(_rt('08'), 'vejen', 'højeste')} andel cementsten af de {nw()} byer. {rp('vejen','10')} har tegl. Bølgeplader fra før 1984 kan indeholde asbest, så få taget vurderet, før panelerne monteres.",
   ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "koebenhavn": lambda: f"Københavns Kommune har {tal(STOCK['koebenhavn']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['koebenhavn']['B']['før 1960'],STOCK['koebenhavn']['tot'])} er bygget før 1960 – {rk(lambda x: STOCK[x]['B']['før 1960'] / STOCK[x]['tot'], 'koebenhavn', 'højeste')} andel af de {nw()} byer, mod {pct(STOCK['dk']['B']['før 1960'],STOCK['dk']['tot'])} på landsplan. {pct(STOCK['koebenhavn']['raekke'],STOCK['koebenhavn']['tot'])} er række-, kæde- eller dobbelthuse. Mange villaområder har servitutter fra starten af 1900-tallet, så tjek tingbogen, før du bestiller.",
 "vejen": lambda: f"Vejen Kommune har {tal(STOCK['vejen']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['vejen']['B']['1960-1979'],STOCK['vejen']['tot'])} er bygget 1960-1979, mod {pct(STOCK['dk']['B']['1960-1979'],STOCK['dk']['tot'])} på landsplan. {pct(STOCK['vejen']['ejer'],STOCK['vejen']['tot'])} bebos af ejeren. Vejen by har {tal(town('vejen','Vejen'))} indbyggere, Brørup {tal(town('vejen','Brørup'))}, Holsted {tal(town('vejen','Holsted'))}, Rødding {tal(town('vejen','Rødding'))} og Jels {tal(town('vejen','Jels'))}. Siden gælder hele kommunen.",
})
SOL_HOMES_SRC_NEW.update({"koebenhavn": ["kbh_serv"], "vejen": []})
SOL_HOMES_H.update({"koebenhavn": "Ældre villaer og rækkehuse i København", "vejen": "Huse fra Vejen til Brørup, Holsted, Rødding og Jels"})
SOL_XFAQ.update({
 "koebenhavn": [("Kan jeg få hjælp til at vurdere solceller i København?", lambda: "Københavns Kommune henviser til Solcellepuljen, hvor ejendomme kan søge støtte til en professionel teknisk rådgiver, der screener, om ejendommen er velegnet til solceller. Se betingelserne på kommunens side om byfornyelsespuljer.", ["kbh_sol"])],
 "vejen": [("Kræver solceller på jorden tilladelse i Vejen Kommune?", lambda: "Ja. Vejen Kommune skriver, at et fritstående anlæg på terræn kræver byggetilladelse, og at kommunen kan stille vilkår om anlæggets farve og refleksion.", ["vjn_byg"])],
})
VP_HEAT.update({
 "koebenhavn": ("Over ni ud af ti huse har fjernvarme i København",
   lambda: f"{hp('koebenhavn','FJ',1)} af de {tal(hs('koebenhavn'))} beboede parcel- og rækkehuse i Københavns Kommune har fjernvarme, mod {hp('dk','FJ')} på landsplan. Kun {tal(HEAT['koebenhavn']['VP'])} har varmepumpe, {tal(HEAT['koebenhavn']['ELV'])} elvarme og {tal(HEAT['koebenhavn']['CO'])} oliefyr, og Danmarks Statistik registrerer {tal(HEAT['koebenhavn']['CN'])} {'hus' if HEAT['koebenhavn']['CN'] == 1 else 'huse'} med naturgas."),
 "vejen": ("Næsten hvert femte hus har naturgas i Vejen",
   lambda: f"{tal(HEAT['vejen']['CN'])} af de {tal(hs('vejen'))} beboede parcel- og rækkehuse i Vejen Kommune ({hp('vejen','CN',1)}) har naturgas, mod {hp('dk','CN',1)} på landsplan, og {tal(HEAT['vejen']['CO'])} har oliefyr. Kun {hp('vejen','FJ')} har fjernvarme. {tal(HEAT['vejen']['VP'])} har allerede varmepumpe ({hp('vejen','VP',1)}) – {rk(_hf('VP'), 'vejen', 'højeste')} andel af de {nw()} byer."),
})
VP_HEAT_SRC_NEW.update({"koebenhavn": ["kbh_tilsl"], "vejen": ["vjn_fv"]})
VP_TOWNS.update({
 "koebenhavn": [("Hele kommunen", "Tilslutningspligt; enfamiliehuse må vælge varmepumpe, men betaler effektbidrag", ["kbh_tilsl"]),
                ("Nordhavn", "HOFORs 24 MW havvandsvarmepumpe i drift vinteren 2027/28", ["hofor_sk"]),
                ("Midtbyen", "Højeste fremløbstemperatur i dag; ældre anlæg kan kræve opgradering", ["hofor_vk"]),
                ("Brønshøj", "Yderst i nettet med de laveste temperaturer i dag", ["hofor_vk"])],
 "vejen": [("Vejen", "Varmega (tidl. Vejen Varmeværk)", ["vjn_fv", "ft_pris"]),
           ("Brørup", "Brørup Fjernvarme, blandt landets billigste", ["vjn_fv", "ft_pris"]),
           ("Holsted / Rødding", "Holsted Varmeværk og Rødding Varmecentral", ["vjn_fv"]),
           ("Jels", "Fjernvarmeprojekt opgivet 2026: individuel løsning", ["vjn_jels2"])],
})
VP_TOWNS_NOTE.update({
 "koebenhavn": "Har du fjernvarme i København, er første skridt at tjekke, om anlægget er klar til lavere temperatur. En varmepumpe er mest relevant for de få huse med olie, elvarme eller anden opvarmning – og husk effektbidraget, hvis matriklen har tilslutningspligt.",
 "vejen": "Bor du i Vejen, Brørup, Holsted eller Rødding, så spørg værket, om din adresse kan få fjernvarme. I Jels og de mindre landsbyer med naturgas er en luft til vand-varmepumpe det typiske valg, når gasfyret skal skiftes.",
})
VP_XFAQ.update({
 "koebenhavn": [("Hvor mange huse i København har ikke fjernvarme?", lambda: f"Ca. {tal(hs('koebenhavn')-HEAT['koebenhavn']['FJ'])} af {tal(hs('koebenhavn'))} beboede parcel- og rækkehuse ({pct(hs('koebenhavn')-HEAT['koebenhavn']['FJ'],hs('koebenhavn'),1)}) ifølge Danmarks Statistik, 2026. Heraf har {tal(HEAT['koebenhavn']['VP'])} varmepumpe, {tal(HEAT['koebenhavn']['ELV'])} elvarme og {tal(HEAT['koebenhavn']['CO'])} oliefyr.", ["dst_bol102"])],
 "vejen": [("Hvor mange huse i Vejen Kommune har naturgas?", lambda: f"{tal(HEAT['vejen']['CN'])} af de {tal(hs('vejen'))} beboede parcel- og rækkehuse ({hp('vejen','CN',1)}) ifølge Danmarks Statistik, 2026. {tal(HEAT['vejen']['VP'])} har allerede varmepumpe, og {tal(HEAT['vejen']['CO'])} har oliefyr.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "koebenhavn": [("HOFOR installerer en <strong>24 MW havvandsvarmepumpe</strong> i energicentralen i Nordhavn, som skal kunne forsyne ca. 12.500 husstande. Den skal i drift i løbet af vinteren 2027/2028.", ["hofor_sk"]),
                ("Fjernvarmen kommer i dag fra affaldsforbrænding, kraftvarmeværker, varmepumper, spidslastanlæg og vekslerstationer. Varmen fra bl.a. Amagerværket føres op i tunnelen i Adelgade og ved Fredens Park.", ["hofor_vk"])],
 "vejen": [("Vejen Varmeværk hedder nu <strong>Varmega</strong>.", ["vjn_fv"]),
           ("Jels Varmes projekt skulle primært producere varme med varmepumper suppleret med biomasse og naturgas; i de seneste beregninger indgik briketter af overskudstræ og savsmuld.", ["vjn_jels2"])],
})
FV_SHARE.update({
 "koebenhavn": lambda: f"{hp('koebenhavn','FJ',1)} af de beboede parcel- og rækkehuse i Københavns Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Det efterlader ca. {tal(hs('koebenhavn')-HEAT['koebenhavn']['FJ'])} huse med anden opvarmning, heraf {tal(HEAT['koebenhavn']['VP'])} med varmepumpe.",
 "vejen": lambda: f"{hp('vejen','FJ',1)} af de beboede parcel- og rækkehuse i Vejen Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('vejen','CN',1)} har naturgas og {hp('vejen','VP',1)} varmepumpe.",
})
FV_SOURCES_H.update({"koebenhavn": "Havvand, affald og Amagerværket", "vejen": "Fire værker og et opgivet projekt i Jels"})
_reg_age_old14 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "koebenhavn":
        return (f"{tal(B['før 1960'])} af de beboede huse i Københavns Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Mange villaområder har servitutter fra starten af 1900-tallet, og er grunden omfattet af servitut eller lokalplan, kræver solceller byggetilladelse.", ["kbh_serv", "kbh_sol"])
    if c == "vejen":
        return (f"{tal(B['1960-1979'])} af de beboede huse i Vejen Kommune ({pct(B['1960-1979'], t)}) er bygget 1960-1979. Er huset omfattet af en lokalplan eller fredning, kan solceller kræve dispensation – tjek reglerne for din adresse i Byg & Miljø.", ["vjn_byg"])
    return _reg_age_old14(c, kommune)

# keyword-backlog 10/11 2026: 'luft til vand varmepumpe aabenraa' (GSC 40 visninger, pos. 79,4) -> FAQ om pris og elvarme på /varmepumpe/aabenraa/
VP_XFAQ["aabenraa"] = VP_XFAQ.get("aabenraa", []) + [("Hvad koster en luft til vand-varmepumpe i Aabenraa?", lambda: f"SparEnergi angiver typisk 100.000-130.000 kr. for en luft til vand-varmepumpe, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Har huset elvarme med paneler – det gælder {tal(HEAT['aabenraa']['ELV'])} af de {tal(hs('aabenraa'))} beboede parcel- og rækkehuse i Aabenraa Kommune – skal der også etableres radiatorer eller gulvvarme, før en luft til vand-varmepumpe kan bruges. Ellers er en luft til luft-varmepumpe det billigere valg.", ["se_vp", "es_vp", "es_l2v", "dst_bol102"])]

# ---------- daglig by-rutine 11. nov. 2026: Varde (DK1) og Faxe (DK2) ----------
SOL_ORDER.update({
 "varde": ["produktion", "lokalt", "tage", "faq", "boliger", "guides"],
 "faxe": ["lokalt", "boliger", "produktion", "tage", "faq", "guides"],
})
VP_ORDER.update({
 "varde": ["opvarmning", "lokale-byer", "lokalt", "pris", "faq", "guides"],
 "faxe": ["lokalt", "lokale-byer", "opvarmning", "faq", "pris", "guides"],
})
FV_ORDER.update({
 "varde": ["priser", "status", "billigst", "andel", "faq", "varmekilder"],
 "faxe": ["status", "andel", "priser", "faq", "billigst", "varmekilder"],
})
SOL_PROD.update({
 "varde": ("Solceller i Varde: vestkyst og hældning",
   lambda: f"PVGIS beregner ca. {tal(PV['varde']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Varde og ca. {tal(PV['varde']['opt'])} kWh ved den bedste hældning på {PV['varde']['opt_angle']}°. Et 6 kWp-anlæg giver ca. {tal(PV['varde']['syd']*6)} kWh om året. Juni alene giver ca. {tal(PV['varde']['months'][5]*6)} kWh, december kun ca. {tal(PV['varde']['months'][11]*6)} kWh. Mod øst er det ca. {tal(PV['varde']['oest'])} og mod vest ca. {tal(PV['varde']['vest'])} kWh pr. kWp."),
 "faxe": ("Solceller i Faxe: blandt de solrigeste på sitet",
   lambda: f"PVGIS beregner ca. {tal(PV['faxe']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Faxe – {rk(_PVY, 'faxe', 'højeste')} af de {nw()} byer på dette site. Et 6 kWp-anlæg giver ca. {tal(PV['faxe']['syd']*6)} kWh om året. Mod øst giver det ca. {tal(PV['faxe']['oest'])} og mod vest ca. {tal(PV['faxe']['vest'])} kWh pr. kWp, så et øst-vest-tag giver ca. en femtedel mindre end et sydvendt."),
})
SOL_PROD_SRC_NEW.update({"varde": ["pv_varde", "pvo_varde", "pvv_varde"], "faxe": ["pv_faxe", "pvo_faxe", "pvv_faxe"]})
SOL_ROOF.update({
 "varde": ("Fibercement, cementsten og tegl på tagene i Varde",
   lambda: f"{rp('varde','06')} af parcel- og rækkehusene i Varde Kommune har tag af <strong>fibercement</strong>, {rp('varde','08')} <strong>cementsten</strong> og {rp('varde','10')} <strong>tegl</strong>. Bølgeplader fra før 1984 kan indeholde asbest, og Varde Kommune råder dig til at få en professionel rådgiver til at vurdere, om tagkonstruktionen kan bære den ekstra vægt fra solcellerne.",
   ["dst_bygb50", "bolius_asb", "var_byg"]),
 "faxe": ("Få tegltage og mange cementsten i Faxe",
   lambda: f"Kun {rp('faxe','10')} af parcel- og rækkehusene i Faxe Kommune har <strong>tegltag</strong> – {rk(_rt('10'), 'faxe', 'laveste', rev=True)} andel af de {nw()} byer – mod {rp('dk','10')} på landsplan. {rp('faxe','06')} har <strong>fibercement</strong> og {rp('faxe','08')} <strong>cementsten</strong>. Flere lokalplaner i kommunen kræver, at solceller er nedfældet i tagfladen, så tjek lokalplanen, før du vælger montering.",
   ["dst_bygb50", "fax_sol"]),
})
SOL_HOMES.update({
 "varde": lambda: f"Varde Kommune har {tal(STOCK['varde']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['varde']['B']['før 1960'],STOCK['varde']['tot'])} er bygget før 1960, mod {pct(STOCK['dk']['B']['før 1960'],STOCK['dk']['tot'])} på landsplan. {pct(STOCK['varde']['ejer'],STOCK['varde']['tot'])} bebos af ejeren. Varde by har {tal(town('varde','Varde'))} indbyggere, Ølgod {tal(town('varde','Ølgod'))}, Oksbøl {tal(town('varde','Oksbøl'))}, Tistrup {tal(town('varde','Tistrup'))} og Nørre Nebel {tal(town('varde','Nørre Nebel'))}. Siden gælder hele kommunen.",
 "faxe": lambda: f"Faxe Kommune har {tal(STOCK['faxe']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['faxe']['raekke'],STOCK['faxe']['tot'])} er række-, kæde- eller dobbelthuse. {pct(STOCK['faxe']['B']['2000+'],STOCK['faxe']['tot'])} er bygget i 2000 eller senere, mod {pct(STOCK['dk']['B']['2000+'],STOCK['dk']['tot'])} på landsplan. Haslev er kommunens største by med {tal(town('faxe','Haslev'))} indbyggere, Faxe har {tal(town('faxe','Faxe'))}, Rønnede {tal(town('faxe','Rønnede'))}, Dalby {tal(town('faxe','Dalby'))}, Faxe Ladeplads {tal(town('faxe','Faxe Ladeplads'))} og Karise {tal(town('faxe','Karise'))}. Siden gælder hele kommunen.",
})
SOL_HOMES_SRC_NEW.update({"varde": [], "faxe": []})
SOL_HOMES_H.update({"varde": "Huse fra Varde til Ølgod, Oksbøl og Tistrup", "faxe": "Huse i Haslev, Faxe og de mindre byer"})
SOL_XFAQ.update({
 "varde": [("Skal solceller registreres i BBR i Varde Kommune?", lambda: "Ja. Varde Kommune skriver, at anlægget altid skal registreres i Bygnings- og Boligregistret (BBR), uanset om det kræver byggetilladelse eller ej.", ["var_byg"])],
 "faxe": [("Kræver solceller på jorden tilladelse i Faxe Kommune?", lambda: "Ja. Et anlæg på jorden er et teknisk anlæg og kræver byggetilladelse, og i landzone også landzonetilladelse. Mindre anlæg til privat brug ved eksisterende bebyggelse får normalt tilladelse, men i områder med særlige natur- eller landskabshensyn gives der normalt afslag.", ["fax_sol"])],
})
VP_HEAT.update({
 "varde": ("Mange oliefyr tilbage i Varde",
   lambda: f"{tal(HEAT['varde']['CO'])} af de {tal(hs('varde'))} beboede parcel- og rækkehuse i Varde Kommune ({hp('varde','CO',1)}) har oliefyr – {rk(_hf('CO'), 'varde', 'højeste')} andel af de {nw()} byer og mod {hp('dk','CO',1)} på landsplan. {tal(HEAT['varde']['CN'])} har naturgas, og {tal(HEAT['varde']['VP'])} har allerede varmepumpe ({hp('varde','VP',1)}). {hp('varde','FJ')} har fjernvarme."),
 "faxe": ("Næsten hvert tredje hus har naturgas i Faxe",
   lambda: f"{tal(HEAT['faxe']['CN'])} af de {tal(hs('faxe'))} beboede parcel- og rækkehuse i Faxe Kommune ({hp('faxe','CN',1)}) har naturgas, mod {hp('dk','CN',1)} på landsplan, og kun {hp('faxe','FJ')} har fjernvarme. {tal(HEAT['faxe']['VP'])} har allerede varmepumpe ({hp('faxe','VP',1)}) – {rk(_hf('VP'), 'faxe', 'højeste')} andel af de {nw()} byer – og {tal(HEAT['faxe']['ELV'])} har elvarme."),
})
VP_HEAT_SRC_NEW.update({"varde": ["var_vpl"], "faxe": ["fax_fl", "fax_es"]})
VP_TOWNS.update({
 "varde": [("Varde / Alslev", "DIN Forsyning Varme via transmissionsledning", ["var_vpl", "ft_pris"]),
           ("Ølgod / Outrup / Ansager / Oksbøl", "Egne værker, alle under landsgennemsnittet i pris", ["var_vpl", "ft_pris"]),
           ("Billum / Janderup", "Konverteret til fjernvarme fra Oksbøl", ["var_oks"]),
           ("Agerbæk, Årre, Næsbjerg m.fl.", "Helle Energi: fjernvarme i løbet af 2026-2027", ["var_helle"])],
 "faxe": [("Faxe", "Faxe Fjernvarmeselskab, under landsgennemsnittet i pris", ["ft_pris"]),
          ("Haslev", "Haslev Fjernvarme; tre udbygningsprojekter afventer", ["fax_haslev", "ft_pris"]),
          ("Faxe Ladeplads", "Ikke længere muligt fjernvarmeområde (2025)", ["fax_fl"]),
          ("Rønnede, Karise, Dalby", "Fjernvarmeprojekter droppet 2023", ["fax_es"])],
})
VP_TOWNS_NOTE.update({
 "varde": "Bor du i en af Helle-byerne eller tæt på et af de ni værker, så spørg først, om din adresse kan få fjernvarme – i et udpeget område kan du ikke få tilskud til varmepumpe. I de mindste landsbyer anbefaler varmeplanen individuelle løsninger som en luft til vand-varmepumpe.",
 "faxe": "Har du gasfyr i Faxe Ladeplads, Karise, Dalby eller Rønnede, er fjernvarme ikke på vej, og en luft til vand-varmepumpe er det typiske valg. Bor du i et af Haslevs projektområder, så spørg kommunen om status, før du søger tilskud.",
})
VP_XFAQ.update({
 "varde": [("Hvor mange huse i Varde Kommune har oliefyr?", lambda: f"{tal(HEAT['varde']['CO'])} af de {tal(hs('varde'))} beboede parcel- og rækkehuse ({hp('varde','CO',1)}) ifølge Danmarks Statistik, 2026. {tal(HEAT['varde']['CN'])} har naturgas, og {tal(HEAT['varde']['VP'])} har allerede varmepumpe.", ["dst_bol102"])],
 "faxe": [("Hvor mange huse i Faxe Kommune har naturgas?", lambda: f"{tal(HEAT['faxe']['CN'])} af de {tal(hs('faxe'))} beboede parcel- og rækkehuse ({hp('faxe','CN',1)}) ifølge Danmarks Statistik, 2026. {tal(HEAT['faxe']['VP'])} har allerede varmepumpe, og {tal(HEAT['faxe']['CO'])} har oliefyr.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "varde": [("Varde by og Alslev får varmen fra DIN Forsyning via en <strong>transmissionsledning fra Esbjerg</strong>, hvor affaldsforbrændingen Energnist ifølge varmeplanen fortsat skal levere ca. halvdelen af varmen.", ["var_vpl"]),
           ("Oksbøl Varmeværk har et solvarmeanlæg på 15.000 m², en 8 MW elkedel og siden 2023 en 8,5 MW fliskedel, så størstedelen af varmen i Oksbøl i dag laves på bæredygtig energi.", ["var_oks"])],
 "faxe": [("Haslev Fjernvarmes udbygning skal bidrage til Faxe Kommunes mål om at udfase gas- og oliefyr i <strong>2030</strong>.", ["fax_haslev"]),
          ("Faxe Kommune skriver, at fjernvarme typisk giver færre lokale støjgener end individuelle varmepumper og mindre vedligeholdelse for den enkelte.", ["fax_haslev"])],
})
FV_SHARE.update({
 "varde": lambda: f"{hp('varde','FJ',1)} af de beboede parcel- og rækkehuse i Varde Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('varde','CO',1)} har oliefyr og {hp('varde','VP',1)} varmepumpe.",
 "faxe": lambda: f"{hp('faxe','FJ',1)} af de beboede parcel- og rækkehuse i Faxe Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('faxe','CN',1)} har naturgas og {hp('faxe','VP',1)} varmepumpe.",
})
FV_SOURCES_H.update({"varde": "Ni værker fra Esbjerg-ledningen til flis i Oksbøl", "faxe": "Haslevs projekter og målet for 2030"})
_reg_age_old15 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "varde":
        return (f"{tal(B['før 1960'])} af de beboede huse i Varde Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Bygninger med SAVE-bevaringsværdi 1-4 er optaget som bevaringsværdige i kommuneplanen, og lokalplaner eller tinglyste deklarationer kan regulere solceller – tjek din ejendom først.", ["var_byg"])
    if c == "faxe":
        return (f"{tal(B['før 1960'])} af de beboede huse i Faxe Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. I bevarende lokalplaner ser Faxe Kommune på husets arkitektur, bevaringsværdi og synlighed fra vej, sti eller fællesareal, før solceller kan godkendes.", ["fax_sol"])
    return _reg_age_old15(c, kommune)


# keyword-backlog 11/11 2026: 'luft til vand varmepumpe svendborg' (GSC 32 visninger, pos. 36,6) -> FAQ om luft til vand-pris og gas/olie på /varmepumpe/svendborg/
VP_XFAQ["svendborg"] = VP_XFAQ["svendborg"] + [("Hvad koster en luft til vand-varmepumpe i Svendborg?", lambda: f"SparEnergi angiver typisk 100.000-130.000 kr. for en luft til vand-varmepumpe, og Energisparer.dk ca. 90.000-150.000 kr. inkl. installation afhængigt af husets størrelse og varmetab. I Svendborg Kommune har {tal(HEAT['svendborg']['CN'])} beboede parcel- og rækkehuse naturgas og {tal(HEAT['svendborg']['CO'])} oliefyr – huse, der typisk allerede har radiatorer, så en luft til vand-varmepumpe kan overtage både rumvarme og varmt vand.", ["se_vp", "es_vp", "es_l2v", "dst_bol102"])]
# keyword-backlog 11/11 2026: 'luft til luft varmepumpe aabenraa' (GSC 30 visninger, pos. 84,1) -> FAQ om luft til luft på /varmepumpe/aabenraa/
VP_XFAQ["aabenraa"] = VP_XFAQ.get("aabenraa", []) + [("Hvad koster en luft til luft-varmepumpe i Aabenraa?", lambda: f"SparEnergi angiver 15.000-30.000 kr. på sin side om luft til luft og typisk 30.000-40.000 kr. i sin sammenligning af typer; Energisparer.dk ca. 12.000-25.000 kr. Den passer bedst til huse med elvarme – det gælder {tal(HEAT['aabenraa']['ELV'])} af de {tal(hs('aabenraa'))} beboede parcel- og rækkehuse i Aabenraa Kommune – men den varmer kun de rum, den kan nå, giver ikke varmt vand og er ikke omfattet af Varmepumpepuljen.", ["se_l2l", "se_vp", "es_vp", "se_vpp", "dst_bol102"])]

# keyword-backlog 12/11 2026: 'luft til luft varmepumpe svendborg' (GSC 20 visninger, pos. 36,9) -> FAQ om luft til luft på /varmepumpe/svendborg/
VP_XFAQ["svendborg"] = VP_XFAQ["svendborg"] + [("Hvad koster en luft til luft-varmepumpe i Svendborg?", lambda: f"SparEnergi angiver 15.000-30.000 kr. på sin side om luft til luft og typisk 30.000-40.000 kr. i sin sammenligning af typer; Energisparer.dk ca. 12.000-25.000 kr. Den passer bedst til huse med elvarme – det gælder {tal(HEAT['svendborg']['ELV'])} af de {tal(hs('svendborg'))} beboede parcel- og rækkehuse i Svendborg Kommune – men den varmer kun de rum, den kan nå, giver ikke varmt vand og er ikke omfattet af Varmepumpepuljen. Har du gas- eller oliefyr med radiatorer, er en luft til vand-varmepumpe som regel det rigtige valg.", ["se_l2l", "se_vp", "es_vp", "se_vpp", "dst_bol102"])]
# keyword-backlog 12/11 2026: 'luft til vand varmepumpe aalborg' (GSC 20 visninger, pos. 85,2) -> ny H2 + FAQ om luft til vand på /varmepumpe/aalborg/
VP_HEAT["aalborg"] = ("Luft til vand-varmepumpe i Aalborg: hvem står uden for fjernvarmen?", VP_HEAT["aalborg"][1])
VP_XFAQ["aalborg"] = VP_XFAQ["aalborg"] + [("Hvad koster en luft til vand-varmepumpe i Aalborg?", lambda: f"SparEnergi angiver typisk 100.000-130.000 kr. for en luft til vand-varmepumpe, og Energisparer.dk ca. 90.000-150.000 kr. inkl. installation afhængigt af husets størrelse og varmetab. Vi har ikke fundet kilder med en særlig Aalborg-pris. Det er især de {tal(HEAT['aalborg']['CO'])} huse med oliefyr og {tal(HEAT['aalborg']['CN'])} med naturgas i Aalborg Kommune, der typisk allerede har radiatorer, så en luft til vand-varmepumpe kan overtage både rumvarme og varmt vand.", ["se_vp", "es_vp", "es_l2v", "dst_bol102"])]

# ---------- daglig by-rutine 12. nov. 2026: Kalundborg (DK2) og Skive (DK1) ----------
SOL_ORDER.update({
 "kalundborg": ["produktion", "tage", "lokalt", "boliger", "faq", "guides"],
 "skive": ["lokalt", "tage", "faq", "produktion", "boliger", "guides"],
})
VP_ORDER.update({
 "kalundborg": ["opvarmning", "lokalt", "pris", "lokale-byer", "faq", "guides"],
 "skive": ["lokale-byer", "opvarmning", "faq", "lokalt", "pris", "guides"],
})
FV_ORDER.update({
 "kalundborg": ["status", "priser", "andel", "billigst", "faq", "varmekilder"],
 "skive": ["priser", "andel", "status", "billigst", "varmekilder", "faq"],
})
SOL_PROD.update({
 "kalundborg": ("Blandt de solrigeste byer på sitet: produktion i Kalundborg",
   lambda: f"PVGIS beregner ca. <strong>{tal(PV['kalundborg']['syd'])} kWh pr. kWp om året</strong> for et sydvendt tag med 35° hældning i Kalundborg – {rk(_PVY, 'kalundborg', 'højeste')} af de {nw()} byer på dette site. Et 6 kWp-anlæg giver ca. {tal(PV['kalundborg']['syd']*6)} kWh om året, og ved den bedste hældning på {PV['kalundborg']['opt_angle']}° ca. {tal(PV['kalundborg']['opt']*6)} kWh. Maj giver ca. {tal(PV['kalundborg']['months'][4]*6)} kWh og juni ca. {tal(PV['kalundborg']['months'][5]*6)} kWh, december kun ca. {tal(PV['kalundborg']['months'][11]*6)} kWh."),
 "skive": ("Hvor meget giver solceller i Skive?",
   lambda: f"For et sydvendt tag med 35° hældning i Skive beregner PVGIS ca. {tal(PV['skive']['syd'])} kWh pr. kWp om året. Et 6 kWp-anlæg giver dermed ca. {tal(PV['skive']['syd']*6)} kWh om året. Skive ligger i den nordlige del af landet, og PVGIS giver {rk(_PVY, 'skive', 'laveste', rev=True)} produktion af de {nw()}. Mod vest falder det til ca. {tal(PV['skive']['vest'])} og mod øst til ca. {tal(PV['skive']['oest'])} kWh pr. kWp, så sydvendte tagflader betaler sig bedst."),
})
SOL_PROD_SRC_NEW.update({"kalundborg": ["pv_kalundborg", "pvo_kalundborg", "pvv_kalundborg"], "skive": ["pv_skive", "pvo_skive", "pvv_skive"]})
SOL_ROOF.update({
 "kalundborg": ("Mange fibercement-tage i Kalundborg",
   lambda: f"{rp('kalundborg','06')} af parcel- og rækkehusene i Kalundborg Kommune har tag af <strong>fibercement</strong> – {rk(_rt('06'), 'kalundborg', 'højeste')} andel af de {nw()} byer og mod {rp('dk','06')} på landsplan. {rp('kalundborg','10')} har <strong>tegl</strong> og {rp('kalundborg','08')} <strong>cementsten</strong>. Bølgeplader fra før 1984 kan indeholde asbest, så få tagets tilstand vurderet, før der monteres solceller.",
   ["dst_bygb50", "bolius_asb"]),
 "skive": ("Hvert andet hus har fibercement-tag i Skive",
   lambda: f"{rp('skive','06')} af parcel- og rækkehusene i Skive Kommune har tag af <strong>fibercement</strong> – {rk(_rt('06'), 'skive', 'højeste')} andel af de {nw()} byer og mod {rp('dk','06')} på landsplan. Kun {rp('skive','10')} har <strong>tegl</strong> og {rp('skive','08')} <strong>cementsten</strong>. Skive Kommune beder dig undersøge, om tagkonstruktionen kan klare den øgede belastning, og bølgeplader fra før 1984 kan indeholde asbest.",
   ["dst_bygb50", "ski_sol", "bolius_asb"]),
})
SOL_HOMES.update({
 "kalundborg": lambda: f"Kalundborg Kommune har {tal(STOCK['kalundborg']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['kalundborg']['B']['før 1960'],STOCK['kalundborg']['tot'])} er bygget før 1960, mod {pct(STOCK['dk']['B']['før 1960'],STOCK['dk']['tot'])} på landsplan. {pct(STOCK['kalundborg']['ejer'],STOCK['kalundborg']['tot'])} bebos af ejeren. Kalundborg by har {tal(town('kalundborg','Kalundborg'))} indbyggere, Høng {tal(town('kalundborg','Høng'))}, Gørlev {tal(town('kalundborg','Gørlev'))}, Svebølle {tal(town('kalundborg','Svebølle'))} og Ubby {tal(town('kalundborg','Ubby'))}. Siden gælder hele kommunen.",
 "skive": lambda: f"Skive Kommune har {tal(STOCK['skive']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['skive']['ejer'],STOCK['skive']['tot'])} bebos af ejeren, mod {pct(STOCK['dk']['ejer'],STOCK['dk']['tot'])} på landsplan. Kun {pct(STOCK['skive']['B']['2000+'],STOCK['skive']['tot'])} er bygget i 2000 eller senere, mod {pct(STOCK['dk']['B']['2000+'],STOCK['dk']['tot'])} i hele landet. Skive by har {tal(town('skive','Skive'))} indbyggere, Højslev Stationsby {tal(town('skive','Højslev Stationsby'))}, Glyngøre {tal(town('skive','Glyngøre'))}, Roslev {tal(town('skive','Roslev'))} og Balling {tal(town('skive','Balling'))}. Siden gælder hele kommunen.",
})
SOL_HOMES_SRC_NEW.update({"kalundborg": [], "skive": []})
SOL_HOMES_H.update({"kalundborg": "Huse fra Kalundborg til Høng, Gørlev og Svebølle", "skive": "Huse i Skive, Højslev, Glyngøre og Roslev"})
SOL_XFAQ.update({
 "kalundborg": [("Hvad gør jeg, hvis lokalplanen ikke tillader solceller i Kalundborg?", lambda: "Du kan søge Kalundborg Kommune om dispensation, men kommunen kan kun give dispensation til mindre væsentlige lempelser, der ikke strider mod lokalplanens hovedprincipper. Ellers kræver det en ny lokalplan.", ["kal_lp"])],
 "skive": [("Skal jeg bruge refleksfri solpaneler i Skive?", lambda: "Det er ikke et krav, men Skive Kommune anbefaler altid refleksbehandlede paneler, så genskin ikke generer naboerne.", ["ski_sol"])],
})
VP_HEAT.update({
 "kalundborg": ("Mange huse med elvarme i Kalundborg",
   lambda: f"{tal(HEAT['kalundborg']['ELV'])} af de {tal(hs('kalundborg'))} beboede parcel- og rækkehuse i Kalundborg Kommune ({hp('kalundborg','ELV',1)}) har elvarme – {rk(_hf('ELV'), 'kalundborg', 'højeste')} andel af de {nw()} byer og mod {hp('dk','ELV',1)} på landsplan. {tal(HEAT['kalundborg']['CO'])} har oliefyr og kun {tal(HEAT['kalundborg']['CN'])} naturgas. {tal(HEAT['kalundborg']['VP'])} har allerede varmepumpe ({hp('kalundborg','VP',1)}), og {hp('kalundborg','FJ')} har fjernvarme."),
 "skive": ("Hvert femte hus har naturgas i Skive",
   lambda: f"{tal(HEAT['skive']['CN'])} af de {tal(hs('skive'))} beboede parcel- og rækkehuse i Skive Kommune ({hp('skive','CN',1)}) har naturgas, og {tal(HEAT['skive']['CO'])} ({hp('skive','CO',1)}) har oliefyr – {rk(_hf('CO'), 'skive', 'højeste')} olieandel af de {nw()} byer og mod {hp('dk','CO',1)} på landsplan. {tal(HEAT['skive']['VP'])} har allerede varmepumpe ({hp('skive','VP',1)}), og {hp('skive','FJ')} har fjernvarme."),
})
VP_HEAT_SRC_NEW.update({"kalundborg": ["kal_tv"], "skive": ["ski_sf"]})
VP_TOWNS.update({
 "kalundborg": [("Kalundborg", "Kalundborg Forsyning, varme fra Asnæsværket", ["kal_ff", "ft_pris"]),
                ("Høng / Svebølle / Ubby-Jerslev", "Egne værker: Høng, Svebølle-Viskinge og Hvidebæk", ["ft_pris"]),
                ("Gørlev / Kirke Helsinge", "Fjernvarmeprojekt indstillet (for lav tilslutning)", ["kal_tv"]),
                ("Sæby / Reerslev", "For lille volumen til central varme", ["kal_tv"])],
 "skive": [("Skive", "Skive Fjernvarme udvider frem mod 2028", ["ski_sf", "ft_pris"]),
           ("Roslev / Glyngøre / Durup / Højslev", "Egne værker, Roslev og Glyngøre under landsgennemsnittet", ["ski_kol", "ft_pris"]),
           ("Oddense / Jebjerg / Breum / Hem", "Naturgasbyer; overskudsvarme fra GreenLab undersøges", ["ski_gl"]),
           ("Fur / Ramsing-Lem-Lihme", "Egne værker, blandt de dyreste i landet", ["ft_pris"])],
})
VP_TOWNS_NOTE.update({
 "kalundborg": "Har du gasfyr i Gørlev, Kirke Helsinge, Sæby eller Reerslev, er fjernvarme ikke på vej, og en luft til vand-varmepumpe er det typiske valg. Har du elvarme med paneler, skal der først etableres radiatorer eller gulvvarme – ellers er en luft til luft-varmepumpe det billigere valg.",
 "skive": "Bor du i et af Skive Fjernvarmes udvidelsesområder, så tjek din adresse først. Kommunen anbefaler at lease en varmepumpe i områder, hvor der på sigt kommer fjernvarme. I landsbyer langt fra et net kan et termonet eller en luft til vand-varmepumpe være løsningen.",
})
VP_XFAQ.update({
 "kalundborg": [("Hvor mange huse i Kalundborg Kommune har elvarme?", lambda: f"{tal(HEAT['kalundborg']['ELV'])} af de {tal(hs('kalundborg'))} beboede parcel- og rækkehuse ({hp('kalundborg','ELV',1)}) ifølge Danmarks Statistik, 2026. {tal(HEAT['kalundborg']['CO'])} har oliefyr, og {tal(HEAT['kalundborg']['VP'])} har allerede varmepumpe.", ["dst_bol102"])],
 "skive": [("Hvor mange huse i Skive Kommune har naturgas?", lambda: f"{tal(HEAT['skive']['CN'])} af de {tal(hs('skive'))} beboede parcel- og rækkehuse ({hp('skive','CN',1)}) ifølge Danmarks Statistik, 2026. {tal(HEAT['skive']['CO'])} har oliefyr, og {tal(HEAT['skive']['VP'])} har allerede varmepumpe.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "kalundborg": [("Kalundborg Forsynings fjernvarme kommer fra <strong>Asnæsværket</strong>, hvor varmen laves sammen med el og damp, så brændslet – flis – udnyttes bedst muligt.", ["kal_ff"]),
                ("En <strong>akkumuleringstank på over 60 meter</strong> ved Asnæsværket rummer varmt fjernvarmevand til en uges forbrug om sommeren.", ["kal_ff"])],
 "skive": [("GreenLab Skive forventer at kunne levere store mængder <strong>overskudsvarme fra brintproduktion</strong>, som kan bruges til at konvertere naturgasbyer i Skive og Morsø Kommune.", ["ski_gl"]),
           ("Overskudsvarmen kan ikke dække de koldeste perioder alene, så et nærliggende værk eller lokale enheder som varmepumper eller elkedler skal også producere varme.", ["ski_gl"])],
})
FV_SHARE.update({
 "kalundborg": lambda: f"{hp('kalundborg','FJ',1)} af de beboede parcel- og rækkehuse i Kalundborg Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('kalundborg','ELV',1)} har elvarme og {hp('kalundborg','VP',1)} varmepumpe.",
 "skive": lambda: f"{hp('skive','FJ',1)} af de beboede parcel- og rækkehuse i Skive Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('skive','CN',1)} har naturgas og {hp('skive','CO',1)} oliefyr.",
})
FV_SOURCES_H.update({"kalundborg": "Flis på Asnæsværket og en 60 meter høj varmetank", "skive": "Overskudsvarme fra GreenLab og lokale værker"})
_reg_age_old16 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "kalundborg":
        return (f"{tal(B['før 1960'])} af de beboede huse i Kalundborg Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Ældre kvarterer er ofte omfattet af lokalplaner eller byplanvedtægter med krav til, hvordan husene skal se ud – søg din adresse på kommunens kort, før du bestiller.", ["kal_lp"])
    if c == "skive":
        return (f"{tal(B['før 1960'])} af de beboede huse i Skive Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Lokalplaner, byplanvedtægter og deklarationer kan stille krav til farve, materiale og blankhed på taget, og strider anlægget mod dem, skal du søge dispensation, før du går i gang.", ["ski_sol"])
    return _reg_age_old16(c, kommune)


# ---------- daglig by-rutine 13. nov. 2026: Gladsaxe og Kongens Lyngby (hovedstadsområdet, DK2) ----------
VP_XFAQ["silkeborg"] = VP_XFAQ["silkeborg"] + [("Hvad koster en varmepumpe i Silkeborg?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering for en luft til vand-varmepumpe, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Silkeborg-pris. Ligger huset i Silkeborg Syd eller et andet område med planlagt fjernvarme, så tjek tidsplanen hos Silkeborg Forsyning, før du køber.", ["se_vp", "es_vp", "es_l2v", "sil_syd"])]
_GLA_T = "Gladsaxe (kommunens del af hovedstadsområdet)"; _LYN_T = "Lyngby-Taarbæk (kommunens del af hovedstadsområdet)"
_RK = lambda c: STOCK[c]["raekke"] / STOCK[c]["tot"]
SOL_ORDER.update({"gladsaxe": ["boliger", "lokalt", "tage", "produktion", "faq", "guides"],
                  "kongens-lyngby": ["tage", "lokalt", "faq", "boliger", "produktion", "guides"]})
VP_ORDER.update({"gladsaxe": ["lokalt", "opvarmning", "faq", "pris", "lokale-byer", "guides"],
                 "kongens-lyngby": ["opvarmning", "lokale-byer", "lokalt", "faq", "pris", "guides"]})
FV_ORDER.update({"gladsaxe": ["status", "andel", "priser", "faq", "billigst", "varmekilder"],
                 "kongens-lyngby": ["andel", "status", "varmekilder", "priser", "billigst", "faq"]})
SOL_PROD.update({
 "gladsaxe": ("Solceller i Gladsaxe: produktion pr. måned",
   lambda: f"PVGIS beregner ca. {tal(PV['gladsaxe']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Gladsaxe. Den bedste hældning er {PV['gladsaxe']['opt_angle']}°, hvor det giver ca. {tal(PV['gladsaxe']['opt'])} kWh. Et 6 kWp-anlæg på et sydvendt tag giver ca. {tal(PV['gladsaxe']['syd']*6)} kWh om året – ca. {tal(PV['gladsaxe']['months'][4]*6)} kWh i maj, men kun {tal(PV['gladsaxe']['months'][11]*6)} kWh i december. På et øst-vest-tag, som mange rækkehuse har, giver hver side ca. {tal(PV['gladsaxe']['oest'])}-{tal(PV['gladsaxe']['vest'])} kWh pr. kWp."),
 "kongens-lyngby": ("Hvor meget giver solceller i Kongens Lyngby?",
   lambda: f"For et sydvendt tag med 35° hældning i Kongens Lyngby beregner PVGIS ca. {tal(PV['kongens-lyngby']['syd'])} kWh pr. kWp om året, så et 6 kWp-anlæg giver ca. {tal(PV['kongens-lyngby']['syd']*6)} kWh. Mod øst falder det til ca. {tal(PV['kongens-lyngby']['oest'])} og mod vest til ca. {tal(PV['kongens-lyngby']['vest'])} kWh pr. kWp. Juni giver ca. {tal(PV['kongens-lyngby']['months'][5]*6)} kWh fra et 6 kWp-anlæg og januar ca. {tal(PV['kongens-lyngby']['months'][0]*6)} kWh."),
})
SOL_PROD_SRC_NEW.update({"gladsaxe": ["pv_gladsaxe", "pvo_gladsaxe", "pvv_gladsaxe"], "kongens-lyngby": ["pv_kongens-lyngby", "pvo_kongens-lyngby", "pvv_kongens-lyngby"]})
SOL_ROOF.update({
 "gladsaxe": ("Tegl og fibercement på Gladsaxes tage",
   lambda: f"{rp('gladsaxe','10')} af parcel- og rækkehusene i Gladsaxe Kommune har <strong>tegltag</strong> – {rk(_rt('10'), 'gladsaxe', 'højeste')} andel af de {nw()} byer og mod {rp('dk','10')} på landsplan. {rp('gladsaxe','06')} har <strong>fibercement</strong>, og {pct(_flat('gladsaxe'), ROOF['gladsaxe']['tot'])} har fladt tag eller tagpap. På et fladt tag monteres panelerne på et stativ, og bølgeplader fra før 1984 kan indeholde asbest.",
   ["dst_bygb50", "bolius_asb", "bolius_mont"]),
 "kongens-lyngby": ("Over halvdelen tegltage: tagene i Kongens Lyngby",
   lambda: f"{rp('kongens-lyngby','10')} af parcel- og rækkehusene i Lyngby-Taarbæk Kommune har <strong>tegltag</strong> – {rk(_rt('10'), 'kongens-lyngby', 'højeste')} andel af de {nw()} byer på dette site og mod {rp('dk','10')} på landsplan. {pct(_flat('kongens-lyngby'), ROOF['kongens-lyngby']['tot'])} har fladt tag eller tagpap, og kun {rp('kongens-lyngby','06')} har fibercement. Kommuneplanen kræver, at tagmateriale højst har glansværdi 15.",
   ["dst_bygb50", "lyn_kp", "bolius_mont"]),
})
SOL_HOMES.update({
 "gladsaxe": lambda: f"Gladsaxe Kommune har {tal(STOCK['gladsaxe']['tot'])} beboede parcel- og rækkehuse, og {tal(STOCK['gladsaxe']['raekke'])} af dem ({pct(STOCK['gladsaxe']['raekke'],STOCK['gladsaxe']['tot'])}) er række-, kæde- eller dobbelthuse – {rk(_RK, 'gladsaxe', 'højeste')} andel af de {nw()} byer og mod {pct(STOCK['dk']['raekke'],STOCK['dk']['tot'])} på landsplan. Netop her skal du kontakte Byggesag, før du sætter solceller op. {pct(STOCK['gladsaxe']['B']['før 1960'],STOCK['gladsaxe']['tot'])} af husene er bygget før 1960. Gladsaxe-delen af hovedstadsområdet har {tal(town('gladsaxe', _GLA_T))} indbyggere, og siden gælder hele kommunen, også Søborg, Buddinge, Mørkhøj og Bagsværd.",
 "kongens-lyngby": lambda: f"Lyngby-Taarbæk Kommune har {tal(STOCK['kongens-lyngby']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['kongens-lyngby']['ejer'],STOCK['kongens-lyngby']['tot'])} bebos af ejeren – {rk(_EJ, 'kongens-lyngby', 'højeste')} andel af de {nw()} byer. {pct(STOCK['kongens-lyngby']['B']['før 1960'],STOCK['kongens-lyngby']['tot'])} er bygget før 1960, mod {pct(STOCK['dk']['B']['før 1960'],STOCK['dk']['tot'])} på landsplan, og en del af dem har høj bevaringsværdi. Kommunens del af hovedstadsområdet har {tal(town('kongens-lyngby', _LYN_T))} indbyggere, og siden gælder hele kommunen, også Virum, Sorgenfri, Lundtofte og Taarbæk.",
})
SOL_HOMES_SRC_NEW.update({"gladsaxe": ["gla_byg"], "kongens-lyngby": ["lyn_kp"]})
SOL_HOMES_H.update({"gladsaxe": "Rækkehuse og villaer i Gladsaxe Kommune", "kongens-lyngby": "Ældre ejerboliger i Lyngby-Taarbæk"})
SOL_XFAQ.update({
 "gladsaxe": [("Hvor mange huse i Gladsaxe er rækkehuse?", lambda: f"{tal(STOCK['gladsaxe']['raekke'])} af de {tal(STOCK['gladsaxe']['tot'])} beboede parcel- og rækkehuse i Gladsaxe Kommune er række-, kæde- eller dobbelthuse ifølge Danmarks Statistik, 2026. Ved dobbelt- og rækkehuse skal du kontakte Byggesag, før du sætter solceller op.", ["dst_bol101", "gla_byg"])],
 "kongens-lyngby": [("Kan jeg få en gratis snak med kommunen om solceller i Lyngby?", lambda: "Ja. Lyngby-Taarbæk Kommune tilbyder en forhåndsdialog på 30 minutter, som er gratis. Den kan bookes, når kommunen har kapacitet, og byggesagsvagten kan også kontaktes alle hverdage på 45 97 38 87.", ["lyn_byg"])],
})
VP_HEAT.update({
 "gladsaxe": ("Næsten hvert andet hus har naturgas i Gladsaxe",
   lambda: f"{tal(HEAT['gladsaxe']['CN'])} af de {tal(hs('gladsaxe'))} beboede parcel- og rækkehuse i Gladsaxe Kommune ({hp('gladsaxe','CN',1)}) har naturgas, mod {hp('dk','CN',1)} på landsplan, og {tal(HEAT['gladsaxe']['FJ'])} ({hp('gladsaxe','FJ',1)}) har fjernvarme. Kun {tal(HEAT['gladsaxe']['VP'])} ({hp('gladsaxe','VP',1)}) har varmepumpe. Kommunen skriver, at fjernvarmen i dag dækker ca. 60 % af varmebehovet og skal op på næsten 100 % i 2030."),
 "kongens-lyngby": ("To ud af tre huse fyrer med gas: varmen i Kongens Lyngby",
   lambda: f"{tal(HEAT['kongens-lyngby']['CN'])} af de {tal(hs('kongens-lyngby'))} beboede parcel- og rækkehuse i Lyngby-Taarbæk Kommune ({hp('kongens-lyngby','CN',1)}) har naturgas – {rk(_hf('CN'), 'kongens-lyngby', 'højeste')} andel af de {nw()} byer og mod {hp('dk','CN',1)} på landsplan. Kun {hp('kongens-lyngby','FJ',1)} har fjernvarme, og {tal(HEAT['kongens-lyngby']['VP'])} ({hp('kongens-lyngby','VP',1)}) har allerede varmepumpe."),
})
VP_HEAT_SRC_NEW.update({"gladsaxe": ["gla_fv"], "kongens-lyngby": []})
VP_TOWNS.update({
 "gladsaxe": [("Syd i kommunen", "Gentofte Gladsaxe Fjernvarme, ca. 5.000 bygninger", ["gla_ggf", "ft_pris"]),
              ("Nord for Motorring 3 / vest for Stengårds Allé", "Vestforbrænding, ca. 4.000 bygninger", ["gla_fv", "gla_ggf", "ft_pris"]),
              ("Høje Gladsaxe", "Fællesdriften af Høje Gladsaxe", ["ft_pris"]),
              ("Nybrovej (spredte bygninger)", "Endnu ikke omfattet af projektforslag", ["gla_ggf"])],
 "kongens-lyngby": [("Virum / Sorgenfri (C1)", "Vestforbrænding, alle tilbudt senest 2025", ["lyn_fvng"]),
                    ("Lyngby / Lundtofte / Jægersborg", "Vestforbrænding etape 2, graveopstart 2026", ["lyn_info", "lyn_pdf"]),
                    ("Åbrinken", "Norfors", ["lyn_fvng", "ft_pris"]),
                    ("Spring Forbi / Raadvad / Frederiksdal", "Ingen fjernvarme – varmepumpe eller termonet", ["lyn_fvng"])],
})
VP_TOWNS_NOTE.update({
 "gladsaxe": "Fjernvarmen er planlagt til stort set hele kommunen, så for de fleste gasfyr handler valget om timing. Går fyret i stykker, før fjernvarmen kommer, nævner kommunen en midlertidig varmepumpe som en mulighed. Er huset ikke omfattet af et projektforslag, er en luft til vand-varmepumpe det typiske valg.",
 "kongens-lyngby": "Har du gasfyr i Spring Forbi, Raadvad, Bakken, Frederiksdal, Ny Frederiksdal eller det østlige Virum ved Mølleåen, kommer der ikke fjernvarme, og kommunen peger på varmepumpe eller termonet. Vælger du jordvarme, kræver anlægget altid tilladelse.",
})
VP_XFAQ.update({
 "gladsaxe": [("Hvor mange huse i Gladsaxe Kommune har naturgas?", lambda: f"{tal(HEAT['gladsaxe']['CN'])} af de {tal(hs('gladsaxe'))} beboede parcel- og rækkehuse ({hp('gladsaxe','CN',1)}) ifølge Danmarks Statistik, 2026. {tal(HEAT['gladsaxe']['FJ'])} har fjernvarme, og {tal(HEAT['gladsaxe']['VP'])} har allerede varmepumpe.", ["dst_bol102"])],
 "kongens-lyngby": [("Hvor mange huse i Lyngby-Taarbæk har naturgas?", lambda: f"{tal(HEAT['kongens-lyngby']['CN'])} af de {tal(hs('kongens-lyngby'))} beboede parcel- og rækkehuse ({hp('kongens-lyngby','CN',1)}) ifølge Danmarks Statistik, 2026. {tal(HEAT['kongens-lyngby']['FJ'])} har fjernvarme, og {tal(HEAT['kongens-lyngby']['VP'])} har allerede varmepumpe.", ["dst_bol102"]),
                    ("Hvad koster en luft til vand-varmepumpe i Kongens Lyngby?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Lyngby-pris. Ligger din adresse i et af Vestforbrændings udrulningsområder, så sammenlign med fjernvarmetilslutningen, der koster 15.000 kr. i kampagneperioden.", ["se_vp", "es_vp", "lyn_pdf"])],
})
FV_SOURCES.update({
 "gladsaxe": [("Omtrent <strong>80 %</strong> af fjernvarmens energi i Gladsaxe Kommune kommer fra halm, flis, affald og samproduktion med el, og andelen stiger år for år.", ["gla_fv"]),
              ("Vestforbrændings fjernvarme nord for Motorring 3 stammer primært fra <strong>affaldsforbrænding</strong>.", ["gla_fv"])],
 "kongens-lyngby": [("Der arbejdes på et <strong>geotermianlæg</strong>, som skal forsyne 10.000 kunder i Virum-området, og i etape 2 ses der på overskudsvarme fra Mølleåværket.", ["lyn_fvng"]),
                    ("Vestforbrænding vil gøre fjernvarmen klimaneutral i 2030, bl.a. med CO2-fangst på affaldsforbrændingsanlægget i Glostrup.", ["lyn_fvng"])],
})
FV_SHARE.update({
 "gladsaxe": lambda: f"{hp('gladsaxe','FJ',1)} af de beboede parcel- og rækkehuse i Gladsaxe Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('gladsaxe','CN',1)} har naturgas, så udbygningen frem mod 2029 rammer mange huse.",
 "kongens-lyngby": lambda: f"{hp('kongens-lyngby','FJ',1)} af de beboede parcel- og rækkehuse i Lyngby-Taarbæk Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('kongens-lyngby','CN',1)} har naturgas.",
})
FV_SOURCES_H.update({"gladsaxe": "Halm, flis, affald og samproduktion", "kongens-lyngby": "Geotermi i Virum og affaldsvarme"})
_reg_age_old17 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "gladsaxe":
        return (f"{tal(B['før 1960'])} af de beboede huse i Gladsaxe Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Slå husets bevaringsværdi op hos Slots- og Kulturstyrelsen: ved værdi 1-4 skal du kontakte Byggesag, før du går i gang.", ["gla_byg"])
    if c == "kongens-lyngby":
        return (f"{tal(B['før 1960'])} af de beboede huse i Lyngby-Taarbæk Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Ejendomme med høj bevaringsværdi (SAVE 1-3) er udpeget som bevaringsværdige i kommuneplanen, og kommunen vil gerne se projektet, før du går i gang.", ["lyn_kp", "lyn_byg"])
    return _reg_age_old17(c, kommune)

# ---------- daglig by-rutine 16. nov. 2026: Holstebro (DK1) og Fredensborg (DK2) ----------
_FRE_K = "Hørsholm-byområdet (delen i Fredensborg Kommune, Kokkedal)"
SOL_ORDER.update({"holstebro": ["lokalt", "produktion", "boliger", "faq", "tage", "guides"],
                  "fredensborg": ["boliger", "tage", "lokalt", "produktion", "faq", "guides"]})
VP_ORDER.update({"holstebro": ["opvarmning", "lokalt", "lokale-byer", "pris", "faq", "guides"],
                 "fredensborg": ["lokalt", "lokale-byer", "opvarmning", "faq", "pris", "guides"]})
FV_ORDER.update({"holstebro": ["priser", "andel", "status", "varmekilder", "faq", "billigst"],
                 "fredensborg": ["status", "priser", "billigst", "andel", "varmekilder", "faq"]})
SOL_PROD.update({
 "holstebro": ("Hvad giver solceller i Holstebro?",
   lambda: f"PVGIS beregner ca. {tal(PV['holstebro']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Holstebro – {rk(lambda x: PV[x]['syd'], 'holstebro', 'laveste', rev=True)} værdi af de {nw()} byer. Et 6 kWp-anlæg giver dermed ca. {tal(PV['holstebro']['syd']*6)} kWh om året, heraf ca. {tal(PV['holstebro']['months'][5]*6)} kWh i juni og kun {tal(PV['holstebro']['months'][11]*6)} kWh i december. Vender taget mod vest, giver det ca. {tal(PV['holstebro']['vest'])} kWh pr. kWp, mod øst ca. {tal(PV['holstebro']['oest'])}."),
 "fredensborg": ("Solproduktion i Fredensborg Kommune",
   lambda: f"I Fredensborg giver et sydvendt tag med 35° hældning ca. {tal(PV['fredensborg']['syd'])} kWh pr. kWp om året ifølge PVGIS, og ved den bedste hældning på {PV['fredensborg']['opt_angle']}° ca. {tal(PV['fredensborg']['opt'])} kWh. Et 6 kWp-anlæg giver ca. {tal(PV['fredensborg']['syd']*6)} kWh om året. Mange rækkehuse har tagflader mod øst og vest; her giver hver kWp ca. {tal(PV['fredensborg']['oest'])}-{tal(PV['fredensborg']['vest'])} kWh, og kommunen nævner selv, at øst-vest-tage passer godt til forbruget morgen og aften."),
})
SOL_PROD_SRC_NEW.update({"holstebro": ["pv_holstebro", "pvo_holstebro", "pvv_holstebro"], "fredensborg": ["pv_fredensborg", "pvo_fredensborg", "pvv_fredensborg", "fre_sol"]})
SOL_ROOF.update({
 "holstebro": ("Fibercement og cementsten dominerer tagene i Holstebro",
   lambda: f"{rp('holstebro','06')} af parcel- og rækkehusene i Holstebro Kommune har <strong>fibercement</strong> og {rp('holstebro','08')} <strong>cementsten</strong>, mens kun {rp('holstebro','10')} har tegltag – {rk(_rt('10'), 'holstebro', 'laveste', rev=True)} andel af de {nw()} byer og mod {rp('dk','10')} på landsplan. Bølgeplader fra før 1984 kan indeholde asbest, så få taget vurderet, før der monteres solceller.",
   ["dst_bygb50", "bolius_asb", "bolius_mont"]),
 "fredensborg": ("Tegl, tagpap og flade tage i Fredensborg",
   lambda: f"{rp('fredensborg','10')} af parcel- og rækkehusene i Fredensborg Kommune har <strong>tegltag</strong>, og {pct(_flat('fredensborg'), ROOF['fredensborg']['tot'])} har fladt tag eller tagpap. Kun {rp('fredensborg','06')} har fibercement – {rk(_rt('06'), 'fredensborg', 'laveste', rev=True)} andel af de {nw()} byer og mod {rp('dk','06')} på landsplan. På flade tage monteres panelerne på stativ, og ved dispensation anbefaler kommunen matte paneler, der følger tagfladen.",
   ["dst_bygb50", "fre_sol", "bolius_mont"]),
})
SOL_HOMES.update({
 "holstebro": lambda: f"Holstebro Kommune har {tal(STOCK['holstebro']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['holstebro']['B']['2000+'],STOCK['holstebro']['tot'])} af dem er bygget i 2000 eller senere – {rk(_sb('2000+'), 'holstebro', 'højeste')} andel af de {nw()} byer og mod {pct(STOCK['dk']['B']['2000+'],STOCK['dk']['tot'])} på landsplan. {pct(STOCK['holstebro']['ejer'],STOCK['holstebro']['tot'])} bebos af ejeren. Holstebro by har {tal(town('holstebro','Holstebro'))} indbyggere, Vinderup {tal(town('holstebro','Vinderup'))} og Ulfborg {tal(town('holstebro','Ulfborg'))}.",
 "fredensborg": lambda: f"Fredensborg Kommune har {tal(STOCK['fredensborg']['tot'])} beboede parcel- og rækkehuse, og {tal(STOCK['fredensborg']['raekke'])} af dem ({pct(STOCK['fredensborg']['raekke'],STOCK['fredensborg']['tot'])}) er række-, kæde- eller dobbelthuse – {rk(_RK, 'fredensborg', 'højeste')} andel af de {nw()} byer og mod {pct(STOCK['dk']['raekke'],STOCK['dk']['tot'])} på landsplan. {pct(STOCK['fredensborg']['B']['1960-1979'],STOCK['fredensborg']['tot'])} er bygget 1960-1979. De største byområder er Kokkedal-delen af Hørsholm-byområdet ({tal(town('fredensborg', _FRE_K))} indbyggere), Humlebæk ({tal(town('fredensborg','Humlebæk'))}), Fredensborg ({tal(town('fredensborg','Fredensborg'))}) og Nivå ({tal(town('fredensborg','Nivå'))}).",
})
SOL_HOMES_SRC_NEW.update({"holstebro": ["dst_by3"], "fredensborg": ["dst_by3"]})
SOL_HOMES_H.update({"holstebro": "Mange nyere huse i Holstebro Kommune", "fredensborg": "Rækkehusene præger boligerne i Fredensborg Kommune"})
SOL_XFAQ.update({
 "holstebro": [("Hvor meget strøm giver et 6 kWp-anlæg i Holstebro?", lambda: f"Ca. {tal(PV['holstebro']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS 5.3. Vender taget mod vest, er det ca. {tal(PV['holstebro']['vest']*6)} kWh, og mod øst ca. {tal(PV['holstebro']['oest']*6)} kWh.", ["pv_holstebro", "pvo_holstebro", "pvv_holstebro"])],
 "fredensborg": [("Gælder der særlige regler for solceller på rækkehuse i Fredensborg?", lambda: "Tjek lokalplan, byplanvedtægt og tinglyste deklarationer for din bebyggelse: indeholder de bestemmelser om tagmaterialer eller anlæg til vedvarende energi, kan det kræve dispensation. Kommunen går gerne i dialog med grundejerforeninger i områder, hvor der opleves barrierer for solceller.", ["fre_sol"])],
})
VP_HEAT.update({
 "holstebro": ("Fjernvarme i fire ud af fem huse i Holstebro",
   lambda: f"{tal(HEAT['holstebro']['FJ'])} af de {tal(hs('holstebro'))} beboede parcel- og rækkehuse i Holstebro Kommune ({hp('holstebro','FJ',1)}) har fjernvarme – {rk(_hf('FJ'), 'holstebro', 'højeste')} andel af de {nw()} byer. Kun {tal(HEAT['holstebro']['CN'])} ({hp('holstebro','CN',1)}) har naturgas, mens {tal(HEAT['holstebro']['CO'])} ({hp('holstebro','CO',1)}) stadig har oliefyr og {tal(HEAT['holstebro']['VP'])} ({hp('holstebro','VP',1)}) varmepumpe, mod {hp('dk','VP',1)} på landsplan."),
 "fredensborg": ("Gas og fjernvarme næsten lige store i Fredensborg",
   lambda: f"{tal(HEAT['fredensborg']['CN'])} af de {tal(hs('fredensborg'))} beboede parcel- og rækkehuse i Fredensborg Kommune ({hp('fredensborg','CN',1)}) har naturgas og {tal(HEAT['fredensborg']['FJ'])} ({hp('fredensborg','FJ',1)}) fjernvarme. {tal(HEAT['fredensborg']['VP'])} ({hp('fredensborg','VP',1)}) har allerede varmepumpe, og {tal(HEAT['fredensborg']['ELV'])} ({hp('fredensborg','ELV',1)}) har elvarme – {rk(_hf('ELV'), 'fredensborg', 'højeste')} andel af de {nw()} byer."),
})
VP_HEAT_SRC_NEW.update({"holstebro": ["hol_varme"], "fredensborg": ["fre_fv"]})
VP_TOWNS.update({
 "holstebro": [("Holstebro", "Vestforsyning Varme", ["hol_varme", "hol_vfomr", "ft_pris"]),
               ("Vinderup", "Vinderup Varmeværk", ["hol_varme", "ft_pris"]),
               ("Ulfborg", "Ulfborg Fjernvarmeværk", ["hol_varme", "ft_pris"]),
               ("Tvis", "Vestforsyning (vekslerstation i Tvis)", ["hol_vfomr"]),
               ("Vemb", "Vemb Varmeværk", ["hol_varme"]),
               ("Thorsminde", "Thorsminde Varmeværk", ["hol_varme", "ft_pris"]),
               ("Ejsing", "Ejsing Fjernvarme", ["hol_varme", "ft_pris"])],
 "fredensborg": [(_FRE_K, "Norfors; områder godkendt 2024 venter på nye varmeanlæg", ["fre_monrad"]),
                 ("Humlebæk", "Norfors; nye områder fra 2024 forsynes fra Helsingør", ["fre_monrad"]),
                 ("Fredensborg", "Projekterne i byen og Fredensborg Øst annulleret okt. 2026", ["fre_es", "fre_humle"]),
                 ("Nivå", "Norfors; kun Nivå Bymidte udbygges", ["fre_monrad", "fre_nivaa"])],
})
VP_TOWNS_NOTE.update({
 "holstebro": "Holstebro by og de større omegnsbyer har fjernvarme fra Vestforsyning, og fem mindre byer har egne værker. Varmepumpen er derfor især relevant i de mindre landsbyer og i det åbne land, hvor der hverken er fjernvarme eller gas – og for de huse, der stadig har oliefyr.",
 "fredensborg": "I Fredensborg by er der efter byrådets beslutning ingen fjernvarme på vej, og i Nivå udbygges kun bymidten. Her er en luft til vand-varmepumpe det oplagte skifte fra gas. Bor du i rækkehus, så husk kommunens støjgrænse på 35 dB i skel om natten – flere varmepumper tæt på hinanden kan give cikadeeffekt.",
})
VP_XFAQ.update({
 "holstebro": [("Hvor mange huse i Holstebro har oliefyr?", lambda: f"{tal(HEAT['holstebro']['CO'])} af de {tal(hs('holstebro'))} beboede parcel- og rækkehuse i Holstebro Kommune ({hp('holstebro','CO',1)}) ifølge Danmarks Statistik, 2026. Hertil kommer {tal(HEAT['holstebro']['ELV'])} med elvarme. Det er især disse huse uden for fjernvarmenettet, hvor en varmepumpe kan give mening.", ["dst_bol102"]),
               ("Hvad koster en luft til vand-varmepumpe i Holstebro?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Holstebro-pris. Til sammenligning koster et standardhus 14.846 kr. om året i fjernvarme hos Vestforsyning ifølge Forsyningstilsynet.", ["se_vp", "es_vp", "ft_pris"])],
 "fredensborg": [("Hvor mange huse i Fredensborg Kommune har naturgas?", lambda: f"{tal(HEAT['fredensborg']['CN'])} af de {tal(hs('fredensborg'))} beboede parcel- og rækkehuse ({hp('fredensborg','CN',1)}) ifølge Danmarks Statistik, 2026. {tal(HEAT['fredensborg']['FJ'])} har fjernvarme, og {tal(HEAT['fredensborg']['VP'])} har allerede varmepumpe.", ["dst_bol102"]),
                 ("Hvad koster en luft til vand-varmepumpe i Fredensborg?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Fredensborg-pris. Norfors' beregning for Fredensborg By og Fredensborg Øst viste, at fjernvarmen samlet ville blive 10,2 mio. kr. (3,2 %) dyrere end individuelle luft til vand-varmepumper over 20 år.", ["se_vp", "es_vp", "fre_es"])],
})
FV_SOURCES.update({
 "holstebro": [("Varmen kommer primært fra <strong>MEC – BioHeat & Power</strong>, der producerer varme af lokale energikilder som affald, halm og flis.", ["hol_vfomr"]),
               ("Varmen fordeles via fem vekslerstationer i Holstebro og stationer i <strong>Mejrup og Tvis</strong>; varmecentraler dækker vinterbehovet og udfald på kraftvarmeværket.", ["hol_vfomr"])],
 "fredensborg": [("Der kan ikke produceres mere varme på <strong>Usserødværket</strong>, og den nye affaldslov har gjort værkets fremtid uafklaret, så udvidelser er sat midlertidigt på pause.", ["fre_monrad"]),
                 ("Norfors undersøger <strong>geotermi og store varmepumper</strong> og forbereder et større ledningsnet, der kan føre varme rundt i forsyningsområdet.", ["fre_monrad"])],
})
FV_SHARE.update({
 "holstebro": lambda: f"{hp('holstebro','FJ',1)} af de beboede parcel- og rækkehuse i Holstebro Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Kun {hp('holstebro','CN',1)} har naturgas.",
 "fredensborg": lambda: f"{hp('fredensborg','FJ',1)} af de beboede parcel- og rækkehuse i Fredensborg Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('fredensborg','CN',1)} har naturgas.",
})
FV_SOURCES_H.update({"holstebro": "Affald, halm og flis fra Måbjerg", "fredensborg": "Usserødværket på pause og nye varmekilder"})
# Keyword 16/11 2026: 'varmepumpe slagelse' (GSC 1.-7/11)
VP_XFAQ["slagelse"] = VP_XFAQ.get("slagelse", []) + [("Hvad koster en varmepumpe i Slagelse?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering for en luft til vand-varmepumpe, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Slagelse-pris. Bor du i Skælskør, Vemmelev, Forlev eller Sørbymagle, hvor fjernvarmeprojekterne er droppet, er en varmepumpe det typiske alternativ til gas og olie.", ["se_vp", "es_vp"])]
_reg_age_old18 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "holstebro":
        return (f"{tal(B['før 1960'])} af de beboede huse i Holstebro Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Kommunen henviser til kulturarv.dk, hvor du kan se, om huset er fredet eller bevaringsværdigt, og til Plandata.dk for lokalplaner og byplanvedtægter.", ["hol_byg"])
    if c == "fredensborg":
        return (f"Kun {tal(B['før 1960'])} af de beboede huse i Fredensborg Kommune ({pct(B['før 1960'], t)}) er bygget før 1960 – {rk(_sb('før 1960'), 'fredensborg', 'laveste', rev=True)} andel af de {nw()} byer. Bevaringsværdige bygninger kan ses på kommunens kort, og ved SAVE 1-4 gives der som udgangspunkt ikke tilladelse til solceller.", ["fre_sol"])
    return _reg_age_old18(c, kommune)

# ---------- daglig by-rutine 17. nov. 2026: Nakskov (DK2, Lolland Kommune) og Assens (DK1) ----------
SOL_ORDER.update({"nakskov": ["produktion", "lokalt", "tage", "boliger", "faq", "guides"],
                  "assens": ["lokalt", "boliger", "produktion", "tage", "faq", "guides"]})
VP_ORDER.update({"nakskov": ["opvarmning", "faq", "lokalt", "lokale-byer", "pris", "guides"],
                 "assens": ["lokalt", "opvarmning", "pris", "lokale-byer", "faq", "guides"]})
FV_ORDER.update({"nakskov": ["priser", "status", "varmekilder", "billigst", "andel", "faq"],
                 "assens": ["status", "andel", "priser", "faq", "varmekilder", "billigst"]})
SOL_PROD.update({
 "nakskov": ("Næsten mest sol af byerne på sitet",
   lambda: f"PVGIS beregner ca. {tal(PV['nakskov']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Nakskov – {rk(lambda x: PV[x]['syd'], 'nakskov', 'højeste')} værdi af de {nw()} byer. Et 6 kWp-anlæg giver dermed ca. {tal(PV['nakskov']['syd']*6)} kWh om året, heraf ca. {tal(PV['nakskov']['months'][4]*6)} kWh i maj og kun {tal(PV['nakskov']['months'][11]*6)} kWh i december. Mod vest giver hver kWp ca. {tal(PV['nakskov']['vest'])} kWh, mod øst ca. {tal(PV['nakskov']['oest'])}."),
 "assens": ("Hvad giver solceller i Assens?",
   lambda: f"I Assens giver et sydvendt tag med 35° hældning ca. {tal(PV['assens']['syd'])} kWh pr. kWp om året ifølge PVGIS, og ved den bedste hældning på {PV['assens']['opt_angle']}° ca. {tal(PV['assens']['opt'])} kWh. Et 6 kWp-anlæg giver ca. {tal(PV['assens']['syd']*6)} kWh om året – {tal(PV['assens']['months'][5]*6)} kWh i juni og {tal(PV['assens']['months'][0]*6)} kWh i januar. Et øst- eller vestvendt tag giver ca. {tal(PV['assens']['oest'])}-{tal(PV['assens']['vest'])} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"nakskov": ["pv_nakskov", "pvo_nakskov", "pvv_nakskov"], "assens": ["pv_assens", "pvo_assens", "pvv_assens"]})
SOL_ROOF.update({
 "nakskov": ("Fibercement på to ud af fem tage i Lolland Kommune",
   lambda: f"{rp('nakskov','06')} af parcel- og rækkehusene i Lolland Kommune har <strong>fibercement</strong>, {rp('nakskov','10')} tegl og {rp('nakskov','08')} cementsten. Kun {pct(_flat('nakskov'), ROOF['nakskov']['tot'])} har fladt tag eller tagpap – {rk(lambda x: _flat(x) / ROOF[x]['tot'], 'nakskov', 'laveste', rev=True)} andel af de {nw()} byer. Mange huse er gamle, og bølgeplader fra før 1984 kan indeholde asbest, så få taget vurderet – kommunen beder dig også tjekke, om taget kan bære vægten.",
   ["dst_bygb50", "nak_sol", "bolius_asb"]),
 "assens": ("Fibercement og cementsten på tre ud af fem tage i Assens",
   lambda: f"{rp('assens','06')} af parcel- og rækkehusene i Assens Kommune har <strong>fibercement</strong> og {rp('assens','08')} <strong>cementsten</strong>, mens {rp('assens','10')} har tegl. {pct(_flat('assens'), ROOF['assens']['tot'])} har fladt tag eller tagpap; her kræver Assens Kommune, at du søger, fordi panelerne ikke følger en taghældning.",
   ["dst_bygb50", "ass_sol", "bolius_mont"]),
})
SOL_HOMES.update({
 "nakskov": lambda: f"Lolland Kommune har {tal(STOCK['nakskov']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['nakskov']['B']['før 1960'],STOCK['nakskov']['tot'])} er bygget før 1960 – {rk(_sb('før 1960'), 'nakskov', 'højeste')} andel af de {nw()} byer og mod {pct(STOCK['dk']['B']['før 1960'],STOCK['dk']['tot'])} på landsplan. Kun {pct(STOCK['nakskov']['B']['2000+'],STOCK['nakskov']['tot'])} er fra 2000 eller senere. Nakskov har {tal(town('nakskov','Nakskov'))} indbyggere, Maribo {tal(town('nakskov','Maribo'))} og Rødby {tal(town('nakskov','Rødby'))}.",
 "assens": lambda: f"Assens Kommune har {tal(STOCK['assens']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['assens']['ejer'],STOCK['assens']['tot'])} bebos af ejeren. {pct(STOCK['assens']['B']['før 1960'],STOCK['assens']['tot'])} er bygget før 1960 mod {pct(STOCK['dk']['B']['før 1960'],STOCK['dk']['tot'])} på landsplan. Kommunen har ingen stor by: Assens har {tal(town('assens','Assens'))} indbyggere, Glamsbjerg {tal(town('assens','Glamsbjerg'))}, Vissenbjerg {tal(town('assens','Vissenbjerg'))} og Aarup {tal(town('assens','Aarup'))}.",
})
SOL_HOMES_SRC_NEW.update({"nakskov": ["dst_by3"], "assens": ["dst_by3"]})
SOL_HOMES_H.update({"nakskov": "Mange gamle huse: boligerne i Lolland Kommune", "assens": "Mange små byer: boligerne i Assens Kommune"})
SOL_XFAQ.update({
 "nakskov": [("Hvor meget strøm giver et 6 kWp-anlæg i Nakskov?", lambda: f"Ca. {tal(PV['nakskov']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS 5.3. Mod vest er det ca. {tal(PV['nakskov']['vest']*6)} kWh og mod øst ca. {tal(PV['nakskov']['oest']*6)} kWh.", ["pv_nakskov", "pvo_nakskov", "pvv_nakskov"])],
 "assens": [("Hvor meget strøm giver et 6 kWp-anlæg i Assens?", lambda: f"Ca. {tal(PV['assens']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS 5.3. Mod vest er det ca. {tal(PV['assens']['vest']*6)} kWh og mod øst ca. {tal(PV['assens']['oest']*6)} kWh.", ["pv_assens", "pvo_assens", "pvv_assens"])],
})
VP_HEAT.update({
 "nakskov": ("Flest oliefyr på sitet: opvarmningen i Lolland Kommune",
   lambda: f"{tal(HEAT['nakskov']['CO'])} af de {tal(hs('nakskov'))} beboede parcel- og rækkehuse i Lolland Kommune ({hp('nakskov','CO',1)}) har stadig oliefyr – {rk(_hf('CO'), 'nakskov', 'højeste')} andel af de {nw()} byer og mod {hp('dk','CO',1)} på landsplan. {tal(HEAT['nakskov']['ELV'])} ({hp('nakskov','ELV',1)}) har elvarme, {tal(HEAT['nakskov']['FJ'])} ({hp('nakskov','FJ',1)}) fjernvarme og {tal(HEAT['nakskov']['VP'])} ({hp('nakskov','VP',1)}) varmepumpe. Ingen er registreret med naturgas."),
 "assens": ("Fjernvarme i lidt over halvdelen af husene i Assens",
   lambda: f"{tal(HEAT['assens']['FJ'])} af de {tal(hs('assens'))} beboede parcel- og rækkehuse i Assens Kommune ({hp('assens','FJ',1)}) har fjernvarme, {tal(HEAT['assens']['VP'])} ({hp('assens','VP',1)}) varmepumpe og {tal(HEAT['assens']['CN'])} ({hp('assens','CN',1)}) naturgas. {tal(HEAT['assens']['CO'])} ({hp('assens','CO',1)}) har stadig oliefyr, og {tal(HEAT['assens']['CA'])} ({hp('assens','CA',1)}) fyrer med træ, træpiller eller anden biomasse."),
})
VP_HEAT_SRC_NEW.update({"nakskov": ["nak_lf"], "assens": ["ass_vp"]})
VP_TOWNS.update({
 "nakskov": [("Nakskov", "Lolland Varme (ca. 4.500 kunder)", ["nak_lf", "ft_pris"]),
             ("Maribo", "Sydhavsvarme (tidl. Maribo Varmeværk)", ["nak_syd"]),
             ("Rødby", "Rødby Varmeværk", ["ft_pris"]),
             ("Rødbyhavn", "Rødbyhavn Fjernvarme", ["ft_pris"]),
             ("Holeby", "Holeby Fjernvarme", ["ft_pris"]),
             ("Søllested", "Lolland Varme (halm og solfangere)", ["nak_lf"]),
             ("Bandholm, Nørreballe, Stokkemarke", "Lolland Varme Midtlolland (varme fra Sakskøbing via Maribo)", ["nak_lf"])],
 "assens": [("Assens", "Assens Fjernvarme", ["ass_af900", "ft_pris"]),
            ("Aarup", "Assens Fjernvarme (udrulning 2023-2026)", ["ass_af900", "ass_aftid"]),
            ("Glamsbjerg og Haarby", "Glamsbjerg-Haarby Varmeværk", ["ft_pris"]),
            ("Tommerup og Tommerup Stationsby", "Tommerup Bys Fjernvarmeforsyning / Tommerup St. Varmeforsyning", ["ft_pris"]),
            ("Langs transmissionsledningen Assens-Aarup", "Ingen fjernvarme – etapen droppet 2026", ["ass_nb"])],
})
VP_TOWNS_NOTE.update({
 "nakskov": "Fjernvarmen dækker Nakskov, Maribo, Rødby, Rødbyhavn, Holeby, Søllested og en række landsbyer på Midtlolland. Uden for nettene – og i de mange ældre huse med oliefyr eller elvarme – er en luft til vand-varmepumpe det typiske alternativ. Vil du have jordvarme, kræver det tilladelse fra kommunen.",
 "assens": "Assens, Aarup, Glamsbjerg, Haarby og Tommerup har fjernvarme. Langs transmissionsledningen fra Assens mod Aarup blev en etape droppet, fordi varmepumper var billigere. Kommunen anbefaler varmepumpe, hvor der ikke kommer fjernvarme – tjek din adresse på kommunens kort.",
})
VP_XFAQ.update({
 "nakskov": [("Hvor mange huse i Lolland Kommune har oliefyr?", lambda: f"{tal(HEAT['nakskov']['CO'])} af de {tal(hs('nakskov'))} beboede parcel- og rækkehuse ({hp('nakskov','CO',1)}) ifølge Danmarks Statistik, 2026 – mod {hp('dk','CO',1)} på landsplan. Hertil kommer {tal(HEAT['nakskov']['ELV'])} med elvarme.", ["dst_bol102"]),
             ("Hvad koster en luft til vand-varmepumpe i Nakskov?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Nakskov-pris. Til sammenligning koster et standardhus 13.723 kr. om året i fjernvarme hos Lolland Varme ifølge Forsyningstilsynet.", ["se_vp", "es_vp", "ft_pris"])],
 "assens": [("Hvad koster en luft til vand-varmepumpe i Assens?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Assens-pris. Langs transmissionsledningen mod Aarup viste Assens Fjernvarmes beregning, at fjernvarme ville være 24 % dyrere end individuelle varmepumper.", ["se_vp", "es_vp", "ass_nb"]),
            ("Hvor mange huse i Assens Kommune har varmepumpe?", lambda: f"{tal(HEAT['assens']['VP'])} af de {tal(hs('assens'))} beboede parcel- og rækkehuse ({hp('assens','VP',1)}) ifølge Danmarks Statistik, 2026, mod {hp('dk','VP',1)} på landsplan. {tal(HEAT['assens']['CN'])} har stadig naturgas og {tal(HEAT['assens']['CO'])} oliefyr.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "nakskov": [("Varmen i Nakskov kommer fra <strong>flisværket på Savnsøvej</strong> (2 kedler, 19 MW) og <strong>halmværket på Drammenvej</strong> (3 kedler, 22,5 MW).", ["nak_lfvv"]),
             ("Produktionen er ca. 135.000 MWh om året på ca. 14.000 tons flis og op mod 60.000 bigballer; en planlagt <strong>40 MW elkedel</strong> skal skære op til 40 % af halmen.", ["nak_lf", "nak_elk"])],
 "assens": [("Fjernvarmen til Aarup og landsbyerne sendes fra Assens gennem en <strong>18 km lang transmissionsledning</strong>; flere kunder giver et større aftræk og en mere stabil forsyning.", ["ass_af900"]),
            ("Kommunens kollektive varmeforsyning består af <strong>fem lokale fjernvarmeselskaber</strong> og et naturgasselskab.", ["ass_nb"])],
})
FV_SHARE.update({
 "nakskov": lambda: f"{hp('nakskov','FJ',1)} af de beboede parcel- og rækkehuse i Lolland Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Ingen er registreret med naturgas, men {hp('nakskov','CO',1)} har oliefyr.",
 "assens": lambda: f"{hp('assens','FJ',1)} af de beboede parcel- og rækkehuse i Assens Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('assens','CN',1)} har naturgas.",
})
FV_SOURCES_H.update({"nakskov": "Flis, halm og snart en elkedel i Nakskov", "assens": "Fra Assens til Aarup i én ledning"})
_reg_age_old19 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "nakskov":
        return (f"{tal(B['før 1960'])} af de beboede huse i Lolland Kommune ({pct(B['før 1960'], t)}) er bygget før 1960 – {rk(_sb('før 1960'), 'nakskov', 'højeste')} andel af de {nw()} byer. Kommunen beder dig tjekke, om huset er bevaringsværdigt eller fredet, og om taget kan bære den ekstra vægt.", ["nak_sol"])
    if c == "assens":
        return (f"{tal(B['før 1960'])} af de beboede huse i Assens Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Find lokalplanen for din adresse på kommunens kort: lokalplaner kan kræve dispensation, selv når solcellerne følger taghældningen.", ["ass_sol"])
    return _reg_age_old19(c, kommune)

# keyword-backlog 17/11 2026: 'luft til vand varmepumpe slagelse' (GSC 18 visninger, pos. 27,1) -> luft til vand-H2 + FAQ på /varmepumpe/slagelse/
VP_HEAT["slagelse"] = ("Luft til vand-varmepumpe i Slagelse: gas, olie og elvarme i kommunen", VP_HEAT["slagelse"][1])
VP_XFAQ["slagelse"] = VP_XFAQ["slagelse"] + [("Hvem i Slagelse Kommune kan få tilskud til en luft til vand-varmepumpe?", lambda: f"Byrådet annullerede i 2025 fjernvarmeprojekterne i det centrale Skælskør og i Vemmelev og Forlev, så boligejerne dér igen kan søge tilskud til varmepumpe. Varmepumpepuljen gav 27.000 kr. i 2026 ved skift til luft til vand-varmepumpe, når huset ikke lå i et område med fjernvarme eller planlagt fjernvarme. Puljen er lukket nu og forlænges i 2027. Danmarks Statistik registrerer {tal(HEAT['slagelse']['CN'])} huse med naturgas og {tal(HEAT['slagelse']['CO'])} med oliefyr i Slagelse Kommune – typisk huse med radiatorer, hvor en luft til vand-varmepumpe kan overtage både rumvarme og varmt vand.", ["slg_fv", "se_vpp", "se_vpp_luk", "kefm_vpp27", "dst_bol102", "es_l2v"])]


# ---------- daglig by-rutine 18. nov. 2026: Hinnerup (DK1, Favrskov Kommune) og Helsinge (DK2, Gribskov Kommune) ----------
SOL_ORDER.update({"hinnerup": ["boliger", "produktion", "lokalt", "faq", "tage", "guides"],
                  "helsinge": ["tage", "lokalt", "produktion", "faq", "boliger", "guides"]})
VP_ORDER.update({"hinnerup": ["lokale-byer", "opvarmning", "lokalt", "faq", "pris", "guides"],
                 "helsinge": ["opvarmning", "lokalt", "pris", "faq", "lokale-byer", "guides"]})
FV_ORDER.update({"hinnerup": ["andel", "priser", "status", "faq", "billigst", "varmekilder"],
                 "helsinge": ["status", "priser", "varmekilder", "faq", "andel", "billigst"]})
SOL_PROD.update({
 "hinnerup": ("Solcelleproduktion i Hinnerup og Favrskov",
   lambda: f"Et sydvendt tag med 35° hældning i Hinnerup giver ca. {tal(PV['hinnerup']['syd'])} kWh pr. kWp om året ifølge PVGIS 5.3. Et 6 kWp-anlæg ender på ca. {tal(PV['hinnerup']['syd']*6)} kWh – fra ca. {tal(PV['hinnerup']['months'][0]*6)} kWh i januar til ca. {tal(PV['hinnerup']['months'][5]*6)} kWh i juni. Øst- og vestvendte tage giver begge ca. {tal(PV['hinnerup']['oest'])}-{tal(PV['hinnerup']['vest'])} kWh pr. kWp, og den bedste hældning er {PV['hinnerup']['opt_angle']}° med ca. {tal(PV['hinnerup']['opt'])} kWh."),
 "helsinge": ("Nordkystens sol: produktion i Helsinge",
   lambda: f"PVGIS beregner ca. {tal(PV['helsinge']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Helsinge – {rk(lambda x: PV[x]['syd'], 'helsinge', 'højeste')} værdi af de {nw()} byer. Et 6 kWp-anlæg giver dermed ca. {tal(PV['helsinge']['syd']*6)} kWh om året, heraf ca. {tal(PV['helsinge']['months'][6]*6)} kWh i juli. Mod vest giver hver kWp ca. {tal(PV['helsinge']['vest'])} kWh og mod øst ca. {tal(PV['helsinge']['oest'])} kWh."),
})
SOL_PROD_SRC_NEW.update({"hinnerup": ["pv_hinnerup", "pvo_hinnerup", "pvv_hinnerup"], "helsinge": ["pv_helsinge", "pvo_helsinge", "pvv_helsinge"]})
SOL_ROOF.update({
 "hinnerup": ("Fibercement og cementsten dominerer i Favrskov",
   lambda: f"{rp('hinnerup','06')} af parcel- og rækkehusene i Favrskov Kommune har <strong>fibercement</strong>, {rp('hinnerup','08')} cementsten og {rp('hinnerup','10')} tegl. {pct(_flat('hinnerup'), ROOF['hinnerup']['tot'])} har fladt tag eller tagpap. Favrskov Kommune skriver, at en lokalplan eller deklaration kan begrænse valget af tagmaterialer og farver – tjek den, før du lægger solceller på, og få et ældre fibercementtag vurderet for asbest.",
   ["dst_bygb50", "hin_byg", "bolius_asb"]),
 "helsinge": ("Mange stråtage i Gribskov",
   lambda: f"{rp('helsinge','06')} af parcel- og rækkehusene i Gribskov Kommune har <strong>fibercement</strong>, {rp('helsinge','10')} tegl og {rp('helsinge','08')} cementsten. {tal(ROOF['helsinge']['T']['14'])} huse ({rp('helsinge','14',1)}) har <strong>stråtag</strong> – {rk(_rt('14'), 'helsinge', 'højeste')} andel af de {nw()} byer – og {pct(_flat('helsinge'), ROOF['helsinge']['tot'])} har fladt tag eller tagpap. Gribskov Kommune skriver, at en lokalplan eller byplanvedtægt skal overholdes – tjek din, før du bestiller.",
   ["dst_bygb50", "hel_byg", "bolius_mont"]),
})
SOL_HOMES.update({
 "hinnerup": lambda: f"Favrskov Kommune har {tal(STOCK['hinnerup']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['hinnerup']['B']['2000+'],STOCK['hinnerup']['tot'])} er bygget i 2000 eller senere – {rk(_sb('2000+'), 'hinnerup', 'højeste')} andel af de {nw()} byer og mod {pct(STOCK['dk']['B']['2000+'],STOCK['dk']['tot'])} på landsplan. {pct(STOCK['hinnerup']['ejer'],STOCK['hinnerup']['tot'])} bebos af ejeren. Hinnerup har {tal(town('hinnerup','Hinnerup'))} indbyggere, Hadsten {tal(town('hinnerup','Hadsten'))}, Hammel {tal(town('hinnerup','Hammel'))} og Søften {tal(town('hinnerup','Søften'))}.",
 "helsinge": lambda: f"Gribskov Kommune har {tal(STOCK['helsinge']['tot'])} beboede parcel- og rækkehuse. {pct(STOCK['helsinge']['B']['1960-1979'],STOCK['helsinge']['tot'])} er bygget 1960-1979 – {rk(_sb('1960-1979'), 'helsinge', 'højeste')} andel af de {nw()} byer – og {pct(STOCK['helsinge']['ejer'],STOCK['helsinge']['tot'])} bebos af ejeren. Helsinge har {tal(town('helsinge','Helsinge'))} indbyggere, Gilleleje {tal(town('helsinge','Gilleleje'))} og Græsted {tal(town('helsinge','Græsted'))}.",
})
SOL_HOMES_SRC_NEW.update({"hinnerup": ["dst_by3"], "helsinge": ["dst_by3"]})
SOL_HOMES_H.update({"hinnerup": "Nye huse og tre jævnstore byer i Favrskov", "helsinge": "Huse fra 60'erne og 70'erne: boligerne i Gribskov"})
SOL_XFAQ.update({
 "hinnerup": [("Hvor meget strøm giver et 6 kWp-anlæg i Hinnerup?", lambda: f"Ca. {tal(PV['hinnerup']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS 5.3. Mod øst er det ca. {tal(PV['hinnerup']['oest']*6)} kWh og mod vest ca. {tal(PV['hinnerup']['vest']*6)} kWh.", ["pv_hinnerup", "pvo_hinnerup", "pvv_hinnerup"])],
 "helsinge": [("Hvor meget strøm giver et 6 kWp-anlæg i Helsinge?", lambda: f"Ca. {tal(PV['helsinge']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS 5.3. Mod vest er det ca. {tal(PV['helsinge']['vest']*6)} kWh og mod øst ca. {tal(PV['helsinge']['oest']*6)} kWh.", ["pv_helsinge", "pvo_helsinge", "pvv_helsinge"])],
})
VP_HEAT.update({
 "hinnerup": ("To ud af tre huse har fjernvarme i Favrskov",
   lambda: f"{tal(HEAT['hinnerup']['FJ'])} af de {tal(hs('hinnerup'))} beboede parcel- og rækkehuse i Favrskov Kommune ({hp('hinnerup','FJ',1)}) har fjernvarme, mod {hp('dk','FJ',1)} på landsplan. {tal(HEAT['hinnerup']['VP'])} ({hp('hinnerup','VP',1)}) har varmepumpe, {tal(HEAT['hinnerup']['CN'])} ({hp('hinnerup','CN',1)}) naturgas, {tal(HEAT['hinnerup']['CA'])} ({hp('hinnerup','CA',1)}) træ, piller eller anden biomasse og {tal(HEAT['hinnerup']['CO'])} ({hp('hinnerup','CO',1)}) oliefyr."),
 "helsinge": ("Højeste andel med varmepumpe, næsthøjeste med elvarme: opvarmningen i Gribskov",
   lambda: f"{tal(HEAT['helsinge']['VP'])} af de {tal(hs('helsinge'))} beboede parcel- og rækkehuse i Gribskov Kommune ({hp('helsinge','VP',1)}) har varmepumpe – {rk(_hf('VP'), 'helsinge', 'højeste')} andel af de {nw()} byer og mod {hp('dk','VP',1)} på landsplan. {tal(HEAT['helsinge']['ELV'])} ({hp('helsinge','ELV',1)}) har elvarme, også {rk(_hf('ELV'), 'helsinge', 'højeste')} andel, og {tal(HEAT['helsinge']['CO'])} ({hp('helsinge','CO',1)}) har oliefyr – {rk(_hf('CO'), 'helsinge', 'højeste')} andel. Kun {hp('helsinge','FJ',1)} har fjernvarme."),
})
VP_HEAT_SRC_NEW.update({"hinnerup": ["hin_skift"], "helsinge": ["hel_vplan"]})
VP_TOWNS.update({
 "hinnerup": [("Hinnerup", "Hinnerup Fjernvarme (5.405 forbrugere i 2025)", ["hin_ber", "ft_pris"]),
              ("Søften", "Hinnerup Fjernvarme – nettet udvides under Ølstedvej", ["hin_soef"]),
              ("Grundfør og Norring/Foldby", "Hinnerup Fjernvarme – nye boliger og projektforslag", ["hin_ber"]),
              ("Hadsten", "Hadsten Varmeværk", ["ft_pris"]),
              ("Hammel", "Hammel Fjernvarme", ["ft_pris"]),
              ("Thorsø", "Thorsø Fjernvarmeværk", ["ft_pris"])],
 "helsinge": [("Helsinge", "Helsinge Fjernvarme (over 2.059 husstande)", ["hel_ber", "ft_pris"]),
              ("Helsinge Øst og Vest (gasområder)", "Planlagt konvertering til fjernvarme", ["hel_fj"]),
              ("Gilleleje", "Gilleleje Fjernvarme", ["ft_pris"]),
              ("Græsted", "Græsted Fjernvarme", ["ft_pris"]),
              ("Vejby og Tisvilde", "Vejby-Tisvilde Fjernvarme", ["ft_pris", "hel_varme"]),
              ("Annisse Nord og Ramløse", "Byvarme (ø-varme) undersøges", ["hel_fj"])],
})
VP_TOWNS_NOTE.update({
 "hinnerup": "Hinnerup, Søften, Hadsten, Hammel og Thorsø har fjernvarme, og Hinnerup Fjernvarmes net vokser. Uden for nettene – og for de huse, der stadig har naturgas eller olie – er en luft til vand-varmepumpe det typiske alternativ. Jordvarme kræver anmeldelse eller tilladelse fra Favrskov Kommune.",
 "helsinge": "Helsinge, Gilleleje, Græsted, Vejby og Tisvilde har fjernvarme, og gasområderne i Helsinge Øst og Vest skal efter planen over på fjernvarme. Resten af Gribskov Kommune er udlagt til individuel varme – her har mange allerede valgt varmepumpe. Tjek din adresse på kommunens kort, før du vælger.",
})
VP_XFAQ.update({
 "hinnerup": [("Hvor mange huse i Favrskov Kommune har stadig naturgas?", lambda: f"{tal(HEAT['hinnerup']['CN'])} af de {tal(hs('hinnerup'))} beboede parcel- og rækkehuse ({hp('hinnerup','CN',1)}) ifølge Danmarks Statistik, 2026 – mod {hp('dk','CN',1)} på landsplan. Hertil kommer {tal(HEAT['hinnerup']['CO'])} med oliefyr.", ["dst_bol102"]),
              ("Hvad koster en luft til vand-varmepumpe i Hinnerup?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Hinnerup-pris. Til sammenligning koster et standardhus 13.326 kr. om året i fjernvarme hos Hinnerup Fjernvarme ifølge Forsyningstilsynet.", ["se_vp", "es_vp", "ft_pris"])],
 "helsinge": [("Hvor mange huse i Gribskov Kommune har elvarme?", lambda: f"{tal(HEAT['helsinge']['ELV'])} af de {tal(hs('helsinge'))} beboede parcel- og rækkehuse ({hp('helsinge','ELV',1)}) ifølge Danmarks Statistik, 2026 – mod {hp('dk','ELV',1)} på landsplan. Har huset elpaneler uden radiatorer, er en luft til luft-varmepumpe ofte det billigste skifte.", ["dst_bol102", "se_vp"]),
              ("Hvad koster en luft til vand-varmepumpe i Helsinge?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Helsinge-pris. Bor du i Helsinge Øst eller Vest, hvor fjernvarmen er planlagt, kan du ikke få tilskud, hvis der er et godkendt projektforslag i området.", ["se_vp", "es_vp", "hel_varme"])],
})
FV_SOURCES.update({
 "hinnerup": [("Ca. <strong>72 % af varmen</strong> blev i 2025 produceret på halm, 21 % på flis, 7 % var overskudsvarme og 0,1 % naturgas; en absorptionsvarmepumpe på halmkedel 2 øger kedlens virkningsgrad med 12-15 %.", ["hin_ber"]),
              ("En ny <strong>elkedel og akkumuleringstank</strong> i Søften Erhverv skal producere varme, når strømmen er billigst, og give adgang til overskudsvarme fra virksomheder.", ["hin_elk", "hin_ber"])],
 "helsinge": [("Helsinge Fjernvarme kører <strong>gasmotorer</strong>, der laver el og varme, når elprisen er høj, og en <strong>elkedel med akkumuleringstanke</strong>, når elprisen er lav eller negativ.", ["hel_ber"]),
              ("Værket har også <strong>solvarme</strong>, og bestyrelsen undersøger eldrevne varmepumper eller endnu en elkedel. Naturgas dækkede i 2020 ca. 27 % af fjernvarmeproduktionen i Gribskov Kommune og skal udfases.", ["hel_fo", "hel_ber", "hel_varme"])],
})
FV_SHARE.update({
 "hinnerup": lambda: f"{hp('hinnerup','FJ',1)} af de beboede parcel- og rækkehuse i Favrskov Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('hinnerup','CN',1)} har stadig naturgas.",
 "helsinge": lambda: f"Kun {hp('helsinge','FJ',1)} af de beboede parcel- og rækkehuse i Gribskov Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet, mens {hp('helsinge','VP',1)} har varmepumpe.",
})
FV_SOURCES_H.update({"hinnerup": "Halm, flis og snart en elkedel i Søften", "helsinge": "Gasmotorer, elkedel og solvarme i Helsinge"})
_reg_age_old20 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "hinnerup":
        return (f"{tal(B['2000+'])} af de beboede huse i Favrskov Kommune ({pct(B['2000+'], t)}) er bygget i 2000 eller senere – mange i nyere udstykninger med lokalplaner, der kan stille krav til tage og farver. Tjek lokalplanen for din adresse på kommunens webkort.", ["hin_byg"])
    if c == "helsinge":
        return (f"{tal(B['1960-1979'])} af de beboede huse i Gribskov Kommune ({pct(B['1960-1979'], t)}) er bygget 1960-1979. Er huset omfattet af en lokalplan eller byplanvedtægt, skal den overholdes, ellers skal du søge dispensation.", ["hel_byg"])
    return _reg_age_old20(c, kommune)

# ---------- daglig by-rutine 19. nov. 2026: Middelfart (DK1, Middelfart Kommune) og Tønder (DK1, Tønder Kommune) ----------
SOL_ORDER.update({"middelfart": ["lokalt", "tage", "produktion", "boliger", "faq", "guides"],
                  "toender": ["boliger", "tage", "faq", "produktion", "lokalt", "guides"]})
VP_ORDER.update({"middelfart": ["lokalt", "lokale-byer", "pris", "opvarmning", "faq", "guides"],
                 "toender": ["opvarmning", "faq", "lokalt", "lokale-byer", "pris", "guides"]})
FV_ORDER.update({"middelfart": ["status", "faq", "priser", "andel", "varmekilder", "billigst"],
                 "toender": ["priser", "varmekilder", "status", "andel", "faq", "billigst"]})
SOL_PROD.update({
 "middelfart": ("Solcelleproduktion ved Lillebælt",
   lambda: f"PVGIS 5.3 beregner ca. {tal(PV['middelfart']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Middelfart. Et anlæg på 6 kWp giver dermed ca. {tal(PV['middelfart']['syd']*6)} kWh om året – ca. {tal(PV['middelfart']['months'][4]*6)} kWh i maj og kun ca. {tal(PV['middelfart']['months'][11]*6)} kWh i december. Et vestvendt tag giver ca. {tal(PV['middelfart']['vest'])} kWh pr. kWp, et østvendt ca. {tal(PV['middelfart']['oest'])} kWh."),
 "toender": ("Solcelleproduktion i Tønder og marsken",
   lambda: f"Et sydvendt tag med 35° hældning i Tønder giver ca. {tal(PV['toender']['syd'])} kWh pr. kWp om året ifølge PVGIS 5.3, og den bedste hældning er {PV['toender']['opt_angle']}° med ca. {tal(PV['toender']['opt'])} kWh. Et 6 kWp-anlæg ender på ca. {tal(PV['toender']['syd']*6)} kWh om året. Mod vest giver hver kWp ca. {tal(PV['toender']['vest'])} kWh og mod øst ca. {tal(PV['toender']['oest'])} kWh."),
})
SOL_PROD_SRC_NEW.update({"middelfart": ["pv_middelfart", "pvo_middelfart", "pvv_middelfart"], "toender": ["pv_toender", "pvo_toender", "pvv_toender"]})
SOL_ROOF.update({
 "middelfart": ("Mange cementstenstage i Middelfart",
   lambda: f"{rp('middelfart','08')} af parcel- og rækkehusene i Middelfart Kommune har tag af <strong>cementsten</strong> – {rk(_rt('08'), 'middelfart', 'højeste')} andel af de {nw()} byer. {rp('middelfart','10')} har tegl og {rp('middelfart','06')} fibercement. Middelfart Kommune vil have en redegørelse for, om solcellerne øger lasten på bygningen med mere end 5 % – få derfor installatøren til at vurdere tagkonstruktionen, inden du får et tilbud.",
   ["dst_bygb50", "mid_byg", "bolius_mont"]),
 "toender": ("Fibercement og stråtage i Tønder Kommune",
   lambda: f"{rp('toender','06')} af parcel- og rækkehusene i Tønder Kommune har <strong>fibercement</strong>, {rp('toender','08')} cementsten og {rp('toender','10')} tegl. {tal(ROOF['toender']['T']['14'])} huse ({rp('toender','14',1)}) har <strong>stråtag</strong> – {rk(_rt('14'), 'toender', 'højeste')} andel af de {nw()} byer. Er huset fredet eller bevaringsværdigt, skal du søge Tønder Kommune om tilladelse, og et ældre fibercementtag bør vurderes for asbest, før der monteres solceller.",
   ["dst_bygb50", "ton_sol", "bolius_asb"]),
})
SOL_HOMES.update({
 "middelfart": lambda: f"Middelfart Kommune har {tal(STOCK['middelfart']['tot'])} beboede parcel- og rækkehuse. {pct(STOCK['middelfart']['B']['før 1960'],STOCK['middelfart']['tot'])} er bygget før 1960, men {pct(STOCK['middelfart']['B']['2000+'],STOCK['middelfart']['tot'])} er fra 2000 eller senere – {rk(_sb('2000+'), 'middelfart', 'højeste')} andel af de {nw()} byer. {pct(STOCK['middelfart']['ejer'],STOCK['middelfart']['tot'])} bebos af ejeren. Middelfart har {tal(town('middelfart','Middelfart'))} indbyggere, Strib {tal(town('middelfart','Strib'))}, Nørre Aaby {tal(town('middelfart','Nørre Aaby'))} og Ejby {tal(town('middelfart','Ejby'))}.",
 "toender": lambda: f"Tønder Kommune har {tal(STOCK['toender']['tot'])} beboede parcel- og rækkehuse, og kun {pct(STOCK['toender']['B']['2000+'],STOCK['toender']['tot'],1)} er bygget i 2000 eller senere – {rk(_sb('2000+'), 'toender', 'laveste', rev=True)} andel af de {nw()} byer. {pct(STOCK['toender']['B']['før 1960'],STOCK['toender']['tot'])} er fra før 1960. Tønder har {tal(town('toender','Tønder'))} indbyggere, Løgumkloster {tal(town('toender','Løgumkloster'))}, Toftlund {tal(town('toender','Toftlund'))} og Skærbæk {tal(town('toender','Skærbæk'))}.",
})
SOL_HOMES_SRC_NEW.update({"middelfart": ["dst_by3"], "toender": ["dst_by3"]})
SOL_HOMES_H.update({"middelfart": "Gamle bykerner og nye kvarterer: boligerne i Middelfart", "toender": "Ældre huse og fire mindre byer: boligerne i Tønder Kommune"})
SOL_XFAQ.update({
 "middelfart": [("Hvor meget strøm giver et 6 kWp-anlæg i Middelfart?", lambda: f"Ca. {tal(PV['middelfart']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS 5.3. Mod vest er det ca. {tal(PV['middelfart']['vest']*6)} kWh og mod øst ca. {tal(PV['middelfart']['oest']*6)} kWh.", ["pv_middelfart", "pvo_middelfart", "pvv_middelfart"])],
 "toender": [("Hvor meget strøm giver et 6 kWp-anlæg i Tønder?", lambda: f"Ca. {tal(PV['toender']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS 5.3. Mod vest er det ca. {tal(PV['toender']['vest']*6)} kWh og mod øst ca. {tal(PV['toender']['oest']*6)} kWh.", ["pv_toender", "pvo_toender", "pvv_toender"])],
})
VP_HEAT.update({
 "middelfart": ("Fjernvarme i byerne, gas i resten: opvarmningen i Middelfart",
   lambda: f"{tal(HEAT['middelfart']['FJ'])} af de {tal(hs('middelfart'))} beboede parcel- og rækkehuse i Middelfart Kommune ({hp('middelfart','FJ',1)}) har fjernvarme, mod {hp('dk','FJ',1)} på landsplan. {tal(HEAT['middelfart']['CN'])} ({hp('middelfart','CN',1)}) har naturgas, {tal(HEAT['middelfart']['VP'])} ({hp('middelfart','VP',1)}) varmepumpe og {tal(HEAT['middelfart']['CO'])} ({hp('middelfart','CO',1)}) oliefyr. Kun {hp('middelfart','ELV',1)} har elvarme."),
 "toender": ("Mange med elvarme og oliefyr: opvarmningen i Tønder",
   lambda: f"{tal(HEAT['toender']['ELV'])} af de {tal(hs('toender'))} beboede parcel- og rækkehuse i Tønder Kommune ({hp('toender','ELV',1)}) har elvarme – {rk(_hf('ELV'), 'toender', 'højeste')} andel af de {nw()} byer – og {tal(HEAT['toender']['CO'])} ({hp('toender','CO',1)}) har oliefyr, {rk(_hf('CO'), 'toender', 'højeste')} andel. {tal(HEAT['toender']['VP'])} ({hp('toender','VP',1)}) har allerede varmepumpe, {tal(HEAT['toender']['CN'])} ({hp('toender','CN',1)}) naturgas, og {hp('toender','FJ',1)} har fjernvarme."),
})
VP_HEAT_SRC_NEW.update({"middelfart": ["mid_vplan"], "toender": ["ton_kp"]})
VP_TOWNS.update({
 "middelfart": [("Middelfart", "Middelfart Fjernvarme", ["mf_takst", "ft_pris"]),
                ("Strib", "Middelfart Fjernvarme (eget grundbidrag)", ["mf_takst"]),
                ("Nørre Aaby og Ejby", "Middelfart Fjernvarme", ["mf_takst"]),
                ("Gelsted", "Gelsted Fjernvarmecentral", ["ft_pris"]),
                ("Føns", "Føns Nærvarme", ["ft_pris"]),
                ("Båring og Asperup", "Fjernvarmeområde aflyst – individuel opvarmning", ["mid_baer"])],
 "toender": [("Tønder", "Tønder Fjernvarmeselskab (ca. 3.200 forbrugere)", ["tf_fakta", "ft_pris"]),
             ("Løgumkloster", "Løgumkloster Fjernvarme", ["ft_pris"]),
             ("Toftlund", "Toftlund Fjernvarme", ["ft_pris"]),
             ("Skærbæk", "Skærbæk Fjernvarme", ["ft_pris"]),
             ("Bredebro", "Bredebro Varmeværk", ["ft_pris"]),
             ("Havneby (Rømø)", "Havneby Varmeværk", ["ft_pris", "ton_kp"])],
})
VP_TOWNS_NOTE.update({
 "middelfart": "Middelfart, Strib, Nørre Aaby og Ejby forsynes af Middelfart Fjernvarme, mens Gelsted og Føns har egne, dyrere værker. I Båring og Asperup er fjernvarmen droppet, så her er en luft til vand-varmepumpe det typiske valg. Tjek din adresse i Varmeplan Middelfart 2022, før du vælger.",
 "toender": "Tønder, Løgumkloster, Toftlund, Skærbæk og Bredebro har hver deres fjernvarmeværk, og der er mindre værker i bl.a. Havneby på Rømø. I landsbyerne og det åbne land er en varmepumpe det typiske alternativ til olie, gas og elvarme – kommuneplanen har netop som mål at udbrede varmepumper i områder uden kollektiv varme.",
})
VP_XFAQ.update({
 "middelfart": [("Hvor mange huse i Middelfart Kommune har stadig naturgas?", lambda: f"{tal(HEAT['middelfart']['CN'])} af de {tal(hs('middelfart'))} beboede parcel- og rækkehuse ({hp('middelfart','CN',1)}) ifølge Danmarks Statistik, 2026 – mod {hp('dk','CN',1)} på landsplan. Hertil kommer {tal(HEAT['middelfart']['CO'])} med oliefyr. Middelfart Kommune har sendt varmebreve til alle bygningsejere med olie- eller gasfyr om mulighederne for at skifte.", ["dst_bol102", "mid_vplan"]),
                ("Hvad koster en luft til vand-varmepumpe i Middelfart?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Middelfart-pris. Til sammenligning koster et standardhus 15.860 kr. om året i fjernvarme hos Middelfart Fjernvarme ifølge Forsyningstilsynet.", ["se_vp", "es_vp", "ft_pris"])],
 "toender": [("Hvor mange huse i Tønder Kommune har oliefyr eller elvarme?", lambda: f"{tal(HEAT['toender']['CO'])} har oliefyr og {tal(HEAT['toender']['ELV'])} elvarme af de {tal(hs('toender'))} beboede parcel- og rækkehuse ifølge Danmarks Statistik, 2026 – tilsammen {pct(HEAT['toender']['CO']+HEAT['toender']['ELV'], hs('toender'))}. Har huset elpaneler uden radiatorer, er en luft til luft-varmepumpe ofte det billigste skifte; med radiatorer er det typisk en luft til vand-varmepumpe.", ["dst_bol102", "se_vp"]),
             ("Hvad koster en luft til vand-varmepumpe i Tønder?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Tønder-pris. Tønder Dagblad skriver, at en luft til vand-varmepumpe i projektforslaget for Rosinfeltvej koster 246.000 kr. over 10 år for en villa på 181 m².", ["se_vp", "es_vp", "tf_rosin"])],
})
FV_SOURCES.update({
 "middelfart": [("Middelfart Fjernvarme opkræver en <strong>motivationstarif</strong>: 1 % rabat på forbruget pr. grad, returtemperaturen er lavere end forventet, og 1 % tillæg pr. grad, den er højere – højst 20 % hver vej.", ["mf_takst"]),
                ("I nyere forsyningsområder og i Strib er <strong>grundbidraget</strong> 30 kr. pr. m² mod 20 kr. i de ældre områder i Middelfart, Nr. Aaby og Ejby (inkl. moms, 2026).", ["mf_takst"])],
 "toender": [("Tønder Fjernvarmeselskab producerer på <strong>to fliskedler</strong> (3,75 og 10 MW), en <strong>elkedel på 15 MW</strong> og <strong>varmepumper på 3,6 MW</strong>, med en akkumuleringstank på 4.400 m³.", ["tf_fakta"]),
             ("Tre <strong>gaskedler</strong> på Energivej, Østergade og Grønnevej bruges kun som supplement i spidsbelastningsperioder.", ["tf_fakta"])],
})
FV_SHARE.update({
 "middelfart": lambda: f"{hp('middelfart','FJ',1)} af de beboede parcel- og rækkehuse i Middelfart Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('middelfart','CN',1)} har stadig naturgas.",
 "toender": lambda: f"{hp('toender','FJ',1)} af de beboede parcel- og rækkehuse i Tønder Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet, mens {hp('toender','ELV',1)} har elvarme og {hp('toender','CO',1)} oliefyr.",
})
FV_SOURCES_H.update({"middelfart": "Returtemperatur og grundbidrag hos Middelfart Fjernvarme", "toender": "Flis, elkedel og varmepumper i Tønder"})
_reg_age_old21 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "middelfart":
        return (f"{tal(B['før 1960'])} af de beboede huse i Middelfart Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Kommunen har et kort over bevaringsværdige bygninger – og et hus kan også være bevaringsværdigt via lokalplan eller tinglyst deklaration. Tjek det, før du bestiller solceller.", ["mid_byg"])
    if c == "toender":
        return (f"{tal(B['før 1960'])} af de beboede huse i Tønder Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Er dit hus fredet eller bevaringsværdigt, skal du søge kommunen om tilladelse til solceller – også på taget.", ["ton_sol"])
    return _reg_age_old21(c, kommune)

# keyword-backlog 19/11 2026: 'jordvarme silkeborg' (GSC 13 visninger, pos. 71,5) -> FAQ om jordvarme på /varmepumpe/silkeborg/
VP_XFAQ["silkeborg"] = [("Skal jeg søge om jordvarme i Silkeborg Kommune?", lambda: "Ja. Silkeborg Kommune skriver, at du skal søge tilladelse eller anmelde jordvarmeanlægget via Byg og Miljø, før du etablerer det. Du kan nøjes med en anmeldelse, hvis anlægget er vandret, ikke-industrielt, ligger uden for områder med særlige drikkevandsinteresser og indvindingsoplande og kun bruger de frostsikringsmidler, jordvarmebekendtgørelsen tillader. Hører du ikke fra kommunen inden for 4 uger, må du gå i gang. Måske skal du også have byggetilladelse.", ["sil_jord"]),
                        ("Hvad koster jordvarme i Silkeborg?", lambda: "Vi har ikke fundet kilder med en særlig Silkeborg-pris. Energisparer.dk angiver ca. 120.000-180.000 kr. inkl. montering for jordvarme og ca. 93.000-153.000 kr. med de 27.000 kr., Varmepumpepuljen gav i 2026 uden for områder med fjernvarme eller planlagt fjernvarme. Puljen er lukket nu og forlænges i 2027. Har din ejendom tilslutningspligt i lokalplanen, kan du kun få dispensation til jordvarme, hvis huset opføres som lavenergibyggeri.", ["es_vp", "se_vpp", "se_vpp_luk", "kefm_vpp27", "sil_jord"])] + VP_XFAQ["silkeborg"]

# ---------- daglig by-rutine 20. nov. 2026: Rønne (DK2, Bornholms Regionskommune) og Hobro (DK1, Mariagerfjord Kommune) ----------
SOL_ORDER.update({"roenne": ["produktion", "lokalt", "boliger", "tage", "faq", "guides"],
                  "hobro": ["tage", "lokalt", "faq", "boliger", "produktion", "guides"]})
VP_ORDER.update({"roenne": ["opvarmning", "lokalt", "faq", "lokale-byer", "pris", "guides"],
                 "hobro": ["lokale-byer", "lokalt", "opvarmning", "pris", "faq", "guides"]})
FV_ORDER.update({"roenne": ["priser", "status", "varmekilder", "faq", "andel", "billigst"],
                 "hobro": ["andel", "status", "priser", "varmekilder", "billigst", "faq"]})
SOL_PROD.update({
 "roenne": ("Mest sol på sitet: solcelleproduktion på Bornholm",
   lambda: f"PVGIS 5.3 beregner ca. {tal(PV['roenne']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Rønne – {rk(_PVs, 'roenne', 'højeste')} af de {nw()} byer på dette site. Et anlæg på 6 kWp giver dermed ca. {tal(PV['roenne']['syd']*6)} kWh om året – ca. {tal(PV['roenne']['months'][4]*6)} kWh i maj og kun ca. {tal(PV['roenne']['months'][11]*6)} kWh i december. Mod vest giver hver kWp ca. {tal(PV['roenne']['vest'])} kWh og mod øst ca. {tal(PV['roenne']['oest'])} kWh."),
 "hobro": ("Solcelleproduktion ved Mariager Fjord",
   lambda: f"Et sydvendt tag med 35° hældning i Hobro giver ca. {tal(PV['hobro']['syd'])} kWh pr. kWp om året ifølge PVGIS 5.3, og den bedste hældning er {PV['hobro']['opt_angle']}° med ca. {tal(PV['hobro']['opt'])} kWh. Et 6 kWp-anlæg ender på ca. {tal(PV['hobro']['syd']*6)} kWh om året, heraf ca. {tal(PV['hobro']['months'][5]*6)} kWh i juni. Mod vest giver hver kWp ca. {tal(PV['hobro']['vest'])} kWh og mod øst ca. {tal(PV['hobro']['oest'])} kWh."),
})
SOL_PROD_SRC_NEW.update({"roenne": ["pv_roenne", "pvo_roenne", "pvv_roenne"], "hobro": ["pv_hobro", "pvo_hobro", "pvv_hobro"]})
SOL_ROOF.update({
 "roenne": ("Tegltage og fibercement på Bornholm",
   lambda: f"{rp('roenne','10')} af parcel- og rækkehusene i Bornholms Regionskommune har tag af <strong>tegl</strong> – {rk(_rt('10'), 'roenne', 'højeste')} andel af de {nw()} byer. {rp('roenne','06')} har fibercement og {rp('roenne','08')} cementsten. Ligger huset i en bevarende lokalplan, kan den være meget specifik om tagdækningen, skriver kommunen – tjek den, før du vælger panelernes udseende. Et ældre fibercementtag bør vurderes for asbest, før der monteres solceller.",
   ["dst_bygb50", "brk_sol", "bolius_asb"]),
 "hobro": ("Næsten hvert andet tag er fibercement i Mariagerfjord",
   lambda: f"{rp('hobro','06')} af parcel- og rækkehusene i Mariagerfjord Kommune har tag af <strong>fibercement</strong> – {rk(_rt('06'), 'hobro', 'højeste')} andel af de {nw()} byer. {rp('hobro','08')} har cementsten og {rp('hobro','10')} tegl. Følger anlægget tagets hældning og afgrænsning, kræver det som udgangspunkt ikke byggetilladelse – men et ældre fibercementtag bør vurderes for asbest og bæreevne, før der monteres solceller.",
   ["dst_bygb50", "mfk_solgr", "bolius_asb"]),
})
SOL_HOMES.update({
 "roenne": lambda: f"Bornholms Regionskommune har {tal(STOCK['roenne']['tot'])} beboede parcel- og rækkehuse. {pct(STOCK['roenne']['B']['før 1960'],STOCK['roenne']['tot'])} er bygget før 1960, og kun {pct(STOCK['roenne']['B']['2000+'],STOCK['roenne']['tot'],1)} er fra 2000 eller senere – {rk(_sb('2000+'), 'roenne', 'laveste', rev=True)} andel af de {nw()} byer. {pct(STOCK['roenne']['ejer'],STOCK['roenne']['tot'])} bebos af ejeren. Rønne har {tal(town('roenne','Rønne'))} indbyggere, Nexø {tal(town('roenne','Nexø'))}, Aakirkeby {tal(town('roenne','Aakirkeby'))} og Hasle {tal(town('roenne','Hasle'))}.",
 "hobro": lambda: f"Mariagerfjord Kommune har {tal(STOCK['hobro']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['hobro']['parcel'],STOCK['hobro']['tot'])} er parcelhuse. {pct(STOCK['hobro']['B']['før 1960'],STOCK['hobro']['tot'])} er bygget før 1960 og {pct(STOCK['hobro']['B']['2000+'],STOCK['hobro']['tot'])} i 2000 eller senere. Hobro har {tal(town('hobro','Hobro'))} indbyggere, Hadsund {tal(town('hobro','Hadsund'))}, Mariager {tal(town('hobro','Mariager'))} og Arden {tal(town('hobro','Arden'))}.",
})
SOL_HOMES_SRC_NEW.update({"roenne": ["dst_by3"], "hobro": ["dst_by3"]})
SOL_HOMES_H.update({"roenne": "Gamle huse og fire købstæder: boligerne på Bornholm", "hobro": "Parcelhuse ved fjorden: boligerne i Mariagerfjord"})
SOL_XFAQ.update({
 "roenne": [("Hvor meget strøm giver et 6 kWp-anlæg i Rønne?", lambda: f"Ca. {tal(PV['roenne']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS 5.3. Mod vest er det ca. {tal(PV['roenne']['vest']*6)} kWh og mod øst ca. {tal(PV['roenne']['oest']*6)} kWh.", ["pv_roenne", "pvo_roenne", "pvv_roenne"])],
 "hobro": [("Hvor meget strøm giver et 6 kWp-anlæg i Hobro?", lambda: f"Ca. {tal(PV['hobro']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS 5.3. Mod vest er det ca. {tal(PV['hobro']['vest']*6)} kWh og mod øst ca. {tal(PV['hobro']['oest']*6)} kWh.", ["pv_hobro", "pvo_hobro", "pvv_hobro"])],
})
VP_HEAT.update({
 "roenne": ("Ingen gas, men meget elvarme: opvarmningen på Bornholm",
   lambda: f"{tal(HEAT['roenne']['ELV'])} af de {tal(hs('roenne'))} beboede parcel- og rækkehuse i Bornholms Regionskommune ({hp('roenne','ELV',1)}) har elvarme – {rk(_hf('ELV'), 'roenne', 'højeste')} andel af de {nw()} byer – mod {hp('dk','ELV',1)} på landsplan. {tal(HEAT['roenne']['FJ'])} ({hp('roenne','FJ',1)}) har fjernvarme, {tal(HEAT['roenne']['VP'])} ({hp('roenne','VP',1)}) varmepumpe, {tal(HEAT['roenne']['CA'])} anden centralvarme som fx træpiller og {tal(HEAT['roenne']['CO'])} oliefyr. Kun {tal(HEAT['roenne']['CN'])} hus har naturgas."),
 "hobro": ("Olie, træpiller og gas uden for byerne: opvarmningen i Mariagerfjord",
   lambda: f"{tal(HEAT['hobro']['FJ'])} af de {tal(hs('hobro'))} beboede parcel- og rækkehuse i Mariagerfjord Kommune ({hp('hobro','FJ',1)}) har fjernvarme. {tal(HEAT['hobro']['CN'])} ({hp('hobro','CN',1)}) har naturgas, {tal(HEAT['hobro']['CO'])} ({hp('hobro','CO',1)}) oliefyr og {tal(HEAT['hobro']['CA'])} ({hp('hobro','CA',1)}) anden centralvarme som fx træpiller – {rk(_hf('CA'), 'hobro', 'højeste')} andel af de {nw()} byer. {tal(HEAT['hobro']['VP'])} ({hp('hobro','VP',1)}) har allerede varmepumpe."),
})
VP_HEAT_SRC_NEW.update({"roenne": ["rvv_fv"], "hobro": ["mfk_status"]})
VP_TOWNS.update({
 "roenne": [("Rønne", "Rønne Varme A/S (varme fra Bornholms Elproduktion og BOFA)", ["rvv_fv", "ft_pris"]),
            ("Nexø og Aakirkeby", "Bornholms Varme (BEOF)", ["beof_tilsl", "ft_pris"]),
            ("Hasle og Allinge-Sandvig", "Bornholms Varme (BEOF)", ["beof_tilsl"]),
            ("Svaneke og Gudhjem", "Bornholms Varme (BEOF)", ["beof_tilsl"]),
            ("Pedersker", "Bornholms Varme – overgangstakster frem til 2030", ["beof_takst"])],
 "hobro": [("Hobro", "Hobro Varmeværk (ca. 3.500 forbrugere)", ["df_hobro", "ft_pris"]),
           ("Hadsund", "Hadsund Fjernvarmeværk (flis og overskudsvarme)", ["mfk_vp22", "ft_pris"]),
           ("Mariager", "Mariager Fjernvarme (biomasse)", ["mfk_vp22", "ft_pris"]),
           ("Arden", "Arden Varmeværk (mest overskudsvarme fra Rockwool)", ["mfk_vp22", "ft_pris"]),
           ("Assens og Als", "Assens Fjernvarme og Als Fjernvarme", ["mfk_vp22", "ft_pris"]),
           ("Valsgaard og Hørby Kirkeby", "Fjernvarmeprojekt afventer – forventning om for lav tilslutning", ["mfk_status"])],
})
VP_TOWNS_NOTE.update({
 "roenne": "Rønne har sit eget fjernvarmeselskab, mens Bornholms Varme forsyner over 6.800 adresser i de øvrige byer fra Allinge til Aakirkeby. Landsbyer og sommerhusområder uden fjernvarme har hverken naturgas eller fjernvarme som alternativ – her er en varmepumpe det typiske skifte fra elvarme, olie eller træpiller.",
 "hobro": "Hobro, Hadsund, Mariager, Arden, Assens og Als har hver deres fjernvarmeværk. Uden for byerne ligger ca. 2.200 boliger med olie eller gas, som ifølge kommunen ikke kan tilkobles fjernvarme – her er en varmepumpe det oplagte alternativ. Tjek din adresse i varmeplanen, før du vælger.",
})
VP_XFAQ.update({
 "roenne": [("Hvor mange huse på Bornholm har elvarme?", lambda: f"{tal(HEAT['roenne']['ELV'])} af de {tal(hs('roenne'))} beboede parcel- og rækkehuse ({hp('roenne','ELV',1)}) ifølge Danmarks Statistik, 2026 – mod {hp('dk','ELV',1)} på landsplan. Har huset elpaneler uden radiatorer, er en luft til luft-varmepumpe ofte det billigste skifte; med radiatorer er det typisk en luft til vand-varmepumpe.", ["dst_bol102", "se_vp"]),
            ("Hvad koster en luft til vand-varmepumpe i Rønne?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Bornholm-pris. Til sammenligning koster et standardhus 17.526 kr. om året i fjernvarme hos Rønne Varme og 22.669 kr. hos Bornholms Varme ifølge Forsyningstilsynet.", ["se_vp", "es_vp", "ft_pris"])],
 "hobro": [("Hvor mange huse i Mariagerfjord Kommune har oliefyr eller naturgas?", lambda: f"{tal(HEAT['hobro']['CO'])} har oliefyr og {tal(HEAT['hobro']['CN'])} naturgas af de {tal(hs('hobro'))} beboede parcel- og rækkehuse ifølge Danmarks Statistik, 2026. Kommunen har opgjort, at ca. 2.200 boliger med olie eller gas ligger uden for fjernvarmeområdet.", ["dst_bol102", "mfk_status"]),
           ("Hvad koster en luft til vand-varmepumpe i Hobro?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Hobro-pris. Til sammenligning koster et standardhus 16.236 kr. om året i fjernvarme hos Hobro Varmeværk ifølge Forsyningstilsynet.", ["se_vp", "es_vp", "ft_pris"])],
})
FV_SOURCES.update({
 "roenne": [("Rønne Varme producerer ikke selv varmen til daglig: den købes hos <strong>kraftvarmeværket Bornholms Elproduktion</strong> og <strong>affaldsforbrændingen BOFA</strong>, og selskabet driver kun en reserve- og spidsbelastningscentral.", ["rvv_fv"]),
            ("Bornholms Varmes fjernvarme er ifølge BEOF <strong>99,98 % vedvarende</strong> og produceres primært på lokal halm og træflis.", ["beof_tilsl"])],
 "hobro": [("Hobro Varmeværk får i 2026 ca. <strong>15 % af varmen fra overskudsvarme</strong>, resten fra flis, en <strong>elkedel på 40 MW</strong> og fire varmepumper på i alt <strong>7,2 MW</strong>, der skulle i drift fra uge 35 i 2026.", ["df_hobro"]),
           ("Arden Varmeværk får størstedelen af varmen som <strong>overskudsvarme fra Rockwool</strong>, og Hadsund Fjernvarme modtager overskudsvarme fra Mariagerfjord Vand.", ["mfk_vp22"])],
})
FV_SHARE.update({
 "roenne": lambda: f"{hp('roenne','FJ',1)} af de beboede parcel- og rækkehuse i Bornholms Regionskommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet, mens {hp('roenne','ELV',1)} har elvarme.",
 "hobro": lambda: f"{hp('hobro','FJ',1)} af de beboede parcel- og rækkehuse i Mariagerfjord Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('hobro','CN',1)} har stadig naturgas og {hp('hobro','CO',1)} oliefyr.",
})
FV_SOURCES_H.update({"roenne": "Kraftvarme, affald og halm: her kommer varmen fra", "hobro": "Overskudsvarme, flis og elkedel i Hobro"})
_reg_age_old22 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "roenne":
        return (f"{tal(B['før 1960'])} af de beboede huse i Bornholms Regionskommune ({pct(B['før 1960'], t)}) er bygget før 1960. Mange ældre huse ligger i bevarende lokalplaner, og alle svenskehusene er omfattet af deklarationer – tjek begge dele, før du bestiller solceller.", ["brk_sol"])
    if c == "hobro":
        return (f"{tal(B['før 1960'])} af de beboede huse i Mariagerfjord Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Lokalplaner, byplanvedtægter og servitutter kan have krav til farve, materiale og blankhed på taget – også for solceller, der følger taghældningen.", ["mfk_sol"])
    return _reg_age_old22(c, kommune)

# ---------- daglig by-rutine 23. nov. 2026: Ebeltoft (DK1, Syddjurs Kommune) og Thisted (DK1, Thisted Kommune) ----------
SOL_ORDER.update({"ebeltoft": ["lokalt", "tage", "produktion", "faq", "boliger", "guides"],
                  "thisted": ["tage", "produktion", "lokalt", "boliger", "faq", "guides"]})
VP_ORDER.update({"ebeltoft": ["opvarmning", "pris", "lokalt", "lokale-byer", "faq", "guides"],
                 "thisted": ["lokalt", "lokale-byer", "opvarmning", "faq", "pris", "guides"]})
FV_ORDER.update({"ebeltoft": ["status", "priser", "varmekilder", "andel", "faq", "billigst"],
                 "thisted": ["varmekilder", "priser", "status", "billigst", "andel", "faq"]})
SOL_PROD.update({
 "ebeltoft": ("Solcelleproduktion på Djursland",
   lambda: f"PVGIS 5.3 beregner ca. {tal(PV['ebeltoft']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Ebeltoft – {rk(_PVs, 'ebeltoft', 'højeste')} værdi af de {nw()} byer på dette site. Ved den bedste hældning på {PV['ebeltoft']['opt_angle']}° bliver det ca. {tal(PV['ebeltoft']['opt'])} kWh. Et 6 kWp-anlæg giver ca. {tal(PV['ebeltoft']['syd']*6)} kWh om året, heraf ca. {tal(PV['ebeltoft']['months'][6]*6)} kWh i juli og ca. {tal(PV['ebeltoft']['months'][0]*6)} kWh i januar. Mod vest giver hver kWp ca. {tal(PV['ebeltoft']['vest'])} kWh og mod øst ca. {tal(PV['ebeltoft']['oest'])} kWh."),
 "thisted": ("Solceller ved Vesterhavet: produktion i Thy",
   lambda: f"Et sydvendt tag med 35° hældning i Thisted giver ca. {tal(PV['thisted']['syd'])} kWh pr. kWp om året ifølge PVGIS 5.3. Et anlæg på 6 kWp ender på ca. {tal(PV['thisted']['syd']*6)} kWh om året – ca. {tal(PV['thisted']['months'][5]*6)} kWh i juni, men kun ca. {tal(PV['thisted']['months'][11]*6)} kWh i december. Et vestvendt tag giver ca. {tal(PV['thisted']['vest'])} kWh pr. kWp og et østvendt ca. {tal(PV['thisted']['oest'])} kWh, så vest er det bedste alternativ, hvis du ikke har et sydvendt tag."),
})
SOL_PROD_SRC_NEW.update({"ebeltoft": ["pv_ebeltoft", "pvo_ebeltoft", "pvv_ebeltoft"], "thisted": ["pv_thisted", "pvo_thisted", "pvv_thisted"]})
SOL_ROOF.update({
 "ebeltoft": ("Fibercement, tegl og cementsten i Syddjurs",
   lambda: f"{rp('ebeltoft','06')} af parcel- og rækkehusene i Syddjurs Kommune har tag af <strong>fibercement</strong>, {rp('ebeltoft','10')} <strong>tegl</strong> og {rp('ebeltoft','08')} cementsten, og {rp('ebeltoft','12',1)} har metalplader – {rk(_rt('12'), 'ebeltoft', 'højeste')} andel af de {nw()} byer. Kommunen anbefaler paneler med antirefleksbelægning, så naboer og trafikanter ikke generes af genskin, og at du får en rådgiver til at vurdere, om tagkonstruktionen kan bære vægten. Et ældre fibercementtag bør også vurderes for asbest.",
   ["dst_bygb50", "syd_sol", "bolius_asb"]),
 "thisted": ("Flest fibercementtage på sitet: Thisted Kommune",
   lambda: f"{rp('thisted','06')} af parcel- og rækkehusene i Thisted Kommune har tag af <strong>fibercement</strong> – {rk(_rt('06'), 'thisted', 'højeste')} andel af de {nw()} byer – mens kun {rp('thisted','10')} har tegl, {rk(_rt('10'), 'thisted', 'laveste', rev=True)} andel. {rp('thisted','08')} har cementsten. Fibercementtage fra før 1984 kan indeholde asbest, så få taget vurderet, før der monteres solceller – og husk, at panelerne skal ligge plant med tagfladen, hvis du vil undgå en byggetilladelse.",
   ["dst_bygb50", "thi_sol", "bolius_asb"]),
})
SOL_HOMES.update({
 "ebeltoft": lambda: f"Syddjurs Kommune har {tal(STOCK['ebeltoft']['tot'])} beboede parcel- og rækkehuse. {pct(STOCK['ebeltoft']['B']['2000+'],STOCK['ebeltoft']['tot'])} er bygget i 2000 eller senere – {rk(_sb('2000+'), 'ebeltoft', 'højeste')} andel af de {nw()} byer – og {pct(STOCK['ebeltoft']['B']['før 1960'],STOCK['ebeltoft']['tot'])} før 1960. {pct(STOCK['ebeltoft']['ejer'],STOCK['ebeltoft']['tot'])} bebos af ejeren. Ebeltoft har {tal(town('ebeltoft','Ebeltoft'))} indbyggere, Hornslet {tal(town('ebeltoft','Hornslet'))}, Rønde {tal(town('ebeltoft','Rønde'))} og Ryomgård {tal(town('ebeltoft','Ryomgård'))}.",
 "thisted": lambda: f"Thisted Kommune har {tal(STOCK['thisted']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['thisted']['parcel'],STOCK['thisted']['tot'])} er parcelhuse. {pct(STOCK['thisted']['B']['før 1960'],STOCK['thisted']['tot'])} er bygget før 1960 og {pct(STOCK['thisted']['B']['1960-1979'],STOCK['thisted']['tot'])} i 1960-1979, mens kun {pct(STOCK['thisted']['B']['2000+'],STOCK['thisted']['tot'])} er fra 2000 eller senere. Thisted har {tal(town('thisted','Thisted'))} indbyggere, Hurup {tal(town('thisted','Hurup'))}, Hanstholm {tal(town('thisted','Hanstholm'))} og Klitmøller {tal(town('thisted','Klitmøller'))}.",
})
SOL_HOMES_SRC_NEW.update({"ebeltoft": ["dst_by3"], "thisted": ["dst_by3"]})
SOL_HOMES_H.update({"ebeltoft": "Mange nyere huse: boligerne i Syddjurs", "thisted": "Ældre parcelhuse i Thy: boligerne i Thisted Kommune"})
SOL_XFAQ.update({
 "ebeltoft": [("Hvor meget strøm giver et 6 kWp-anlæg i Ebeltoft?", lambda: f"Ca. {tal(PV['ebeltoft']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS 5.3. Mod vest er det ca. {tal(PV['ebeltoft']['vest']*6)} kWh og mod øst ca. {tal(PV['ebeltoft']['oest']*6)} kWh.", ["pv_ebeltoft", "pvo_ebeltoft", "pvv_ebeltoft"])],
 "thisted": [("Hvor meget strøm giver et 6 kWp-anlæg i Thisted?", lambda: f"Ca. {tal(PV['thisted']['syd']*6)} kWh om året på et sydvendt tag med 35° hældning ifølge PVGIS 5.3. Mod vest er det ca. {tal(PV['thisted']['vest']*6)} kWh og mod øst ca. {tal(PV['thisted']['oest']*6)} kWh.", ["pv_thisted", "pvo_thisted", "pvv_thisted"])],
})
VP_HEAT.update({
 "ebeltoft": ("Ingen naturgas, men meget elvarme: opvarmningen i Syddjurs",
   lambda: f"Danmarks Statistik registrerer ingen beboede parcel- og rækkehuse med naturgas i Syddjurs Kommune. {tal(HEAT['ebeltoft']['FJ'])} af de {tal(hs('ebeltoft'))} huse ({hp('ebeltoft','FJ',1)}) har fjernvarme, {tal(HEAT['ebeltoft']['VP'])} ({hp('ebeltoft','VP',1)}) har allerede varmepumpe – {rk(_hf('VP'), 'ebeltoft', 'højeste')} andel af de {nw()} byer – og {tal(HEAT['ebeltoft']['ELV'])} ({hp('ebeltoft','ELV',1)}) har <strong>elvarme</strong>, mod {hp('dk','ELV',1)} på landsplan. {tal(HEAT['ebeltoft']['CO'])} ({hp('ebeltoft','CO',1)}) har oliefyr og {tal(HEAT['ebeltoft']['CA'])} anden centralvarme som fx træpiller."),
 "thisted": ("Seks ud af ti med fjernvarme – men mange oliefyr i Thy",
   lambda: f"{tal(HEAT['thisted']['FJ'])} af de {tal(hs('thisted'))} beboede parcel- og rækkehuse i Thisted Kommune ({hp('thisted','FJ',1)}) har fjernvarme. {tal(HEAT['thisted']['CO'])} ({hp('thisted','CO',1)}) har <strong>oliefyr</strong> – {rk(_hf('CO'), 'thisted', 'højeste')} andel af de {nw()} byer og mod {hp('dk','CO',1)} på landsplan – og {tal(HEAT['thisted']['CA'])} ({hp('thisted','CA',1)}) anden centralvarme som fx træpiller. {tal(HEAT['thisted']['CN'])} har naturgas, og {tal(HEAT['thisted']['VP'])} ({hp('thisted','VP',1)}) har allerede varmepumpe."),
})
VP_HEAT_SRC_NEW.update({"ebeltoft": ["syd_fv"], "thisted": ["thi_varme"]})
VP_TOWNS.update({
 "ebeltoft": [("Ebeltoft", "Ebeltoft Fjernvarmeværk (primært flis)", ["ef_2026", "ft_pris"]),
              ("Rønde", "Rønde Fjernvarmeværk – udvidelse prioriteret af byrådet i 2026", ["syd_energi", "ft_pris"]),
              ("Hornslet", "Hornslet Fjernvarmeselskab", ["ft_pris"]),
              ("Ryomgård og Kolind", "Ryomgård Fjernvarmeværk og Kolind Fjernvarmeværk", ["ft_pris"]),
              ("Mørke og Thorsager", "Mørke Fjernvarmeselskab og Thorsager Fjernvarmeværk", ["ft_pris"]),
              ("Knebel og Mols", "Intet fjernvarmeværk i Forsyningstilsynets prisstatistik", ["ft_pris"])],
 "thisted": [("Thisted og Klitmøller", "Thisted Varmeforsyning (affald, halm og geotermi)", ["tvf_prod", "ft_pris"]),
             ("Hanstholm", "Hanstholm Varmeværk", ["ft_pris"]),
             ("Hurup", "Hurup Fjernvarme", ["ft_pris"]),
             ("Snedsted", "Snedsted Varmeværk", ["ft_pris", "kun_snedsted"]),
             ("Vestervig", "Vestervig Fjernvarme – planer om varmepumper og ny tank", ["dbt_vest", "ft_pris"]),
             ("Vilsund, Sundby, Koldby, Hørdum og Hundborg", "Fjernvarmeprojekt trukket tilbage", ["kun_snedsted"])],
})
VP_TOWNS_NOTE.update({
 "ebeltoft": "Syddjurs har mange små fjernvarmeværker, men intet naturgasnet. Uden for byerne – fx på Mols – er alternativet til elvarme, olie eller træpiller derfor typisk en varmepumpe. Spørg dit lokale værk, om din adresse kan tilsluttes, før du vælger.",
 "thisted": "Thisted Kommune har en række fjernvarmeværker fra Hanstholm til Hurup. I landsbyerne i Midtthy, hvor fjernvarmeprojektet er trukket tilbage, er en varmepumpe det oplagte alternativ til olie- og gasfyret. Spørg dit lokale værk, om din adresse kan tilsluttes, før du vælger.",
})
VP_XFAQ.update({
 "ebeltoft": [("Hvor mange huse i Syddjurs har elvarme?", lambda: f"{tal(HEAT['ebeltoft']['ELV'])} af de {tal(hs('ebeltoft'))} beboede parcel- og rækkehuse ({hp('ebeltoft','ELV',1)}) ifølge Danmarks Statistik, 2026 – mod {hp('dk','ELV',1)} på landsplan. Har huset elpaneler uden radiatorer, er en luft til luft-varmepumpe ofte det billigste skifte; med radiatorer er det typisk en luft til vand-varmepumpe.", ["dst_bol102", "se_vp"]),
              ("Hvad koster en luft til vand-varmepumpe i Ebeltoft?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Ebeltoft-pris. Til sammenligning koster et standardhus 14.566 kr. om året i fjernvarme hos Ebeltoft Fjernvarmeværk ifølge Forsyningstilsynet.", ["se_vp", "es_vp", "ft_pris"])],
 "thisted": [("Hvor mange huse i Thisted Kommune har oliefyr?", lambda: f"{tal(HEAT['thisted']['CO'])} af de {tal(hs('thisted'))} beboede parcel- og rækkehuse ({hp('thisted','CO',1)}) ifølge Danmarks Statistik, 2026, og {tal(HEAT['thisted']['CN'])} har naturgas. Ligger huset uden for et fjernvarmeområde, er en luft til vand-varmepumpe det typiske skifte.", ["dst_bol102"]),
             ("Hvad koster en luft til vand-varmepumpe i Thisted?", lambda: "SparEnergi angiver typisk 100.000-130.000 kr. inkl. montering, og Energisparer.dk ca. 90.000-150.000 kr. afhængigt af husets størrelse. Vi har ikke fundet kilder med en særlig Thisted-pris. Til sammenligning koster et standardhus 15.228 kr. om året i fjernvarme hos Thisted Varmeforsyning ifølge Forsyningstilsynet.", ["se_vp", "es_vp", "ft_pris"])],
})
FV_SOURCES.update({
 "ebeltoft": [("Ebeltoft Fjernvarme producerer i dag <strong>hovedparten af varmen på flis</strong>, men omstiller dele af produktionen til el og forventer investeringer for omkring <strong>80 mio. kr.</strong> over fem år – bl.a. fordi en fliskedel på 35-40 år ikke kan overholde kravene fra 2030.", ["ef_2026"]),
              ("I 2025 investerede værket i en <strong>absorptionsvarmepumpe</strong>, der genbruger varmen i røggassen, samt et solcelleanlæg og en ORC-turbine, som tilsammen forventes at dække op til 70 % af værkets eget elforbrug.", ["ef_2025"])],
 "thisted": [("Kraftvarmeværk Thisted brænder ca. <strong>50.000 tons affald</strong> om året og producerer ca. 130.000 MWh varme og 20.000 MWh el.", ["tvf_prod"]),
             ("Thisted Varmeforsyning har desuden et <strong>geotermianlæg</strong> med en boring på 1.243 m og halmvarmeanlæg, og centralerne i Hillerslev og Klitmøller er fusioneret ind i selskabet.", ["tvf_prod"])],
})
FV_SHARE.update({
 "ebeltoft": lambda: f"{hp('ebeltoft','FJ',1)} af de beboede parcel- og rækkehuse i Syddjurs Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Ingen har naturgas, mens {hp('ebeltoft','ELV',1)} har elvarme og {hp('ebeltoft','VP',1)} varmepumpe.",
 "thisted": lambda: f"{hp('thisted','FJ',1)} af de beboede parcel- og rækkehuse i Thisted Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. {hp('thisted','CO',1)} har oliefyr og {hp('thisted','CN',1)} naturgas.",
})
FV_SOURCES_H.update({"ebeltoft": "Flis, røggas og egen strøm: her kommer varmen fra", "thisted": "Affald, halm og geotermi i Thisted"})
_reg_age_old23 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "ebeltoft":
        return (f"{tal(B['før 1960'])} af de beboede huse i Syddjurs Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Lokalplaner, byplanvedtægter og tinglyste deklarationer kan regulere eller forbyde solceller – også på et parcelhus, hvor der ellers ikke kræves byggetilladelse.", ["syd_sol"])
    if c == "thisted":
        return (f"{tal(B['før 1960'])} af de beboede huse i Thisted Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Er dit hus fredet eller bevaringsværdigt, gælder undtagelsen for solceller ikke – og en lokalplan kan fx kræve, at taget fremstår med rød tegl.", ["thi_sol"])
    return _reg_age_old23(c, kommune)


# ---------- dry-run 25. nov. 2026: Frederiksberg ----------
SOL_ORDER.update({
 "frederiksberg": ["boliger", "tage", "lokalt", "faq", "produktion", "guides"],
})
FV_ORDER.update({
 "frederiksberg": ["status", "opvarmning", "priser", "lokalt", "andel", "billigst", "lokale-byer", "faq", "varmekilder"],
})
SOL_PROD.update({
 "frederiksberg": ("Solceller på Frederiksberg: mod syd, øst eller vest",
   lambda: f"PVGIS 5.3 beregner ca. {tal(PV['frederiksberg']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning på Frederiksberg (et 6 kWp-anlæg giver ca. {tal(PV['frederiksberg']['syd']*6)} kWh/år). Mod øst giver det ca. {tal(PV['frederiksberg']['oest'])} og mod vest ca. {tal(PV['frederiksberg']['vest'])} kWh pr. kWp – vigtigt, fordi kommunen på bevaringsværdige bygninger peger på placering mod gård- eller havesiden."),
})
SOL_PROD_SRC_NEW.update({"frederiksberg": ["pv_frederiksberg", "pvo_frederiksberg", "pvv_frederiksberg", "frb_bev"]})
SOL_ROOF.update({
 "frederiksberg": ("Tegltage dominerer på Frederiksberg",
   lambda: f"{rp('frederiksberg','10')} af parcel- og rækkehusene i Frederiksberg Kommune har <strong>tegltag</strong> ({rk(lambda x: ROOF[x]['T']['10'] / ROOF[x]['tot'], 'frederiksberg', 'højeste')} andel af de {nw()} byer, mod {rp('dk','10')} på landsplan), mens {rp('frederiksberg','06')} har fibercement og {pct(_flat('frederiksberg'), ROOF['frederiksberg']['tot'])} fladt tag eller tagpap. Kommunen stiller krav om, at solceller integreres nænsomt i tagfladen – fx nedfældet på skrå tage.",
   ["dst_bygb50", "frb_sol"]),
})
SOL_HOMES.update({
 "frederiksberg": lambda: f"Frederiksberg Kommune har {tal(STOCK['frederiksberg']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['frederiksberg']['B']['før 1960'], STOCK['frederiksberg']['tot'])} er bygget før 1960 ({rk(lambda x: STOCK[x]['B']['før 1960'] / STOCK[x]['tot'], 'frederiksberg', 'højeste')} andel af de {nw()} byer, mod {pct(STOCK['dk']['B']['før 1960'], STOCK['dk']['tot'])} på landsplan). {pct(STOCK['frederiksberg']['raekke'], STOCK['frederiksberg']['tot'])} er række-, kæde- eller dobbelthuse, og kommunen vurderer bevaringsværdi og arkitektur i hver enkelt byggesag.",
})
SOL_HOMES_SRC_NEW.update({"frederiksberg": ["frb_sol", "frb_bev"]})
SOL_HOMES_H.update({"frederiksberg": "Ældre villaer og rækkehuse på Frederiksberg"})
SOL_XFAQ.update({
 "frederiksberg": [("Hvor mange huse på Frederiksberg har tegltag?", lambda: f"{tal(ROOF['frederiksberg']['T']['10'])} af de {tal(ROOF['frederiksberg']['tot'])} parcel- og rækkehuse med oplyst tagdækning ({rp('frederiksberg','10')}) har tegltag ifølge Danmarks Statistik (BYGB50, 2026), og {pct(STOCK['frederiksberg']['B']['før 1960'], STOCK['frederiksberg']['tot'])} af husene er bygget før 1960.", ["dst_bygb50", "dst_bol101"])],
})
VP_HEAT.update({
 "frederiksberg": ("97,6 % af husene på Frederiksberg har fjernvarme",
   lambda: f"{hp('frederiksberg','FJ',1)} af de {tal(hs('frederiksberg'))} beboede parcel- og rækkehuse i Frederiksberg Kommune har fjernvarme, mod {hp('dk','FJ')} på landsplan. Kun {tal(HEAT['frederiksberg']['CO'])} har oliefyr, {tal(HEAT['frederiksberg']['ELV'])} elvarme og {tal(HEAT['frederiksberg']['VP'])} varmepumpe, og Danmarks Statistik registrerer 0 huse med naturgas."),
})
VP_HEAT_SRC_NEW.update({"frederiksberg": ["frb_fv_varme"]})
VP_TOWNS.update({
 "frederiksberg": [("Hele kommunen", "99 % af alle boliger på Frederiksberg har fjernvarme via Frederiksberg Forsyning", ["frb_fv_varme"]),
                   ("Større ejendomme og nybyggeri", "CTR-fjernvarme med mindst 85 % fossilfri produktion", ["frb_fv_varme"])],
})
VP_TOWNS_NOTE.update({
 "frederiksberg": "Når 97,6 % af parcel- og rækkehusene allerede har fjernvarme og prisen ligger under landsgennemsnittet, er en varmepumpe sjældent rentabel som erstatning – den er primært relevant for de få boliger med elvarme eller oliefyr.",
})
VP_XFAQ.update({
 "frederiksberg": [("Hvor mange huse på Frederiksberg har ikke fjernvarme?", lambda: f"Kun {tal(hs('frederiksberg') - HEAT['frederiksberg']['FJ'])} af {tal(hs('frederiksberg'))} beboede parcel- og rækkehuse ({pct(hs('frederiksberg') - HEAT['frederiksberg']['FJ'], hs('frederiksberg'), 1)}) ifølge Danmarks Statistik, 2026. Heraf har {tal(HEAT['frederiksberg']['CO'])} oliefyr, {tal(HEAT['frederiksberg']['ELV'])} elvarme og {tal(HEAT['frederiksberg']['VP'])} varmepumpe.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "frederiksberg": [("<strong>CTR-transmissionsnettet:</strong> Frederiksberg Forsyning køber fjernvarme via Centralkommunernes Transmissionsselskab fra hovedstadsområdets kraftvarmeværker og affaldsanlæg.", ["frb_fv_varme"]),
                   ("<strong>Mindst 85 % fossilfri:</strong> produktionen er baseret på bl.a. træpiller, halmpiller, affald og geotermi; målet i forsyningens miljødeklaration er løbende udfasning af fossile brændsler.", ["frb_fv_varme", "frb_fv_miljoe"])],
})
FV_SHARE.update({
 "frederiksberg": lambda: f"{hp('frederiksberg','FJ',1)} af de beboede parcel- og rækkehuse i Frederiksberg Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Det efterlader kun {tal(hs('frederiksberg') - HEAT['frederiksberg']['FJ'])} huse med anden opvarmning, heraf {tal(HEAT['frederiksberg']['VP'])} med varmepumpe.",
})
FV_SOURCES_H.update({"frederiksberg": "CTR-fjernvarme fra fossilfrie brændsler"})
_reg_age_old24 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "frederiksberg":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Frederiksberg Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. På Frederiksberg skal du altid søge byggetilladelse til solceller, og kommunen vurderer bevaringsværdi og tagfladens arkitektur i hver enkelt sag.", ["frb_sol", "frb_bev"])
    return _reg_age_old24(c, kommune)


# ---------- daglig by-rutine 25. nov. 2026: Gentofte ----------
SOL_ORDER.update({
 "gentofte": ["tage", "boliger", "produktion", "lokalt", "faq", "guides"],
})
VP_ORDER.update({
 "gentofte": ["opvarmning", "lokale-byer", "pris", "lokalt", "faq", "guides"],
})
FV_ORDER.update({
 "gentofte": ["status", "varmekilder", "priser", "andel", "billigst", "faq"],
})
SOL_PROD.update({
 "gentofte": ("Solindstråling i Gentofte: syd, øst og vest",
  lambda: f"PVGIS 5.3 beregner ca. {tal(PV['gentofte']['syd'])} kWh pr. kWp om året på et sydvendt 35°-tag i Gentofte – ca. {tal(PV['gentofte']['syd']*6)} kWh om året for et 6 kWp-anlæg, toppende med ca. {tal(PV['gentofte']['months'][4]*6)} kWh i maj og {tal(PV['gentofte']['months'][5]*6)} kWh i juni. Et vestvendt tag giver ca. {tal(PV['gentofte']['vest'])} kWh pr. kWp og et østvendt ca. {tal(PV['gentofte']['oest'])} kWh pr. kWp, mens optimal hældning på {PV['gentofte']['opt_angle']}° mod syd giver ca. {tal(PV['gentofte']['opt'])} kWh."),
})
SOL_PROD_SRC_NEW.update({"gentofte": ["pv_gentofte", "pvo_gentofte", "pvv_gentofte"]})
SOL_ROOF.update({
 "gentofte": ("Næsten to ud af tre huse i Gentofte har tegltag",
  lambda: f"{rp('gentofte','10')} af parcel- og rækkehusene i Gentofte Kommune har <strong>tegltag</strong> – {rk(lambda x: ROOF[x]['T']['10'] / ROOF[x]['tot'], 'gentofte', 'højeste')} andel af de {nw()} byer, mod {rp('dk','10')} på landsplan – mens {rp('gentofte','04')} har tagpap med hældning og kun {rp('gentofte','06')} fibercement ({rk(lambda x: ROOF[x]['T']['06'] / ROOF[x]['tot'], 'gentofte', 'laveste', rev=True)} andel på sitet). På bevaringsværdige huse kræver solceller altid tilladelse via en planmæssig forespørgsel.",
  ["dst_bygb50", "gen_sol_byg", "gen_bev"]),
})
SOL_HOMES.update({
 "gentofte": lambda: f"Gentofte Kommune tæller {tal(STOCK['gentofte']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['gentofte']['B']['før 1960'], STOCK['gentofte']['tot'])} er opført før 1960 ({rk(lambda x: STOCK[x]['B']['før 1960'] / STOCK[x]['tot'], 'gentofte', 'højeste')} andel af de {nw()} byer, mod {pct(STOCK['dk']['B']['før 1960'], STOCK['dk']['tot'])} i hele landet). {pct(STOCK['gentofte']['ejer'], STOCK['gentofte']['tot'])} er ejerboliger, og {pct(STOCK['gentofte']['raekke'], STOCK['gentofte']['tot'])} er række-, kæde- eller dobbelthuse.",
})
SOL_HOMES_SRC_NEW.update({"gentofte": ["gen_bev"]})
SOL_HOMES_H.update({"gentofte": "Klassiske villaer før 1960 i Gentofte"})
SOL_XFAQ.update({
 "gentofte": [("Hvor mange villaer i Gentofte har tegltag?", lambda: f"{tal(ROOF['gentofte']['T']['10'])} af de {tal(ROOF['gentofte']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('gentofte','10')}) har tegltag ifølge Danmarks Statistik (BYGB50, 2026), og {pct(STOCK['gentofte']['B']['før 1960'], STOCK['gentofte']['tot'])} af husene er bygget før 1960.", ["dst_bygb50", "dst_bol101"])],
})
VP_HEAT.update({
 "gentofte": ("Hvert fjerde hus i Gentofte har stadig naturgas",
  lambda: f"{tal(HEAT['gentofte']['FJ'])} af de {tal(hs('gentofte'))} beboede parcel- og rækkehuse i Gentofte Kommune ({hp('gentofte','FJ',1)}) har fjernvarme, men {tal(HEAT['gentofte']['CN'])} huse ({hp('gentofte','CN',1)}) varmer stadig med <strong>naturgas</strong>, {tal(HEAT['gentofte']['CO'])} med oliefyr og {tal(HEAT['gentofte']['ELV'])} med elvarme. {tal(HEAT['gentofte']['VP'])} huse ({hp('gentofte','VP',1)}) har allerede varmepumpe."),
})
VP_HEAT_SRC_NEW.update({"gentofte": ["gen_forsyning", "gen_niras"]})
VP_TOWNS.update({
 "gentofte": [("Eksisterende fjernvarmeområder", "Gentofte Gladsaxe Fjernvarme (tilslutningsbidrag 90.000 kr. inkl. moms i 2026)", ["gen_forsyning", "gen_fv_tilslut"]),
              ("Delområder 4.6, 4.7, 4.8 og 5.4–5.8", "Fjernvarmeudbygning aflyst 22. juni 2026; omklassificeret til luft til vand-varmepumper", ["gen_forsyning", "gen_niras"]),
              ("Igangværende udbygningsområder", "Gentofte Gladsaxe Fjernvarme (kampagnetilslutning 0 kr. i særlige områder)", ["gen_fv_tilslut"])],
})
VP_TOWNS_NOTE.update({
 "gentofte": "Efter kommunalbestyrelsens beslutning den 22. juni 2026 om at stoppe fjernvarme i otte ikke-igangsatte delområder skal husejere dér som udgangspunkt skifte fra gasfyr til individuel varmepumpe. Bor du i et igangværende eller eksisterende område, kan du slå din adresse op hos Gentofte Gladsaxe Fjernvarme.",
})
VP_XFAQ.update({
 "gentofte": [("Hvor mange huse i Gentofte har naturgas i dag?", lambda: f"{tal(HEAT['gentofte']['CN'])} af {tal(hs('gentofte'))} beboede parcel- og rækkehuse ({hp('gentofte','CN',1)}) ifølge Danmarks Statistik, 2026. Desuden har {tal(HEAT['gentofte']['CO'])} huse oliefyr og {tal(HEAT['gentofte']['ELV'])} elvarme.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "gentofte": [("<strong>CTR og 94 % fossilfri brændsler:</strong> Gentofte Fjernvarme køber varmen gennem Centralkommunernes Transmissionsselskab. I miljødeklarationen for 2024 kom 37,2 % fra træpiller, 30,3 % fra flis, 23,0 % fra bioaffald, 2,3 % fra halm og 1,9 % fra biogas.", ["gen_fv_miljoe"]),
              ("<strong>Store centrale varmepumper på vej:</strong> Gentofte Gladsaxe Fjernvarme arbejder sammen med CTR om yderligere vedvarende kilder, herunder store varmepumper.", ["gen_fv_miljoe", "gen_forsyning"])],
})
FV_SHARE.update({
 "gentofte": lambda: f"{hp('gentofte','FJ',1)} af de beboede parcel- og rækkehuse i Gentofte Kommune har fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('gentofte','CN',1)} stadig fyrer med naturgas.",
})
FV_SOURCES_H.update({"gentofte": "CTR-varme og 94 % fossilfrie brændsler i Gentofte"})
_reg_age_old25 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "gentofte":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Gentofte Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. På almindelige huse kræver solceller normalt ikke tilladelse, men på bevaringsværdige bygninger skal du altid søge som en planmæssig forespørgsel i Byg- og Miljøportalen.", ["gen_sol_byg", "gen_bev"])
    return _reg_age_old25(c, kommune)

# ---------- daglig by-rutine 26. nov. 2026: Hvidovre og Hørsholm ----------
SOL_ORDER.update({
 "hvidovre": ["produktion", "tage", "boliger", "lokalt", "faq", "guides"],
 "hoersholm": ["boliger", "tage", "produktion", "lokalt", "faq", "guides"],
})
VP_ORDER.update({
 "hvidovre": ["lokale-byer", "opvarmning", "pris", "lokalt", "faq", "guides"],
 "hoersholm": ["opvarmning", "pris", "lokale-byer", "lokalt", "faq", "guides"],
})
FV_ORDER.update({
 "hvidovre": ["status", "priser", "varmekilder", "andel", "billigst", "faq"],
 "hoersholm": ["status", "varmekilder", "andel", "priser", "billigst", "faq"],
})
SOL_PROD.update({
 "hvidovre": ("Hvidovres solindstråling: sydtag, øst-vest og optimal hældning",
  lambda: f"I Hvidovre giver et sydvendt tag med 35° hældning ifølge PVGIS 5.3 ca. {tal(PV['hvidovre']['syd'])} kWh pr. kWp om året. Et 6 kWp-anlæg når dermed ca. {tal(PV['hvidovre']['syd']*6)} kWh, med ca. {tal(PV['hvidovre']['months'][4]*6)} kWh i maj og {tal(PV['hvidovre']['months'][5]*6)} kWh i juni. Vender taget mod vest, falder udbyttet til ca. {tal(PV['hvidovre']['vest'])} kWh pr. kWp, og mod øst er det ca. {tal(PV['hvidovre']['oest'])} kWh. Den optimale hældning på {PV['hvidovre']['opt_angle']}° mod syd giver ca. {tal(PV['hvidovre']['opt'])} kWh pr. kWp."),
 "hoersholm": ("Solindstråling i Hørsholm: hvad et sydtag og et østvesttag giver",
  lambda: f"PVGIS 5.3 beregner for Hørsholm ca. {tal(PV['hoersholm']['syd'])} kWh pr. kWp om året på et sydvendt 35°-tag, altså ca. {tal(PV['hoersholm']['syd']*6)} kWh om året for 6 kWp. Produktionen topper i maj (ca. {tal(PV['hoersholm']['months'][4]*6)} kWh) og juni (ca. {tal(PV['hoersholm']['months'][5]*6)} kWh). Et vestvendt tag giver ca. {tal(PV['hoersholm']['vest'])} kWh pr. kWp, et østvendt ca. {tal(PV['hoersholm']['oest'])} kWh, og den optimale hældning på {PV['hoersholm']['opt_angle']}° mod syd ca. {tal(PV['hoersholm']['opt'])} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"hvidovre": ["pv_hvidovre", "pvo_hvidovre", "pvv_hvidovre"], "hoersholm": ["pv_hoersholm", "pvo_hoersholm", "pvv_hoersholm"]})
SOL_ROOF.update({
 "hvidovre": ("Mere end hvert fjerde hus i Hvidovre har fibercementtag",
  lambda: f"{rp('hvidovre','06')} af parcel- og rækkehusene i Hvidovre Kommune har <strong>fibercementtag inkl. asbest</strong> mod {rp('dk','06')} på landsplan, mens {rp('hvidovre','10')} har tegl, {rp('hvidovre','08')} cementsten, {rp('hvidovre','04')} tagpap med hældning og {rp('hvidovre','02')} built-up. Har taget asbestholdig fibercement, kræver monteringen forsigtighed.",
  ["dst_bygb50", "bolius_asb"]),
 "hoersholm": ("Næsten hvert andet hus i Hørsholm har tegltag",
  lambda: f"{rp('hoersholm','10')} af parcel- og rækkehusene i Hørsholm Kommune har <strong>tegltag</strong> mod {rp('dk','10')} på landsplan, {rp('hoersholm','06')} har fibercement inkl. asbest, {rp('hoersholm','02')} built-up og {rp('hoersholm','04')} tagpap med hældning. Kræver en lokalplan, at solceller er integreret i tagfladen, er tagtypen afgørende for monteringen.",
  ["dst_bygb50", "hsm_sol"]),
})
SOL_HOMES.update({
 "hvidovre": lambda: f"Hvidovre Kommune tæller {tal(STOCK['hvidovre']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['hvidovre']['B']['før 1960'], STOCK['hvidovre']['tot'])} er opført før 1960 og {pct(STOCK['hvidovre']['B']['1960-1979'], STOCK['hvidovre']['tot'])} i 1960–79. {pct(STOCK['hvidovre']['ejer'], STOCK['hvidovre']['tot'])} er ejerboliger, og {pct(STOCK['hvidovre']['raekke'], STOCK['hvidovre']['tot'])} er række-, kæde- eller dobbelthuse mod {pct(STOCK['dk']['raekke'], STOCK['dk']['tot'])} på landsplan.",
 "hoersholm": lambda: f"Hørsholm Kommune har {tal(STOCK['hoersholm']['tot'])} beboede parcel- og rækkehuse. {pct(STOCK['hoersholm']['B']['1960-1979'], STOCK['hoersholm']['tot'])} er opført i 1960–79, {pct(STOCK['hoersholm']['B']['før 1960'], STOCK['hoersholm']['tot'])} før 1960 og {pct(STOCK['hoersholm']['B']['1980-1999'], STOCK['hoersholm']['tot'])} i 1980–99. {pct(STOCK['hoersholm']['ejer'], STOCK['hoersholm']['tot'])} er ejerboliger, og {pct(STOCK['hoersholm']['raekke'], STOCK['hoersholm']['tot'])} er række-, kæde- eller dobbelthuse.",
})
SOL_HOMES_SRC_NEW.update({"hvidovre": ["hvi_bev"], "hoersholm": ["hsm_bev"]})
SOL_HOMES_H.update({"hvidovre": "Parcel- og rækkehuse i Hvidovre: bevaringsværdi og alder", "hoersholm": "Parcelhuse fra 1960'erne og 70'erne i Hørsholm"})
SOL_XFAQ.update({
 "hvidovre": [("Hvor mange huse i Hvidovre har fibercementtag?", lambda: f"{tal(ROOF['hvidovre']['T']['06'])} af de {tal(ROOF['hvidovre']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('hvidovre','06')}) har fibercement inkl. asbest ifølge Danmarks Statistik (BYGB50, 2026).", ["dst_bygb50"])],
 "hoersholm": [("Hvor mange huse i Hørsholm har tegltag?", lambda: f"{tal(ROOF['hoersholm']['T']['10'])} af de {tal(ROOF['hoersholm']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('hoersholm','10')}) har tegltag ifølge Danmarks Statistik (BYGB50, 2026).", ["dst_bygb50"])],
})
VP_HEAT.update({
 "hvidovre": ("Næsten halvdelen af husene i Hvidovre varmes stadig med naturgas",
  lambda: f"{tal(HEAT['hvidovre']['FJ'])} af de {tal(hs('hvidovre'))} beboede parcel- og rækkehuse i Hvidovre Kommune ({hp('hvidovre','FJ',1)}) har fjernvarme, mens {tal(HEAT['hvidovre']['CN'])} huse ({hp('hvidovre','CN',1)}) varmer med <strong>naturgas</strong>, {tal(HEAT['hvidovre']['VP'])} ({hp('hvidovre','VP',1)}) med varmepumpe, {tal(HEAT['hvidovre']['ELV'])} med elvarme og {tal(HEAT['hvidovre']['CO'])} med oliefyr."),
 "hoersholm": ("Over halvdelen af husene i Hørsholm har stadig naturgas",
  lambda: f"{tal(HEAT['hoersholm']['CN'])} af de {tal(hs('hoersholm'))} beboede parcel- og rækkehuse i Hørsholm Kommune ({hp('hoersholm','CN',1)}) varmer med <strong>naturgas</strong>, mens {tal(HEAT['hoersholm']['FJ'])} ({hp('hoersholm','FJ',1)}) har fjernvarme, {tal(HEAT['hoersholm']['VP'])} ({hp('hoersholm','VP',1)}) varmepumpe, {tal(HEAT['hoersholm']['ELV'])} elvarme og {tal(HEAT['hoersholm']['CO'])} oliefyr."),
})
VP_HEAT_SRC_NEW.update({"hvidovre": ["hvi_varmeplan", "hvi_groen"], "hoersholm": ["hsm_varme"]})
VP_TOWNS.update({
 "hvidovre": [("Hvidovre (kommunens del af hovedstadsområdet)", "Fjernvarme fra FD Hvidovre og Avedøre Fjernvarme; flere områder udbygges", ["hvi_fv", "hvi_hfs"]),
              ("Nymarken og Mågeparken", "Udbygningsområde hos Hvidovre Fjernvarme (nyhedsbreve november 2026)", ["hvi_fv"]),
              ("Strandmark Nord", "Udbygningsområde hos Hvidovre Fjernvarme (nyhedsbrev november 2026)", ["hvi_fv"]),
              ("Avedøre Landsby", "Udbygningsområde hos Hvidovre Fjernvarme", ["hvi_fv"])],
 "hoersholm": [("Hørsholm-byområdet (delen i Hørsholm Kommune)", "Norfors; nye områder ikke længere på vej – kommunen arbejder for at konvertere gasområder til fjernvarme inden 2035", ["hsm_varme"]),
               ("Eksisterende Norfors-områder", "Uforpligtende tilbud hos Norfors for adresser i områder med fjernvarme", ["hsm_nf"]),
               ("Områder uden fjernvarme", "Projektforslaget om nye områder er trukket tilbage; varmepumpe er den vej, kommunen peger på", ["hsm_varme"])],
})
VP_TOWNS_NOTE.update({
 "hvidovre": "Hvidovre Kommune har kun ét byområde i Danmarks Statistiks opgørelse, så indbyggertallet gælder byområdet og opvarmningstallene hele kommunen. Hvilke veje der får fjernvarme først, afgør udbygningsplanen hos Hvidovre Fjernvarme – spørg dem, før du vælger anden varmekilde.",
 "hoersholm": "Hørsholm-byområdet strækker sig ind i Rudersdal og Fredensborg Kommune. Danmarks Statistik opgør 48.797 indbyggere i alt, hvoraf 24.833 bor i Hørsholm Kommune. Opvarmningstallene gælder hele Hørsholm Kommune. Om din adresse er udlagt til fjernvarme, ser du på kommunens varmeplanskort.",
})
VP_XFAQ.update({
 "hvidovre": [("Hvor mange huse i Hvidovre har varmepumpe?", lambda: f"{tal(HEAT['hvidovre']['VP'])} af {tal(hs('hvidovre'))} beboede parcel- og rækkehuse ({hp('hvidovre','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['hvidovre']['CN'])} ({hp('hvidovre','CN',1)}) har naturgas.", ["dst_bol102"])],
 "hoersholm": [("Hvor mange huse i Hørsholm har varmepumpe?", lambda: f"{tal(HEAT['hoersholm']['VP'])} af {tal(hs('hoersholm'))} beboede parcel- og rækkehuse ({hp('hoersholm','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, og {tal(HEAT['hoersholm']['CN'])} ({hp('hoersholm','CN',1)}) har naturgas.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "hvidovre": [("<strong>Fordelingsselskab:</strong> Hvidovre Fjernvarmeselskab, stiftet i 1984 og ejet af kommunen og distributionsselskaberne, tager sig af nyanlæg, finansiering og køb og salg af varme. Planen er, at hele Hvidovre konverteres til fjernvarmeområde.", ["hvi_hfs"]),
              ("<strong>Spidslastcentral i Avedøre:</strong> Avedøre Fjernvarmes kedler på Rebslagerporten sættes i drift, når der er behov, og centralen har status som spidslastcentral for vestegnens fjernvarmeforsyning.", ["hvi_ave_om"]),
              ("<strong>Miljødeklarationer:</strong> Avedøre Fjernvarme har offentliggjort miljødeklarationer for 2022–2025, og Hvidovre Fjernvarmeselskab har en miljødeklaration på sin side.", ["hvi_ave_om", "hvi_hfs"])],
 "hoersholm": [("<strong>Usserødværket:</strong> værket leverer varmen til Norfors' fjernvarmeområder, og usikkerheden om værkets fremtid påvirker udrulningen af fjernvarme i Hørsholm og nabokommunerne.", ["hsm_varme"]),
               ("<strong>Fire forsyningsområder:</strong> Norfors Fjernvarme består af sammenhængende områder i Hørsholm, Rudersdal, Fredensborg og Allerød Kommune.", ["hsm_nf"])],
})
FV_SHARE.update({
 "hvidovre": lambda: f"Fjernvarme findes i {hp('hvidovre','FJ',1)} af de beboede parcel- og rækkehuse i Hvidovre Kommune (landet: {hp('dk','FJ',1)}), og {hp('hvidovre','CN',1)} fyrer stadig med naturgas.",
 "hoersholm": lambda: f"I Hørsholm Kommune har {hp('hoersholm','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme mod {hp('dk','FJ',1)} på landsplan, og {hp('hoersholm','CN',1)} bruger naturgas.",
})
FV_SOURCES_H.update({"hvidovre": "Fordelingsselskab og spidslast: sådan leveres varmen i Hvidovre", "hoersholm": "Usserødværket og Norfors' fire forsyningsområder"})
_reg_age_old26 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "hvidovre":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Hvidovre Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Næsten alle ejendomme er omfattet af en lokalplan eller byplanvedtægt, så tjek planen for din adresse og om huset er bevaringsværdigt, før du bestiller solceller.", ["hvi_bygg", "hvi_bev"])
    if c == "hoersholm":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Hørsholm Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. På huse udpeget som bevaringsværdige i Temalokalplan 143 skal kommunen godkende ændringer af husets ydre, så spørg kommunen, før solceller kommer på et sådant tag.", ["hsm_bev"])
    return _reg_age_old26(c, kommune)

# ---------- daglig by-rutine 27. nov. 2026: Rødovre og Ballerup ----------
SOL_ORDER.update({
 "roedovre": ["tage", "boliger", "produktion", "lokalt", "faq", "guides"],
 "ballerup": ["boliger", "produktion", "tage", "lokalt", "faq", "guides"],
})
VP_ORDER.update({
 "roedovre": ["opvarmning", "lokale-byer", "pris", "lokalt", "faq", "guides"],
 "ballerup": ["pris", "opvarmning", "lokale-byer", "lokalt", "faq", "guides"],
})
FV_ORDER.update({
 "roedovre": ["status", "andel", "priser", "varmekilder", "billigst", "faq"],
 "ballerup": ["priser", "status", "varmekilder", "andel", "billigst", "faq"],
})
SOL_PROD.update({
 "roedovre": ("Solindstråling i Rødovre: sydtag, øst-vest og optimal vinkel",
  lambda: f"PVGIS 5.3 giver for Rødovre ca. {tal(PV['roedovre']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så et 6 kWp-anlæg når ca. {tal(PV['roedovre']['syd']*6)} kWh. Maj giver ca. {tal(PV['roedovre']['months'][4]*6)} kWh og juni ca. {tal(PV['roedovre']['months'][5]*6)} kWh, mens december kun giver ca. {tal(PV['roedovre']['months'][11]*6)} kWh. Et vestvendt tag giver ca. {tal(PV['roedovre']['vest'])} kWh pr. kWp, et østvendt ca. {tal(PV['roedovre']['oest'])} kWh, og den optimale hældning på {PV['roedovre']['opt_angle']}° mod syd giver ca. {tal(PV['roedovre']['opt'])} kWh pr. kWp."),
 "ballerup": ("Hvad giver solen i Ballerup? Syd, øst-vest og optimal hældning",
  lambda: f"Ifølge PVGIS 5.3 producerer et sydvendt 35°-tag i Ballerup ca. {tal(PV['ballerup']['syd'])} kWh pr. kWp om året. Med 6 kWp bliver det ca. {tal(PV['ballerup']['syd']*6)} kWh, heraf ca. {tal(PV['ballerup']['months'][4]*6)} kWh i maj og ca. {tal(PV['ballerup']['months'][5]*6)} kWh i juni. Vest giver ca. {tal(PV['ballerup']['vest'])} kWh pr. kWp, øst ca. {tal(PV['ballerup']['oest'])} kWh, og med den optimale hældning på {PV['ballerup']['opt_angle']}° mod syd ca. {tal(PV['ballerup']['opt'])} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"roedovre": ["pv_roedovre", "pvo_roedovre", "pvv_roedovre"], "ballerup": ["pv_ballerup", "pvo_ballerup", "pvv_ballerup"]})
SOL_ROOF.update({
 "roedovre": ("Mere end fire ud af ti huse i Rødovre har tegltag",
  lambda: f"{rp('roedovre','10')} af parcel- og rækkehusene i Rødovre Kommune har <strong>tegltag</strong> mod {rp('dk','10')} på landsplan, {rp('roedovre','06')} har fibercement inkl. asbest, {rp('roedovre','08')} cementsten, {rp('roedovre','04')} tagpap med hældning og {rp('roedovre','02')} built-up. Kommunens retningslinjer vil have anlæg, der følger tagfladens hældning og har tagets farve, så tagtypen har betydning for, hvordan anlægget skal se ud.",
  ["dst_bygb50", "rod_sol"]),
 "ballerup": ("Næsten hvert tredje hus i Ballerup har fibercementtag",
  lambda: f"{rp('ballerup','06')} af parcel- og rækkehusene i Ballerup Kommune har <strong>fibercementtag inkl. asbest</strong> mod {rp('dk','06')} på landsplan, {rp('ballerup','10')} har tegl, {rp('ballerup','08')} cementsten, {rp('ballerup','04')} tagpap med hældning og {rp('ballerup','02')} built-up. Har taget asbestholdig fibercement, kræver monteringen forsigtighed.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "roedovre": lambda: f"Rødovre Kommune tæller {tal(STOCK['roedovre']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['roedovre']['B']['før 1960'], STOCK['roedovre']['tot'])} er opført før 1960 og {pct(STOCK['roedovre']['B']['1960-1979'], STOCK['roedovre']['tot'])} i 1960–79. {pct(STOCK['roedovre']['ejer'], STOCK['roedovre']['tot'])} er ejerboliger, og {pct(STOCK['roedovre']['raekke'], STOCK['roedovre']['tot'])} er række-, kæde- eller dobbelthuse mod {pct(STOCK['dk']['raekke'], STOCK['dk']['tot'])} på landsplan.",
 "ballerup": lambda: f"Ballerup Kommune har {tal(STOCK['ballerup']['tot'])} beboede parcel- og rækkehuse. {pct(STOCK['ballerup']['B']['1960-1979'], STOCK['ballerup']['tot'])} er opført i 1960–79, {pct(STOCK['ballerup']['B']['1980-1999'], STOCK['ballerup']['tot'])} i 1980–99 og kun {pct(STOCK['ballerup']['B']['før 1960'], STOCK['ballerup']['tot'])} før 1960. {pct(STOCK['ballerup']['ejer'], STOCK['ballerup']['tot'])} er ejerboliger, og {pct(STOCK['ballerup']['raekke'], STOCK['ballerup']['tot'])} er række-, kæde- eller dobbelthuse.",
})
SOL_HOMES_SRC_NEW.update({"roedovre": ["rod_bev"], "ballerup": ["bal_bev"]})
SOL_HOMES_H.update({"roedovre": "Rækkehuse og SAVE-værdier i Rødovre", "ballerup": "Over halvdelen af husene i Ballerup er fra 1960'erne og 70'erne"})
SOL_XFAQ.update({
 "roedovre": [("Hvor mange huse i Rødovre har tegltag?", lambda: f"{tal(ROOF['roedovre']['T']['10'])} af de {tal(ROOF['roedovre']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('roedovre','10')}) har tegltag ifølge Danmarks Statistik (BYGB50, 2026).", ["dst_bygb50"])],
 "ballerup": [("Hvor mange huse i Ballerup har fibercementtag?", lambda: f"{tal(ROOF['ballerup']['T']['06'])} af de {tal(ROOF['ballerup']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('ballerup','06')}) har fibercement inkl. asbest ifølge Danmarks Statistik (BYGB50, 2026).", ["dst_bygb50"])],
})
VP_HEAT.update({
 "roedovre": ("Over halvdelen af husene i Rødovre varmes med naturgas",
  lambda: f"{tal(HEAT['roedovre']['CN'])} af de {tal(hs('roedovre'))} beboede parcel- og rækkehuse i Rødovre Kommune ({hp('roedovre','CN',1)}) varmer med <strong>naturgas</strong>, mens {tal(HEAT['roedovre']['FJ'])} ({hp('roedovre','FJ',1)}) har fjernvarme, {tal(HEAT['roedovre']['VP'])} ({hp('roedovre','VP',1)}) varmepumpe, {tal(HEAT['roedovre']['ELV'])} elvarme og {tal(HEAT['roedovre']['CO'])} oliefyr."),
 "ballerup": ("Næsten to tredjedele af husene i Ballerup fyrer med naturgas",
  lambda: f"{tal(HEAT['ballerup']['CN'])} af de {tal(hs('ballerup'))} beboede parcel- og rækkehuse i Ballerup Kommune ({hp('ballerup','CN',1)}) varmer med <strong>naturgas</strong>, mens {tal(HEAT['ballerup']['FJ'])} ({hp('ballerup','FJ',1)}) har fjernvarme, {tal(HEAT['ballerup']['VP'])} ({hp('ballerup','VP',1)}) varmepumpe, {tal(HEAT['ballerup']['ELV'])} elvarme og {tal(HEAT['ballerup']['CO'])} oliefyr."),
})
VP_HEAT_SRC_NEW.update({"roedovre": ["rod_varme"], "ballerup": ["bal_vp"]})
VP_TOWNS.update({
 "roedovre": [("Rødovre (kommunens del af hovedstadsområdet)", "Fjernvarme fra Rødovre Kommunale Fjernvarmeforsyning (varme fra VEKS) i fem separate ledningsnet", ["rkf_om"]),
              ("Nord og syd for Roskildevej", "Udbygning ventes afsluttet i 2028 (nord) og 2027 (syd); tilmelding er åben", ["rkf_faq", "rkf_om"]),
              ("Islev og nord og syd for Jyllingevej", "Udrulning 2026–2032 efter interesse og teknisk mulighed", ["rkf_ny", "rkf_faq"])],
 "ballerup": [("Ballerup (kommunens del af hovedstadsområdet)", "Fjernvarme fra Vestforbrænding; etape 1 til 2028 og etape 2 2026–2030", ["bal_fv", "vf_bal"]),
              ("Skovlunde", "Etape 1: Skovlunde Ø, V og N forventes tilsluttet 2026–2027", ["bal_fv"]),
              ("Måløv og Egebjerg", "Gershøj og Egebjerg V afsluttet; Måløv S og Ø i etape 2 (2027–2030)", ["bal_fv"]),
              ("Bjørnekær, Smørumvej og Baneskrænten", "Fjernvarme fra Smørum Kraftvarmeværk senest 2030", ["bal_fv"])],
})
VP_TOWNS_NOTE.update({
 "roedovre": "Rødovre Kommune har kun ét byområde i Danmarks Statistiks opgørelse, så indbyggertallet gælder byområdet og opvarmningstallene hele kommunen. Om din adresse allerede har fjernvarme eller kommer med i udbygningen, afgør Rødovre Kommunale Fjernvarmeforsyning, som skriver til dig, når der er en tidsplan for dit område.",
 "ballerup": "Ballerup-byområdet er kommunens del af Hovedstadsområdet, mens Smørumnedre-byområdet (8.663 indbyggere i alt) går på tværs af flere kommuner, så kun en del bor i Ballerup Kommune. Opvarmningstallene gælder hele Ballerup Kommune. På Vestforbrændings kort kan du slå din adresse op.",
})
VP_XFAQ.update({
 "roedovre": [("Hvor mange huse i Rødovre har varmepumpe?", lambda: f"{tal(HEAT['roedovre']['VP'])} af {tal(hs('roedovre'))} beboede parcel- og rækkehuse ({hp('roedovre','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['roedovre']['CN'])} ({hp('roedovre','CN',1)}) har naturgas.", ["dst_bol102"])],
 "ballerup": [("Hvor mange huse i Ballerup har varmepumpe?", lambda: f"{tal(HEAT['ballerup']['VP'])} af {tal(hs('ballerup'))} beboede parcel- og rækkehuse ({hp('ballerup','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['ballerup']['CN'])} ({hp('ballerup','CN',1)}) har naturgas.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "roedovre": [("<strong>Distributionsselskab:</strong> Rødovre Kommunale Fjernvarmeforsyning producerer ikke selv varme, men køber den hos transmissionsselskabet VEKS og leverer den videre i fem separate ledningsnet, som hver forsynes fra en vekslerstation.", ["rkf_om"]),
              ("<strong>VEKS' kilder:</strong> VEKS køber varme fra flere kilder, herunder Køge Kraftvarme, ARGO (affaldsforbrænding i Roskilde) og Avedøreværket. Ifølge RKF blev 94 % af fjernvarmen i 2024 produceret med vedvarende energikilder.", ["rkf_pris", "rkf_forside"]),
              ("<strong>Nonprofit:</strong> både VEKS og RKF arbejder efter hvile-i-sig-selv-princippet, så indtægter og omkostninger skal balancere, og eventuelle overskud går tilbage til forbrugerne.", ["rkf_pris"])],
 "ballerup": [("<strong>Brændselsmix 2025:</strong> Vestforbrændings deklaration for eget net viser 40,35 % bioaffald, 35,92 % fossilt affald, 14,65 % naturgas, 6,97 % elektricitet og 2,10 % gasolie. Andelen af vedvarende energi er 83,2 %.", ["vf_dekl"]),
              ("<strong>CO2 og rangering:</strong> udledningen er 11,78 kg CO2-ækvivalenter pr. GJ (42,4 kg pr. MWh), hvilket giver Energistyrelsens gule rangering – mindre udledning end et gasfyr, men mere end en luft-til-vand-varmepumpe.", ["vf_dekl"]),
              ("<strong>Varmeplan 2030:</strong> det første hus i Ballerup blev koblet på i februar 2025. Udbygningen kan frem mod 2030 koble 39.000 husstande i syv kommuner på og lægger 450 km fjernvarmerør.", ["vf_nyhed"])],
})
FV_SHARE.update({
 "roedovre": lambda: f"Fjernvarme findes i {hp('roedovre','FJ',1)} af de beboede parcel- og rækkehuse i Rødovre Kommune (landet: {hp('dk','FJ',1)}), og {hp('roedovre','CN',1)} fyrer med naturgas.",
 "ballerup": lambda: f"I Ballerup Kommune har {hp('ballerup','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme mod {hp('dk','FJ',1)} på landsplan, og {hp('ballerup','CN',1)} bruger naturgas.",
})
FV_SOURCES_H.update({"roedovre": "Distributionsselskab og VEKS-varme: sådan leveres varmen i Rødovre", "ballerup": "Vestforbrændings brændselsmix og deklaration 2025"})
_reg_age_old27 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "roedovre":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Rødovre Kommune ({pct(B['før 1960'], t)}) er bygget før 1960. Kommunen har SAVE-registreret huse i 31 bykvarterer, og bygninger med bevaringsværdi 1-3 (rækkehuse 1-4) er omfattet af bevaringshensyn i Kommuneplan 2022, så tjek husets SAVE-værdi og lokalplanen, før du bestiller solceller.", ["rod_bev"])
    if c == "ballerup":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Ballerup Kommune ({pct(B['før 1960'], t)}) er bygget før 1960, mens {tal(B['1960-1979'])} ({pct(B['1960-1979'], t)}) er fra 1960–79. Står huset som fredet eller bevaringsværdigt, henviser kommunen til byggetilladelse via Bygogmiljø.dk, og i Gl. Skovlunde forbyder vejledningen til Lokalplan 104 solceller på bevaringsværdige bygninger.", ["bal_bev", "bal_skov"])
    return _reg_age_old27(c, kommune)

# ---------- daglig by-rutine 28. nov. 2026: Tårnby og Fredericia ----------
SOL_ORDER.update({
 "taarnby": ["lokalt", "boliger", "tage", "produktion", "faq", "guides"],
 "fredericia": ["tage", "lokalt", "produktion", "boliger", "faq", "guides"],
})
VP_ORDER.update({
 "taarnby": ["opvarmning", "pris", "lokalt", "lokale-byer", "faq", "guides"],
 "fredericia": ["lokale-byer", "opvarmning", "pris", "lokalt", "faq", "guides"],
})
FV_ORDER.update({
 "taarnby": ["status", "priser", "andel", "varmekilder", "billigst", "faq"],
 "fredericia": ["andel", "priser", "varmekilder", "status", "billigst", "faq"],
})
SOL_PROD.update({
 "taarnby": ("Solen over Amager: hvad giver et tag i Tårnby?",
  lambda: f"PVGIS 5.3 beregner for Tårnby ca. {tal(PV['taarnby']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så 6 kWp giver ca. {tal(PV['taarnby']['syd']*6)} kWh. Juni og juli er stærkest med ca. {tal(PV['taarnby']['months'][5]*6)} og ca. {tal(PV['taarnby']['months'][6]*6)} kWh, mens december kun giver ca. {tal(PV['taarnby']['months'][11]*6)} kWh. Øst giver ca. {tal(PV['taarnby']['oest'])} kWh pr. kWp, vest ca. {tal(PV['taarnby']['vest'])} kWh, og med {PV['taarnby']['opt_angle']}° hældning mod syd når du op på ca. {tal(PV['taarnby']['opt'])} kWh pr. kWp."),
 "fredericia": ("Solindstråling i Fredericia: syd, øst, vest og bedste hældning",
  lambda: f"I Fredericia giver PVGIS 5.3 ca. {tal(PV['fredericia']['syd'])} kWh pr. kWp om året for et tag mod syd med 35°, dvs. ca. {tal(PV['fredericia']['syd']*6)} kWh for et 6 kWp-anlæg. Maj når ca. {tal(PV['fredericia']['months'][4]*6)} kWh og juli ca. {tal(PV['fredericia']['months'][6]*6)} kWh, mens januar kun giver ca. {tal(PV['fredericia']['months'][0]*6)} kWh. Et østtag giver ca. {tal(PV['fredericia']['oest'])} og et vesttag ca. {tal(PV['fredericia']['vest'])} kWh pr. kWp. Optimal hældning er {PV['fredericia']['opt_angle']}° (ca. {tal(PV['fredericia']['opt'])} kWh pr. kWp)."),
})
SOL_PROD_SRC_NEW.update({"taarnby": ["pv_taarnby", "pvo_taarnby", "pvv_taarnby"], "fredericia": ["pv_fredericia", "pvo_fredericia", "pvv_fredericia"]})
SOL_ROOF.update({
 "taarnby": ("Fibercement og tegl dækker næsten to tredjedele af tagene i Tårnby",
  lambda: f"{rp('taarnby','06')} af parcel- og rækkehusene i Tårnby Kommune har <strong>fibercementtag inkl. asbest</strong> og {rp('taarnby','10')} har tegl (landet: {rp('dk','06')} og {rp('dk','10')}). Cementsten udgør {rp('taarnby','08')}, tagpap med hældning {rp('taarnby','04')} og built-up {rp('taarnby','02')}. Kommunen kræver, at anlægget følger tagets hældning, så tagtypen afgør, hvordan monteringen skal laves.",
  ["dst_bygb50", "taa_sol"]),
 "fredericia": ("Cementsten, tegl og fibercement deler tagene i Fredericia",
  lambda: f"I Fredericia Kommune har {rp('fredericia','08')} af parcel- og rækkehusene <strong>cementstenstag</strong>, {rp('fredericia','10')} tegl og {rp('fredericia','06')} fibercement inkl. asbest. Resten fordeler sig på tagpap med hældning ({rp('fredericia','04')}), built-up ({rp('fredericia','02')}) og metalplader ({rp('fredericia','12')}). Landet har {rp('dk','08')} cementsten og {rp('dk','06')} fibercement.",
  ["dst_bygb50", "bolius_mont"]),
})
SOL_HOMES.update({
 "taarnby": lambda: f"Tårnby Kommune har {tal(STOCK['taarnby']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['taarnby']['ejer'], STOCK['taarnby']['tot'])} er ejerboliger. {pct(STOCK['taarnby']['B']['før 1960'], STOCK['taarnby']['tot'])} er fra før 1960, {pct(STOCK['taarnby']['B']['1960-1979'], STOCK['taarnby']['tot'])} fra 1960–79 og kun {pct(STOCK['taarnby']['B']['1980-1999'], STOCK['taarnby']['tot'])} fra 1980–99. {pct(STOCK['taarnby']['raekke'], STOCK['taarnby']['tot'])} er række-, kæde- eller dobbelthuse.",
 "fredericia": lambda: f"Fredericia Kommune har {tal(STOCK['fredericia']['tot'])} beboede parcel- og rækkehuse. {pct(STOCK['fredericia']['B']['1960-1979'], STOCK['fredericia']['tot'])} er opført i 1960–79, {pct(STOCK['fredericia']['B']['før 1960'], STOCK['fredericia']['tot'])} før 1960, og {pct(STOCK['fredericia']['B']['2000+'], STOCK['fredericia']['tot'])} er fra 2000 eller senere. {pct(STOCK['fredericia']['ejer'], STOCK['fredericia']['tot'])} er ejerboliger, og {pct(STOCK['fredericia']['raekke'], STOCK['fredericia']['tot'])} er række-, kæde- eller dobbelthuse.",
})
SOL_HOMES_SRC_NEW.update({"taarnby": ["taa_bygg"], "fredericia": ["frc_bev"]})
SOL_HOMES_H.update({"taarnby": "Ejerboliger og efterkrigshuse i Tårnby", "fredericia": "Mere end hvert tredje hus i Fredericia er fra 1960'erne og 70'erne"})
SOL_XFAQ.update({
 "taarnby": [("Hvor mange huse i Tårnby har fibercementtag?", lambda: f"{tal(ROOF['taarnby']['T']['06'])} af de {tal(ROOF['taarnby']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('taarnby','06')}) har fibercement inkl. asbest ifølge Danmarks Statistik (BYGB50, 2026).", ["dst_bygb50"])],
 "fredericia": [("Hvilket tag er mest almindeligt på husene i Fredericia?", lambda: f"Cementsten med {tal(ROOF['fredericia']['T']['08'])} af {tal(ROOF['fredericia']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('fredericia','08')}), foran tegl ({rp('fredericia','10')}) og fibercement inkl. asbest ({rp('fredericia','06')}) ifølge Danmarks Statistik (BYGB50, 2026).", ["dst_bygb50"])],
})
VP_HEAT.update({
 "taarnby": ("Næsten tre ud af fire huse i Tårnby fyrer med naturgas",
  lambda: f"{tal(HEAT['taarnby']['CN'])} af de {tal(hs('taarnby'))} beboede parcel- og rækkehuse i Tårnby Kommune ({hp('taarnby','CN',1)}) varmer med <strong>naturgas</strong>. Kun {tal(HEAT['taarnby']['FJ'])} ({hp('taarnby','FJ',1)}) har fjernvarme, {tal(HEAT['taarnby']['VP'])} ({hp('taarnby','VP',1)}) har varmepumpe, {tal(HEAT['taarnby']['ELV'])} elvarme og {tal(HEAT['taarnby']['CO'])} oliefyr."),
 "fredericia": ("Over otte ud af ti huse i Fredericia har fjernvarme",
  lambda: f"{tal(HEAT['fredericia']['FJ'])} af de {tal(hs('fredericia'))} beboede parcel- og rækkehuse i Fredericia Kommune ({hp('fredericia','FJ',1)}) har <strong>fjernvarme</strong>. {tal(HEAT['fredericia']['VP'])} ({hp('fredericia','VP',1)}) har varmepumpe, {tal(HEAT['fredericia']['ELV'])} ({hp('fredericia','ELV',1)}) elvarme og {tal(HEAT['fredericia']['CO'])} ({hp('fredericia','CO',1)}) oliefyr, mens naturgas stort set ikke findes i boligerne."),
})
VP_HEAT_SRC_NEW.update({"taarnby": ["taa_fv", "taa_plan"], "fredericia": ["frc_varme"]})
VP_TOWNS.update({
 "taarnby": [("Tårnby (kommunens del af hovedstadsområdet)", "Fjernvarme fra Tårnby Forsyning; hovedparten af varmen leveres af CTR", ["tf_tid", "tf_dekl"]),
             ("Nord for motorvejen", "Udbygningen er gennemført efter den tidligere udmeldte plan", ["tf_tid"]),
             ("Vestamager (område 3, 4 og 5)", "Projektforslaget genberegnes sammen med kommunen, og områdernes status kan ændres", ["tf_tid"]),
             ("Områder uden årstal", "Kapaciteten i varmeinfrastrukturen skal afklares, før et leveringstidspunkt kan oplyses", ["tf_tid"])],
 "fredericia": [("Fredericia", "Fredericia Fjernvarme leverer til flere områder; selskabet blev stiftet i 1954", ["tvis_fvs"]),
                ("Taulov", "Leverandør afgøres adresse for adresse på kommunens kort over kollektiv varmeforsyning", ["frc_varme"]),
                ("Skærbæk", "Kommunens kort viser områder udlagt til kollektiv varmeforsyning og aktuelt forsyningsselskab", ["frc_varme"]),
                ("Erhvervsområder med gas", "Varmeplan 2022 pegede på konvertering fra gas til fjernvarme; opdateringen blev igangsat 14/9 2026", ["frc_varme", "frc_vplan"])],
})
VP_TOWNS_NOTE.update({
 "taarnby": "Tårnby Kommune har kun ét byområde i Danmarks Statistiks opgørelse, så indbyggertallet gælder byområdet og opvarmningstallene hele kommunen. Om din adresse allerede kan få fjernvarme, kan du tjekke på Tårnby Forsynings adressesøgning.",
 "fredericia": "Indbyggertallene gælder Danmarks Statistiks byområder, mens opvarmningstallene gælder hele Fredericia Kommune. Kommunen skriver, at fjernvarmen leveres af Fredericia Fjernvarme eller TREFOR Varme, afhængigt af området, og at EWII Varme også leverer i kommunen, så tjek din adresse på kommunens kort.",
})
VP_XFAQ.update({
 "taarnby": [("Hvor mange huse i Tårnby har naturgas?", lambda: f"{tal(HEAT['taarnby']['CN'])} af {tal(hs('taarnby'))} beboede parcel- og rækkehuse ({hp('taarnby','CN',1)}) har naturgas ifølge Danmarks Statistik, 2026, mens {tal(HEAT['taarnby']['VP'])} ({hp('taarnby','VP',1)}) har varmepumpe.", ["dst_bol102"])],
 "fredericia": [("Hvor mange huse i Fredericia har varmepumpe?", lambda: f"{tal(HEAT['fredericia']['VP'])} af {tal(hs('fredericia'))} beboede parcel- og rækkehuse ({hp('fredericia','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['fredericia']['FJ'])} ({hp('fredericia','FJ',1)}) har fjernvarme.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "taarnby": [("<strong>CTR leverer hovedparten:</strong> Tårnby Forsyning producerer kun en brøkdel af varmen og er afhængig af CTR I/S, som ifølge Tårnby Forsyning leverer hovedparten.", ["tf_tid", "tf_dekl"]),
             ("<strong>CTR's brændselsmix 2024:</strong> træpiller 36,9 %, flis 30,0 %, bioaffald 22,8 %, halm 2,3 %, naturgas 3,1 % og gasolie 1,1 %. 94 % er fossilfrie brændsler, og udledningen er 3,4 kg CO2-ækvivalenter pr. GJ (grøn i Energistyrelsens rangering).", ["ctr_dekl"]),
             ("<strong>Egen energicentral:</strong> Tårnby Forsyning kan producere 6,5 MW fjernvarme og 4,3 MW fjernkøling med renset spildevand på sin energicentral.", ["tf_br"])],
 "fredericia": [("<strong>TVIS leverer varmen:</strong> kommunens kollektive fjernvarme er ifølge kommunen primært baseret på overskudsvarme, affaldsvarme og bæredygtig biomassevarme, og TVIS sørger for aftalerne med leverandørerne.", ["frc_varme", "tvis_lev"]),
                ("<strong>Overskudsvarme fra raffinering:</strong> den største overskudsvarme kommer fra raffinerings- og produktionsanlæg i Fredericia og svarer ifølge TVIS til varmeforbruget i ca. 23.000 husstande. Hertil kommer biomassevarme fra Skærbækværket og affaldsvarme fra Kolding.", ["tvis_lev"]),
                ("<strong>Spids- og reservelast:</strong> i de koldeste måneder kan lokale naturgas- og oliekedler sættes i drift, og TVIS arbejder på at udfase de fossile brændsler i spidslasten.", ["tvis_lev"])],
})
FV_SHARE.update({
 "taarnby": lambda: f"Fjernvarme findes i {hp('taarnby','FJ',1)} af de beboede parcel- og rækkehuse i Tårnby Kommune (landet: {hp('dk','FJ',1)}), mens {hp('taarnby','CN',1)} fyrer med naturgas.",
 "fredericia": lambda: f"I Fredericia Kommune har {hp('fredericia','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme mod {hp('dk','FJ',1)} på landsplan, og kun {hp('fredericia','CN',1)} bruger naturgas.",
})
FV_SOURCES_H.update({"taarnby": "CTR's brændselsmix og Tårnby Forsynings egen energicentral", "fredericia": "Overskudsvarme, biomasse og affaldsvarme via TVIS"})
_reg_age_old28 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "taarnby":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Tårnby Kommune ({pct(B['før 1960'], t)}) er bygget før 1960, og {tal(B['1960-1979'])} ({pct(B['1960-1979'], t)}) er fra 1960–79. Er huset fredet eller bevaringsværdigt, kræver solceller byggetilladelse, så tjek status på kulturarv.dk og lokalplanen, før du bestiller.", ["taa_sol", "taa_bygg"])
    if c == "fredericia":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Fredericia Kommune ({pct(B['før 1960'], t)}) er bygget før 1960, mens {tal(B['1960-1979'])} ({pct(B['1960-1979'], t)}) er fra 1960–79. Kommunen har en liste over fredede og bevaringsværdige bygninger med SAVE-vurdering, som du bør slå op, og som ejer er du ansvarlig for, at BBR er korrekt.", ["frc_bev", "frc_bbr"])
    return _reg_age_old28(c, kommune)


# ---------- daglig by-rutine 29. nov. 2026: Brøndby og Taastrup ----------
SOL_ORDER.update({
 "broendby": ["lokalt", "tage", "boliger", "produktion", "faq", "guides"],
 "taastrup": ["produktion", "lokalt", "tage", "boliger", "guides", "faq"],
})
VP_ORDER.update({
 "broendby": ["lokalt", "opvarmning", "pris", "lokale-byer", "faq", "guides"],
 "taastrup": ["opvarmning", "lokale-byer", "lokalt", "pris", "guides", "faq"],
})
FV_ORDER.update({
 "broendby": ["status", "varmekilder", "priser", "andel", "billigst", "faq"],
 "taastrup": ["priser", "status", "andel", "varmekilder", "billigst", "faq"],
})
SOL_PROD.update({
 "broendby": ("Sydvendt tag i Brøndby: hvad giver et anlæg om året?",
  lambda: f"PVGIS 5.3 beregner for Brøndby ca. {tal(PV['broendby']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så 6 kWp giver ca. {tal(PV['broendby']['syd']*6)} kWh. Øst- eller vestvendt tag lander på ca. {tal(PV['broendby']['oest'])}–{tal(PV['broendby']['vest'])} kWh pr. kWp, og den bedste hældning er {tal(PV['broendby']['opt_angle'])}° med ca. {tal(PV['broendby']['opt'])} kWh pr. kWp. Koordinaterne er byens egne."),
 "taastrup": ("Solindstråling over Taastrup: syd, øst, vest og bedste hældning",
  lambda: f"I Taastrup giver PVGIS 5.3 ca. {tal(PV['taastrup']['syd'])} kWh pr. kWp om året for et tag mod syd med 35°, dvs. ca. {tal(PV['taastrup']['syd']*6)} kWh for et 6 kWp-anlæg. Øst og vest ligger på ca. {tal(PV['taastrup']['oest'])} og {tal(PV['taastrup']['vest'])} kWh pr. kWp, og den optimale hældning er {tal(PV['taastrup']['opt_angle'])}° ({tal(PV['taastrup']['opt'])} kWh pr. kWp). Tallene er beregnet på Taastrups egne koordinater, ikke kommunens øvrige byer."),
})
SOL_PROD_SRC_NEW.update({"broendby": ["pv_broendby", "pvo_broendby", "pvv_broendby"], "taastrup": ["pv_taastrup", "pvo_taastrup", "pvv_taastrup"]})
SOL_ROOF.update({
 "broendby": ("Fibercement og cementsten dækker næsten seks ud af ti tage i Brøndby",
  lambda: f"{rp('broendby','06')} af parcel- og rækkehusene i Brøndby Kommune har <strong>fibercementtag inkl. asbest</strong> og {rp('broendby','08')} har cementsten (landet: {rp('dk','06')} og {rp('dk','08')}). Tegl udgør {rp('broendby','10')}. Tjek tagets stand – og om det indeholder asbest – før du bestiller solceller.",
   ["dst_bygb50", "bolius_asb"]),
 "taastrup": ("Over hvert tredje tag i Høje-Taastrup Kommune er fibercement",
  lambda: f"I Høje-Taastrup Kommune, som Taastrup indgår i, har {rp('taastrup','06')} af parcel- og rækkehusene <strong>fibercementtag inkl. asbest</strong>. Cementsten og tegl ligger næsten lige med {rp('taastrup','08')} og {rp('taastrup','10')}. Tagtallene er kommunetal; de gælder også Hedehusene og de øvrige byer i kommunen.",
   ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "broendby": lambda: f"Brøndby Kommune har {tal(STOCK['broendby']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['broendby']['ejer'], STOCK['broendby']['tot'])} er ejerboliger. {pct(STOCK['broendby']['B']['1960-1979'], STOCK['broendby']['tot'])} er opført i 1960–79, og {pct(STOCK['broendby']['B']['før 1960'], STOCK['broendby']['tot'])} er fra før 1960. Kommunen består i Danmarks Statistik af ét byområde med {tal(TOWNS['broendby'][0][1])} indbyggere.",
 "taastrup": lambda: f"Høje-Taastrup Kommune har {tal(STOCK['taastrup']['tot'])} beboede parcel- og rækkehuse; {pct(STOCK['taastrup']['ejer'], STOCK['taastrup']['tot'])} er ejerboliger, og næsten halvdelen ({pct(STOCK['taastrup']['B']['1960-1979'], STOCK['taastrup']['tot'])}) er fra 1960–79. Tallene er kommunetal. Selve Taastrup har {tal(TOWNS['taastrup'][0][1])} indbyggere, mens Hedehusene har {tal(TOWNS['taastrup'][1][1])}.",
})
SOL_HOMES_SRC_NEW.update({"broendby": ["bro_sol"], "taastrup": ["htk_sol"]})
SOL_HOMES_H.update({"broendby": "Efterkrigshusene og ejerboligerne i Brøndby", "taastrup": "Taastrup og de øvrige byer i Høje-Taastrup Kommune"})
SOL_XFAQ.update({
 "broendby": [("Hvilket tag er mest almindeligt på husene i Brøndby?", lambda: f"Fibercement inkl. asbest er mest udbredt med {tal(ROOF['broendby']['T']['06'])} af {tal(ROOF['broendby']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('broendby','06')}), efterfulgt af cementsten ({rp('broendby','08')}) og tegl ({rp('broendby','10')}).", ["dst_bygb50"])],
 "taastrup": [("Hvor mange huse i Høje-Taastrup Kommune har fibercementtag?", lambda: f"{tal(ROOF['taastrup']['T']['06'])} af de {tal(ROOF['taastrup']['tot'])} parcel- og rækkehuse med oplyst tag i kommunen ({rp('taastrup','06')}) har fibercement inkl. asbest. Det er kommunetal og dækker også Hedehusene og de øvrige byer, ikke kun Taastrup.", ["dst_bygb50"])],
})
VP_HEAT.update({
 "broendby": ("To ud af tre huse i Brøndby har fjernvarme",
  lambda: f"{tal(HEAT['broendby']['FJ'])} af de {tal(hs('broendby'))} beboede parcel- og rækkehuse i Brøndby Kommune ({hp('broendby','FJ',1)}) har <strong>fjernvarme</strong>. {tal(HEAT['broendby']['CN'])} ({hp('broendby','CN',1)}) fyrer med naturgas, og {tal(HEAT['broendby']['VP'])} ({hp('broendby','VP',1)}) har varmepumpe. Kommunen udgør ét byområde i statistikken, så tallene gælder både by og kommune."),
 "taastrup": ("Tre ud af fire huse i kommunen har fjernvarme",
  lambda: f"{tal(HEAT['taastrup']['FJ'])} af de {tal(hs('taastrup'))} beboede parcel- og rækkehuse i <strong>Høje-Taastrup Kommune</strong> ({hp('taastrup','FJ',1)}) har fjernvarme, mens {tal(HEAT['taastrup']['CN'])} ({hp('taastrup','CN',1)}) bruger naturgas og {tal(HEAT['taastrup']['VP'])} ({hp('taastrup','VP',1)}) har varmepumpe. Det er kommunetal; selve Taastrup er den største by, men Hedehusene, Sengeløse, Reerslev og Vridsløsemagle indgår også."),
})
VP_HEAT_SRC_NEW.update({"broendby": ["bfjv_strand", "bfjv_pris"], "taastrup": ["htf_pixi", "htf_takst"]})
VP_TOWNS.update({
 "broendby": [("Brøndby (kommunens del af hovedstadsområdet)", "Fjernvarme fra Brøndby Fjernvarme; varmen købes hos VEKS", ["bfjv_pris", "veks_bfjv"]),
              ("Brøndby Strand syd for banen", "Over 50 % af ejendommene er tilmeldt, og gravearbejdet er i gang; tilmelding er stadig mulig", ["bfjv_strand"]),
              ("Eksisterende forsyningsområder", "Fastafgift og takster ifølge takstblad 2026; flere prisområder i Forsyningstilsynets statistik", ["bfjv_takst", "ft_aug26"])],
 "taastrup": [("Taastrup", "Hovedbyen med 38.328 indbyggere; Høje Taastrup Fjernvarme har sæde på Malervej", ["dst_by3", "htf_takst"]),
              ("Hedehusene, Fløng og Sengeløse", "Selskabet forventer fortsat tilslutning i de gasforsynede områder de næste 2–3 år", ["htf_pixi"]),
              ("Høje Taastrup C og Selsmosen", "C har tilslutningspligt; Selsmosen tilsluttes uden tilslutningspligt", ["htk_lp2308", "htk_lp184"]),
              ("Reerslev og Stærkende", "Fjernvarmeprojektet er opgivet, fordi tilslutningen landede på 46 % mod et krav på mindst 60 %", ["htf_pixi"])],
})
VP_TOWNS_NOTE.update({
 "broendby": "Brøndby Kommune har kun ét byområde i Danmarks Statistiks opgørelse, så både indbyggertal og opvarmningstal gælder kommunen som helhed. Om din adresse allerede kan få fjernvarme, eller om den indgår i udbygningen i Brøndby Strand, kan du spørge Brøndby Fjernvarme.",
 "taastrup": "Indbyggertallet og PVGIS-koordinaterne gælder selve Taastrup, mens opvarmnings-, bolig- og tagtallene er for hele Høje-Taastrup Kommune. Spørg Høje Taastrup Fjernvarme, om din adresse kan tilsluttes; i Reerslev og Stærkende er projektet opgivet.",
})
VP_XFAQ.update({
 "broendby": [("Hvor mange huse i Brøndby har naturgas?", lambda: f"{tal(HEAT['broendby']['CN'])} af {tal(hs('broendby'))} beboede parcel- og rækkehuse ({hp('broendby','CN',1)}) har naturgas ifølge Danmarks Statistik, 2026, mens {tal(HEAT['broendby']['FJ'])} ({hp('broendby','FJ',1)}) har fjernvarme.", ["dst_bol102"])],
 "taastrup": [("Gælder fjernvarmeandelen kun Taastrup by?", lambda: f"Nej. {hp('taastrup','FJ',1)} af de beboede parcel- og rækkehuse med fjernvarme er et kommunetal for Høje-Taastrup Kommune, som også omfatter Hedehusene, Sengeløse, Reerslev og Vridsløsemagle. Taastrup by har {tal(TOWNS['taastrup'][0][1])} indbyggere.", ["dst_bol102", "dst_by3"])],
})
FV_SOURCES.update({
 "broendby": [("<strong>VEKS leverer varmen:</strong> Brøndby Fjernvarme køber varmen hos VEKS. Deklarationen for 2025, gældende for 2026, viser 94 % CO₂-neutrale brændsler.", ["veks_bfjv"]),
              ("<strong>Brændselsmix 2025:</strong> træpiller 38,6 %, flis 26,9 %, bioaffald 17,2 %, fossilt affald 8,3 %, naturgas 5,0 %, el 1,7 %, halm 1,6 % og gasolie 0,7 %. Udledningen er 3,8 kg CO₂-ækvivalenter pr. GJ (grøn i Energistyrelsens rangering).", ["veks_bfjv"]),
              ("<strong>Udbygning i Brøndby Strand:</strong> over halvdelen af ejendommene syd for banen er tilmeldt, og gravearbejdet er i gang. Nye kunder betaler et grønt omstillingsbidrag kontant eller over 30 år.", ["bfjv_strand"])],
 "taastrup": [("<strong>VEKS leverer hovedparten:</strong> deklarationen for Høje Taastrup Fjernvarme 2025, gældende for 2026, viser 95 % CO₂-neutrale brændsler og rangerer varmen som grøn (4,1 kg CO₂/GJ).", ["veks_htf"]),
              ("<strong>Brændselsmix 2025:</strong> træpiller 35,6 %, flis 24,8 %, bioaffald 15,8 %, el 9,4 %, fossilt affald 7,6 %, naturgas 4,6 %, halm 1,5 % og gasolie 0,6 %.", ["veks_htf"]),
              ("<strong>Udbygning og stop:</strong> nye boliger tilsluttes i Nærheden, Selsmosen, Rådhusgrunden og Høje Taastrup C, mens projektet til Reerslev, Stærkende og Tune er opgivet.", ["htf_pixi"])],
})
FV_SHARE.update({
 "broendby": lambda: f"Fjernvarme findes i {hp('broendby','FJ',1)} af de beboede parcel- og rækkehuse i Brøndby Kommune (landet: {hp('dk','FJ',1)}), mens {hp('broendby','CN',1)} fyrer med naturgas.",
 "taastrup": lambda: f"I Høje-Taastrup Kommune har {hp('taastrup','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme mod {hp('dk','FJ',1)} på landsplan, og {hp('taastrup','CN',1)} bruger naturgas. Andelen er et kommunetal.",
})
FV_SOURCES_H.update({"broendby": "VEKS-varme og udbygningen i Brøndby Strand", "taastrup": "VEKS-brændselsmix og hvor nettet udbygges – og hvor det ikke gør"})
_reg_age_old29 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "broendby":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Brøndby Kommune ({pct(B['1960-1979'], t)}) er fra 1960–79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) er bygget før 1960. Er huset fredet eller bevaringsværdigt, eller strider anlægget mod lokalplanen, skal du søge dispensation hos Byplanteamet, før du bestiller.", ["bro_sol"])
    if c == "taastrup":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Høje-Taastrup Kommune ({pct(B['1960-1979'], t)}) er fra 1960–79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) er bygget før 1960. Tallene er kommunetal. Tjek lokalplan og deklaration, og husk at et stort anlæg på et hus med teglkrav kan kræve dispensation via bmc@htk.dk.", ["htk_sol"])
    return _reg_age_old29(c, kommune)

# ---------- daglig by-rutine 30. nov. 2026: Hillerød og Herlev ----------
SOL_ORDER.update({
 "hilleroed": ["lokalt", "boliger", "tage", "produktion", "guides", "faq"],
 "herlev": ["tage", "lokalt", "produktion", "boliger", "faq", "guides"],
})
VP_ORDER.update({
 "hilleroed": ["opvarmning", "lokalt", "lokale-byer", "pris", "guides", "faq"],
 "herlev": ["lokale-byer", "opvarmning", "lokalt", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "hilleroed": ["status", "andel", "priser", "varmekilder", "billigst", "faq"],
 "herlev": ["varmekilder", "priser", "status", "andel", "billigst", "faq"],
})
SOL_PROD.update({
 "hilleroed": ("Hvad giver solceller i Hillerød? Beregnet produktion pr. kWp",
  lambda: f"For Hillerød beregner PVGIS 5.3 ca. {tal(PV['hilleroed']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så et anlæg på 6 kWp giver ca. {tal(PV['hilleroed']['syd']*6)} kWh. Øst- og vestvendte tage ligger på ca. {tal(PV['hilleroed']['oest'])} og {tal(PV['hilleroed']['vest'])} kWh pr. kWp, og den bedste hældning er {tal(PV['hilleroed']['opt_angle'])}° med ca. {tal(PV['hilleroed']['opt'])} kWh pr. kWp. Koordinaterne er Hillerøds egne."),
 "herlev": ("Solindstråling i Herlev: sydtag, øst-vest og bedste vinkel",
  lambda: f"PVGIS 5.3 giver for Herlev ca. {tal(PV['herlev']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35°, altså ca. {tal(PV['herlev']['syd']*6)} kWh for 6 kWp. Et østvendt tag giver ca. {tal(PV['herlev']['oest'])} og et vestvendt ca. {tal(PV['herlev']['vest'])} kWh pr. kWp, og vinklen med mest sol er {tal(PV['herlev']['opt_angle'])}° ({tal(PV['herlev']['opt'])} kWh pr. kWp). Beregningen bruger Herlevs egne koordinater."),
})
SOL_PROD_SRC_NEW.update({"hilleroed": ["pv_hilleroed", "pvo_hilleroed", "pvv_hilleroed"], "herlev": ["pv_herlev", "pvo_herlev", "pvv_herlev"]})
SOL_ROOF.update({
 "hilleroed": ("Næsten seks ud af ti tage i Hillerød Kommune er tegl eller fibercement",
  lambda: f"{rp('hilleroed','10')} af parcel- og rækkehusene i Hillerød Kommune har <strong>tegltag</strong>, og {rp('hilleroed','06')} har fibercement inkl. asbest (landet: {rp('dk','10')} og {rp('dk','06')}). Cementsten udgør {rp('hilleroed','08')}. Tjek tagets stand – og om det indeholder asbest – før du bestiller solceller. Tagtallene gælder hele kommunen.",
   ["dst_bygb50", "bolius_asb"]),
 "herlev": ("Fibercement er det mest almindelige tag i Herlev, og hvert femte tag er tegl",
  lambda: f"{rp('herlev','06')} af parcel- og rækkehusene i Herlev Kommune har <strong>fibercementtag inkl. asbest</strong>, og {rp('herlev','10')} har tegl. Tagpap og cementsten ligger på {rp('herlev','04')} og {rp('herlev','08')}, og {rp('herlev','16')} har asbestfri fibercement. Landet ligger på {rp('dk','06')} fibercement og {rp('dk','10')} tegl.",
   ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "hilleroed": lambda: f"Hillerød Kommune har {tal(STOCK['hilleroed']['tot'])} beboede parcel- og rækkehuse; {pct(STOCK['hilleroed']['ejer'], STOCK['hilleroed']['tot'])} er ejerboliger, og {pct(STOCK['hilleroed']['B']['1960-1979'], STOCK['hilleroed']['tot'])} er opført 1960–79. Mere end hvert femte hus ({pct(STOCK['hilleroed']['B']['2000+'], STOCK['hilleroed']['tot'])}) er bygget i 2000 eller senere. Tallene er kommunetal; Hillerød-byområdet har {tal(TOWNS['hilleroed'][0][1])} indbyggere og går på tværs af flere kommuner.",
 "herlev": lambda: f"Herlev Kommune har {tal(STOCK['herlev']['tot'])} beboede parcel- og rækkehuse, hvoraf {tal(STOCK['herlev']['raekke'])} er række-, kæde- og dobbelthuse mod {tal(STOCK['herlev']['parcel'])} parcel- og stuehuse. {pct(STOCK['herlev']['ejer'], STOCK['herlev']['tot'])} er ejerboliger, og {pct(STOCK['herlev']['B']['1960-1979'], STOCK['herlev']['tot'])} er fra 1960–79. Herlev udgør ét byområde med {tal(TOWNS['herlev'][0][1])} indbyggere.",
})
SOL_HOMES_SRC_NEW.update({"hilleroed": ["hil_sol"], "herlev": ["her_sol"]})
SOL_HOMES_H.update({"hilleroed": "Ejerboligerne og de nyere huse i Hillerød Kommune", "herlev": "Rækkehuse og huse fra 1960'erne i Herlev"})
SOL_XFAQ.update({
 "hilleroed": [("Hvor mange huse i Hillerød Kommune har tegltag?", lambda: f"{tal(ROOF['hilleroed']['T']['10'])} af de {tal(ROOF['hilleroed']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('hilleroed','10')}) har tegl, mens {tal(ROOF['hilleroed']['T']['06'])} ({rp('hilleroed','06')}) har fibercement inkl. asbest. Det er kommunetal og gælder også Skævinge, Gørløse og de øvrige byer.", ["dst_bygb50"])],
 "herlev": [("Hvilket tag er mest almindeligt i Herlev?", lambda: f"Fibercement inkl. asbest er mest udbredt med {tal(ROOF['herlev']['T']['06'])} af {tal(ROOF['herlev']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('herlev','06')}), efterfulgt af tegl ({rp('herlev','10')}) og cementsten ({rp('herlev','08')}).", ["dst_bygb50"])],
})
VP_HEAT.update({
 "hilleroed": ("Næsten seks ud af ti huse i Hillerød Kommune har fjernvarme",
  lambda: f"{tal(HEAT['hilleroed']['FJ'])} af de {tal(hs('hilleroed'))} beboede parcel- og rækkehuse i <strong>Hillerød Kommune</strong> ({hp('hilleroed','FJ',1)}) har fjernvarme. {tal(HEAT['hilleroed']['CN'])} ({hp('hilleroed','CN',1)}) bruger naturgas, {tal(HEAT['hilleroed']['VP'])} ({hp('hilleroed','VP',1)}) har varmepumpe, og {tal(HEAT['hilleroed']['ELV'])} ({hp('hilleroed','ELV',1)}) har elvarme. Det er kommunetal og dækker også Skævinge, Gørløse og de øvrige byer."),
 "herlev": ("Naturgas er stadig den mest udbredte opvarmning i Herlev",
  lambda: f"{tal(HEAT['herlev']['CN'])} af de {tal(hs('herlev'))} beboede parcel- og rækkehuse i Herlev Kommune ({hp('herlev','CN',1)}) fyrer med <strong>naturgas</strong>, mens {tal(HEAT['herlev']['FJ'])} ({hp('herlev','FJ',1)}) har fjernvarme og {tal(HEAT['herlev']['VP'])} ({hp('herlev','VP',1)}) har varmepumpe. Herlev udgør ét byområde i statistikken, så tallene gælder både by og kommune."),
})
VP_HEAT_SRC_NEW.update({"hilleroed": ["hf_fv", "hf_stop"], "herlev": ["her_varme", "vfh_herlev"]})
VP_TOWNS.update({
 "hilleroed": [("Hillerød-byområdet (på tværs af flere kommuner)", "Fjernvarme fra Hillerød Forsyning; Danmarks Statistiks byområde går på tværs af flere kommuner", ["hf_fv", "dst_by3"]),
               ("Skævinge", "Fjernvarme fra Hillerød Forsyning; Skævinge Varmeværk er naturgasfyret kraftvarme", ["hf_fv", "hf_central"]),
               ("Ny Hammersholt", "Udbygning i gang: 55 husstande kobles på frem til begyndelsen af 2027", ["hf_stop"]),
               ("Nørre Herlev/Brødeskov, Ny Harløse, Gadevang, Salpetermosen og Sønder Strødam", "Fjernvarmen er droppet, og boligejerne kan søge tilskud til andre løsninger, hvis kommunen godkender indstillingen", ["hf_stop"])],
 "herlev": [("Herlev (kommunens del af hovedstadsområdet)", "Naturgas er mest udbredt; Vestforbrænding leverer fjernvarme og udbygger nettet", ["her_varme", "vfh_herlev"]),
            ("Hjortespring og Tvedvangen", "Fjernvarme tilbydes i etape 1 mellem 2025 og 2028", ["vfh_herlev"]),
            ("Musikkvarteret/Eventyrkvarteret", "Første gravearbejde i etape 2 startede 23. november 2026; fjernvarme tilbydes 2027-2029", ["vfh_etape2", "vfh_herlev"]),
            ("Gammelgårdsvej, Skinderskov og Hækmosen", "Senest på tidsplanen: 2028, 2029 og 2029-2030", ["vfh_herlev"])],
})
VP_TOWNS_NOTE.update({
 "hilleroed": "Opvarmnings-, bolig- og tagtallene gælder hele Hillerød Kommune, mens indbyggertallet er for Hillerød-byområdet, som i Danmarks Statistik går på tværs af flere kommuner. Spørg Hillerød Forsyning, om din adresse kan få fjernvarme; i fem byområder er projekterne droppet.",
 "herlev": "Herlev Kommune har kun ét byområde i Danmarks Statistiks opgørelse, så indbyggertal og opvarmningstal gælder kommunen som helhed. Om dit kvarter står på Vestforbrændings tidsplan, kan du se på selskabets kort.",
})
VP_XFAQ.update({
 "hilleroed": [("Gælder fjernvarmeandelen kun Hillerød by?", lambda: f"Nej. {hp('hilleroed','FJ',1)} med fjernvarme er et kommunetal for Hillerød Kommune, som også omfatter Skævinge, Gørløse, Nødebo, Ny Hammersholt og flere mindre byer. Hillerød-byområdet har {tal(TOWNS['hilleroed'][0][1])} indbyggere.", ["dst_bol102", "dst_by3"])],
 "herlev": [("Hvor mange huse i Herlev har varmepumpe?", lambda: f"{tal(HEAT['herlev']['VP'])} af {tal(hs('herlev'))} beboede parcel- og rækkehuse ({hp('herlev','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['herlev']['CN'])} ({hp('herlev','CN',1)}) har naturgas.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "hilleroed": [("<strong>Lokal produktion:</strong> Hillerød Forsyning producerer varmen på flere anlæg inden for kommunegrænsen, blandt andet et træpillefyret værk, flisfyrede anlæg, et biokraftvarmeværk med ORC-teknologi og naturgasfyrede centraler. Deklarationen for 2025 viser 81,87 % vedvarende energi, og varmen er gul i Energistyrelsens rangering.", ["hf_central", "hf_dekl"]),
               ("<strong>Brændselsmix 2025:</strong> træflis 50,9 %, el 15,8 %, naturgas 15,4 %, biogas 9,7 %, træpiller 4,5 %, brændselsfrit 3,2 % og solenergi 0,5 %. Udledningen er 15,2 kg CO₂-ækvivalenter pr. GJ.", ["hf_dekl"]),
               ("<strong>Udbygning og stop:</strong> nettet udvides i Ny Hammersholt, mens fjernvarmen er droppet i Nørre Herlev/Brødeskov, Ny Harløse, Gadevang, Salpetermosen og Sønder Strødam.", ["hf_stop"])],
 "herlev": [("<strong>Hvem leverer:</strong> Vestforbrænding, hvis seneste deklaration (rev. 18/6 2026) opgiver udledningen til 11,78 kg CO₂-ækvivalenter pr. GJ.", ["vfh_dekl"]),
            ("<strong>Om CO₂-tallet:</strong> deklarationen medregner ikke CO₂ fra affaldet, da Energistyrelsen sætter det til nul for alt affald i affaldsforbrændingsanlæg.", ["vfh_dekl"]),
            ("<strong>Kvarterer:</strong> Hjortespring, Tvedvangen, Musikkvarteret, Gammelgårdsvej, Skinderskov og Hækmosen er de navngivne udbygningsområder på tidsplanen.", ["vfh_herlev"])],
})
FV_SHARE.update({
 "hilleroed": lambda: f"Fjernvarme findes i {hp('hilleroed','FJ',1)} af de beboede parcel- og rækkehuse i Hillerød Kommune (landet: {hp('dk','FJ',1)}), mens {hp('hilleroed','CN',1)} bruger naturgas og {hp('hilleroed','VP',1)} har varmepumpe.",
 "herlev": lambda: f"I Herlev Kommune har {hp('herlev','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme mod {hp('dk','FJ',1)} på landsplan, og {hp('herlev','CN',1)} fyrer med naturgas.",
})
FV_SOURCES_H.update({"hilleroed": "Lokal varmeproduktion og de fem byområder uden fjernvarme", "herlev": "Affaldsvarme, brændselsmix og tidsplanen for udbygningen"})
_reg_age_old30 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "hilleroed":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Hillerød Kommune ({pct(B['1960-1979'], t)}) er fra 1960–79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) er bygget før 1960. Tallene er kommunetal. Er huset fredet eller bevaringsværdigt, kan du ikke regne med dispensation, så tjek SAVE-registret og lokalplanen, før du bestiller.", ["hil_sol", "hil_trin1"])
    if c == "herlev":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Herlev Kommune ({pct(B['1960-1979'], t)}) er fra 1960–79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) er bygget før 1960. Mange af områderne er omfattet af ældre byplanvedtægter og lokalplaner, så tjek, om din ejendom har bestemmelser om materialer eller ensartethed, før du bestiller.", ["her_sol", "her_bygg"])
    return _reg_age_old30(c, kommune)

# ---------- daglig by-rutine 1. dec. 2026: Albertslund (vp_page False, som Frederiksberg) og Glostrup ----------
SOL_ORDER.update({
 "albertslund": ["lokalt", "tage", "boliger", "produktion", "faq", "guides"],
 "glostrup": ["boliger", "lokalt", "produktion", "tage", "guides", "faq"],
})
VP_ORDER.update({
 "glostrup": ["lokalt", "opvarmning", "lokale-byer", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "albertslund": ["opvarmning", "status", "andel", "priser", "varmekilder", "billigst", "lokale-byer", "lokalt", "faq"],
 "glostrup": ["andel", "status", "varmekilder", "priser", "billigst", "faq"],
})
SOL_PROD.update({
 "albertslund": ("Hvad giver solceller i Albertslund? Beregnet produktion pr. kWp",
  lambda: f"PVGIS 5.3 giver for Albertslund ca. {tal(PV['albertslund']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning, så et anlæg på 6 kWp producerer ca. {tal(PV['albertslund']['syd']*6)} kWh. Mod øst giver det ca. {tal(PV['albertslund']['oest'])} og mod vest ca. {tal(PV['albertslund']['vest'])} kWh pr. kWp, og vinklen med mest sol er {tal(PV['albertslund']['opt_angle'])}° ({tal(PV['albertslund']['opt'])} kWh pr. kWp)."),
 "glostrup": ("Solindstråling i Glostrup: sydtag, øst-vest og bedste vinkel",
  lambda: f"For Glostrup beregner PVGIS 5.3 ca. {tal(PV['glostrup']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35°, altså ca. {tal(PV['glostrup']['syd']*6)} kWh for 6 kWp. Øst- og vestvendte tage ligger på ca. {tal(PV['glostrup']['oest'])} og {tal(PV['glostrup']['vest'])} kWh pr. kWp, og den bedste hældning er {tal(PV['glostrup']['opt_angle'])}° med ca. {tal(PV['glostrup']['opt'])} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"albertslund": ["pv_albertslund", "pvo_albertslund", "pvv_albertslund"], "glostrup": ["pv_glostrup", "pvo_glostrup", "pvv_glostrup"]})
SOL_ROOF.update({
 "albertslund": ("Mere end hvert andet tag i Albertslund Kommune er fladt",
  lambda: f"{rp('albertslund','02')} af parcel- og rækkehusene i Albertslund Kommune har <strong>built-up (fladt tag)</strong> ({rk(lambda x: ROOF[x]['T']['02'] / ROOF[x]['tot'], 'albertslund', 'højeste')} andel af de {nw()} byer, mod {rp('dk','02')} på landsplan), og {rp('albertslund','04')} har tagpap med taghældning. Fibercement inkl. asbest udgør {rp('albertslund','06')}, mens tegl kun er på {rp('albertslund','10')} af husene. I Albertslund Syd må tagene ifølge lokalplan 4.10 kun dækkes med sort, plant tagmateriale som tagpap eller begrønnede tage.",
   ["dst_bygb50", "alb_lp410"]),
 "glostrup": ("Tegl er det mest almindelige tag i Glostrup, og over hvert femte er fibercement",
  lambda: f"{rp('glostrup','10')} af parcel- og rækkehusene i Glostrup Kommune har <strong>tegltag</strong>, og {rp('glostrup','06')} har fibercement inkl. asbest. Cementsten udgør {rp('glostrup','08')}, tagpap med taghældning {rp('glostrup','04')}, og kun {rp('glostrup','02')} har fladt tag. Landet ligger på {rp('dk','10')} tegl og {rp('dk','06')} fibercement. Tjek tagets stand og et eventuelt asbestindhold, før du bestiller solceller.",
   ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "albertslund": lambda: f"Albertslund Kommune har {tal(STOCK['albertslund']['tot'])} beboede parcel- og rækkehuse, og {tal(STOCK['albertslund']['raekke'])} af dem ({pct(STOCK['albertslund']['raekke'], STOCK['albertslund']['tot'])}) er række-, kæde- eller dobbelthuse, {rk(lambda x: STOCK[x]['raekke'] / STOCK[x]['tot'], 'albertslund', 'højeste')} andel af de {nw()} byer, mod {pct(STOCK['dk']['raekke'], STOCK['dk']['tot'])} på landsplan. {pct(STOCK['albertslund']['B']['1960-1979'], STOCK['albertslund']['tot'])} er opført 1960–79, og kun {pct(STOCK['albertslund']['ejer'], STOCK['albertslund']['tot'])} er ejerboliger, {rk(_EJ, 'albertslund', 'laveste', art='den', rev=True)} andel. Albertslund udgør ét byområde i statistikken, så tallene gælder både by og kommune.",
 "glostrup": lambda: f"Glostrup Kommune har {tal(STOCK['glostrup']['tot'])} beboede parcel- og rækkehuse, hvoraf {tal(STOCK['glostrup']['parcel'])} er parcel- og stuehuse og {tal(STOCK['glostrup']['raekke'])} række-, kæde- og dobbelthuse. {pct(STOCK['glostrup']['ejer'], STOCK['glostrup']['tot'])} er ejerboliger, {pct(STOCK['glostrup']['B']['før 1960'], STOCK['glostrup']['tot'])} er bygget før 1960, og {pct(STOCK['glostrup']['B']['2000+'], STOCK['glostrup']['tot'])} er fra 2000 eller senere. Glostrup udgør ét byområde med {tal(TOWNS['glostrup'][0][1])} indbyggere i Danmarks Statistiks opgørelse.",
})
SOL_HOMES_SRC_NEW.update({"albertslund": ["alb_lp410", "alb_bygg"], "glostrup": ["glo_sol"]})
SOL_HOMES_H.update({"albertslund": "Rækkehusene fra 1960'erne og 70'erne i Albertslund", "glostrup": "Ejerboliger og huse fra før 1960 i Glostrup"})
SOL_XFAQ.update({
 "albertslund": [("Hvor mange huse i Albertslund har fladt tag?", lambda: f"{tal(ROOF['albertslund']['T']['02'])} af de {tal(ROOF['albertslund']['tot'])} parcel- og rækkehuse med oplyst tagdækning ({rp('albertslund','02')}) har built-up (fladt tag), og {tal(ROOF['albertslund']['T']['04'])} ({rp('albertslund','04')}) har tagpap med taghældning ifølge Danmarks Statistik (BYGB50, 2026). Det er kommunetal.", ["dst_bygb50"])],
 "glostrup": [("Hvilket tag er mest almindeligt i Glostrup?", lambda: f"Tegl er mest udbredt med {tal(ROOF['glostrup']['T']['10'])} af {tal(ROOF['glostrup']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('glostrup','10')}), efterfulgt af fibercement inkl. asbest ({rp('glostrup','06')}) og cementsten ({rp('glostrup','08')}).", ["dst_bygb50"])],
})
VP_HEAT.update({
 "albertslund": ("98 % af husene i Albertslund Kommune har fjernvarme",
  lambda: f"{hp('albertslund','FJ',1)} af de {tal(hs('albertslund'))} beboede parcel- og rækkehuse i Albertslund Kommune har fjernvarme, mod {hp('dk','FJ')} på landsplan. Kun {tal(HEAT['albertslund']['CN'])} bruger naturgas, {tal(HEAT['albertslund']['ELV'])} har elvarme og {tal(HEAT['albertslund']['VP'])} har varmepumpe. Kommunens varmeplan fra 2022 opgjorde fjernvarmens andel til ca. 96 % af opvarmningen."),
 "glostrup": ("Gas og fjernvarme fylder 85 % af opvarmningen i Glostrup Kommune",
  lambda: f"{tal(HEAT['glostrup']['CN'])} af de {tal(hs('glostrup'))} beboede parcel- og rækkehuse i Glostrup Kommune ({hp('glostrup','CN',1)}) fyrer med <strong>naturgas</strong>, og {tal(HEAT['glostrup']['FJ'])} ({hp('glostrup','FJ',1)}) har fjernvarme. {tal(HEAT['glostrup']['VP'])} ({hp('glostrup','VP',1)}) har varmepumpe, {tal(HEAT['glostrup']['ELV'])} har elvarme og {tal(HEAT['glostrup']['CO'])} oliefyr. Glostrup udgør ét byområde i statistikken, så tallene gælder både by og kommune."),
})
VP_HEAT_SRC_NEW.update({"albertslund": ["alb_vp"], "glostrup": ["glo_fv_tid", "glo_fv_status"]})
VP_TOWNS.update({
 "albertslund": [("Hele kommunen", "Fjernvarme fra Albertslund Forsyning, som får varmen fra VEKS", ["alb_vp", "alb_dekl"]),
                 ("Herstedøster Landsby og Villaby", "Gasforsynede områder, hvor en konvertering til fjernvarme er godkendt ifølge varmeplanen", ["alb_vp"]),
                 ("Risby", "Ca. 48 ejendomme; varmeplanen vurderer, at fjernvarme ikke er levedygtigt, og kommunen anbefaler grøn individuel opvarmning, fx varmepumper", ["alb_vp"])],
 "glostrup": [("Glostrup (kommunens del af hovedstadsområdet)", "Naturgas er mest udbredt; Glostrup Forsyning udbygger fjernvarmen til 2.700 ejendomme frem mod 2027", ["glo_fv_tid", "glo_fv_status"]),
              ("Syd for jernbanen", "Fjernvarme leveres af Brøndby Fjernvarme", ["glo_fv_tid"])],
})
VP_TOWNS_NOTE.update({
 "albertslund": "Når 98 % af parcel- og rækkehusene allerede har fjernvarme, er en varmepumpe som erstatning for fjernvarmen sjældent det første, du bør regne på. Prisen ligger dog over landsgennemsnittet, så sammenlign de faste takster og de 18 måneders udtrædelsesvarsel med varmepumpens drift, før du beslutter dig. Varmepumpen er først og fremmest relevant for de få huse uden fjernvarme.",
 "glostrup": "Glostrup udgør kun ét byområde i Danmarks Statistiks opgørelse, så opvarmningstallene gælder kommunen som helhed. Om din adresse står på Glostrup Forsynings tidsplan, kan du se på selskabets kort.",
})
VP_XFAQ.update({
 "albertslund": [("Hvor mange huse i Albertslund har ikke fjernvarme?", lambda: f"Kun {tal(hs('albertslund') - HEAT['albertslund']['FJ'])} af {tal(hs('albertslund'))} beboede parcel- og rækkehuse ({pct(hs('albertslund') - HEAT['albertslund']['FJ'], hs('albertslund'), 1)}) ifølge Danmarks Statistik, 2026. Heraf har {tal(HEAT['albertslund']['CN'])} naturgas, {tal(HEAT['albertslund']['ELV'])} elvarme og {tal(HEAT['albertslund']['VP'])} varmepumpe.", ["dst_bol102"])],
 "glostrup": [("Hvor mange huse i Glostrup har varmepumpe?", lambda: f"{tal(HEAT['glostrup']['VP'])} af {tal(hs('glostrup'))} beboede parcel- og rækkehuse ({hp('glostrup','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['glostrup']['CN'])} ({hp('glostrup','CN',1)}) har naturgas og {tal(HEAT['glostrup']['FJ'])} ({hp('glostrup','FJ',1)}) har fjernvarme.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "albertslund": [("<strong>Hvem leverer:</strong> Albertslund Forsyning, stiftet i 1964, køber varmen hos VEKS, som har leveret siden 1987. Deklarationen for 2025 er udarbejdet af VEKS og viser, at træpiller og flis tilsammen leverer ca. to tredjedele af varmen.", ["alb_vp", "alb_dekl"]),
                 ("<strong>Om CO₂-tallet:</strong> deklarationen opgiver 4,0 kg CO₂-ækvivalenter pr. GJ, men 11,1 kg, hvis man medregner emissionerne fra affaldet. 94 % af brændslerne er CO₂-neutrale.", ["alb_dekl"])],
 "glostrup": [("<strong>Hvem leverer:</strong> Glostrup Forsyning køber fjernvarmen hos VEKS. Deklarationen for 2025 viser, at træpiller (37,8 %) og flis (26,3 %) er de største kilder, og at udledningen er 3,6 kg CO₂-ækvivalenter pr. GJ.", ["glo_dekl", "glo_veks"]),
              ("<strong>Udbygning:</strong> fjernvarmen udvides til 2.700 ejendomme, og arbejdet i hvert område går i gang, når mindst 40 % har underskrevet en kundeaftale. Syd for jernbanen er det Brøndby Fjernvarme, du skal kontakte.", ["glo_fv_tid", "glo_fv_status"])],
})
FV_SHARE.update({
 "albertslund": lambda: f"{hp('albertslund','FJ',1)} af de beboede parcel- og rækkehuse i Albertslund Kommune har fjernvarme, mod {hp('dk','FJ',1)} i hele landet. Det efterlader kun {tal(hs('albertslund') - HEAT['albertslund']['FJ'])} huse med anden opvarmning, heraf {tal(HEAT['albertslund']['VP'])} med varmepumpe.",
 "glostrup": lambda: f"I Glostrup Kommune bruger {hp('glostrup','CN',1)} af de beboede parcel- og rækkehuse naturgas og {hp('glostrup','FJ',1)} har fjernvarme, mod {hp('dk','FJ',1)} fjernvarme på landsplan. {hp('glostrup','VP',1)} har varmepumpe.",
})
FV_SOURCES_H.update({"albertslund": "VEKS-varme, brændselsmix og lavtemperatur", "glostrup": "Varmekilder og udbygningen til 2027"})
_reg_age_old31 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "albertslund":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Albertslund Kommune ({pct(B['1960-1979'], t)}) er fra 1960–79, og {pct(s['raekke'], t)} er række-, kæde- eller dobbelthuse. Kommunens byggeside nævner ikke solceller særskilt, så læs din lokalplan og eventuelle deklarationer fra grundejerforeningen, før du bestiller.", ["alb_bygg", "alb_lp410"])
    if c == "glostrup":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Glostrup Kommune ({pct(B['før 1960'], t)}) er bygget før 1960, og {tal(B['1960-1979'])} ({pct(B['1960-1979'], t)}) er fra 1960–79. Er din ejendom omfattet af en lokalplan, byplanvedtægt eller servitut, skal anlægget leve op til kravene dér, før du bestiller.", ["glo_sol", "glo_sol2"])
    return _reg_age_old31(c, kommune)


SOL_ORDER.update({
 "noerresundby": ["lokalt", "produktion", "boliger", "tage", "faq", "guides"],
 "ringsted": ["tage", "lokalt", "produktion", "boliger", "guides", "faq"],
})
VP_ORDER.update({
 "noerresundby": ["opvarmning", "lokale-byer", "lokalt", "pris", "faq", "guides"],
 "ringsted": ["lokalt", "opvarmning", "lokale-byer", "pris", "guides", "faq"],
})
FV_ORDER.update({
 "noerresundby": ["andel", "status", "priser", "varmekilder", "billigst", "faq"],
 "ringsted": ["status", "andel", "priser", "varmekilder", "billigst", "faq"],
})
SOL_PROD.update({
 "noerresundby": ("Sol over Nørresundby: produktion beregnet på byens egne koordinater",
  lambda: f"PVGIS 5.3 giver for Nørresundby ca. {tal(PV['noerresundby']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så 6 kWp lander på ca. {tal(PV['noerresundby']['syd']*6)} kWh. Øst og vest ligger på ca. {tal(PV['noerresundby']['oest'])} og {tal(PV['noerresundby']['vest'])} kWh pr. kWp, og den bedste vinkel er {tal(PV['noerresundby']['opt_angle'])}° med ca. {tal(PV['noerresundby']['opt'])} kWh pr. kWp. Koordinaterne er Nørresundbys egne, ikke Aalborgs midtby."),
 "ringsted": ("Hvad giver solceller i Ringsted? Syd, øst, vest og bedste hældning",
  lambda: f"I Ringsted beregner PVGIS 5.3 ca. {tal(PV['ringsted']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35°, dvs. ca. {tal(PV['ringsted']['syd']*6)} kWh for et 6 kWp-anlæg. Øst- og vestvendte tage giver ca. {tal(PV['ringsted']['oest'])} og {tal(PV['ringsted']['vest'])} kWh pr. kWp, og den optimale hældning er {tal(PV['ringsted']['opt_angle'])}° ({tal(PV['ringsted']['opt'])} kWh pr. kWp)."),
})
SOL_PROD_SRC_NEW.update({"noerresundby": ["pv_noerresundby", "pvo_noerresundby", "pvv_noerresundby"], "ringsted": ["pv_ringsted", "pvo_ringsted", "pvv_ringsted"]})
SOL_ROOF.update({
 "noerresundby": ("Fibercement er det mest almindelige tag i Aalborg Kommune",
  lambda: f"{rp('noerresundby','06')} af parcel- og rækkehusene i <strong>Aalborg Kommune</strong> har fibercementtag inkl. asbest, efterfulgt af cementsten ({rp('noerresundby','08')}) og tegl ({rp('noerresundby','10')}). Landet ligger på {rp('dk','06')} fibercement. Tallene er kommunetal og dækker også Aalborg og de øvrige byer i kommunen, ikke kun Nørresundby. Tjek tagets stand – og om det indeholder asbest – før du bestiller.",
   ["dst_bygb50", "bolius_asb"]),
 "ringsted": ("Tre tagtyper deler parcelhusene i Ringsted næsten ligeligt",
  lambda: f"I Ringsted Kommune har {rp('ringsted','06')} af parcel- og rækkehusene <strong>fibercementtag inkl. asbest</strong>, {rp('ringsted','08')} cementsten og {rp('ringsted','10')} tegl. De tre materialer dækker tilsammen godt fire ud af fem tage. Der findes også {tal(ROOF['ringsted']['T']['14'])} stråtage ({rp('ringsted','14')}). Tjek tagets stand og et eventuelt asbestindhold, før du bestiller solceller.",
   ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "noerresundby": lambda: f"Nørresundby har {tal(town('noerresundby','Nørresundby'))} indbyggere og er den næststørste by i Aalborg Kommune efter Aalborg med {tal(town('noerresundby','Aalborg'))}. Bolig- og tagtallene er derimod kommunetal: kommunen har {tal(STOCK['noerresundby']['tot'])} beboede parcel- og rækkehuse, {pct(STOCK['noerresundby']['parcel'], STOCK['noerresundby']['tot'])} er parcel- og stuehuse, og {pct(STOCK['noerresundby']['ejer'], STOCK['noerresundby']['tot'])} er ejerboliger. {pct(STOCK['noerresundby']['B']['1960-1979'], STOCK['noerresundby']['tot'])} er opført i 1960–79, og {pct(STOCK['noerresundby']['B']['før 1960'], STOCK['noerresundby']['tot'])} er fra før 1960.",
 "ringsted": lambda: f"Selve Ringsted har {tal(town('ringsted','Ringsted'))} indbyggere. Ringsted Kommune har {tal(STOCK['ringsted']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['ringsted']['parcel'], STOCK['ringsted']['tot'])} er parcel- og stuehuse og {pct(STOCK['ringsted']['ejer'], STOCK['ringsted']['tot'])} er ejerboliger. {pct(STOCK['ringsted']['B']['før 1960'], STOCK['ringsted']['tot'])} er bygget før 1960, og {pct(STOCK['ringsted']['B']['2000+'], STOCK['ringsted']['tot'])} er fra 2000 eller senere. Blandt de øvrige byer er Jystrup, Ørslev, Vetterslev og Kværkeby de største.",
})
SOL_HOMES_SRC_NEW.update({"noerresundby": ["dst_by3", "dst_bol101"], "ringsted": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"noerresundby": "Nørresundby by og boligerne i hele Aalborg Kommune", "ringsted": "Ringsted by og de øvrige byer i kommunen"})
SOL_XFAQ.update({
 "noerresundby": [("Gælder tag- og boligtal kun Nørresundby?", lambda: f"Nej. Tag- og boligstatistikken er for hele Aalborg Kommune, som også omfatter Aalborg og en række mindre byer. Nørresundby selv har {tal(town('noerresundby','Nørresundby'))} indbyggere. {tal(ROOF['noerresundby']['T']['06'])} af {tal(ROOF['noerresundby']['tot'])} parcel- og rækkehuse med oplyst tag i kommunen ({rp('noerresundby','06')}) har fibercement inkl. asbest.", ["dst_bygb50", "dst_by3"])],
 "ringsted": [("Hvilket tag er mest almindeligt i Ringsted Kommune?", lambda: f"Fibercement inkl. asbest er lidt foran med {tal(ROOF['ringsted']['T']['06'])} af {tal(ROOF['ringsted']['tot'])} parcel- og rækkehuse med oplyst tag ({rp('ringsted','06')}), derefter kommer cementsten ({rp('ringsted','08')}) og tegl ({rp('ringsted','10')}).", ["dst_bygb50"])],
})
VP_HEAT.update({
 "noerresundby": ("Næsten ni ud af ti huse i Aalborg Kommune har fjernvarme",
  lambda: f"{tal(HEAT['noerresundby']['FJ'])} af de {tal(hs('noerresundby'))} beboede parcel- og rækkehuse i <strong>Aalborg Kommune</strong> ({hp('noerresundby','FJ',1)}) har fjernvarme. {tal(HEAT['noerresundby']['VP'])} ({hp('noerresundby','VP',1)}) har varmepumpe, {tal(HEAT['noerresundby']['CO'])} oliefyr og {tal(HEAT['noerresundby']['CN'])} naturgas. Det er kommunetal; Nørresundby ligger i det centrale fjernvarmeområde, men tallene dækker også Aalborg og omegnsbyerne."),
 "ringsted": ("Kun en tredjedel af husene i Ringsted Kommune har fjernvarme",
  lambda: f"{tal(HEAT['ringsted']['FJ'])} af de {tal(hs('ringsted'))} beboede parcel- og rækkehuse i Ringsted Kommune ({hp('ringsted','FJ',1)}) har <strong>fjernvarme</strong>. {tal(HEAT['ringsted']['CN'])} ({hp('ringsted','CN',1)}) fyrer med naturgas, {tal(HEAT['ringsted']['VP'])} ({hp('ringsted','VP',1)}) har varmepumpe, {tal(HEAT['ringsted']['CO'])} oliefyr og {tal(HEAT['ringsted']['ELV'])} elvarme. Fordelingen gør valget mellem fjernvarme og varmepumpe mere åbent end i mange andre kommuner."),
})
VP_HEAT_SRC_NEW.update({"noerresundby": ["ns_varmeplan", "dst_bol102"], "ringsted": ["ri_varme", "dst_bol102"]})
VP_TOWNS.update({
 "noerresundby": [("Nørresundby", "24.831 indbyggere nord for Limfjorden; ligger i Aalborg Varmes centrale forsyningsområde", ["dst_by3", "ns_varmeplan"]),
                  ("Aalborg midtby syd for fjorden", "Kommunens største by; samme fjernvarmeselskab og samme kommunetal for opvarmning", ["dst_by3", "dst_bol102"]),
                  ("Ajstrup", "Det eneste af de fire screenede områder, hvor en konvertering til fjernvarme gennemføres", ["ns_varmeplan"])],
 "ringsted": [("Ringsted", "Hovedbyen med 23.866 indbyggere; en stor del er allerede fjernvarmeforsynet af Ringsted Fjernvarme", ["dst_by3", "ri_varme"]),
              ("Benløse", "Ca. 2.500 boliger er udlagt til fjernvarme, med krav om mindst 60 % tilmelding i hvert energidistrikt", ["ri_varme", "ri_benloese"]),
              ("Kværkeby", "Tilmelding er åbnet, men projektet afventer endelig godkendelse", ["ri_kvaerkeby"])],
})
VP_TOWNS_NOTE.update({
 "noerresundby": "Indbyggertal og solindstråling gælder selve Nørresundby, mens opvarmning, boliger og tage er opgjort for hele Aalborg Kommune. Om din adresse allerede har fjernvarmestik, kan du spørge Aalborg Forsyning.",
 "ringsted": "Indbyggertal og PVGIS-koordinater gælder selve Ringsted, mens opvarmnings-, bolig- og tagtallene er for hele kommunen. Spørg Ringsted Forsyning, om din adresse kan tilsluttes, før du vælger mellem fjernvarme og varmepumpe.",
})
VP_XFAQ.update({
 "noerresundby": [("Gælder fjernvarmeandelen kun Nørresundby?", lambda: f"Nej. {hp('noerresundby','FJ',1)} af de beboede parcel- og rækkehuse med fjernvarme er et kommunetal for Aalborg Kommune. Nørresundby by har {tal(town('noerresundby','Nørresundby'))} indbyggere og ligger i det centrale net, men tallene omfatter også Aalborg og omegnsbyerne.", ["dst_bol102", "dst_by3"])],
 "ringsted": [("Hvor mange huse i Ringsted Kommune har varmepumpe?", lambda: f"{tal(HEAT['ringsted']['VP'])} af {tal(hs('ringsted'))} beboede parcel- og rækkehuse ({hp('ringsted','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['ringsted']['FJ'])} ({hp('ringsted','FJ',1)}) har fjernvarme og {tal(HEAT['ringsted']['CN'])} ({hp('ringsted','CN',1)}) naturgas.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "noerresundby": [("<strong>Hvem leverer:</strong> Aalborg Varme A/S (Aalborg Forsyning) forsyner det centrale net, som Nørresundby indgår i. Kundeservice ligger i Norbis Park i Vodskov.", ["ns_fvpris", "ns_takst"]),
                  ("<strong>Udbygning:</strong> kommunen vurderer ikke, at der er grundlag for yderligere fjernvarme ud over konverteringen i Ajstrup. Tilslutningspligt kan ikke pålægges i nye områder efter 1. januar 2019.", ["ns_varmeplan", "ns_varme"])],
 "ringsted": [("<strong>Hvem leverer:</strong> Ringsted Fjernvarme A/S under Ringsted Forsyning, Bragesvej 18 i Ringsted.", ["ri_takst"]),
              ("<strong>Udbygning:</strong> Benløse udlægges med ca. 2.500 boliger, så antallet af fjernvarmeforsynede ejendomme ventes at stige fra ca. 8.000 til ca. 11.000 frem mod 2028, hvis tilslutningen rammer mindst 60 % i hvert distrikt. Kværkeby afventer godkendelse.", ["ri_varme", "ri_benloese", "ri_kvaerkeby"])],
})
FV_SHARE.update({
 "noerresundby": lambda: f"{hp('noerresundby','FJ',1)} af de beboede parcel- og rækkehuse i Aalborg Kommune har fjernvarme, mod {hp('dk','FJ',1)} på landsplan. Andelen er et kommunetal; Nørresundby selv ligger i det centrale net.",
 "ringsted": lambda: f"I Ringsted Kommune har {hp('ringsted','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mens {hp('ringsted','CN',1)} bruger naturgas og {hp('ringsted','VP',1)} har varmepumpe (landet: {hp('dk','FJ',1)} fjernvarme).",
})
FV_SOURCES_H.update({"noerresundby": "Aalborg Varme og varmeplanens grænse for ny udbygning", "ringsted": "Benløse, Kværkeby og prisen under landsgennemsnittet"})
_reg_age_old32 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "noerresundby":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Aalborg Kommune ({pct(B['1960-1979'], t)}) er fra 1960–79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) er ældre end 1960. Tallene er kommunetal. Udskiftning af tagbeklædning kræver som udgangspunkt ikke tilladelse, men tjek lokalplan og deklarationer for din adresse i Nørresundby, før du bestiller.", ["ns_byg", "dst_bol101"])
    if c == "ringsted":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Ringsted Kommune ({pct(B['før 1960'], t)}) er bygget før 1960, og {tal(B['2000+'])} ({pct(B['2000+'], t)}) er fra 2000 eller senere. Solceller lagt direkte på tagfladen kræver som udgangspunkt ikke tilladelse, men højst halve tagfladen uden dispensation, og bevaringsværdige bygninger er undtaget.", ["ri_sol"])
    return _reg_age_old32(c, kommune)


# ---------- daglig by-rutine 3. dec. 2026: Ishøj (ét BY3-byområde) og Smørumnedre (1:mange: kommunetal for Egedal, by-tal for Smørumnedre-byområdet) ----------
SOL_ORDER.update({
 "ishoej": ["tage", "lokalt", "boliger", "produktion", "faq", "guides"],
 "smoerumnedre": ["lokalt", "tage", "boliger", "produktion", "guides", "faq"],
})
VP_ORDER.update({
 "ishoej": ["opvarmning", "lokalt", "lokale-byer", "pris", "faq", "guides"],
 "smoerumnedre": ["lokalt", "lokale-byer", "opvarmning", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "ishoej": ["priser", "status", "andel", "varmekilder", "billigst", "faq"],
 "smoerumnedre": ["priser", "billigst", "status", "andel", "varmekilder", "faq"],
})
SOL_PROD.update({
 "ishoej": ("Solcellernes årsproduktion i Ishøj: beregnet pr. kWp",
  lambda: f"PVGIS 5.3 beregner for Ishøj ca. {tal(PV['ishoej']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, dvs. ca. {tal(PV['ishoej']['syd']*6)} kWh for 6 kWp. Øst- og vestvendte tage giver ca. {tal(PV['ishoej']['oest'])} og {tal(PV['ishoej']['vest'])} kWh pr. kWp, og den optimale hældning er {tal(PV['ishoej']['opt_angle'])}° med ca. {tal(PV['ishoej']['opt'])} kWh pr. kWp."),
 "smoerumnedre": ("Hvad leverer et tag i Smørumnedre? PVGIS-tal pr. kWp",
  lambda: f"For Smørumnedres egne koordinater regner PVGIS 5.3 med ca. {tal(PV['smoerumnedre']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35°, så et 6 kWp-anlæg giver ca. {tal(PV['smoerumnedre']['syd']*6)} kWh. Mod øst og vest bliver det ca. {tal(PV['smoerumnedre']['oest'])} og {tal(PV['smoerumnedre']['vest'])} kWh pr. kWp, og vinklen med mest sol er {tal(PV['smoerumnedre']['opt_angle'])}° ({tal(PV['smoerumnedre']['opt'])} kWh pr. kWp)."),
})
SOL_PROD_SRC_NEW.update({"ishoej": ["pv_ishoej", "pvo_ishoej", "pvv_ishoej"], "smoerumnedre": ["pv_smoerumnedre", "pvo_smoerumnedre", "pvv_smoerumnedre"]})
SOL_ROOF.update({
 "ishoej": ("Næsten fire ud af ti tage i Ishøj Kommune er fibercement",
  lambda: f"{rp('ishoej','06')} af parcel- og rækkehusene i Ishøj Kommune har <strong>fibercementtag inkl. asbest</strong>, {rp('ishoej','08')} har cementsten, {rp('ishoej','02')} har fladt tag og {rp('ishoej','10')} tegl. Fibercement er den tagtype, der oftest rummer asbest, så få taget vurderet, før du bestiller solceller. Landet ligger på {rp('dk','06')} fibercement og {rp('dk','10')} tegl.",
  ["dst_bygb50", "bolius_asb"]),
 "smoerumnedre": ("Tagene i Egedal Kommune: næsten seks ud af ti er fibercement eller cementsten",
  lambda: f"I Egedal Kommune har {rp('smoerumnedre','06')} af parcel- og rækkehusene <strong>fibercement inkl. asbest</strong> og {rp('smoerumnedre','08')} <strong>cementsten</strong>, mens {rp('smoerumnedre','10')} har tegl og {rp('smoerumnedre','02')} fladt tag. Tallene er kommunetal og gælder ikke kun den del af Smørumnedre, der ligger i Egedal. Tjek tagets stand og et eventuelt asbestindhold, før du bestiller solceller.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "ishoej": lambda: f"Ishøj Kommune har {tal(STOCK['ishoej']['tot'])} beboede parcel- og rækkehuse, og {tal(STOCK['ishoej']['raekke'])} af dem ({pct(STOCK['ishoej']['raekke'], STOCK['ishoej']['tot'])}) er række-, kæde- eller dobbelthuse, {rk(lambda x: STOCK[x]['raekke'] / STOCK[x]['tot'], 'ishoej', 'højeste')} andel af de {nw()} byer, mod {pct(STOCK['dk']['raekke'], STOCK['dk']['tot'])} på landsplan. {pct(STOCK['ishoej']['B']['1960-1979'], STOCK['ishoej']['tot'])} er opført 1960–79, og {pct(STOCK['ishoej']['ejer'], STOCK['ishoej']['tot'])} er ejerboliger. Ishøj udgør ét byområde i statistikken med {tal(TOWNS['ishoej'][0][1])} indbyggere i kommunens del af hovedstadsområdet; Ishøj Landsby har {tal(town('ishoej','Ishøj Landsby'))} og Torslunde {tal(town('ishoej','Torslunde'))}.",
 "smoerumnedre": lambda: f"Smørumnedre-byområdet har {tal(21918)} indbyggere i alt, men kun {tal(TOWNS['smoerumnedre'][0][1])} bor i Egedal Kommune; resten bor i Ballerup og Furesø. Boligtallene gælder hele Egedal Kommune: {tal(STOCK['smoerumnedre']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['smoerumnedre']['ejer'], STOCK['smoerumnedre']['tot'])} er ejerboliger og {pct(STOCK['smoerumnedre']['raekke'], STOCK['smoerumnedre']['tot'])} er række-, kæde- eller dobbelthuse. {pct(STOCK['smoerumnedre']['B']['1960-1979'], STOCK['smoerumnedre']['tot'])} er opført 1960–79.",
})
SOL_HOMES_SRC_NEW.update({"ishoej": ["dst_by3", "dst_bol101"], "smoerumnedre": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"ishoej": "Rækkehuse og 1960'er-huse i Ishøj", "smoerumnedre": "Smørumnedre på tværs af tre kommuner"})
SOL_XFAQ.update({
 "ishoej": [("Hvor mange huse i Ishøj er rækkehuse?", lambda: f"{tal(STOCK['ishoej']['raekke'])} af {tal(STOCK['ishoej']['tot'])} beboede parcel- og rækkehuse i Ishøj Kommune ({pct(STOCK['ishoej']['raekke'], STOCK['ishoej']['tot'])}) er række-, kæde- eller dobbelthuse ifølge Danmarks Statistik (BOL101, 2026).", ["dst_bol101"])],
 "smoerumnedre": [("Hvor mange bor i Smørumnedre, og hvilken kommune hører de til?", lambda: f"Smørumnedre-byområdet har {tal(21918)} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026): {tal(TOWNS['smoerumnedre'][0][1])} i Egedal Kommune, 8.663 i Ballerup Kommune og 2.420 i Furesø Kommune.", ["dst_by3"])],
})
VP_HEAT.update({
 "ishoej": ("43 % af husene i Ishøj Kommune fyrer med naturgas",
  lambda: f"{tal(HEAT['ishoej']['CN'])} af de {tal(hs('ishoej'))} beboede parcel- og rækkehuse i Ishøj Kommune ({hp('ishoej','CN',1)}) fyrer med <strong>naturgas</strong>, og {tal(HEAT['ishoej']['FJ'])} ({hp('ishoej','FJ',1)}) har fjernvarme. {tal(HEAT['ishoej']['VP'])} ({hp('ishoej','VP',1)}) har varmepumpe, {tal(HEAT['ishoej']['ELV'])} har elvarme og {tal(HEAT['ishoej']['CO'])} oliefyr. Ishøj udgør ét byområde i statistikken, så tallene gælder både by og kommune."),
 "smoerumnedre": ("Gas, fjernvarme og varmepumpe i Egedal Kommune",
  lambda: f"I Egedal Kommune fyrer {hp('smoerumnedre','CN',1)} af de {tal(hs('smoerumnedre'))} beboede parcel- og rækkehuse med <strong>naturgas</strong>, mens {hp('smoerumnedre','FJ',1)} har fjernvarme og {hp('smoerumnedre','VP',1)} har varmepumpe ({tal(HEAT['smoerumnedre']['VP'])} huse). {tal(HEAT['smoerumnedre']['ELV'])} har elvarme og {tal(HEAT['smoerumnedre']['CO'])} oliefyr. Det er kommunetal; i selve Smørumnedre forsyner Smørum Kraftvarme ca. to tredjedele af bebyggelsen."),
})
VP_HEAT_SRC_NEW.update({"ishoej": ["ish_fv_omr", "dst_bol102"], "smoerumnedre": ["smk_om", "dst_bol102"]})
VP_TOWNS.update({
 "ishoej": [("Ishøj (kommunens del af hovedstadsområdet)", "Udbygning i etaper; flere villakvarterer er åbne for tilmelding, og strandområdet står som område 5", ["ish_fv_omr"]),
            ("Ishøj Landsby og Torslunde", "Står på forsyningens liste over områder, der er åbne for tilmelding, sammen med Vestervang", ["ish_fv_omr"])],
 "smoerumnedre": [("Smørumnedre (delen i Egedal Kommune)", "Smørum Kraftvarme forsyner ca. to tredjedele af bebyggelsen; prisen er blandt landets laveste", ["smk_om", "ft_pris"]),
                  ("Gasopvarmede områder uden fjernvarme", "Udvidelsen i det centrale Smørum og i Frugtvangen og Hindbærvangen er droppet eller anbefalet annulleret; her er varmepumpe alternativet", ["smk_udv", "smk_ann", "smk_flod"])],
})
VP_TOWNS_NOTE.update({
 "ishoej": "Ligger din adresse i et område, der er åbent for tilmelding hos Ishøj Forsyning, så få et tilbud på fjernvarme med stikledningsbidrag og faste takster, og sammenlign det med en varmepumpe. Ligger adressen uden for udbygningen, er en luft til vand-varmepumpe det typiske valg, når gasfyret skal skiftes.",
 "smoerumnedre": "Har du gasfyr i centrale Smørum eller i Frugtvangen og Hindbærvangen, kommer fjernvarmen ikke. Bor du i Smørum Kraftvarmes eksisterende forsyningsområde, er værkets pris svær at slå. Opvarmningstallene er kommunetal for Egedal, så de siger ikke, hvor mange i Smørumnedre selv der har gasfyr.",
})
VP_XFAQ.update({
 "ishoej": [("Hvor mange huse i Ishøj har varmepumpe?", lambda: f"{tal(HEAT['ishoej']['VP'])} af {tal(hs('ishoej'))} beboede parcel- og rækkehuse ({hp('ishoej','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['ishoej']['CN'])} ({hp('ishoej','CN',1)}) har naturgas og {tal(HEAT['ishoej']['FJ'])} ({hp('ishoej','FJ',1)}) har fjernvarme.", ["dst_bol102"])],
 "smoerumnedre": [("Gælder opvarmningstallene kun Smørumnedre?", lambda: f"Nej. {hp('smoerumnedre','FJ',1)} med fjernvarme, {hp('smoerumnedre','CN',1)} med naturgas og {hp('smoerumnedre','VP',1)} med varmepumpe er tal for hele Egedal Kommune i 2026. Smørumnedre-byområdet strækker sig også ind i Ballerup og Furesø Kommune.", ["dst_bol102", "dst_by3"])],
})
FV_SOURCES.update({
 "ishoej": [("<strong>Hvem leverer:</strong> Ishøj Varmeværk A/S under Ishøj Forsyning, Industrivangen 34 i Ishøj, køber varmen hos VEKS.", ["ish_fv_takst", "ish_dekl"]),
            ("<strong>Udbygning:</strong> nettet udvides i etaper, og forsyningen har åbent for tilmelding i flere områder. Du kan slå din adresse op, og er dit område ikke klar, kan du se, hvornår forsyningen forventer at komme forbi.", ["ish_fv_omr", "ish_fv_tilmeld"])],
 "smoerumnedre": [("<strong>Hvem leverer:</strong> Smørum Kraftvarme A.m.b.A., Skebjergvej 25 i Smørum, et forbrugerejet nonprofit-selskab.", ["smk_om"]),
                  ("<strong>Udbygning:</strong> udvidelsen i centrale Smørum blev droppet, fordi kun 26 % af de gasopvarmede ejendomme meldte interesse, og projektet i Frugtvangen og Hindbærvangen er annulleret. Egedal Kommunes varmeplan har et mål om, at 80 % har adgang til fjernvarme i 2030.", ["smk_udv", "smk_ann", "ege_varme"])],
})
FV_SHARE.update({
 "ishoej": lambda: f"I Ishøj Kommune bruger {hp('ishoej','CN',1)} af de beboede parcel- og rækkehuse naturgas, og {hp('ishoej','FJ',1)} har fjernvarme, mod {hp('dk','FJ',1)} fjernvarme på landsplan. {hp('ishoej','VP',1)} har varmepumpe.",
 "smoerumnedre": lambda: f"I Egedal Kommune har {hp('smoerumnedre','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, {hp('smoerumnedre','CN',1)} bruger naturgas og {hp('smoerumnedre','VP',1)} har varmepumpe (landet: {hp('dk','FJ',1)} fjernvarme). Smørum Kraftvarme forsyner ca. to tredjedele af bebyggelsen i Smørumnedre selv.",
})
FV_SOURCES_H.update({"ishoej": "VEKS-varme, udbygning og tilslutning", "smoerumnedre": "Sol, varmepumpe og de droppede udvidelser"})
_reg_age_old33 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "ishoej":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Ishøj Kommune ({pct(B['1960-1979'], t)}) er fra 1960–79, og {pct(s['raekke'], t)} er række-, kæde- eller dobbelthuse. Kommunen beder dig tjekke lokalplan og deklarationer, før du sætter solceller op, også selv om anlægget ikke kræver tilladelse.", ["ish_sol"])
    if c == "smoerumnedre":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Egedal Kommune ({pct(B['1960-1979'], t)}) er fra 1960–79, og {pct(B['før 1960'], t)} er ældre end 1960. Tallene er kommunetal. Står der i en lokalplan eller deklaration noget om tagbelægning, skal du søge dispensation.", ["ege_sol"])
    return _reg_age_old33(c, kommune)

# ---------- daglig by-rutine 4. dec. 2026: Birkerød (1:mange: by-tal for Birkerød-byområdet, kommunetal for Rudersdal) og Farum (Furesø Kommune) ----------
SOL_ORDER.update({
 "birkeroed": ["lokalt", "tage", "boliger", "produktion", "faq", "guides"],
 "farum": ["tage", "boliger", "lokalt", "produktion", "guides", "faq"],
})
VP_ORDER.update({
 "birkeroed": ["opvarmning", "lokale-byer", "lokalt", "pris", "guides", "faq"],
 "farum": ["lokale-byer", "lokalt", "opvarmning", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "birkeroed": ["status", "priser", "andel", "varmekilder", "billigst", "faq"],
 "farum": ["priser", "status", "billigst", "andel", "varmekilder", "faq"],
})
SOL_PROD.update({
 "birkeroed": ("Hvad giver et tag i Birkerød? PVGIS-tal pr. kWp",
  lambda: f"For Birkerøds egne koordinater beregner PVGIS 5.3 ca. {tal(PV['birkeroed']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, dvs. ca. {tal(PV['birkeroed']['syd']*6)} kWh for 6 kWp. Øst- og vestvendte tage giver ca. {tal(PV['birkeroed']['oest'])} og {tal(PV['birkeroed']['vest'])} kWh pr. kWp, og den optimale hældning er {tal(PV['birkeroed']['opt_angle'])}° med ca. {tal(PV['birkeroed']['opt'])} kWh pr. kWp."),
 "farum": ("Solcellernes årsproduktion i Farum: beregnet pr. kWp",
  lambda: f"PVGIS 5.3 regner for Farum med ca. {tal(PV['farum']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35°, så 6 kWp giver ca. {tal(PV['farum']['syd']*6)} kWh. Mod øst og vest bliver det ca. {tal(PV['farum']['oest'])} og {tal(PV['farum']['vest'])} kWh pr. kWp, og vinklen med mest sol er {tal(PV['farum']['opt_angle'])}° ({tal(PV['farum']['opt'])} kWh pr. kWp)."),
})
SOL_PROD_SRC_NEW.update({"birkeroed": ["pv_birkeroed", "pvo_birkeroed", "pvv_birkeroed"], "farum": ["pv_farum", "pvo_farum", "pvv_farum"]})
SOL_ROOF.update({
 "birkeroed": ("Næsten fire ud af ti tage i Rudersdal Kommune er tegl",
  lambda: f"I Rudersdal Kommune har {rp('birkeroed','10')} af parcel- og rækkehusene <strong>tegltag</strong>, {rp('birkeroed','06')} har fibercement inkl. asbest, {rp('birkeroed','04')} har tagpap med hældning, {rp('birkeroed','08')} cementsten og {rp('birkeroed','02')} fladt tag. Landet ligger på {rp('dk','10')} tegl og {rp('dk','06')} fibercement. Tallene er kommunetal og gælder hele Rudersdal, ikke kun Birkerød. Få fibercementtage vurderet for asbest, før du bestiller solceller.",
  ["dst_bygb50", "bolius_asb"]),
 "farum": ("Tegl, cementsten og fibercement deler tagene i Furesø Kommune",
  lambda: f"I Furesø Kommune har {rp('farum','10')} af parcel- og rækkehusene tegl, {rp('farum','08')} cementsten, {rp('farum','06')} <strong>fibercement inkl. asbest</strong> og {rp('farum','02')} fladt tag, mens {rp('farum','04')} har tagpap med hældning. Landet ligger på {rp('dk','10')} tegl og {rp('dk','06')} fibercement. Det er kommunetal, så de gælder både Farum og Værløse. Tjek tagets stand og et eventuelt asbestindhold, før du bestiller solceller.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "birkeroed": lambda: f"Birkerød-byområdet har {tal(TOWNS['birkeroed'][0][1])} indbyggere i den del, der ligger i Rudersdal Kommune. Boligtallene gælder hele kommunen: {tal(STOCK['birkeroed']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['birkeroed']['ejer'], STOCK['birkeroed']['tot'])} er ejerboliger og {pct(STOCK['birkeroed']['raekke'], STOCK['birkeroed']['tot'])} er række-, kæde- eller dobbelthuse. {pct(STOCK['birkeroed']['B']['1960-1979'], STOCK['birkeroed']['tot'])} er opført 1960-79, og {pct(STOCK['birkeroed']['B']['før 1960'], STOCK['birkeroed']['tot'])} er ældre end 1960.",
 "farum": lambda: f"Farum har {tal(TOWNS['farum'][0][1])} indbyggere, og Værløse {tal(town('farum','Værløse'))}. Furesø Kommune har {tal(STOCK['farum']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['farum']['raekke'], STOCK['farum']['tot'])} af dem er række-, kæde- eller dobbelthuse. {pct(STOCK['farum']['B']['1960-1979'], STOCK['farum']['tot'])} er opført 1960-79, {pct(STOCK['farum']['B']['2000+'], STOCK['farum']['tot'])} er fra 2000 eller senere, og {pct(STOCK['farum']['ejer'], STOCK['farum']['tot'])} er ejerboliger.",
})
SOL_HOMES_SRC_NEW.update({"birkeroed": ["dst_by3", "dst_bol101"], "farum": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"birkeroed": "Birkerød og boligerne i Rudersdal", "farum": "Rækkehuse og 1960'er-huse i Furesø"})
SOL_XFAQ.update({
 "birkeroed": [("Hvor mange bor i Birkerød?", lambda: f"Birkerød-byområdet har {tal(TOWNS['birkeroed'][0][1])} indbyggere i Rudersdal Kommune ifølge Danmarks Statistik (BY3, 1. januar 2026). Byområdet strækker sig også kortvarigt ind i andre kommuner, men indbyggertallet her er delen i Rudersdal.", ["dst_by3"])],
 "farum": [("Hvor mange bor i Farum?", lambda: f"Farum har {tal(TOWNS['farum'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). Furesø Kommune har desuden bl.a. Værløse med {tal(town('farum','Værløse'))} indbyggere.", ["dst_by3"])],
})
VP_HEAT.update({
 "birkeroed": ("Naturgas på seks ud af ti huse i Rudersdal Kommune",
  lambda: f"{tal(HEAT['birkeroed']['CN'])} af de {tal(hs('birkeroed'))} beboede parcel- og rækkehuse i Rudersdal Kommune ({hp('birkeroed','CN',1)}) fyrer med <strong>naturgas</strong>, og {tal(HEAT['birkeroed']['VP'])} ({hp('birkeroed','VP',1)}) har varmepumpe. {tal(HEAT['birkeroed']['FJ'])} ({hp('birkeroed','FJ',1)}) har fjernvarme, {tal(HEAT['birkeroed']['ELV'])} har elvarme og {tal(HEAT['birkeroed']['CO'])} oliefyr. Det er kommunetal, så de siger ikke, hvor mange i Birkerød selv der har gasfyr."),
 "farum": ("Fjernvarme og naturgas deler husene i Furesø Kommune",
  lambda: f"{tal(HEAT['farum']['FJ'])} af de {tal(hs('farum'))} beboede parcel- og rækkehuse i Furesø Kommune ({hp('farum','FJ',1)}) har <strong>fjernvarme</strong>, og {tal(HEAT['farum']['CN'])} ({hp('farum','CN',1)}) fyrer med naturgas. {tal(HEAT['farum']['VP'])} ({hp('farum','VP',1)}) har varmepumpe, {tal(HEAT['farum']['ELV'])} har elvarme og {tal(HEAT['farum']['CO'])} oliefyr. Tallene gælder hele kommunen, også Værløse."),
})
VP_HEAT_SRC_NEW.update({"birkeroed": ["bir_fjv", "dst_bol102"], "farum": ["far_fjv", "dst_bol102"]})
VP_TOWNS.update({
 "birkeroed": [("Birkerød og Bistrup", "Norfors' projekt for ca. 4.700 kunder kræver mindst 70 % tilslutning; luft-til-vand-varmepumpe på Blokken", ["bir_fjv", "bir_qa"]),
               ("Holte, Øverød, Nærum, Søllerød, Trørød og Skodsborg", "Fjernvarmeprojekterne er aflyst, så gas og olie skal erstattes individuelt", ["bir_fjv"]),
               ("Vedbæk", "E.ON's projekt for ca. 530 kunder er forsinket, og tilslutningen skal nå 70 %", ["bir_fjv"])],
 "farum": [("Lillevang og Solvang", "Projekterne genoptages, og mindst 50 % af boligerne skal tilmelde sig", ["far_fjv"]),
           ("Øvrige udpegede områder i Farum", "Der er pt. ikke økonomi til at udbygge fjernvarmen her", ["far_fjv"]),
           ("Værløse", "Eget værk, Værløse Varmeværk, med 17.876 kr. for standardhuset pr. 31. august 2026", ["ft_aug26"])],
})
VP_TOWNS_NOTE.update({
 "birkeroed": "Bor du i Birkerød eller Bistrup, kan du vente på Norfors' konkrete tilbud, men fjernvarmen kommer tidligst efter lokalplanen i foråret 2027 og kun ved mindst 70 % tilslutning. Er gasfyret ved at være slidt, er en luft til vand-varmepumpe det sikre valg. Opvarmningstallene er kommunetal for Rudersdal.",
 "farum": "Ligger din adresse i Lillevang eller Solvang, kan du følge Vestforbrændings tilmelding, men projekterne kræver mindst 50 % tilslutning. I de øvrige områder er der ikke økonomi til udbygning, så her er en varmepumpe det naturlige valg, når gasfyret skal skiftes. Tallene er kommunetal for Furesø.",
})
VP_XFAQ.update({
 "birkeroed": [("Gælder opvarmningstallene kun Birkerød?", lambda: f"Nej. {hp('birkeroed','CN',1)} med naturgas, {hp('birkeroed','VP',1)} med varmepumpe og {hp('birkeroed','FJ',1)} med fjernvarme er tal for hele Rudersdal Kommune i 2026, også Holte, Nærum og Vedbæk.", ["dst_bol102"])],
 "farum": [("Hvor mange huse i Furesø har varmepumpe?", lambda: f"{tal(HEAT['farum']['VP'])} af {tal(hs('farum'))} beboede parcel- og rækkehuse ({hp('farum','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['farum']['FJ'])} ({hp('farum','FJ',1)}) har fjernvarme og {tal(HEAT['farum']['CN'])} ({hp('farum','CN',1)}) har naturgas.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "birkeroed": [("<strong>Hvem leverer:</strong> Fjernvarmen i Rudersdal Kommune leveres af Norfors Fjernvarme, Savsvinget 2 i Hørsholm. I Vedbæk skal E.ON Danmark levere fjernvarmen.", ["bir_fjv"]),
               ("<strong>Varmekilde i Birkerød:</strong> projektet bygger på luft-til-vand-varmepumper, fordi Norfors' varmekapacitet er fuldt udnyttet. Kommunen oplyser, at geotermi undersøges som mulig fremtidig løsning, men ikke er mulig inden for de nuværende projekters tidshorisont.", ["bir_qa", "bir_fjv"])],
 "farum": [("<strong>Hvem leverer:</strong> Vestforbrænding har overtaget Farum Fjernvarme. Tilslutning i områder, der allerede har fjernvarme, sker gennem Vestforbrænding.", ["far_fjv", "far_vfnyt"]),
           ("<strong>Udbygning:</strong> arbejdet fokuserer på Lillevang og Solvang, hvor mindst 50 % af boligerne skal tilmelde sig. Det eksisterende net kan ifølge kommunen ikke levere nok varmt vand til flere nye områder uden større investeringer.", ["far_fjv"])],
})
FV_SHARE.update({
 "birkeroed": lambda: f"I Rudersdal Kommune har {hp('birkeroed','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('birkeroed','CN',1)} bruger naturgas og {hp('birkeroed','VP',1)} har varmepumpe.",
 "farum": lambda: f"I Furesø Kommune har {hp('farum','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('farum','CN',1)} bruger naturgas og {hp('farum','VP',1)} har varmepumpe.",
})
FV_SOURCES_H.update({"birkeroed": "Norfors, varmepumpe på Blokken og tilslutning", "farum": "Vestforbrænding og udbygning i Lillevang og Solvang"})
_reg_age_old34 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "birkeroed":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Rudersdal Kommune ({pct(B['før 1960'], t)}) er opført før 1960. Kommunen peger på ældre lokalplaner fra før 2000, herunder nr. 81 fra tidligere Birkerød, som kan regulere tagbelægning og solanlæg og kræve dispensation.", ["bir_sol"])
    if c == "farum":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Furesø Kommune ({pct(B['1960-1979'], t)}) er fra 1960-79. Lokalplaner kan stille krav til tagets hældning og blankhed, og så kan solceller kræve dispensation med mindst 14 dages naboorientering.", ["far_sol"])
    return _reg_age_old34(c, kommune)

# ---------- daglig by-rutine 5. dec. 2026: Vallensbæk (Vallensbæk Kommune) og Solrød Strand (Solrød Kommune) ----------
SOL_ORDER.update({
 "vallensbaek": ["boliger", "tage", "lokalt", "produktion", "faq", "guides"],
 "solroed-strand": ["produktion", "lokalt", "tage", "boliger", "guides", "faq"],
})
VP_ORDER.update({
 "vallensbaek": ["pris", "opvarmning", "lokalt", "lokale-byer", "guides", "faq"],
 "solroed-strand": ["lokalt", "opvarmning", "lokale-byer", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "vallensbaek": ["status", "billigst", "priser", "andel", "varmekilder", "faq"],
 "solroed-strand": ["andel", "priser", "status", "varmekilder", "billigst", "faq"],
})
SOL_PROD.update({
 "vallensbaek": ("Hvor meget sol får et tag i Vallensbæk? PVGIS pr. kWp",
  lambda: f"For Vallensbæks koordinater giver PVGIS 5.3 ca. {tal(PV['vallensbaek']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så 6 kWp svarer til ca. {tal(PV['vallensbaek']['syd']*6)} kWh. Et øst- eller vestvendt tag giver ca. {tal(PV['vallensbaek']['oest'])} og {tal(PV['vallensbaek']['vest'])} kWh pr. kWp, og den bedste hældning er {tal(PV['vallensbaek']['opt_angle'])}° med ca. {tal(PV['vallensbaek']['opt'])} kWh pr. kWp."),
 "solroed-strand": ("Solrød Strands solindstråling: hvad giver et kWp?",
  lambda: f"PVGIS 5.3 beregner for Solrød Strand ca. {tal(PV['solroed-strand']['syd'])} kWh pr. kWp pr. år på et sydvendt tag med 35°, og 6 kWp giver dermed ca. {tal(PV['solroed-strand']['syd']*6)} kWh. Mod øst og vest falder det til ca. {tal(PV['solroed-strand']['oest'])} og {tal(PV['solroed-strand']['vest'])} kWh pr. kWp. Mest sol får taget ved {tal(PV['solroed-strand']['opt_angle'])}° hældning, ca. {tal(PV['solroed-strand']['opt'])} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"vallensbaek": ["pv_vallensbaek", "pvo_vallensbaek", "pvv_vallensbaek"], "solroed-strand": ["pv_solroed-strand", "pvo_solroed-strand", "pvv_solroed-strand"]})
SOL_ROOF.update({
 "vallensbaek": ("Cementsten og fibercement dækker seks ud af ti tage i Vallensbæk",
  lambda: f"I Vallensbæk Kommune har {rp('vallensbaek','08')} af parcel- og rækkehusene tag af <strong>cementsten</strong> og {rp('vallensbaek','06')} <strong>fibercement inkl. asbest</strong>, mens kun {rp('vallensbaek','10')} har tegl. {rp('vallensbaek','04')} har tagpap med hældning og {rp('vallensbaek','02')} fladt tag. Landet ligger på {rp('dk','10')} tegl og {rp('dk','06')} fibercement. Det er kommunetal for hele Vallensbæk. Få et fibercementtag vurderet for asbest, før du bestiller solceller.",
  ["dst_bygb50", "bolius_asb"]),
 "solroed-strand": ("Cementsten og fibercement dækker knap to tredjedele af tagene i Solrød",
  lambda: f"I Solrød Kommune har {rp('solroed-strand','08')} af parcel- og rækkehusene <strong>cementsten</strong> på taget og {rp('solroed-strand','06')} <strong>fibercement inkl. asbest</strong>. {rp('solroed-strand','10')} har tegl, {rp('solroed-strand','04')} tagpap med hældning og {rp('solroed-strand','02')} fladt tag, mens landet ligger på {rp('dk','10')} tegl. Tallene gælder hele kommunen, også Havdrup. Tjek tagets stand og et eventuelt asbestindhold, før panelerne bestilles.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "vallensbaek": lambda: f"Vallensbæk-byområdet har {tal(TOWNS['vallensbaek'][0][1])} indbyggere, og Vallensbæk Landsby {tal(town('vallensbaek','Vallensbæk Landsby'))}. Kommunen har {tal(STOCK['vallensbaek']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['vallensbaek']['B']['1960-1979'], STOCK['vallensbaek']['tot'])} er opført 1960-79 og {pct(STOCK['vallensbaek']['B']['2000+'], STOCK['vallensbaek']['tot'])} i 2000 eller senere. {pct(STOCK['vallensbaek']['raekke'], STOCK['vallensbaek']['tot'])} er række-, kæde- eller dobbelthuse, og {pct(STOCK['vallensbaek']['ejer'], STOCK['vallensbaek']['tot'])} er ejerboliger.",
 "solroed-strand": lambda: f"Solrød Strand har {tal(TOWNS['solroed-strand'][0][1])} indbyggere ifølge Danmarks Statistik, og Havdrup-byområdets del i kommunen {tal(town('solroed-strand','Havdrup-byområdet (delen i Solrød Kommune)'))}. Solrød Kommune har {tal(STOCK['solroed-strand']['tot'])} beboede parcel- og rækkehuse, hvor {pct(STOCK['solroed-strand']['parcel'], STOCK['solroed-strand']['tot'])} er parcelhuse og {pct(STOCK['solroed-strand']['raekke'], STOCK['solroed-strand']['tot'])} række-, kæde- eller dobbelthuse. {pct(STOCK['solroed-strand']['B']['1960-1979'], STOCK['solroed-strand']['tot'])} er fra 1960-79, {pct(STOCK['solroed-strand']['B']['2000+'], STOCK['solroed-strand']['tot'])} fra 2000 eller senere, og {pct(STOCK['solroed-strand']['ejer'], STOCK['solroed-strand']['tot'])} er ejerboliger.",
})
SOL_HOMES_SRC_NEW.update({"vallensbaek": ["dst_by3", "dst_bol101"], "solroed-strand": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"vallensbaek": "Næsten to ud af tre huse i Vallensbæk er fra 1960-79", "solroed-strand": "Parcelhuse og 1960'er-huse i Solrød"})
SOL_XFAQ.update({
 "vallensbaek": [("Hvor mange bor i Vallensbæk?", lambda: f"Vallensbæk-byområdet har {tal(TOWNS['vallensbaek'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026), og Vallensbæk Landsby har {tal(town('vallensbaek','Vallensbæk Landsby'))}.", ["dst_by3"])],
 "solroed-strand": [("Hvor mange bor i Solrød Strand?", lambda: f"Solrød Strand har {tal(TOWNS['solroed-strand'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). Solrød Kommune har desuden bl.a. Havdrup-byområdets del i kommunen med {tal(town('solroed-strand','Havdrup-byområdet (delen i Solrød Kommune)'))} indbyggere, Jersie med {tal(town('solroed-strand','Jersie'))} og Solrød med {tal(town('solroed-strand','Solrød'))}.", ["dst_by3"])],
})
VP_HEAT.update({
 "vallensbaek": ("Naturgas og fjernvarme deler husene i Vallensbæk næsten lige",
  lambda: f"{tal(HEAT['vallensbaek']['CN'])} af de {tal(hs('vallensbaek'))} beboede parcel- og rækkehuse i Vallensbæk Kommune ({hp('vallensbaek','CN',1)}) fyrer med <strong>naturgas</strong>, og {tal(HEAT['vallensbaek']['FJ'])} ({hp('vallensbaek','FJ',1)}) har fjernvarme. {tal(HEAT['vallensbaek']['ELV'])} har elvarme, {tal(HEAT['vallensbaek']['VP'])} ({hp('vallensbaek','VP',1)}) har varmepumpe og {tal(HEAT['vallensbaek']['CO'])} oliefyr. Det er kommunetal for hele Vallensbæk."),
 "solroed-strand": ("Fjernvarme på 44 % af husene i Solrød Kommune, gas på 37 %",
  lambda: f"{tal(HEAT['solroed-strand']['FJ'])} af de {tal(hs('solroed-strand'))} beboede parcel- og rækkehuse i Solrød Kommune ({hp('solroed-strand','FJ',1)}) har <strong>fjernvarme</strong>, mens {tal(HEAT['solroed-strand']['CN'])} ({hp('solroed-strand','CN',1)}) fyrer med naturgas. {tal(HEAT['solroed-strand']['VP'])} ({hp('solroed-strand','VP',1)}) har varmepumpe, {tal(HEAT['solroed-strand']['ELV'])} har elvarme og {tal(HEAT['solroed-strand']['CO'])} oliefyr. Tallene gælder hele kommunen, også Havdrup og Jersie."),
})
VP_HEAT_SRC_NEW.update({"vallensbaek": ["val_fjv", "dst_bol102"], "solroed-strand": ["slr_fjv", "dst_bol102"]})
VP_TOWNS.update({
 "vallensbaek": [("Vallensbæk Syd, Etape 2", "Tilmelding åben til 28. februar 2027, og 65 % skal være tilmeldt", ["val_e2"]),
                 ("Vallensbæk Syd, Etape 4", "Godkendt 7. oktober 2026; kræver 65 %, og etableringen forventes i sidste halvdel af 2027", ["val_e4", "val_vfe4"]),
                 ("Vallensbæk Nord", "Vallensbæk Fjernvarme Nord leverer nord for Holbækmotorvejen; kontakt selskabet om udvidelse", ["val_fjv"])],
 "solroed-strand": [("Solrød Strand Vest", "Projektforslag for 1.255 ejendomme godkendt i 2023; spørg selskabet om status", ["slr_fjv"]),
                    ("Havdrup", "Fase 2 gennemført; fase 3-6 i bero og genbesøges i 2027-2028", ["slr_fjv"]),
                    ("Jersie Landsby", "Fjernvarmeprojektet for 221 villaer er gennemført", ["slr_fjv"])],
})
VP_TOWNS_NOTE.update({
 "vallensbaek": "Bor du syd for Holbækmotorvejen, kan du tilmelde dig via Vallensbæk Fjernvarme SYD, men projekterne kræver 65 % tilmeldte, og der er ikke tilslutningspligt. Er gasfyret ved at være slidt, og din adresse ikke har en sikker tidsplan, er en luft til vand-varmepumpe det sikre valg. Opvarmningstallene er kommunetal for Vallensbæk.",
 "solroed-strand": "Bor du i et område uden fjernvarme, er nye konverteringer sat i bero i 2026, så en varmepumpe er det sikre valg, når gasfyret skal skiftes. Spørg Solrød Fjernvarme, hvis din adresse ligger i et af de godkendte områder. Opvarmningstallene er kommunetal for Solrød.",
})
VP_XFAQ.update({
 "vallensbaek": [("Hvor mange huse i Vallensbæk har varmepumpe?", lambda: f"{tal(HEAT['vallensbaek']['VP'])} af {tal(hs('vallensbaek'))} beboede parcel- og rækkehuse ({hp('vallensbaek','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['vallensbaek']['CN'])} ({hp('vallensbaek','CN',1)}) har naturgas og {tal(HEAT['vallensbaek']['FJ'])} ({hp('vallensbaek','FJ',1)}) har fjernvarme.", ["dst_bol102"])],
 "solroed-strand": [("Gælder opvarmningstallene kun Solrød Strand?", lambda: f"Nej. {hp('solroed-strand','FJ',1)} med fjernvarme, {hp('solroed-strand','CN',1)} med naturgas og {hp('solroed-strand','VP',1)} med varmepumpe er tal for hele Solrød Kommune i 2026, også Havdrup og Jersie.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "vallensbaek": [("<strong>Hvem leverer:</strong> VEKS leverer fjernvarmen i Vallensbæk Kommune, og den fordeles primært af Vallensbæk Fjernvarme Nord a.m.b.a. og Vallensbæk Fjernvarme Syd a.m.b.a. Kommunen henviser til selskabet i dit område.", ["val_fjv"]),
                 ("<strong>Udvidelse i syd:</strong> kommunalbestyrelsen begrundede godkendelsen af Etape 4 med, at VEKS har en målsætning om CO2-neutral fjernvarme fra 2030, og at projektet er i overensstemmelse med den strategiske varmeplan 2022. Projektet kræver mindst 65 % tilslutning.", ["val_e4"])],
 "solroed-strand": [("<strong>Hvem leverer:</strong> Solrød Fjernvarme a.m.b.a., Engvangen 14 i Solrød Strand, anlægger og leverer fjernvarmen i hele kommunen. Varmen leveres altovervejende gennem VEKS.", ["slr_fjv", "slr_sfv"]),
                    ("<strong>Lokale varmekilder:</strong> selskabet oplyser, at solfangeranlægget i Havdrup leverer 100 % grøn varme til forbrugerne, og at et biofyr i Gl. Havdrup leverer varme til ca. 100 aftagere ved hjælp af halm fra lokale landmænd. Nye projekter med overskudsvarme og elektriske varmepumper omtales som i støbeskeen.", ["slr_sfv"])],
})
FV_SHARE.update({
 "vallensbaek": lambda: f"I Vallensbæk Kommune har {hp('vallensbaek','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('vallensbaek','CN',1)} bruger naturgas og {hp('vallensbaek','VP',1)} har varmepumpe.",
 "solroed-strand": lambda: f"I Solrød Kommune har {hp('solroed-strand','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('solroed-strand','CN',1)} bruger naturgas og {hp('solroed-strand','VP',1)} har varmepumpe.",
})
FV_SOURCES_H.update({"vallensbaek": "VEKS, de to selskaber og udbygningen i syd", "solroed-strand": "Solrød Fjernvarme, udbygning i bero og lokale varmekilder"})
_reg_age_old35 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "vallensbaek":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Vallensbæk Kommune ({pct(B['1960-1979'], t)}) er fra 1960-79. Kommunen beder dig tjekke lokalplan, deklaration og grundejerforeningens retningslinjer for tagets hældning og blankhed, og i Vallensbæk Landsby forbyder lokalplan nr. 73 blanke tagmaterialer.", ["val_sol", "val_disp"])
    if c == "solroed-strand":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Solrød Kommune ({pct(B['1960-1979'], t)}) er fra 1960-79, og {pct(B['før 1960'], t)} er ældre end 1960. Kommunen beder dig tjekke lokalplan, fredning, bevaringsværdi og deklarationer, før du sætter solceller op.", ["slr_byg"])
    return _reg_age_old35(c, kommune)

# ---------- daglig by-rutine 6. dec. 2026: Hedehusene (Høje-Taastrup Kommune, deler kommunetal med Taastrup) og Nyborg (Nyborg Kommune) ----------
SOL_ORDER.update({
 "hedehusene": ["lokalt", "boliger", "produktion", "tage", "faq", "guides"],
 "nyborg": ["tage", "produktion", "boliger", "lokalt", "guides", "faq"],
})
VP_ORDER.update({
 "hedehusene": ["lokalt", "pris", "opvarmning", "lokale-byer", "faq", "guides"],
 "nyborg": ["opvarmning", "lokalt", "pris", "lokale-byer", "guides", "faq"],
})
FV_ORDER.update({
 "hedehusene": ["status", "priser", "andel", "billigst", "varmekilder", "faq"],
 "nyborg": ["priser", "status", "andel", "varmekilder", "billigst", "faq"],
})
SOL_PROD.update({
 "hedehusene": ("Solindstråling i Hedehusene: hvad giver et kWp?",
  lambda: f"PVGIS 5.3 beregner for Hedehusenes koordinater ca. {tal(PV['hedehusene']['syd'])} kWh pr. kWp pr. år på et sydvendt tag med 35° hældning, og 6 kWp giver dermed ca. {tal(PV['hedehusene']['syd']*6)} kWh. Et øst- eller vestvendt tag giver ca. {tal(PV['hedehusene']['oest'])} og {tal(PV['hedehusene']['vest'])} kWh pr. kWp. Bedst er {tal(PV['hedehusene']['opt_angle'])}° hældning med ca. {tal(PV['hedehusene']['opt'])} kWh pr. kWp."),
 "nyborg": ("Hvor meget sol får et tag i Nyborg? PVGIS pr. kWp",
  lambda: f"For Nyborg giver PVGIS 5.3 ca. {tal(PV['nyborg']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så et anlæg på 6 kWp svarer til ca. {tal(PV['nyborg']['syd']*6)} kWh. Mod øst og vest er det ca. {tal(PV['nyborg']['oest'])} og {tal(PV['nyborg']['vest'])} kWh pr. kWp, og den bedste hældning er {tal(PV['nyborg']['opt_angle'])}° med ca. {tal(PV['nyborg']['opt'])} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"hedehusene": ["pv_hedehusene", "pvo_hedehusene", "pvv_hedehusene"], "nyborg": ["pv_nyborg", "pvo_nyborg", "pvv_nyborg"]})
SOL_ROOF.update({
 "hedehusene": ("Fibercement er det mest almindelige tag i Høje-Taastrup Kommune",
  lambda: f"I Høje-Taastrup Kommune har {rp('hedehusene','06')} af parcel- og rækkehusene <strong>fibercement inkl. asbest</strong> på taget, {rp('hedehusene','08')} har <strong>cementsten</strong> og {rp('hedehusene','10')} tegl. {rp('hedehusene','04')} har tagpap med hældning og {rp('hedehusene','02')} fladt tag, mens landet ligger på {rp('dk','06')} fibercement. Tallene gælder hele kommunen, ikke kun Hedehusene. Få taget vurderet for asbest og bæreevne, før du bestiller solceller.",
  ["dst_bygb50", "bolius_asb", "hdh_sol"]),
 "nyborg": ("Tegl, fibercement og cementsten dækker næsten alle tage i Nyborg",
  lambda: f"I Nyborg Kommune har {rp('nyborg','06')} af parcel- og rækkehusene <strong>fibercement inkl. asbest</strong> på taget, {rp('nyborg','10')} har <strong>tegl</strong> og {rp('nyborg','08')} <strong>cementsten</strong>. Kun {rp('nyborg','04')} har tagpap med hældning og {rp('nyborg','02')} fladt tag. Landet ligger på {rp('dk','10')} tegl og {rp('dk','06')} fibercement. Tallene gælder hele kommunen. Kommuneplanens glansværdi på højst 10 gælder nye lokalplaner, og almindelig uglaseret tegl ligger ifølge kommunen på 2-5.",
  ["dst_bygb50", "bolius_asb", "nyb_kpbol"]),
})
SOL_HOMES.update({
 "hedehusene": lambda: f"Hedehusene-byområdet har {tal(TOWNS['hedehusene'][0][1])} indbyggere ifølge Danmarks Statistik, og Taastrup-byområdet {tal(town('hedehusene','Taastrup'))}. Høje-Taastrup Kommune har {tal(STOCK['hedehusene']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['hedehusene']['B']['1960-1979'], STOCK['hedehusene']['tot'])} er opført 1960-79 og {pct(STOCK['hedehusene']['B']['2000+'], STOCK['hedehusene']['tot'])} i 2000 eller senere. {pct(STOCK['hedehusene']['raekke'], STOCK['hedehusene']['tot'])} er række-, kæde- eller dobbelthuse, og {pct(STOCK['hedehusene']['ejer'], STOCK['hedehusene']['tot'])} er ejerboliger. Boligtallene gælder hele kommunen.",
 "nyborg": lambda: f"Nyborg har {tal(TOWNS['nyborg'][0][1])} indbyggere ifølge Danmarks Statistik, og Ullerslev {tal(town('nyborg','Ullerslev'))}. Nyborg Kommune har {tal(STOCK['nyborg']['tot'])} beboede parcel- og rækkehuse, hvor {pct(STOCK['nyborg']['parcel'], STOCK['nyborg']['tot'])} er parcelhuse. {pct(STOCK['nyborg']['B']['før 1960'], STOCK['nyborg']['tot'])} er opført før 1960, {pct(STOCK['nyborg']['B']['1960-1979'], STOCK['nyborg']['tot'])} i 1960-79 og {pct(STOCK['nyborg']['B']['2000+'], STOCK['nyborg']['tot'])} i 2000 eller senere, og {pct(STOCK['nyborg']['ejer'], STOCK['nyborg']['tot'])} er ejerboliger.",
})
SOL_HOMES_SRC_NEW.update({"hedehusene": ["dst_by3", "dst_bol101"], "nyborg": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"hedehusene": "Næsten halvdelen af husene i kommunen er fra 1960-79", "nyborg": "Syv ud af ti huse i Nyborg er parcelhuse"})
SOL_XFAQ.update({
 "hedehusene": [("Hvor mange bor i Hedehusene?", lambda: f"Hedehusene-byområdet har {tal(TOWNS['hedehusene'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). Til sammenligning har Taastrup-byområdet {tal(town('hedehusene','Taastrup'))}, og Sengeløse har {tal(town('hedehusene','Sengeløse'))}.", ["dst_by3"])],
 "nyborg": [("Hvor mange bor i Nyborg?", lambda: f"Nyborg har {tal(TOWNS['nyborg'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). Kommunen har desuden bl.a. Ullerslev med {tal(town('nyborg','Ullerslev'))}, Ørbæk med {tal(town('nyborg','Ørbæk'))} og Refsvindinge med {tal(town('nyborg','Refsvindinge'))} indbyggere.", ["dst_by3"])],
})
VP_HEAT.update({
 "hedehusene": ("Fjernvarme i tre ud af fire huse i Høje-Taastrup Kommune",
  lambda: f"{tal(HEAT['hedehusene']['FJ'])} af de {tal(hs('hedehusene'))} beboede parcel- og rækkehuse i Høje-Taastrup Kommune ({hp('hedehusene','FJ',1)}) har <strong>fjernvarme</strong>, mens {tal(HEAT['hedehusene']['CN'])} ({hp('hedehusene','CN',1)}) fyrer med naturgas. {tal(HEAT['hedehusene']['VP'])} ({hp('hedehusene','VP',1)}) har varmepumpe, {tal(HEAT['hedehusene']['ELV'])} har elvarme og {tal(HEAT['hedehusene']['CO'])} oliefyr. Tallene gælder hele kommunen, også Taastrup og Sengeløse."),
 "nyborg": ("Fjernvarme på 61 % af husene i Nyborg Kommune, gas på 14 %",
  lambda: f"{tal(HEAT['nyborg']['FJ'])} af de {tal(hs('nyborg'))} beboede parcel- og rækkehuse i Nyborg Kommune ({hp('nyborg','FJ',1)}) har <strong>fjernvarme</strong>, og {tal(HEAT['nyborg']['CN'])} ({hp('nyborg','CN',1)}) fyrer med naturgas. {tal(HEAT['nyborg']['VP'])} ({hp('nyborg','VP',1)}) har varmepumpe, {tal(HEAT['nyborg']['CO'])} oliefyr og {tal(HEAT['nyborg']['ELV'])} elvarme. Tallene gælder hele kommunen, også Ullerslev, Ørbæk og landsbyerne."),
})
VP_HEAT_SRC_NEW.update({"hedehusene": ["hdh_htfbud", "dst_bol102"], "nyborg": ["nyb_nfs", "dst_bol102"]})
VP_TOWNS.update({
 "hedehusene": [("Hedehusene Øst (Baldersbrønde)", "Et mindre boligområde med ca. 42 enheder mangler; forventedes færdigt i 2026", ["hdh_htfbud"]),
                ("Hedehusene Vest (Jernalderen, Guldalderen)", "Afventer jernbanekrydsning; selskabet regnede i 2025 med færdigt i 2028", ["hdh_htfbud"]),
                ("Fløng (Vangerne)", "Udrulning i hele 2026 og et stykke ind i 2027", ["hdh_htfbud"])],
 "nyborg": [("Refsvindinge", "Driftstryk på fjernvarmen siden juni 2025; kontakt en vvs-installatør for husinstallationen", ["nyb_ref"]),
            ("Ørbæk", "Zoner åbnes løbende; de sidste forventes færdige i 1. kvartal og 3.-4. kvartal 2027", ["nyb_ref"]),
            ("Nyborg og Ullerslev", "Størstedelen af byerne er i forsyningsområdet; spørg selskabet om din adresse", ["nyb_nfs"])],
})
VP_TOWNS_NOTE.update({
 "hedehusene": "Bor du i Hedehusene Vest, hvor udrulningen afventer en jernbanekrydsning, eller uden for udbygningsområderne, og er gasfyret slidt, er en luft til vand-varmepumpe det sikre valg. Har du olie- eller gasfyr i et område, hvor selskabet kan levere, så spørg om en kampagneplads. Opvarmningstallene er kommunetal for Høje-Taastrup.",
 "nyborg": "Bor du i et område, der er planlagt til fjernvarme, anbefaler kommunen en midlertidig løsning, når fyret skal skiftes, fordi udbygningen må forventes at tage flere år. Ligger din adresse uden for planerne, er en luft til vand-varmepumpe det sikre valg. Opvarmningstallene er kommunetal for Nyborg.",
})
VP_XFAQ.update({
 "hedehusene": [("Gælder opvarmningstallene kun Hedehusene?", lambda: f"Nej. {hp('hedehusene','FJ',1)} med fjernvarme, {hp('hedehusene','CN',1)} med naturgas og {hp('hedehusene','VP',1)} med varmepumpe er tal for hele Høje-Taastrup Kommune i 2026, og Taastrup-siden bruger de samme kommunetal.", ["dst_bol102"])],
 "nyborg": [("Hvor mange huse i Nyborg har varmepumpe?", lambda: f"{tal(HEAT['nyborg']['VP'])} af {tal(hs('nyborg'))} beboede parcel- og rækkehuse ({hp('nyborg','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['nyborg']['FJ'])} ({hp('nyborg','FJ',1)}) har fjernvarme og {tal(HEAT['nyborg']['CN'])} ({hp('nyborg','CN',1)}) naturgas.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "hedehusene": [("<strong>Hvem leverer:</strong> Høje Taastrup Fjernvarme a.m.b.a. leverer fjernvarmen i Hedehusene og har et udbygningsområde for Hedehusene og Fløng. Selskabet skriver, at alle i områder, hvor det udruller fjernvarme, får kampagnetilbud, efterhånden som det når til området.", ["hdh_htfkort"]),
                ("<strong>Tilslutning i udbygningsområder:</strong> prisbladet for 2026 skriver, at der ikke opkræves tilslutningsbidrag i særlige kampagne- og udbygningsområder. Uden for dem er stikledningsbidraget 26.475 kr. inkl. moms plus 40,37 kr. pr. m² for boliger under 500 m².", ["hdh_htfpris"])],
 "nyborg": [("<strong>Hvem leverer:</strong> Nyborg Forsyning & Service A/S driver det kommunale fjernvarmenet Forsyningsområdet dækker størstedelen af Nyborg og Ullerslev.", ["nyb_nfs", "nyb_varmeplan"]),
            ("<strong>Overskudsvarme:</strong> projektsiden for Ørbæk og Refsvindinge forudsætter, at overskudsvarme fra lokale virksomheder kan dække 90 % af varmebehovet der, og at en reserve- og spidslastcentral dækker ca. 10 %.", ["nyb_ref"])],
})
FV_SHARE.update({
 "hedehusene": lambda: f"I Høje-Taastrup Kommune har {hp('hedehusene','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('hedehusene','CN',1)} bruger naturgas og {hp('hedehusene','VP',1)} har varmepumpe.",
 "nyborg": lambda: f"I Nyborg Kommune har {hp('nyborg','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('nyborg','CN',1)} bruger naturgas og {hp('nyborg','VP',1)} har varmepumpe.",
})
FV_SOURCES_H.update({"hedehusene": "Høje Taastrup Fjernvarme, kampagne og tilslutning", "nyborg": "Nyborg Forsyning og overskudsvarme"})
_reg_age_old36 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "hedehusene":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Høje-Taastrup Kommune ({pct(B['1960-1979'], t)}) er fra 1960-79. Mange af kommunens lokalplaner forbyder blanke eller reflekterende tagmaterialer, og nogle kræver et bestemt tagmateriale som tegl, så solceller kan kræve dispensation.", ["hdh_sol"])
    if c == "nyborg":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Nyborg Kommune ({pct(B['før 1960'], t)}) er opført før 1960. Kommunen peger på lokalplan, tinglyste forhold og bevaringsværdi, og bor du i et historisk område som Nyborg bykerne, kan facade- og tagændringer kræve tilladelse.", ["nyb_sol", "nyb_bygg"])
    return _reg_age_old36(c, kommune)

# ---------- daglig by-rutine 7. dec. 2026: Ikast (Ikast-Brande Kommune) og Lillerød (Allerød Kommune) ----------
SOL_ORDER.update({
 "ikast": ["boliger", "lokalt", "tage", "produktion", "faq", "guides"],
 "lilleroed": ["lokalt", "tage", "boliger", "produktion", "guides", "faq"],
})
VP_ORDER.update({
 "ikast": ["pris", "lokalt", "opvarmning", "lokale-byer", "faq", "guides"],
 "lilleroed": ["lokale-byer", "opvarmning", "pris", "lokalt", "guides", "faq"],
})
FV_ORDER.update({
 "ikast": ["status", "priser", "varmekilder", "andel", "billigst", "faq"],
 "lilleroed": ["andel", "status", "priser", "billigst", "varmekilder", "faq"],
})
SOL_PROD.update({
 "ikast": ("Solindstråling i Ikast: hvad giver et kWp?",
  lambda: f"PVGIS 5.3 beregner for Ikasts koordinater ca. {tal(PV['ikast']['syd'])} kWh pr. kWp pr. år på et sydvendt tag med 35° hældning, og 6 kWp giver dermed ca. {tal(PV['ikast']['syd']*6)} kWh. Et øst- eller vestvendt tag giver ca. {tal(PV['ikast']['oest'])} og {tal(PV['ikast']['vest'])} kWh pr. kWp. Bedst er {tal(PV['ikast']['opt_angle'])}° hældning med ca. {tal(PV['ikast']['opt'])} kWh pr. kWp."),
 "lilleroed": ("Hvor meget sol får et tag i Lillerød? PVGIS pr. kWp",
  lambda: f"For Lillerød giver PVGIS 5.3 ca. {tal(PV['lilleroed']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så et anlæg på 6 kWp svarer til ca. {tal(PV['lilleroed']['syd']*6)} kWh. Mod øst og vest er det ca. {tal(PV['lilleroed']['oest'])} og {tal(PV['lilleroed']['vest'])} kWh pr. kWp, og den bedste hældning er {tal(PV['lilleroed']['opt_angle'])}° med ca. {tal(PV['lilleroed']['opt'])} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"ikast": ["pv_ikast", "pvo_ikast", "pvv_ikast"], "lilleroed": ["pv_lilleroed", "pvo_lilleroed", "pvv_lilleroed"]})
SOL_ROOF.update({
 "ikast": ("Fibercement og cementsten dækker over to tredjedele af tagene i Ikast-Brande",
  lambda: f"I Ikast-Brande Kommune har {rp('ikast','06')} af parcel- og rækkehusene <strong>fibercement inkl. asbest</strong> på taget, {rp('ikast','08')} har <strong>cementsten</strong> og {rp('ikast','10')} tegl. {rp('ikast','04')} har tagpap med hældning og {rp('ikast','02')} fladt tag, mens landet ligger på {rp('dk','06')} fibercement. Tallene gælder hele kommunen, ikke kun Ikast. Er dit tag fra før 1990 med fibercement, kan det indeholde asbest, og det skal der tages højde for, før der bores i det.",
  ["dst_bygb50", "bolius_asb", "ikb_ens"]),
 "lilleroed": ("Cementsten, fibercement og tegl deler tagene i Allerød Kommune",
  lambda: f"I Allerød Kommune har {rp('lilleroed','08')} af parcel- og rækkehusene <strong>cementsten</strong> på taget, {rp('lilleroed','06')} har <strong>fibercement inkl. asbest</strong> og {rp('lilleroed','10')} <strong>tegl</strong>. {rp('lilleroed','02')} har fladt tag og {rp('lilleroed','04')} tagpap med hældning, mens landet ligger på {rp('dk','06')} fibercement. Tallene gælder hele kommunen, ikke kun Lillerød. Kommunen skriver, at solceller kan have en størrelse, så de efter lokalplanen skal regnes som en del af tagmaterialet.",
  ["dst_bygb50", "bolius_asb", "all_sol"]),
})
SOL_HOMES.update({
 "ikast": lambda: f"Ikast har {tal(TOWNS['ikast'][0][1])} indbyggere ifølge Danmarks Statistik, og Brande {tal(town('ikast','Brande'))}. Ikast-Brande Kommune har {tal(STOCK['ikast']['tot'])} beboede parcel- og rækkehuse, hvor {pct(STOCK['ikast']['parcel'], STOCK['ikast']['tot'])} er parcelhuse. {pct(STOCK['ikast']['B']['før 1960'], STOCK['ikast']['tot'])} er opført før 1960, {pct(STOCK['ikast']['B']['1960-1979'], STOCK['ikast']['tot'])} i 1960-79 og {pct(STOCK['ikast']['B']['2000+'], STOCK['ikast']['tot'])} i 2000 eller senere, og {pct(STOCK['ikast']['ejer'], STOCK['ikast']['tot'])} er ejerboliger.",
 "lilleroed": lambda: f"Lillerød har {tal(TOWNS['lilleroed'][0][1])} indbyggere ifølge Danmarks Statistik, og Lynge {tal(town('lilleroed','Lynge'))}. Allerød Kommune har {tal(STOCK['lilleroed']['tot'])} beboede parcel- og rækkehuse, hvor {pct(STOCK['lilleroed']['parcel'], STOCK['lilleroed']['tot'])} er parcelhuse. {pct(STOCK['lilleroed']['B']['før 1960'], STOCK['lilleroed']['tot'])} er opført før 1960, {pct(STOCK['lilleroed']['B']['1960-1979'], STOCK['lilleroed']['tot'])} i 1960-79 og {pct(STOCK['lilleroed']['B']['2000+'], STOCK['lilleroed']['tot'])} i 2000 eller senere, og {pct(STOCK['lilleroed']['ejer'], STOCK['lilleroed']['tot'])} er ejerboliger.",
})
SOL_HOMES_SRC_NEW.update({"ikast": ["dst_by3", "dst_bol101"], "lilleroed": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"ikast": "Otte ud af ti huse i Ikast-Brande er parcelhuse", "lilleroed": "Næsten halvdelen af husene i Allerød Kommune er fra 1960-79"})
SOL_XFAQ.update({
 "ikast": [("Hvor mange bor i Ikast?", lambda: f"Ikast har {tal(TOWNS['ikast'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). Kommunen har desuden bl.a. Brande med {tal(town('ikast','Brande'))}, Bording med {tal(town('ikast','Bording'))} og Engesvang med {tal(town('ikast','Engesvang'))} indbyggere.", ["dst_by3"])],
 "lilleroed": [("Hvor mange bor i Lillerød?", lambda: f"Lillerød har {tal(TOWNS['lilleroed'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). Kommunen har desuden bl.a. Lynge med {tal(town('lilleroed','Lynge'))} og Blovstrød med {tal(town('lilleroed','Blovstrød'))} indbyggere.", ["dst_by3"])],
})
VP_HEAT.update({
 "ikast": ("Fjernvarme i to ud af tre huse i Ikast-Brande Kommune",
  lambda: f"{tal(HEAT['ikast']['FJ'])} af de {tal(hs('ikast'))} beboede parcel- og rækkehuse i Ikast-Brande Kommune ({hp('ikast','FJ',1)}) har <strong>fjernvarme</strong>, mens {tal(HEAT['ikast']['CN'])} ({hp('ikast','CN',1)}) fyrer med naturgas. {tal(HEAT['ikast']['VP'])} ({hp('ikast','VP',1)}) har varmepumpe, {tal(HEAT['ikast']['CO'])} oliefyr og {tal(HEAT['ikast']['ELV'])} elvarme. Tallene gælder hele kommunen, også Brande, Bording og landsbyerne."),
 "lilleroed": ("Naturgas i seks ud af ti huse i Allerød Kommune",
  lambda: f"{tal(HEAT['lilleroed']['CN'])} af de {tal(hs('lilleroed'))} beboede parcel- og rækkehuse i Allerød Kommune ({hp('lilleroed','CN',1)}) fyrer med <strong>naturgas</strong>, mens {tal(HEAT['lilleroed']['FJ'])} ({hp('lilleroed','FJ',1)}) har fjernvarme. {tal(HEAT['lilleroed']['VP'])} ({hp('lilleroed','VP',1)}) har varmepumpe, {tal(HEAT['lilleroed']['ELV'])} elvarme og {tal(HEAT['lilleroed']['CO'])} oliefyr. Tallene gælder hele kommunen, ikke kun Lillerød."),
})
VP_HEAT_SRC_NEW.update({"ikast": ["ikb_fakta", "dst_bol102"], "lilleroed": ["all_sags", "dst_bol102"]})
VP_TOWNS.update({
 "ikast": [("Ikast", "Energi Ikast Varme; en stor del af varmen kommer fra Herningværket via en 15 km transmissionsledning", ["ikb_fakta"]),
           ("Bording", "Varmepumpeanlæg, der dækker op til 80 % af varmeforbruget; varmecentraler på Højgade 9 og Fabriksvej 23", ["ikb_fakta"]),
           ("Engesvang-Moselund", "Flisværk, der ifølge selskabet dækker ca. 70 % af byens varmebehov", ["ikb_fakta"]),
           ("Brande", "Eget fjernvarmeværk, Brande Fjernvarme, i Forsyningstilsynets statistik", ["ft_aug26"])],
 "lilleroed": [("Lillerød og Blovstrød", "Norfors' projektforslag for ca. 5.100 ejendomme forventes tidligst medio 2028", ["all_sags"]),
               ("Lynge-Uggeløse", "Kollektiv løsning på lokalt initiativ; kommunen følger arbejdet", ["all_fjv", "all_sags"]),
               ("Brødeskov Kaserne og Teglværkskvarteret", "Afgrænsede fjernvarme- og blokvarmeprojekter er i gang", ["all_sags"])],
})
VP_TOWNS_NOTE.update({
 "ikast": "Ligger din adresse i Ikast, Bording, Tulstrup, Isenvad eller Engesvang-Moselund, så spørg Energi Ikast, om du kan få fjernvarme, før du vælger en varmepumpe. Ligger du uden for forsyningsområdet, er en luft til vand-varmepumpe det sikre valg. Opvarmningstallene er kommunetal for Ikast-Brande.",
 "lilleroed": "Fjernvarmen til Lillerød og Blovstrød kommer tidligst efter 2028. Er gasfyret slidt, er en luft til vand-varmepumpe derfor det realistiske valg, medmindre din adresse ligger i et af de afgrænsede projekter, som kommunen nævner. Opvarmningstallene er kommunetal for Allerød.",
})
VP_XFAQ.update({
 "ikast": [("Hvor mange huse i Ikast-Brande har varmepumpe?", lambda: f"{tal(HEAT['ikast']['VP'])} af {tal(hs('ikast'))} beboede parcel- og rækkehuse ({hp('ikast','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['ikast']['FJ'])} ({hp('ikast','FJ',1)}) har fjernvarme og {tal(HEAT['ikast']['CN'])} ({hp('ikast','CN',1)}) naturgas.", ["dst_bol102"])],
 "lilleroed": [("Hvor mange huse i Allerød Kommune har varmepumpe?", lambda: f"{tal(HEAT['lilleroed']['VP'])} af {tal(hs('lilleroed'))} beboede parcel- og rækkehuse ({hp('lilleroed','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['lilleroed']['CN'])} ({hp('lilleroed','CN',1)}) har naturgas og {tal(HEAT['lilleroed']['FJ'])} ({hp('lilleroed','FJ',1)}) fjernvarme.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "ikast": [("<strong>Hvem leverer:</strong> Energi Ikast Varme forsyner Ikast, Tulstrup, Isenvad, Bording og Engesvang-Moselund. Bording Kraft-Varmeværk har siden 2007 og Engesvang-Moselund Kraftvarmeværk siden 2009 været en del af selskabet.", ["ikb_ei", "ikb_fakta"]),
           ("<strong>Tilslutningsbidrag:</strong> et parcelhus betaler 18.125 kr. inkl. moms med de første 15 meter stikledning, et rækkehus 13.750 kr. og en lejlighed 10.875 kr. Hver ekstra meter stikledning koster 1.000 kr. inkl. moms.", ["ikb_til"])],
 "lilleroed": [("<strong>Hvem leverer:</strong> Kommunen skriver, at Allerød Kommune er ejer af AK-Fjernvarme og medejer af I/S Norfors, men at AK-Fjernvarme ikke spiller en aktiv rolle i den fremtidige varmeplanlægning. Norfors er det selskab, der skal fremlægge projektet for Lillerød og Blovstrød.", ["all_sags"]),
               ("<strong>Mål om kollektiv varme:</strong> byrådet har vedtaget et mål om minimum 75 % kollektiv varmeforsyning i fremtiden, og kommunen reviderer varmeplanen for at udpege flere fjernvarmeområder.", ["all_fjv"])],
})
FV_SHARE.update({
 "ikast": lambda: f"I Ikast-Brande Kommune har {hp('ikast','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('ikast','CN',1)} bruger naturgas og {hp('ikast','VP',1)} har varmepumpe.",
 "lilleroed": lambda: f"I Allerød Kommune har {hp('lilleroed','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('lilleroed','CN',1)} bruger naturgas og {hp('lilleroed','VP',1)} har varmepumpe.",
})
FV_SOURCES_H.update({"ikast": "Energi Ikast Varme og tilslutning", "lilleroed": "Norfors, AK-Fjernvarme og varmeplan"})
_reg_age_old37 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "ikast":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Ikast-Brande Kommune ({pct(B['1960-1979'], t)}) er opført 1960-79. Kommunen skriver, at en lokalplan går forud for kommuneplanens rammer, så tjek, om din ejendom er omfattet af en, før du vælger solceller.", ["ikb_bygg", "ikb_kp"])
    if c == "lilleroed":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Allerød Kommune ({pct(B['1960-1979'], t)}) er opført 1960-79. Kommunen skriver, at lokalplaner, byplanvedtægter og tinglyste deklarationer kan stille krav til placering og udseende, så tjek dem, før du bestiller solceller.", ["all_sol"])
    return _reg_age_old37(c, kommune)


# ---------- daglig by-rutine 8. dec. 2026: Korsør (Slagelse Kommune, kommunekode 330 delt med Slagelse) og Grenaa (Norddjurs Kommune) ----------
SOL_ORDER.update({
 "korsoer": ["lokalt", "boliger", "tage", "produktion", "faq", "guides"],
 "grenaa": ["tage", "lokalt", "produktion", "boliger", "guides", "faq"],
})
VP_ORDER.update({
 "korsoer": ["lokale-byer", "pris", "opvarmning", "lokalt", "faq", "guides"],
 "grenaa": ["opvarmning", "lokale-byer", "pris", "lokalt", "guides", "faq"],
})
FV_ORDER.update({
 "korsoer": ["status", "varmekilder", "priser", "andel", "billigst", "faq"],
 "grenaa": ["priser", "status", "andel", "varmekilder", "billigst", "faq"],
})
SOL_PROD.update({
 "korsoer": ("Solindstråling i Korsør: hvad giver et kWp?",
  lambda: f"PVGIS 5.3 beregner for Korsørs koordinater ca. {tal(PV['korsoer']['syd'])} kWh pr. kWp pr. år på et sydvendt tag med 35° hældning, så 6 kWp giver ca. {tal(PV['korsoer']['syd']*6)} kWh. Et øst- eller vestvendt tag giver ca. {tal(PV['korsoer']['oest'])} og {tal(PV['korsoer']['vest'])} kWh pr. kWp, og den bedste hældning er {tal(PV['korsoer']['opt_angle'])}° med ca. {tal(PV['korsoer']['opt'])} kWh pr. kWp."),
 "grenaa": ("Hvad giver solceller på Djursland? PVGIS for Grenaa",
  lambda: f"For Grenaa giver PVGIS 5.3 ca. {tal(PV['grenaa']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så et anlæg på 6 kWp svarer til ca. {tal(PV['grenaa']['syd']*6)} kWh. Mod øst og vest er det ca. {tal(PV['grenaa']['oest'])} og {tal(PV['grenaa']['vest'])} kWh pr. kWp. Bedst er {tal(PV['grenaa']['opt_angle'])}° hældning med ca. {tal(PV['grenaa']['opt'])} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"korsoer": ["pv_korsoer", "pvo_korsoer", "pvv_korsoer"], "grenaa": ["pv_grenaa", "pvo_grenaa", "pvv_grenaa"]})
SOL_ROOF.update({
 "korsoer": ("Fibercement og tegl dækker to tredjedele af tagene i Slagelse Kommune",
  lambda: f"I Slagelse Kommune har {rp('korsoer','06')} af parcel- og rækkehusene <strong>fibercement inkl. asbest</strong> på taget, {rp('korsoer','10')} har <strong>tegl</strong> og {rp('korsoer','08')} <strong>cementsten</strong>. {rp('korsoer','04')} har tagpap med hældning og {rp('korsoer','02')} fladt tag, mens landet ligger på {rp('dk','06')} fibercement. Tallene gælder hele kommunen, ikke kun Korsør. Har huset fibercement fra før 1990, kan det indeholde asbest, og det skal der tages højde for, før der bores i taget. Kommunen skriver, at hvis lokalplanen kræver en bestemt tagdækning, fx røde teglsten, skal du søge dispensation.",
  ["dst_bygb50", "bolius_asb", "kor_adm"]),
 "grenaa": ("Næsten hvert andet tag i Norddjurs Kommune er fibercement",
  lambda: f"I Norddjurs Kommune har {rp('grenaa','06')} af parcel- og rækkehusene <strong>fibercement inkl. asbest</strong> på taget, {rp('grenaa','10')} har <strong>tegl</strong> og {rp('grenaa','08')} <strong>cementsten</strong>. {rp('grenaa','04')} har tagpap med hældning og {rp('grenaa','02')} fladt tag, mens landet ligger på {rp('dk','06')} fibercement. Tallene gælder hele kommunen, ikke kun Grenaa. Er taget fra før 1990 med fibercement, kan det indeholde asbest. Kommunen peger desuden på, at du skal sikre dig, at tagkonstruktionen kan bære solcellerne.",
  ["dst_bygb50", "bolius_asb", "nd_sol"]),
})
SOL_HOMES.update({
 "korsoer": lambda: f"Korsør har {tal(TOWNS['korsoer'][0][1])} indbyggere ifølge Danmarks Statistik, og Slagelse by {tal(town('korsoer','Slagelse'))}. Slagelse Kommune har {tal(STOCK['korsoer']['tot'])} beboede parcel- og rækkehuse, hvor {pct(STOCK['korsoer']['parcel'], STOCK['korsoer']['tot'])} er parcelhuse. {pct(STOCK['korsoer']['B']['før 1960'], STOCK['korsoer']['tot'])} er opført før 1960, {pct(STOCK['korsoer']['B']['1960-1979'], STOCK['korsoer']['tot'])} i 1960-79 og {pct(STOCK['korsoer']['B']['2000+'], STOCK['korsoer']['tot'])} i 2000 eller senere, og {pct(STOCK['korsoer']['ejer'], STOCK['korsoer']['tot'])} er ejerboliger. Boligtallene er kommunetal, indbyggertallet er Korsørs eget.",
 "grenaa": lambda: f"Grenaa har {tal(TOWNS['grenaa'][0][1])} indbyggere ifølge Danmarks Statistik, og Auning {tal(town('grenaa','Auning'))}. Norddjurs Kommune har {tal(STOCK['grenaa']['tot'])} beboede parcel- og rækkehuse, hvor {pct(STOCK['grenaa']['parcel'], STOCK['grenaa']['tot'])} er parcelhuse. {pct(STOCK['grenaa']['B']['før 1960'], STOCK['grenaa']['tot'])} er opført før 1960, {pct(STOCK['grenaa']['B']['1960-1979'], STOCK['grenaa']['tot'])} i 1960-79 og {pct(STOCK['grenaa']['B']['2000+'], STOCK['grenaa']['tot'])} i 2000 eller senere, og {pct(STOCK['grenaa']['ejer'], STOCK['grenaa']['tot'])} er ejerboliger.",
})
SOL_HOMES_SRC_NEW.update({"korsoer": ["dst_by3", "dst_bol101"], "grenaa": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"korsoer": "Syv ud af ti huse i Slagelse Kommune er parcelhuse", "grenaa": "Fire ud af ti huse i Norddjurs Kommune er fra før 1960"})
SOL_XFAQ.update({
 "korsoer": [("Hvor mange bor i Korsør?", lambda: f"Korsør har {tal(TOWNS['korsoer'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Slagelse Kommune bor der desuden bl.a. {tal(town('korsoer','Slagelse'))} i Slagelse by og {tal(town('korsoer','Skælskør'))} i Skælskør.", ["dst_by3"])],
 "grenaa": [("Hvor mange bor i Grenaa?", lambda: f"Grenaa har {tal(TOWNS['grenaa'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). Kommunen har desuden bl.a. Auning med {tal(town('grenaa','Auning'))} og Allingåbro med {tal(town('grenaa','Allingåbro'))} indbyggere.", ["dst_by3"])],
})
VP_HEAT.update({
 "korsoer": ("Fjernvarme og naturgas i næsten hvert tredje hus i Slagelse Kommune",
  lambda: f"{tal(HEAT['korsoer']['FJ'])} af de {tal(hs('korsoer'))} beboede parcel- og rækkehuse i Slagelse Kommune ({hp('korsoer','FJ',1)}) har <strong>fjernvarme</strong>, og {tal(HEAT['korsoer']['CN'])} ({hp('korsoer','CN',1)}) fyrer med naturgas. {tal(HEAT['korsoer']['VP'])} ({hp('korsoer','VP',1)}) har varmepumpe, {tal(HEAT['korsoer']['ELV'])} elvarme og {tal(HEAT['korsoer']['CO'])} oliefyr. Tallene gælder hele kommunen, ikke kun Korsør, og er de samme som på Slagelse-siden."),
 "grenaa": ("Fjernvarme i seks ud af ti huse i Norddjurs Kommune",
  lambda: f"{tal(HEAT['grenaa']['FJ'])} af de {tal(hs('grenaa'))} beboede parcel- og rækkehuse i Norddjurs Kommune ({hp('grenaa','FJ',1)}) har <strong>fjernvarme</strong>. {tal(HEAT['grenaa']['VP'])} ({hp('grenaa','VP',1)}) har varmepumpe, {tal(HEAT['grenaa']['CO'])} oliefyr og {tal(HEAT['grenaa']['ELV'])} elvarme, mens ingen huse er registreret med naturgas. Tallene gælder hele kommunen, ikke kun Grenaa."),
})
VP_HEAT_SRC_NEW.update({"korsoer": ["kor_fv", "dst_bol102"], "grenaa": ["nd_kvarme", "dst_bol102"]})
VP_TOWNS.update({
 "korsoer": [("Korsør", "Envafors' varmeværk i nord: halm og solvarme, stor varmepumpe under planlægning", ["kor_fv"]),
             ("Halsskov", "Fjernvarmen er udrullet (status februar 2025)", ["kor_fv"]),
             ("Svenstrup", "Endelig afgørelse om fjernvarme forventes i 2029/30", ["kor_fv"]),
             ("Skælskør", "Projektet for det centrale Skælskør er annulleret (maj 2025)", ["kor_fv"])],
 "grenaa": [("Grenaa", "Grenaa Varmeværk; flis og solvarme", ["nd_kvarme"]),
            ("Auning", "Auning Varmeværk; halm", ["nd_kvarme"]),
            ("Allingåbro", "Allingåbro Varmeværk; flis", ["nd_kvarme"]),
            ("Ørsted", "Ørsted Fjernvarmeværk; halm", ["nd_kvarme"]),
            ("Vivild", "Vivild Fjernvarme; flis og solvarme", ["nd_kvarme"])],
})
VP_TOWNS_NOTE.update({
 "korsoer": "Bor du i Korsør by eller Halsskov, så spørg Envafors, om du kan få fjernvarme, før du vælger varmepumpe. I Svenstrup er der først en afgørelse i 2029/30, og i det centrale Skælskør er projektet annulleret. Opvarmningstallene er kommunetal for Slagelse Kommune.",
 "grenaa": "Bor du i Grenaa, Auning, Allingåbro, Ørsted eller Vivild, så spørg byens varmeværk, om din adresse kan tilsluttes, før du vælger varmepumpe. Ligger du uden for et værks område, er en luft til vand-varmepumpe det sikre valg. Opvarmningstallene er kommunetal for Norddjurs.",
})
VP_XFAQ.update({
 "korsoer": [("Hvor mange huse i Slagelse Kommune bruger oliefyr eller elvarme?", lambda: f"{tal(HEAT['korsoer']['CO'])} af {tal(hs('korsoer'))} beboede parcel- og rækkehuse ({hp('korsoer','CO',1)}) har oliefyr, og {tal(HEAT['korsoer']['ELV'])} ({hp('korsoer','ELV',1)}) har elvarme ifølge Danmarks Statistik, 2026. Tallene gælder hele kommunen, ikke kun Korsør.", ["dst_bol102"])],
 "grenaa": [("Hvor mange huse i Norddjurs Kommune har varmepumpe?", lambda: f"{tal(HEAT['grenaa']['VP'])} af {tal(hs('grenaa'))} beboede parcel- og rækkehuse ({hp('grenaa','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['grenaa']['FJ'])} ({hp('grenaa','FJ',1)}) har fjernvarme og {tal(HEAT['grenaa']['CO'])} ({hp('grenaa','CO',1)}) oliefyr.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "korsoer": [("<strong>Hvem leverer:</strong> kommunen skriver, at Slagelse Kommune har to fjernvarmeselskaber: Envafors, før SK Forsyning A/S, som forsyner de fleste områder i Slagelse og Korsør, og Hashøj Kraftvarmeforsyning, som forsyner Dalmose og Hashøj.", ["kor_fv"]),
             ("<strong>Tilslutningspris:</strong> kommunen skriver, at tilslutningsafgiften afhænger af det enkelte værks størrelse, økonomi og din boligs beliggenhed, og at du som boligejer ikke kan søge individuelt tilskud til fjernvarme.", ["kor_fv"])],
 "grenaa": [("<strong>Hvem leverer:</strong> Grenaa Varmeværk A.m.b.A. forsyner Grenaa. Kommunens liste har flere værker, fx Auning Varmeværk (halm), Allingåbro Varmeværk (flis), Ørsted Fjernvarmeværk (halm) og Vivild Fjernvarme (flis og solvarme).", ["nd_kvarme"]),
            ("<strong>Tilslutningsbidrag:</strong> et fritliggende enfamiliehus op til 150 m² betaler 22.500 kr. inkl. moms, et række- eller kædehus 15.000 kr. og en etagebolig 11.250 kr. Er huset over 150 m², tillægges et bidrag efter en skala i takstbladet. Stikledningen koster 1.210 kr. pr. meter inkl. moms.", ["gvv_takst"])],
})
FV_SHARE.update({
 "korsoer": lambda: f"I Slagelse Kommune har {hp('korsoer','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('korsoer','CN',1)} bruger naturgas og {hp('korsoer','VP',1)} har varmepumpe.",
 "grenaa": lambda: f"I Norddjurs Kommune har {hp('grenaa','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('grenaa','VP',1)} har varmepumpe og {hp('grenaa','CO',1)} oliefyr.",
})
FV_SOURCES_H.update({"korsoer": "Envafors i Korsør og Halsskov", "grenaa": "Grenaa Varmeværk og tilslutning"})
_reg_age_old38 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "korsoer":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Slagelse Kommune ({pct(B['før 1960'], t)}) er opført før 1960. Kommunens administrationsgrundlag nævner bevarende lokalplaner i bl.a. Korsør, så tjek, om din ejendom er omfattet, før du vælger solceller.", ["kor_adm"])
    if c == "grenaa":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Norddjurs Kommune ({pct(B['før 1960'], t)}) er opført før 1960. Kommunen peger på, at du skal tjekke lokalplan, servitutter og fredning, før du sætter solceller på taget.", ["nd_sol"])
    return _reg_age_old38(c, kommune)

# ---------- daglig by-rutine 9. dec. 2026: Odder (Odder Kommune) og Værløse (Furesø Kommune, kommunekode 190 delt med Farum) ----------
_MN = ["januar", "februar", "marts", "april", "maj", "juni", "juli", "august", "september", "oktober", "november", "december"]
SOL_ORDER.update({
 "odder": ["tage", "lokalt", "boliger", "produktion", "faq", "guides"],
 "vaerloese": ["produktion", "boliger", "lokalt", "tage", "faq", "guides"],
})
VP_ORDER.update({
 "odder": ["opvarmning", "lokale-byer", "pris", "lokalt", "faq", "guides"],
 "vaerloese": ["lokale-byer", "opvarmning", "lokalt", "pris", "guides", "faq"],
})
FV_ORDER.update({
 "odder": ["status", "priser", "andel", "varmekilder", "billigst", "faq"],
 "vaerloese": ["priser", "status", "varmekilder", "andel", "billigst", "faq"],
})
SOL_PROD.update({
 "odder": ("Solceller i Odder: PVGIS-tal for Østjylland",
  lambda: f"For Odders koordinater giver PVGIS 5.3 ca. {tal(PV['odder']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så et anlæg på 6 kWp svarer til ca. {tal(PV['odder']['syd']*6)} kWh. På et øst- eller vestvendt tag er det ca. {tal(PV['odder']['oest'])} og {tal(PV['odder']['vest'])} kWh pr. kWp, og den bedste hældning er {tal(PV['odder']['opt_angle'])}° med ca. {tal(PV['odder']['opt'])} kWh pr. kWp."),
 "vaerloese": ("Solindstråling i Værløse: hvad giver 6 kWp?",
  lambda: f"PVGIS 5.3 regner for Værløse med ca. {tal(PV['vaerloese']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning, så 6 kWp giver ca. {tal(PV['vaerloese']['syd']*6)} kWh. Øst og vest giver ca. {tal(PV['vaerloese']['oest'])} og {tal(PV['vaerloese']['vest'])} kWh pr. kWp, og bedst er {tal(PV['vaerloese']['opt_angle'])}° hældning med ca. {tal(PV['vaerloese']['opt'])} kWh pr. kWp. Produktionen topper i {_MN[max(range(12), key=lambda i: PV['vaerloese']['months'][i])]} med ca. {tal(max(PV['vaerloese']['months']))} kWh pr. kWp og er lavest i {_MN[min(range(12), key=lambda i: PV['vaerloese']['months'][i])]} med ca. {tal(min(PV['vaerloese']['months']))}. Maj til juli giver tilsammen ca. {tal(sum(PV['vaerloese']['months'][4:7]))} kWh pr. kWp, mens november til januar kun giver ca. {tal(PV['vaerloese']['months'][10]+PV['vaerloese']['months'][11]+PV['vaerloese']['months'][0])}. Tallene er beregnet for Værløses koordinater, ikke for hele Furesø Kommune."),
})
SOL_PROD_SRC_NEW.update({"odder": ["pv_odder", "pvo_odder", "pvv_odder"], "vaerloese": ["pv_vaerloese", "pvo_vaerloese", "pvv_vaerloese"]})
SOL_ROOF.update({
 "odder": ("Hvert tredje tag i Odder Kommune er fibercement",
  lambda: f"I Odder Kommune har {rp('odder','06')} af parcel- og rækkehusene <strong>fibercement inkl. asbest</strong> på taget, {rp('odder','10')} har <strong>tegl</strong> og {rp('odder','08')} <strong>cementsten</strong>. {rp('odder','04')} har tagpap med hældning og {rp('odder','02')} fladt tag, mens landet ligger på {rp('dk','06')} fibercement. Tallene gælder hele kommunen, ikke kun Odder by. Er taget fra før 1990 med fibercement, kan det indeholde asbest, og det skal der tages højde for, før der bores i taget. Kommunen anbefaler desuden, at du tjekker lokalplan, servitutter og andre tilladelser, før du bestiller.",
  ["dst_bygb50", "bolius_asb", "odd_byg"]),
 "vaerloese": ("Hvert syvende tag i Furesø Kommune er fladt",
  lambda: f"I Furesø Kommune har {rp('vaerloese','02')} af parcel- og rækkehusene fladt tag, {rp('vaerloese','04')} tagpap med hældning, {rp('vaerloese','10')} tegl, {rp('vaerloese','08')} cementsten og {rp('vaerloese','06')} <strong>fibercement inkl. asbest</strong>. Landet ligger på {rp('dk','02')} fladt tag. Tallene gælder hele kommunen, ikke kun Værløse, og er de samme som på Farum-siden. Er taget fra før 1990 med fibercement, kan det indeholde asbest, og kommunen skriver, at lokalplaner og fredningsbestemmelser kan stille krav til tagets hældning og blankhed.",
  ["dst_bygb50", "bolius_asb", "vae_sol"]),
})
SOL_HOMES.update({
 "odder": lambda: f"Odder har {tal(TOWNS['odder'][0][1])} indbyggere ifølge Danmarks Statistik, og Hov {tal(town('odder','Hov'))}. Odder Kommune har {tal(STOCK['odder']['tot'])} beboede parcel- og rækkehuse, hvor {pct(STOCK['odder']['parcel'], STOCK['odder']['tot'])} er parcelhuse. {pct(STOCK['odder']['B']['før 1960'], STOCK['odder']['tot'])} er opført før 1960, {pct(STOCK['odder']['B']['1960-1979'], STOCK['odder']['tot'])} i 1960-79 og {pct(STOCK['odder']['B']['2000+'], STOCK['odder']['tot'])} i 2000 eller senere, og {pct(STOCK['odder']['ejer'], STOCK['odder']['tot'])} er ejerboliger.",
 "vaerloese": lambda: f"Værløse har {tal(TOWNS['vaerloese'][0][1])} indbyggere ifølge Danmarks Statistik, og Farum {tal(town('vaerloese','Farum'))}. Furesø Kommune har {tal(STOCK['vaerloese']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['vaerloese']['raekke'], STOCK['vaerloese']['tot'])} er række-, kæde- og dobbelthuse og {pct(STOCK['vaerloese']['parcel'], STOCK['vaerloese']['tot'])} parcelhuse. {pct(STOCK['vaerloese']['B']['1960-1979'], STOCK['vaerloese']['tot'])} er opført i 1960-79, {pct(STOCK['vaerloese']['B']['før 1960'], STOCK['vaerloese']['tot'])} før 1960 og {pct(STOCK['vaerloese']['B']['2000+'], STOCK['vaerloese']['tot'])} i 2000 eller senere. {pct(STOCK['vaerloese']['ejer'], STOCK['vaerloese']['tot'])} er ejerboliger, og med {tal(STOCK['vaerloese']['parcel'])} parcelhuse og {tal(STOCK['vaerloese']['raekke'])} række-, kæde- og dobbelthuse er de to typer næsten lige store. Tallene gælder hele kommunen.",
})
SOL_HOMES_SRC_NEW.update({"odder": ["dst_by3", "dst_bol101"], "vaerloese": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"odder": "Tre ud af fire huse i Odder Kommune er parcelhuse", "vaerloese": "Næsten hvert andet hus i Furesø Kommune er et rækkehus"})
SOL_XFAQ.update({
 "odder": [("Hvor mange bor i Odder?", lambda: f"Odder har {tal(TOWNS['odder'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). Kommunen har desuden bl.a. Hov med {tal(town('odder','Hov'))} og Saksild med {tal(town('odder','Saksild'))} indbyggere.", ["dst_by3"])],
 "vaerloese": [("Hvor mange bor i Værløse?", lambda: f"Værløse har {tal(TOWNS['vaerloese'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Furesø Kommune bor der desuden {tal(town('vaerloese','Farum'))} i Farum og {tal(town('vaerloese','Kirke Værløse'))} i Kirke Værløse.", ["dst_by3"]),
             ("Hvor mange parcelhuse og rækkehuse er der i Furesø Kommune?", lambda: f"Danmarks Statistik tæller {tal(STOCK['vaerloese']['tot'])} beboede parcel- og rækkehuse i Furesø Kommune i 2026: {tal(STOCK['vaerloese']['parcel'])} parcelhuse og {tal(STOCK['vaerloese']['raekke'])} række-, kæde- og dobbelthuse. {tal(STOCK['vaerloese']['ejer'])} er ejerboliger. Tallene gælder hele kommunen og ikke kun Værløse.", ["dst_bol101"]),
             ("Hvornår på året giver solceller mest i Værløse?", lambda: f"Ifølge PVGIS giver et sydvendt anlæg mest i {_MN[max(range(12), key=lambda i: PV['vaerloese']['months'][i])]}, ca. {tal(max(PV['vaerloese']['months']))} kWh pr. kWp, og mindst i {_MN[min(range(12), key=lambda i: PV['vaerloese']['months'][i])]}, ca. {tal(min(PV['vaerloese']['months']))} kWh pr. kWp. Månedstallene er beregnet for Værløses koordinater.", ["pv_vaerloese"])],
})
VP_HEAT.update({
 "odder": ("Fjernvarme i to ud af tre huse i Odder Kommune",
  lambda: f"{tal(HEAT['odder']['FJ'])} af de {tal(hs('odder'))} beboede parcel- og rækkehuse i Odder Kommune ({hp('odder','FJ',1)}) har <strong>fjernvarme</strong>. {tal(HEAT['odder']['VP'])} ({hp('odder','VP',1)}) har varmepumpe, {tal(HEAT['odder']['CO'])} oliefyr, {tal(HEAT['odder']['ELV'])} elvarme og {tal(HEAT['odder']['CA'])} centralvarme fra anden kilde, mens kun {tal(HEAT['odder']['CN'])} huse er registreret med naturgas. Tallene gælder hele kommunen, ikke kun Odder by."),
 "vaerloese": ("Naturgas i fire ud af ti huse i Furesø Kommune",
  lambda: f"{tal(HEAT['vaerloese']['CN'])} af de {tal(hs('vaerloese'))} beboede parcel- og rækkehuse i Furesø Kommune ({hp('vaerloese','CN',1)}) fyrer med <strong>naturgas</strong>, og {tal(HEAT['vaerloese']['FJ'])} ({hp('vaerloese','FJ',1)}) har fjernvarme. {tal(HEAT['vaerloese']['VP'])} ({hp('vaerloese','VP',1)}) har varmepumpe, {tal(HEAT['vaerloese']['ELV'])} elvarme og {tal(HEAT['vaerloese']['CO'])} oliefyr. Det er kommunetal og gælder også Farum; Danmarks Statistik opgør ikke Værløse for sig."),
})
VP_HEAT_SRC_NEW.update({"odder": ["odd_vp", "dst_bol102"], "vaerloese": ["vae_fjv", "dst_bol102"]})
VP_TOWNS.update({
 "odder": [("Odder", "Odder Varmeværk; varme fra Kredsløb, kontrakten udløber 2030", ["odd_vv"]),
           ("Saksild og Rørt", "Odder Varmeværk; udvidet i 2017, højere forbrugsbidrag", ["odd_vv", "odd_pris"]),
           ("Gylling, Ørting og Falling", "Odder Varmeværk; varmepumpeanlæg til ca. 90 % af varmen", ["odd_vv"]),
           ("Hundslund og Oldrup", "Odder Varmeværk siden 2024; halmfyr", ["odd_vv"]),
           ("Boulstrup-Hou", "Boulstrup-Hou Kraftvarmeværk; selvstændigt værk", ["odd_kan", "odd_bh"])],
 "vaerloese": [("Værløse", "Vestforbrænding udruller etape 1 i Værløse Syd; Værløse Varmeværk i mindre områder", ["vae_fjv"]),
               ("Kirke Værløse og Laanshøj", "Etape 2: fjernvarme forventes etableret fra 2025 til 2028", ["vae_fjv"]),
               ("Dalsø Park", "Etape 2; kommunen nævner særligt tryk på udrulningen i 2026", ["vae_fjv", "vae_tr"]),
               ("Jonstrup", "Midt og Øst: forventet etableret fra uge 38 2026 til uge 52 2027", ["vae_fjv"])],
})
VP_TOWNS_NOTE.update({
 "odder": "Bor du i Odder, Saksild, Rørt, Gylling, Ørting, Falling, Hundslund, Oldrup eller ved Boulstrup-Hou, så spørg værket, om din adresse kan tilsluttes, før du vælger varmepumpe. Ligger du uden for et forsyningsområde, peger kommunen på en luft til vand-varmepumpe. Opvarmningstallene er kommunetal for Odder Kommune.",
 "vaerloese": "Bor du i Værløse, Kirke Værløse, Laanshøj, Dalsø Park eller Jonstrup, så find din adresse i Plandata og spørg Vestforbrænding eller Værløse Varmeværk, om og hvornår du kan tilsluttes, før du vælger varmepumpe. Kommunens tidsplaner er ikke dateret. Opvarmningstallene er kommunetal for Furesø Kommune.",
})
VP_XFAQ.update({
 "odder": [("Hvor mange huse i Odder Kommune har varmepumpe?", lambda: f"{tal(HEAT['odder']['VP'])} af {tal(hs('odder'))} beboede parcel- og rækkehuse ({hp('odder','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['odder']['FJ'])} ({hp('odder','FJ',1)}) har fjernvarme og {tal(HEAT['odder']['CO'])} ({hp('odder','CO',1)}) oliefyr.", ["dst_bol102"])],
 "vaerloese": [("Hvor mange huse i Furesø Kommune har naturgas?", lambda: f"{tal(HEAT['vaerloese']['CN'])} af {tal(hs('vaerloese'))} beboede parcel- og rækkehuse ({hp('vaerloese','CN',1)}) fyrer med naturgas ifølge Danmarks Statistik, 2026. Tallet gælder hele kommunen, ikke kun Værløse, og kommunen skriver, at olie og naturgas udfases som individuel energikilde senest i 2035.", ["dst_bol102", "vae_hf"])],
})
FV_SOURCES.update({
 "odder": [("<strong>Hvem leverer:</strong> Odder Varmeværk forsyner Odder by, Saksild og Rørt med varme, der primært kommer fra Kredsløb. I Gylling, Ørting og Falling leverer et varmepumpeanlæg ca. 90 % af varmen til omkring 500 forbrugere, og i Hundslund og Oldrup leverer et halmfyr varme til omkring 200 forbrugere.", ["odd_vv"]),
           ("<strong>Tilslutningspligt:</strong> kommunen skriver, at områder, der er godkendt til fjernvarme efter 1. januar 2019, ikke må omfatte tilslutningspligt. I ældre områder kan pligten stadig gælde, og du kan søge dispensation, fx hvis du bor i en lavenergibygning.", ["odd_kan"])],
 "vaerloese": [("<strong>Hvem udruller:</strong> Kommunen skriver, at udrulningen i Værløse udføres af Vestforbrænding med Aarsleff som entreprenør, mens Værløse Varmeværk står for mindre områder. Kommunen har lejet tre arealer ud til entreprenørens midlertidige oplag ved Skovstien, Bavnestedet og Kirke Værløsevej/Dalsø Park.", ["vae_fjv"]),
               ("<strong>Tilslutning:</strong> kommunen skriver, at du kan regne med fjernvarme inden for 5 år fra et projektforslags vedtagelse i byrådet, og at der senest i 2024/2025 skulle udarbejdes projektforslag for de områder, der skal konverteres fra naturgas. Bor du uden for et planlagt område, skal du finde en anden opvarmningsform.", ["vae_hf"])],
})
FV_SHARE.update({
 "odder": lambda: f"I Odder Kommune har {hp('odder','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('odder','VP',1)} har varmepumpe og {hp('odder','CO',1)} oliefyr.",
 "vaerloese": lambda: f"I Furesø Kommune har {hp('vaerloese','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('vaerloese','CN',1)} bruger naturgas og {hp('vaerloese','VP',1)} har varmepumpe.",
})
FV_SOURCES_H.update({"odder": "Odder Varmeværk og planen mod 2030", "vaerloese": "Vestforbrænding og Værløse Varmeværk"})
_reg_age_old39 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "odder":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Odder Kommune ({pct(B['før 1960'], t)}) er opført før 1960. Kommunen anbefaler, at du undersøger lokalplan, servitutter og deklarationer, før du bestiller solceller.", ["odd_byg"])
    if c == "vaerloese":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Furesø Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) er fra før 1960. Kommunen skriver, at lokalplaner og fredningsbestemmelser kan stille krav til tagets hældning og blankhed, så tjek planen for din adresse.", ["vae_sol"])
    return _reg_age_old39(c, kommune)


# ---------- daglig by-rutine 10. dec. 2026: Haslev (Faxe Kommune, kommunekode 320 delt med Faxe) og Frederiksværk (Halsnæs Kommune) ----------
SOL_ORDER.update({
 "haslev": ["produktion", "tage", "lokalt", "boliger", "faq", "guides"],
 "frederiksvaerk": ["boliger", "tage", "produktion", "lokalt", "faq", "guides"],
})
VP_ORDER.update({
 "haslev": ["opvarmning", "pris", "lokale-byer", "lokalt", "guides", "faq"],
 "frederiksvaerk": ["pris", "opvarmning", "lokalt", "lokale-byer", "faq", "guides"],
})
FV_ORDER.update({
 "haslev": ["priser", "varmekilder", "status", "billigst", "andel", "faq"],
 "frederiksvaerk": ["varmekilder", "priser", "status", "andel", "billigst", "faq"],
})
SOL_PROD.update({
 "haslev": ("Solceller i Haslev: hvad giver et 6 kWp-anlæg?",
  lambda: f"PVGIS 5.3 giver for Haslevs koordinater ca. {tal(PV['haslev']['syd'])} kWh pr. kWp om året på et tag mod syd med 35° hældning, så 6 kWp svarer til ca. {tal(PV['haslev']['syd']*6)} kWh. Vender taget øst eller vest, er tallet ca. {tal(PV['haslev']['oest'])} og {tal(PV['haslev']['vest'])} kWh pr. kWp, og den optimale hældning er {tal(PV['haslev']['opt_angle'])}° med ca. {tal(PV['haslev']['opt'])} kWh pr. kWp. Månedsproduktionen topper i {_MN[max(range(12), key=lambda i: PV['haslev']['months'][i])]} med ca. {tal(max(PV['haslev']['months']))} kWh pr. kWp og er lavest i {_MN[min(range(12), key=lambda i: PV['haslev']['months'][i])]} med ca. {tal(min(PV['haslev']['months']))}. Beregningen er for Haslev by og ikke for hele Faxe Kommune."),
 "frederiksvaerk": ("Solceller i Frederiksværk: PVGIS-tal for Nordsjælland",
  lambda: f"For Frederiksværks koordinater regner PVGIS 5.3 med ca. {tal(PV['frederiksvaerk']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så et anlæg på 6 kWp giver ca. {tal(PV['frederiksvaerk']['syd']*6)} kWh. Øst- og vestvendte tage giver ca. {tal(PV['frederiksvaerk']['oest'])} og {tal(PV['frederiksvaerk']['vest'])} kWh pr. kWp, og bedst er {tal(PV['frederiksvaerk']['opt_angle'])}° hældning med ca. {tal(PV['frederiksvaerk']['opt'])} kWh pr. kWp. Maj til juli giver tilsammen ca. {tal(sum(PV['frederiksvaerk']['months'][4:7]))} kWh pr. kWp, mens november til januar kun giver ca. {tal(PV['frederiksvaerk']['months'][10]+PV['frederiksvaerk']['months'][11]+PV['frederiksvaerk']['months'][0])}."),
})
SOL_PROD_SRC_NEW.update({"haslev": ["pv_haslev", "pvo_haslev", "pvv_haslev"], "frederiksvaerk": ["pv_frederiksvaerk", "pvo_frederiksvaerk", "pvv_frederiksvaerk"]})
SOL_ROOF.update({
 "haslev": ("Fibercement på godt hvert tredje tag i Faxe Kommune",
  lambda: f"Af parcel- og rækkehusene i Faxe Kommune har {rp('haslev','06')} <strong>fibercement inkl. asbest</strong> på taget, {rp('haslev','08')} <strong>cementsten</strong> og {rp('haslev','10')} <strong>tegl</strong>. {rp('haslev','16')} har et andet tagmateriale end de nævnte, og kun {rp('haslev','02')} har fladt tag. Landsgennemsnittet for fibercement er {rp('dk','06')}. Tallene gælder hele kommunen og ikke kun Haslev. Kommunen minder om, at lokalplaner, deklarationer og fredning kan forhindre solceller på taget, og at fibercement fra før 1990 kan indeholde asbest, som du skal tage højde for, før der bores.",
  ["dst_bygb50", "bolius_asb", "hsl_sol"]),
 "frederiksvaerk": ("Hvert tredje tag i Halsnæs Kommune er fibercement",
  lambda: f"I Halsnæs Kommune har {rp('frederiksvaerk','06')} af parcel- og rækkehusene <strong>fibercement inkl. asbest</strong> på taget, {rp('frederiksvaerk','10')} <strong>tegl</strong> og {rp('frederiksvaerk','08')} <strong>cementsten</strong>. {rp('frederiksvaerk','04')} har tagpap med hældning og {rp('frederiksvaerk','02')} fladt tag. Landet ligger på {rp('dk','06')} fibercement. Tallene dækker hele kommunen, også Hundested, og ikke kun Frederiksværk. Kommunen anbefaler, at anlægget følger tagfladen, og fibercement fra før 1990 kan indeholde asbest, som du skal tage højde for, før der bores i taget.",
  ["dst_bygb50", "bolius_asb", "fvk_klima"]),
})
SOL_HOMES.update({
 "haslev": lambda: f"Haslev har {tal(TOWNS['haslev'][0][1])} indbyggere ifølge Danmarks Statistik, og Faxe by {tal(town('haslev','Faxe'))}. Faxe Kommune har {tal(STOCK['haslev']['tot'])} beboede parcel- og rækkehuse: {tal(STOCK['haslev']['parcel'])} parcelhuse ({pct(STOCK['haslev']['parcel'], STOCK['haslev']['tot'])}) og {tal(STOCK['haslev']['raekke'])} række-, kæde- og dobbelthuse. {pct(STOCK['haslev']['ejer'], STOCK['haslev']['tot'])} er ejerboliger. {pct(STOCK['haslev']['B']['før 1960'], STOCK['haslev']['tot'])} er opført før 1960, {pct(STOCK['haslev']['B']['1960-1979'], STOCK['haslev']['tot'])} i 1960-79 og {pct(STOCK['haslev']['B']['2000+'], STOCK['haslev']['tot'])} i 2000 eller senere. Boligtallene gælder hele kommunen.",
 "frederiksvaerk": lambda: f"Frederiksværk har {tal(TOWNS['frederiksvaerk'][0][1])} indbyggere ifølge Danmarks Statistik, og Hundested {tal(town('frederiksvaerk','Hundested'))}. Halsnæs Kommune har {tal(STOCK['frederiksvaerk']['tot'])} beboede parcel- og rækkehuse, hvor {pct(STOCK['frederiksvaerk']['parcel'], STOCK['frederiksvaerk']['tot'])} er parcelhuse. {pct(STOCK['frederiksvaerk']['B']['1960-1979'], STOCK['frederiksvaerk']['tot'])} er opført i 1960-79, {pct(STOCK['frederiksvaerk']['B']['før 1960'], STOCK['frederiksvaerk']['tot'])} før 1960 og {pct(STOCK['frederiksvaerk']['B']['2000+'], STOCK['frederiksvaerk']['tot'])} i 2000 eller senere, og {pct(STOCK['frederiksvaerk']['ejer'], STOCK['frederiksvaerk']['tot'])} er ejerboliger. Boligtallene gælder hele kommunen.",
})
SOL_HOMES_SRC_NEW.update({"haslev": ["dst_by3", "dst_bol101"], "frederiksvaerk": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"haslev": "Syv ud af ti huse i Faxe Kommune er parcelhuse", "frederiksvaerk": "Tre ud af fire huse i Halsnæs Kommune er parcelhuse"})
SOL_XFAQ.update({
 "haslev": [("Hvor mange bor i Haslev?", lambda: f"Haslev har {tal(TOWNS['haslev'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026), og i Faxe Kommune bor der desuden {tal(town('haslev','Rønnede'))} i Rønnede og {tal(town('haslev','Dalby'))} i Dalby.", ["dst_by3"]),
            ("Hvornår på året giver solceller mest i Haslev?", lambda: f"PVGIS regner for et sydvendt anlæg med mest i {_MN[max(range(12), key=lambda i: PV['haslev']['months'][i])]}, ca. {tal(max(PV['haslev']['months']))} kWh pr. kWp, og mindst i {_MN[min(range(12), key=lambda i: PV['haslev']['months'][i])]}, ca. {tal(min(PV['haslev']['months']))} kWh pr. kWp.", ["pv_haslev"])],
 "frederiksvaerk": [("Hvor mange bor i Frederiksværk?", lambda: f"Frederiksværk har {tal(TOWNS['frederiksvaerk'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Halsnæs Kommune bor der desuden {tal(town('frederiksvaerk','Hundested'))} i Hundested og {tal(town('frederiksvaerk','Ølsted'))} i Ølsted.", ["dst_by3"]),
                    ("Hvor mange parcelhuse er der i Halsnæs Kommune?", lambda: f"Danmarks Statistik tæller {tal(STOCK['frederiksvaerk']['tot'])} beboede parcel- og rækkehuse i Halsnæs Kommune i 2026, og {tal(STOCK['frederiksvaerk']['parcel'])} af dem er parcelhuse. Tallene gælder hele kommunen og ikke kun Frederiksværk.", ["dst_bol101"])],
})
VP_HEAT.update({
 "haslev": ("Næsten hvert fjerde hus i Faxe Kommune har varmepumpe",
  lambda: f"I Faxe Kommune har {tal(HEAT['haslev']['VP'])} af de {tal(hs('haslev'))} beboede parcel- og rækkehuse ({hp('haslev','VP',1)}) <strong>varmepumpe</strong>, mens {tal(HEAT['haslev']['CN'])} ({hp('haslev','CN',1)}) stadig fyrer med naturgas og {tal(HEAT['haslev']['FJ'])} ({hp('haslev','FJ',1)}) har fjernvarme. {tal(HEAT['haslev']['ELV'])} har elvarme, {tal(HEAT['haslev']['CA'])} centralvarme fra anden kilde og {tal(HEAT['haslev']['CO'])} oliefyr. Det er kommunetal: Danmarks Statistik opgør ikke Haslev for sig, og tallene er de samme som på Faxe-siden."),
 "frederiksvaerk": ("Næsten hvert andet hus i Halsnæs Kommune har fjernvarme",
  lambda: f"{tal(HEAT['frederiksvaerk']['FJ'])} af de {tal(hs('frederiksvaerk'))} beboede parcel- og rækkehuse i Halsnæs Kommune ({hp('frederiksvaerk','FJ',1)}) har <strong>fjernvarme</strong>, mod {hp('dk','FJ',1)} på landsplan. {tal(HEAT['frederiksvaerk']['VP'])} ({hp('frederiksvaerk','VP',1)}) har varmepumpe og {tal(HEAT['frederiksvaerk']['ELV'])} ({hp('frederiksvaerk','ELV',1)}) elvarme, mens {tal(HEAT['frederiksvaerk']['CN'])} fyrer med naturgas og {tal(HEAT['frederiksvaerk']['CO'])} med olie. Tallene gælder hele kommunen, også Hundested, og ikke kun Frederiksværk."),
})
VP_HEAT_SRC_NEW.update({"haslev": ["hsl_vp", "dst_bol102"], "frederiksvaerk": ["fvk_kan", "dst_bol102"]})
VP_TOWNS.update({
 "haslev": [("Haslev", "Haslev Fjernvarme; godkendte projektforslag genberegnes uden tidsplan", ["hsl_pf"]),
            ("Floraparken, Pilevang/Bregnevang, Granparken og Johansgade", "Grundejerforeninger, som værket skrev til 17. marts 2026 om lokal grøn fjernvarme", ["hsl_gr"]),
            ("Teknikum-området", "Ole Rømers Vej, Niels Bohrs Vej m.fl.; også nævnt i værkets brev af 17. marts 2026", ["hsl_gr"])],
 "frederiksvaerk": [("Frederiksværk, Unholtvej", "Åbent for tilmelding til 31. januar 2027; tilslutningsbidrag 5.000 kr.", ["fvk_unh"]),
                    ("Asserbo", "Fjernvarme vedtaget; tilslutningsbidrag 5.000 kr. ved tilmelding", ["fvk_kan"]),
                    ("Lynæs", "Fjernvarme vedtaget; 2.500 kr. i alt for tilslutning og stikledning ved tilmelding", ["fvk_kan"]),
                    ("Kregme Syd", "Projektområde; gennemføres kun ved nok tilmeldinger", ["fvk_kan"]),
                    ("Ølsted og Melby", "Vises som områder med fjernvarme i værkets adressesøgning", ["fvk_kan"])],
})
VP_TOWNS_NOTE.update({
 "haslev": "Bor du i Haslev eller i en af grundejerforeningerne ovenfor, så spørg Haslev Fjernvarme, om din adresse er med i et projekt, og tjek din lokalplan, før du vælger varmepumpe. Opvarmningstallene er kommunetal for Faxe Kommune, ikke tal for Haslev.",
 "frederiksvaerk": "Bor du ved Unholtvej, i Asserbo, Lynæs eller Kregme Syd, så tjek din adresse hos Halsnæs Forsyning, før du vælger varmepumpe. Bor du uden for nettet, er en luft til vand-varmepumpe det typiske alternativ. Opvarmningstallene er kommunetal for Halsnæs Kommune.",
})
VP_XFAQ.update({
 "haslev": [("Hvor mange huse i Faxe Kommune har varmepumpe?", lambda: f"{tal(HEAT['haslev']['VP'])} af {tal(hs('haslev'))} beboede parcel- og rækkehuse ({hp('haslev','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, og {tal(HEAT['haslev']['CN'])} ({hp('haslev','CN',1)}) har naturgas. Tallet gælder hele kommunen og ikke kun Haslev.", ["dst_bol102"])],
 "frederiksvaerk": [("Hvor mange huse i Halsnæs Kommune har fjernvarme?", lambda: f"{tal(HEAT['frederiksvaerk']['FJ'])} af {tal(hs('frederiksvaerk'))} beboede parcel- og rækkehuse ({hp('frederiksvaerk','FJ',1)}) har fjernvarme ifølge Danmarks Statistik, 2026, mens {tal(HEAT['frederiksvaerk']['VP'])} ({hp('frederiksvaerk','VP',1)}) har varmepumpe og {tal(HEAT['frederiksvaerk']['ELV'])} ({hp('frederiksvaerk','ELV',1)}) elvarme. Tallene gælder hele kommunen, også Hundested.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "haslev": [("<strong>Værket:</strong> Haslev Fjernvarme har adresse Energivej 35 i Haslev og telefontid mandag til fredag kl. 9-12. Værkets takstblad for 2026 ligger bag en JavaScript-side, så siden her bruger Forsyningstilsynets tal.", ["hsl_gr", "hsl_tb"]),
            ("<strong>Tilslutningspligt:</strong> Faxe Kommune skriver, at en ejendom kan være omfattet af en lokalplan, der udlægger området til naturgas eller fjernvarme med tilslutningspligt. Vil du ikke længere være tilsluttet, kræver det dispensation fra lokalplanen.", ["hsl_vp"])],
 "frederiksvaerk": [("<strong>Hvem leverer:</strong> Halsnæs Forsyning driver to fjernvarmeselskaber, Halsnæs Varme og Hundested Varme, som den overtog i oktober 2024. Priserne er forskellige, og prisen på siden her er Halsnæs Varmes.", ["fvk_tryg"]),
                    ("<strong>Ejerskab:</strong> Halsnæs Forsyning beskriver sig selv som et kommunalt ejet nonprofit-selskab under demokratisk kontrol fra byrådet og uden aktionærer, der skal tjene penge.", ["fvk_tryg"])],
})
FV_SHARE.update({
 "haslev": lambda: f"I Faxe Kommune har {hp('haslev','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('haslev','CN',1)} bruger naturgas og {hp('haslev','VP',1)} har varmepumpe.",
 "frederiksvaerk": lambda: f"I Halsnæs Kommune har {hp('frederiksvaerk','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('frederiksvaerk','VP',1)} har varmepumpe og {hp('frederiksvaerk','ELV',1)} elvarme.",
})
FV_SOURCES_H.update({"haslev": "Haslev Fjernvarme og de nye projektområder", "frederiksvaerk": "Halsnæs Forsyning og udvidelserne"})
_reg_age_old40 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "haslev":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Faxe Kommune ({pct(B['før 1960'], t)}) er opført før 1960. Kommunen skriver, at byplanvedtægter, lokalplaner, deklarationer og en fredet eller bevaringsværdig bygning kan forhindre solceller på taget, så tjek dem, før du bestiller.", ["hsl_sol"])
    if c == "frederiksvaerk":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Halsnæs Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79. Kommunen skriver, at en lokalplan med bestemmelser om tagmaterialer eller blanke tagoverflader kræver dispensation, uanset anlæggets størrelse.", ["fvk_sol"])
    return _reg_age_old40(c, kommune)

# ---------- daglig by-rutine 11. dec. 2026: Brønderslev (Brønderslev Kommune) og Dragør (Dragør Kommune) ----------
SOL_ORDER.update({
 "broenderslev": ["boliger", "tage", "produktion", "lokalt", "faq", "guides"],
 "dragoer": ["lokalt", "produktion", "boliger", "tage", "faq", "guides"],
})
VP_ORDER.update({
 "broenderslev": ["opvarmning", "lokale-byer", "pris", "lokalt", "guides", "faq"],
 "dragoer": ["lokalt", "opvarmning", "pris", "lokale-byer", "faq", "guides"],
})
FV_ORDER.update({
 "broenderslev": ["priser", "status", "varmekilder", "billigst", "andel", "faq"],
 "dragoer": ["status", "andel", "priser", "billigst", "varmekilder", "faq"],
})
SOL_PROD.update({
 "broenderslev": ("Solceller i Brønderslev: hvad giver 6 kWp?",
  lambda: f"PVGIS 5.3 regner for Brønderslev med ca. {tal(PV['broenderslev']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så et anlæg på 6 kWp giver ca. {tal(PV['broenderslev']['syd']*6)} kWh. Øst- og vestvendte tage giver ca. {tal(PV['broenderslev']['oest'])} og {tal(PV['broenderslev']['vest'])} kWh pr. kWp, og bedst er {tal(PV['broenderslev']['opt_angle'])}° hældning med ca. {tal(PV['broenderslev']['opt'])} kWh pr. kWp. Juni giver ca. {tal(PV['broenderslev']['months'][5])} kWh pr. kWp, mens december kun giver ca. {tal(PV['broenderslev']['months'][11])}."),
 "dragoer": ("Solceller i Dragør: PVGIS-tal for Amager",
  lambda: f"For Dragørs koordinater giver PVGIS 5.3 ca. {tal(PV['dragoer']['syd'])} kWh pr. kWp om året på et tag mod syd med 35° hældning, så 6 kWp svarer til ca. {tal(PV['dragoer']['syd']*6)} kWh. Vender taget øst eller vest, er tallet ca. {tal(PV['dragoer']['oest'])} og {tal(PV['dragoer']['vest'])} kWh pr. kWp. Produktionen topper i {_MN[max(range(12), key=lambda i: PV['dragoer']['months'][i])]} med ca. {tal(max(PV['dragoer']['months']))} kWh pr. kWp og er lavest i {_MN[min(range(12), key=lambda i: PV['dragoer']['months'][i])]} med ca. {tal(min(PV['dragoer']['months']))}. Husk, at anlæg tæt på lufthavnen kan skulle i høring, før du regner på størrelsen."),
})
SOL_PROD_SRC_NEW.update({"broenderslev": ["pv_broenderslev", "pvo_broenderslev", "pvv_broenderslev"], "dragoer": ["pv_dragoer", "pvo_dragoer", "pvv_dragoer", "dra_sol"]})
SOL_ROOF.update({
 "broenderslev": ("Over fire ud af ti tage i Brønderslev Kommune er fibercement",
  lambda: f"I Brønderslev Kommune har {rp('broenderslev','06')} af parcel- og rækkehusene <strong>fibercement inkl. asbest</strong> på taget, {rp('broenderslev','08')} <strong>cementsten</strong> og {rp('broenderslev','10')} <strong>tegl</strong>. {rp('broenderslev','04')} har tagpap med hældning og {rp('broenderslev','02')} fladt tag. Landet ligger på {rp('dk','06')} fibercement. Tallene gælder hele kommunen, også Hjallerup og Dronninglund. Fibercement fra før 1990 kan indeholde asbest, som du skal tage højde for, før der bores i taget, og Energistyrelsen nævner, at en lokalplans bestemmelser om tagmateriale kan kræve dispensation.",
  ["dst_bygb50", "bolius_asb", "bro_ens"]),
 "dragoer": ("Tegl og fibercement fylder hver næsten en tredjedel af tagene i Dragør Kommune",
  lambda: f"I Dragør Kommune har {rp('dragoer','10')} af parcel- og rækkehusene <strong>tegl</strong> på taget og {rp('dragoer','06')} <strong>fibercement inkl. asbest</strong>, mens {rp('dragoer','08')} har <strong>cementsten</strong>. {rp('dragoer','04')} har tagpap med hældning og {rp('dragoer','02')} fladt tag. Landsgennemsnittet for fibercement er {rp('dk','06')}. Fibercement fra før 1990 kan indeholde asbest, som du skal tage højde for, før der bores i taget. Kommunen minder om, at en lokalplan kan stille krav til materialer, konstruktioner eller højde, og at de tre bevarende lokalplaner ikke giver forventning om tilladelse til solceller.",
  ["dst_bygb50", "bolius_asb", "dra_sol"]),
})
SOL_HOMES.update({
 "broenderslev": lambda: f"Brønderslev har {tal(TOWNS['broenderslev'][0][1])} indbyggere ifølge Danmarks Statistik, Hjallerup {tal(town('broenderslev','Hjallerup'))} og Dronninglund {tal(town('broenderslev','Dronninglund'))}. Brønderslev Kommune har {tal(STOCK['broenderslev']['tot'])} beboede parcel- og rækkehuse: {tal(STOCK['broenderslev']['parcel'])} parcelhuse ({pct(STOCK['broenderslev']['parcel'], STOCK['broenderslev']['tot'])}) og {tal(STOCK['broenderslev']['raekke'])} række-, kæde- og dobbelthuse. {pct(STOCK['broenderslev']['ejer'], STOCK['broenderslev']['tot'])} er ejerboliger. {pct(STOCK['broenderslev']['B']['før 1960'], STOCK['broenderslev']['tot'])} er opført før 1960, {pct(STOCK['broenderslev']['B']['1960-1979'], STOCK['broenderslev']['tot'])} i 1960-79 og {pct(STOCK['broenderslev']['B']['2000+'], STOCK['broenderslev']['tot'])} i 2000 eller senere. Boligtallene gælder hele kommunen.",
 "dragoer": lambda: f"Dragør har {tal(TOWNS['dragoer'][0][1])} indbyggere ifølge Danmarks Statistik, og Søvang {tal(town('dragoer','Søvang'))}. Dragør Kommune har {tal(STOCK['dragoer']['tot'])} beboede parcel- og rækkehuse: {tal(STOCK['dragoer']['parcel'])} parcelhuse ({pct(STOCK['dragoer']['parcel'], STOCK['dragoer']['tot'])}) og {tal(STOCK['dragoer']['raekke'])} række-, kæde- og dobbelthuse. {pct(STOCK['dragoer']['ejer'], STOCK['dragoer']['tot'])} er ejerboliger. {pct(STOCK['dragoer']['B']['1960-1979'], STOCK['dragoer']['tot'])} er opført i 1960-79, {pct(STOCK['dragoer']['B']['før 1960'], STOCK['dragoer']['tot'])} før 1960 og {pct(STOCK['dragoer']['B']['2000+'], STOCK['dragoer']['tot'])} i 2000 eller senere. Boligtallene gælder hele kommunen.",
})
SOL_HOMES_SRC_NEW.update({"broenderslev": ["dst_by3", "dst_bol101"], "dragoer": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"broenderslev": "Fem ud af seks huse i Brønderslev Kommune er parcelhuse", "dragoer": "To ud af tre huse i Dragør Kommune er parcelhuse"})
SOL_XFAQ.update({
 "broenderslev": [("Hvor mange bor i Brønderslev?", lambda: f"Brønderslev har {tal(TOWNS['broenderslev'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I kommunen bor der desuden {tal(town('broenderslev','Hjallerup'))} i Hjallerup og {tal(town('broenderslev','Dronninglund'))} i Dronninglund.", ["dst_by3"]),
                  ("Hvornår på året giver solceller mest i Brønderslev?", lambda: f"PVGIS regner for et sydvendt anlæg med mest i {_MN[max(range(12), key=lambda i: PV['broenderslev']['months'][i])]}, ca. {tal(max(PV['broenderslev']['months']))} kWh pr. kWp, og mindst i {_MN[min(range(12), key=lambda i: PV['broenderslev']['months'][i])]}, ca. {tal(min(PV['broenderslev']['months']))} kWh pr. kWp.", ["pv_broenderslev"])],
 "dragoer": [("Hvor mange bor i Dragør?", lambda: f"Dragør har {tal(TOWNS['dragoer'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026), og Søvang {tal(town('dragoer','Søvang'))}.", ["dst_by3"]),
             ("Hvor mange af husene i Dragør Kommune er ejerboliger?", lambda: f"Danmarks Statistik tæller {tal(STOCK['dragoer']['ejer'])} ejerboliger blandt de {tal(STOCK['dragoer']['tot'])} beboede parcel- og rækkehuse i kommunen ({pct(STOCK['dragoer']['ejer'], STOCK['dragoer']['tot'])}).", ["dst_bol101"])],
})
VP_HEAT.update({
 "broenderslev": ("To ud af tre huse i Brønderslev Kommune har fjernvarme",
  lambda: f"{tal(HEAT['broenderslev']['FJ'])} af de {tal(hs('broenderslev'))} beboede parcel- og rækkehuse i Brønderslev Kommune ({hp('broenderslev','FJ',1)}) har <strong>fjernvarme</strong>, mod {hp('dk','FJ',1)} på landsplan. {tal(HEAT['broenderslev']['VP'])} ({hp('broenderslev','VP',1)}) har varmepumpe, {tal(HEAT['broenderslev']['CA'])} ({hp('broenderslev','CA',1)}) centralvarme fra anden kilde og {tal(HEAT['broenderslev']['CO'])} ({hp('broenderslev','CO',1)}) oliefyr, mens {tal(HEAT['broenderslev']['CN'])} fyrer med naturgas og {tal(HEAT['broenderslev']['ELV'])} har elvarme. Det er kommunetal: Danmarks Statistik opgør ikke Brønderslev by for sig."),
 "dragoer": ("Tre ud af fire huse i Dragør Kommune fyrer med naturgas",
  lambda: f"{tal(HEAT['dragoer']['CN'])} af de {tal(hs('dragoer'))} beboede parcel- og rækkehuse i Dragør Kommune ({hp('dragoer','CN',1)}) fyrer med <strong>naturgas</strong>. {tal(HEAT['dragoer']['VP'])} ({hp('dragoer','VP',1)}) har varmepumpe, {tal(HEAT['dragoer']['ELV'])} ({hp('dragoer','ELV',1)}) elvarme og {tal(HEAT['dragoer']['FJ'])} ({hp('dragoer','FJ',1)}) fjernvarme, mens {tal(HEAT['dragoer']['CO'])} har oliefyr. Det er kommunetal: Danmarks Statistik opgør ikke Dragør og Søvang hver for sig."),
})
VP_HEAT_SRC_NEW.update({"broenderslev": ["bro_vp", "dst_bol102"], "dragoer": ["dra_vf", "dst_bol102"]})
VP_TOWNS.update({
 "broenderslev": [("Brønderslev", "Brønderslev Varme; fjernvarmen kommer bl.a. fra flis, solvarme og overskudsstrøm", ["bro_bv"]),
                  ("Øster Brønderslev", "Forsynes af Brønderslev Varme, med kraftvarmetillæg for dem, der blev tilsluttet før 1. december 2022", ["bro_bv", "bro_t26"]),
                  ("Hjallerup", "Eget værk i Forsyningstilsynets statistik: Hjallerup Fjernvarmeværk", ["ft_aug26"]),
                  ("Dronninglund", "Eget værk i Forsyningstilsynets statistik: Dronninglund Fjernvarme", ["ft_aug26"]),
                  ("Asaa", "Eget værk i Forsyningstilsynets statistik: Asaa Fjernvarme", ["ft_aug26"]),
                  ("Hallund", "Privat værk, som Brønderslev Forsyning afregner for: Hallund Kraftvarmeværk", ["bro_pv"])],
 "dragoer": [("Dragør", "Fjernvarmeprojektet stoppet 26. juni 2025: tilmeldinger svarede til 35 % af varmebehovet mod mål på mindst 65 %", ["dra_fv"]),
             ("Søvang", "Ingen egen fjernvarmeoplysning; de udpegede fjernvarmeområder i Dragør Kommune er ophævet", ["dra_op"]),
             ("Store Magleby", "Var med i fjernvarmeprojektet, som kommunalbestyrelsen stoppede 26. juni 2025", ["dra_fv"])],
})
VP_TOWNS_NOTE.update({
 "broenderslev": "Bor du i Brønderslev eller Øster Brønderslev, så spørg Brønderslev Varme, om din adresse kan komme med på nettet. Bor du i en af de andre byer, så spørg det lokale værk, og tjek din lokalplan, før du vælger varmepumpe. Opvarmningstallene er kommunetal for Brønderslev Kommune.",
 "dragoer": "Du kan ikke regne med fjernvarme i Dragør Kommune, så en luft til vand-varmepumpe er det typiske alternativ til gasfyret. Bor du i den gamle by eller en anden bevarende lokalplan, skal du have lokalplansgodkendelse først. Opvarmningstallene er kommunetal for Dragør Kommune.",
})
VP_XFAQ.update({
 "broenderslev": [("Hvor mange huse i Brønderslev Kommune har varmepumpe?", lambda: f"{tal(HEAT['broenderslev']['VP'])} af {tal(hs('broenderslev'))} beboede parcel- og rækkehuse ({hp('broenderslev','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['broenderslev']['FJ'])} ({hp('broenderslev','FJ',1)}) har fjernvarme. Tallene gælder hele kommunen.", ["dst_bol102"])],
 "dragoer": [("Hvor mange huse i Dragør Kommune har naturgas?", lambda: f"{tal(HEAT['dragoer']['CN'])} af {tal(hs('dragoer'))} beboede parcel- og rækkehuse ({hp('dragoer','CN',1)}) har naturgas ifølge Danmarks Statistik, 2026, mens {tal(HEAT['dragoer']['VP'])} ({hp('dragoer','VP',1)}) har varmepumpe. Tallene gælder hele kommunen.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "broenderslev": [("<strong>Værket:</strong> Brønderslev Forsyning A/S på Virksomhedsvej 20 i Brønderslev driver Brønderslev Varme, og kundeservice kan nås på 98 80 15 89. Prisen på siden her er Brønderslev Varmes.", ["bro_t26"]),
                  ("<strong>Produktion:</strong> værket skriver, at det kan bruge solvarme, træflis fra en radius af 50 km, overskudsstrøm og naturgas afhængigt af årstid og forbrug, og at det i dag producerer 95 % af fjernvarmen med fossilfri og bæredygtige teknologier.", ["bro_bv"])],
 "dragoer": [("<strong>Selskabet:</strong> Dragør Fjernvarme A/S stod bag projektet, og kommunen har fritaget selskabet for at levere fjernvarme i kommunen.", ["dra_op"]),
             ("<strong>Samarbejdet:</strong> kommunen omtaler projektet som et fjernvarmeprojekt med Tårnby Kommune, som ikke blev gennemført, og skriver, at varmeplanen fra 2022 gælder, indtil kommunalbestyrelsen beslutter andet.", ["dra_st", "dra_fv"])],
})
FV_SHARE.update({
 "broenderslev": lambda: f"I Brønderslev Kommune har {hp('broenderslev','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('broenderslev','VP',1)} har varmepumpe og {hp('broenderslev','CO',1)} oliefyr.",
 "dragoer": lambda: f"I Dragør Kommune har kun {hp('dragoer','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('dragoer','CN',1)} bruger naturgas og {hp('dragoer','VP',1)} har varmepumpe.",
})
FV_SOURCES_H.update({"broenderslev": "Brønderslev Forsyning og produktionen", "dragoer": "Det stoppede fjernvarmeselskab"})
_reg_age_old41 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "broenderslev":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Brønderslev Kommune ({pct(B['før 1960'], t)}) er opført før 1960. Kommunen skriver, at du selv skal sikre, at byggeriet overholder den lokalplan, der gælder for din ejendom.", ["bro_byg"])
    if c == "dragoer":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Dragør Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) er fra før 1960. Kommunen skriver, at du ikke kan forvente tilladelse til solceller i de tre bevarende lokalplaner, bl.a. i den gamle by.", ["dra_sol"])
    return _reg_age_old41(c, kommune)


# ---------- daglig by-rutine 12. dec. 2026: Jyllinge (Roskilde Kommune, kommunekode 265 delt med Roskilde) og Lystrup (Aarhus Kommune, kommunekode 751 delt med Aarhus, vp_page False) ----------
SOL_ORDER.update({
 "jyllinge": ["produktion", "tage", "boliger", "lokalt", "guides", "faq"],
 "lystrup": ["boliger", "produktion", "tage", "lokalt", "faq", "guides"],
})
VP_ORDER.update({
 "jyllinge": ["lokalt", "lokale-byer", "opvarmning", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "jyllinge": ["status", "varmekilder", "andel", "priser", "billigst", "faq"],
 "lystrup": ["priser", "opvarmning", "lokale-byer", "status", "lokalt", "varmekilder", "andel", "billigst", "faq"],
})
SOL_PROD.update({
 "jyllinge": ("Sol ved Roskilde Fjord: PVGIS-tal for Jyllinge",
  lambda: f"PVGIS 5.3 beregner ca. {tal(PV['jyllinge']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning ved Jyllinges koordinater, så 6 kWp giver ca. {tal(PV['jyllinge']['syd']*6)} kWh. Mod øst er tallet ca. {tal(PV['jyllinge']['oest'])} kWh pr. kWp og mod vest ca. {tal(PV['jyllinge']['vest'])}. Den bedste hældning er {tal(PV['jyllinge']['opt_angle'])}° med ca. {tal(PV['jyllinge']['opt'])} kWh pr. kWp. Mest giver {_MN[max(range(12), key=lambda i: PV['jyllinge']['months'][i])]} med ca. {tal(max(PV['jyllinge']['months']))} kWh pr. kWp, mindst {_MN[min(range(12), key=lambda i: PV['jyllinge']['months'][i])]} med ca. {tal(min(PV['jyllinge']['months']))}. Solindstrålingen er beregnet for selve Jyllinge."),
 "lystrup": ("Lystrup nord for Aarhus: hvad producerer solcellerne?",
  lambda: f"For Lystrups koordinater giver PVGIS 5.3 ca. {tal(PV['lystrup']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, og et anlæg på 6 kWp lander dermed på ca. {tal(PV['lystrup']['syd']*6)} kWh. Øst- og vestvendte tage giver ca. {tal(PV['lystrup']['oest'])} og {tal(PV['lystrup']['vest'])} kWh pr. kWp. Maj til juli står for ca. {tal(sum(PV['lystrup']['months'][4:7]))} kWh pr. kWp, mens november til januar kun giver ca. {tal(PV['lystrup']['months'][10]+PV['lystrup']['months'][11]+PV['lystrup']['months'][0])}. Bedst er {tal(PV['lystrup']['opt_angle'])}° hældning med ca. {tal(PV['lystrup']['opt'])} kWh pr. kWp. Tallene gælder Lystrup, ikke hele Aarhus Kommune."),
})
SOL_PROD_SRC_NEW.update({"jyllinge": ["pv_jyllinge", "pvo_jyllinge", "pvv_jyllinge"], "lystrup": ["pv_lystrup", "pvo_lystrup", "pvv_lystrup"]})
SOL_ROOF.update({
 "jyllinge": ("Tegl, fibercement og cementsten deler tagene i Roskilde Kommune",
  lambda: f"Roskilde Kommune har {tal(ROOF['jyllinge']['tot'])} parcel- og rækkehusbygninger i Danmarks Statistiks opgørelse af tagmaterialer. {rp('jyllinge','10')} har <strong>tegl</strong>, {rp('jyllinge','06')} <strong>fibercement inkl. asbest</strong> og {rp('jyllinge','08')} <strong>cementsten</strong>, mens {rp('jyllinge','04')} har tagpap med hældning og {rp('jyllinge','02')} fladt tag. Til sammenligning er {rp('dk','06')} af tagene på landsplan fibercement inkl. asbest. Tallene er kommunetal for Roskilde Kommune og de samme som på Roskilde-siden; de gælder ikke Jyllinge alene. Fibercement fra før 1990 kan indeholde asbest, så få taget vurderet, før der bores i det.",
  ["dst_bygb50", "bolius_asb"]),
 "lystrup": ("Næsten hvert tredje tag i Aarhus Kommune er tegl",
  lambda: f"Blandt de {tal(ROOF['lystrup']['tot'])} parcel- og rækkehusbygninger i Aarhus Kommune er <strong>tegl</strong> det mest udbredte tagmateriale med {rp('lystrup','10')}. Derefter kommer <strong>fibercement inkl. asbest</strong> med {rp('lystrup','06')} og <strong>cementsten</strong> med {rp('lystrup','08')}. Tagpap med hældning udgør {rp('lystrup','04')} og flade tage {rp('lystrup','02')}. Det er kommunetal for hele Aarhus Kommune, som også bruges på Aarhus-siden, og ikke en optælling af tagene i Lystrup. Indeholder taget fibercement fra før 1990, kan der være asbest i det.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "jyllinge": lambda: f"Jyllinge har {tal(TOWNS['jyllinge'][0][1])} indbyggere ifølge Danmarks Statistik og er den næststørste by i Roskilde Kommune efter Roskilde med {tal(town('jyllinge','Roskilde'))}. Kommunen har {tal(STOCK['jyllinge']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['jyllinge']['parcel'], STOCK['jyllinge']['tot'])} er parcelhuse og {pct(STOCK['jyllinge']['raekke'], STOCK['jyllinge']['tot'])} række-, kæde- og dobbelthuse. {pct(STOCK['jyllinge']['B']['1960-1979'], STOCK['jyllinge']['tot'])} er opført i 1960-79 og {pct(STOCK['jyllinge']['B']['før 1960'], STOCK['jyllinge']['tot'])} før 1960, og {pct(STOCK['jyllinge']['ejer'], STOCK['jyllinge']['tot'])} er ejerboliger. Boligtallene gælder hele Roskilde Kommune, mens indbyggertallet er Jyllinges eget.",
 "lystrup": lambda: f"Med {tal(TOWNS['lystrup'][0][1])} indbyggere er Lystrup den største by i Aarhus Kommune uden for Aarhus by, der har {tal(town('lystrup','Aarhus'))}. Aarhus Kommune har {tal(STOCK['lystrup']['tot'])} beboede parcel- og rækkehuse: {tal(STOCK['lystrup']['parcel'])} parcelhuse ({pct(STOCK['lystrup']['parcel'], STOCK['lystrup']['tot'])}) og {tal(STOCK['lystrup']['raekke'])} række-, kæde- og dobbelthuse ({pct(STOCK['lystrup']['raekke'], STOCK['lystrup']['tot'])}). {pct(STOCK['lystrup']['B']['2000+'], STOCK['lystrup']['tot'])} af husene er opført i 2000 eller senere, og {pct(STOCK['lystrup']['ejer'], STOCK['lystrup']['tot'])} er ejerboliger. Boligtallene er kommunetal for Aarhus Kommune og deles med Aarhus-siden.",
})
SOL_HOMES_SRC_NEW.update({"jyllinge": ["dst_by3", "dst_bol101"], "lystrup": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"jyllinge": "Jyllinge er næststørste by i Roskilde Kommune", "lystrup": "Lystrup er den største forstadsby i Aarhus Kommune"})
SOL_XFAQ.update({
 "jyllinge": [("Hvor mange bor i Jyllinge?", lambda: f"Jyllinge har {tal(TOWNS['jyllinge'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Roskilde Kommune bor der desuden bl.a. {tal(town('jyllinge','Gundsømagle'))} i Gundsømagle og {tal(town('jyllinge','Svogerslev'))} i Svogerslev.", ["dst_by3"]),
             ("Gælder boligtallene på siden kun Jyllinge?", lambda: f"Nej. Danmarks Statistik opgør boliger for hele Roskilde Kommune, som har {tal(STOCK['jyllinge']['tot'])} beboede parcel- og rækkehuse, heraf {tal(STOCK['jyllinge']['parcel'])} parcelhuse. Indbyggertallet og solindstrålingen er derimod for Jyllinge.", ["dst_bol101", "dst_by3"])],
 "lystrup": [("Hvor mange bor i Lystrup?", lambda: f"Lystrup har {tal(TOWNS['lystrup'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). Tæt på ligger bl.a. Elev med {tal(town('lystrup','Elev'))} og Hjortshøj med {tal(town('lystrup','Hjortshøj'))} indbyggere.", ["dst_by3"]),
             ("Hvor mange rækkehuse er der i Aarhus Kommune?", lambda: f"Danmarks Statistik tæller {tal(STOCK['lystrup']['raekke'])} beboede række-, kæde- og dobbelthuse og {tal(STOCK['lystrup']['parcel'])} parcelhuse i Aarhus Kommune i 2026. Tallene gælder hele kommunen, ikke kun Lystrup.", ["dst_bol101"])],
})
VP_HEAT.update({
 "jyllinge": ("Fjernvarme, gas og varmepumper i Roskilde Kommune",
  lambda: f"Af de {tal(hs('jyllinge'))} beboede parcel- og rækkehuse i Roskilde Kommune har {tal(HEAT['jyllinge']['FJ'])} ({hp('jyllinge','FJ',1)}) <strong>fjernvarme</strong>, {tal(HEAT['jyllinge']['CN'])} ({hp('jyllinge','CN',1)}) fyrer med <strong>naturgas</strong>, og {tal(HEAT['jyllinge']['VP'])} ({hp('jyllinge','VP',1)}) har varmepumpe. {tal(HEAT['jyllinge']['ELV'])} har elvarme og {tal(HEAT['jyllinge']['CO'])} oliefyr. Det er kommunetal for hele Roskilde Kommune, ikke tal for Jyllinge, hvor fjernvarmeprojektet bortfaldt i august 2026."),
 "lystrup": ("Fjernvarme i 93 % af husene i Aarhus Kommune",
  lambda: f"{tal(HEAT['lystrup']['FJ'])} af de {tal(hs('lystrup'))} beboede parcel- og rækkehuse i Aarhus Kommune ({hp('lystrup','FJ',1)}) har <strong>fjernvarme</strong>. Kun {tal(HEAT['lystrup']['VP'])} ({hp('lystrup','VP',1)}) har varmepumpe, {tal(HEAT['lystrup']['CO'])} oliefyr og {tal(HEAT['lystrup']['ELV'])} elvarme, og {tal(HEAT['lystrup']['CN'])} hus er registreret med naturgas. Danmarks Statistik opgør ikke Lystrup for sig, så tallene er kommunetal for Aarhus Kommune."),
})
VP_HEAT_SRC_NEW.update({"jyllinge": ["jyl_afg", "dst_bol102"], "lystrup": ["lys_hist", "dst_bol102"]})
VP_TOWNS.update({
 "jyllinge": [("Jyllinge", "Fjernvarmeprojektet bortfaldt 5. august 2026; området er igen udlagt til naturgas", ["jyl_afg"]),
              ("Roskilde", "Fors Varme Roskilde; fjernvarme under udrulning i Himmelev og Veddelev", ["jyl_varme"]),
              ("Viby", "Fjernvarmeprojektet bortfaldt; ikke længere udlagt til planlagt fjernvarme", ["jyl_varme"]),
              ("Svogerslev", "Svogerslev Fjernvarmecentral; selvstændigt værk", ["jyl_varme"]),
              ("Gadstrup", "Fjernvarmeprojektet for Gadstrup-Snoldelev bortfaldt", ["jyl_varme"])],
 "lystrup": [("Lystrup", "Lystrup Fjernvarme; tilsluttet ledningsnettet fra Studstrupværket i 1984", ["lys_hist"]),
             ("Elev", "Indlemmet i Lystrup Fjernvarmes forsyningsområde; fjernvarme fra 1991", ["lys_hist"]),
             ("Aarhus", "Kredsløb Fjernvarme", ["lys_fv"]),
             ("Løgten", "Løgten-Skødstrup Fjernvarmeværk", ["ft_aug26"])],
})
VP_TOWNS_NOTE.update({
 "jyllinge": "Jyllinge, Viby-Dåstrup, Gadstrup-Snoldelev og Store Valby-Ågerup er ikke længere udlagt til planlagt fjernvarme, efter at Roskilde Kommune har afgjort, at projektgodkendelserne er bortfaldet. Bor du i Jyllinge, skal du derfor selv vælge en varmeløsning, og kommunen peger på varmepumpen som den oplagte løsning for de fleste. Opvarmningstallene er kommunetal for Roskilde Kommune.",
 "lystrup": "Lystrup Fjernvarme forsyner Lystrup og Elev, mens Kredsløb og andre lokale værker forsyner resten af Aarhus Kommune. Se på din varmeregning, hvilket selskab du er kunde hos. Opvarmningstallene er kommunetal for Aarhus Kommune.",
})
VP_XFAQ.update({
 "jyllinge": [("Hvor mange huse i Roskilde Kommune fyrer med naturgas?", lambda: f"{tal(HEAT['jyllinge']['CN'])} af {tal(hs('jyllinge'))} beboede parcel- og rækkehuse ({hp('jyllinge','CN',1)}) fyrer med naturgas ifølge Danmarks Statistik, 2026. Tallet gælder hele kommunen, ikke kun Jyllinge.", ["dst_bol102"])],
 "lystrup": [("Hvor mange huse i Aarhus Kommune har ikke fjernvarme?", lambda: f"{tal(hs('lystrup') - HEAT['lystrup']['FJ'])} af {tal(hs('lystrup'))} beboede parcel- og rækkehuse ({pct(hs('lystrup') - HEAT['lystrup']['FJ'], hs('lystrup'), 1)}) har ikke fjernvarme ifølge Danmarks Statistik, 2026. Tallet gælder hele Aarhus Kommune og ikke kun Lystrup.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "jyllinge": [("<strong>Ingen fjernvarme i Jyllinge:</strong> projektforslaget for fjernvarmeforsyning af Jyllinge blev godkendt 8. november 2023, og området var tidligere udlagt til naturgas. Da den forudsatte tilslutning på 70 % ikke kunne opnås, konstaterede kommunen 5. august 2026, at godkendelsen var bortfaldet.", ["jyl_afg"]),
              ("<strong>Hvad kommunen anbefaler:</strong> Roskilde Kommune skriver, at du selv skal vælge en varmeløsning, hvis der ikke etableres fjernvarme i dit område, og at en varmepumpe for de fleste vil være den oplagte løsning. I tæt bebyggelse kan det være relevant at undersøge fælles varmeløsninger med naboerne.", ["jyl_varme"])],
 "lystrup": [("<strong>Andelsselskabet:</strong> Lystrup Fjernvarme blev stiftet 22. november 1961 for at forsyne ca. 300 huse. I 1984 blev værket tilsluttet det overordnede ledningsnet fra Studstrupværket og forpligtede sig til at udbygge nettet, så det dækkede 90 % af Lystrups forsyningsområde inden 1990.", ["lys_hist"]),
             ("<strong>Elev:</strong> det blev besluttet allerede i 1979, at Elev skulle indlemmes i Lystrup Fjernvarmes forsyningsområde, men først i 1991 blev Elev forsynet med fjernvarme.", ["lys_hist"])],
})
FV_SHARE.update({
 "jyllinge": lambda: f"I Roskilde Kommune har {hp('jyllinge','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('jyllinge','CN',1)} bruger naturgas og {hp('jyllinge','VP',1)} har varmepumpe. Tallene er kommunetal og omfatter også Roskilde by med fjernvarme.",
 "lystrup": lambda: f"I Aarhus Kommune har {hp('lystrup','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('lystrup','VP',1)} har varmepumpe og {hp('lystrup','CO',1)} oliefyr.",
})
FV_SOURCES_H.update({"jyllinge": "Det bortfaldne fjernvarmeprojekt i Jyllinge", "lystrup": "Lystrup Fjernvarme siden 1961"})
_reg_age_old42 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "jyllinge":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Roskilde Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79. Tallet er kommunetal. Roskilde Kommune beder dig gennemgå lokalplaner, tinglyste deklarationer og regler om fredning eller bevaring, før du sætter solceller op.", ["jyl_byg"])
    if c == "lystrup":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Aarhus Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['2000+'])} ({pct(B['2000+'], t)}) i 2000 eller senere. Tallene er kommunetal. Aarhus Kommune beder dig undersøge lokalplan, byplanvedtægt og tinglyste servitutter, før du investerer i solceller.", ["lys_sol"])
    return _reg_age_old42(c, kommune)

# ---------- daglig by-rutine 13. dec. 2026: Struer (Struer Kommune) og Støvring (Rebild Kommune) ----------
SOL_ORDER.update({
 "struer": ["tage", "produktion", "boliger", "lokalt", "faq", "guides"],
 "stoevring": ["produktion", "boliger", "tage", "lokalt", "guides", "faq"],
})
VP_ORDER.update({
 "struer": ["opvarmning", "lokalt", "lokale-byer", "pris", "guides", "faq"],
 "stoevring": ["lokale-byer", "opvarmning", "lokalt", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "struer": ["priser", "status", "varmekilder", "andel", "billigst", "faq"],
 "stoevring": ["status", "priser", "varmekilder", "andel", "billigst", "faq"],
})
SOL_PROD.update({
 "struer": ("Sol ved Limfjorden: hvad giver et anlæg i Struer?",
  lambda: f"PVGIS 5.3 beregner ca. {tal(PV['struer']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning ved Struers koordinater, så et anlæg på 6 kWp giver ca. {tal(PV['struer']['syd']*6)} kWh. Mod øst er tallet ca. {tal(PV['struer']['oest'])} kWh pr. kWp og mod vest ca. {tal(PV['struer']['vest'])}. Den bedste hældning er {tal(PV['struer']['opt_angle'])}° med ca. {tal(PV['struer']['opt'])} kWh pr. kWp. Mest giver {_MN[max(range(12), key=lambda i: PV['struer']['months'][i])]} med ca. {tal(max(PV['struer']['months']))} kWh pr. kWp, mindst {_MN[min(range(12), key=lambda i: PV['struer']['months'][i])]} med ca. {tal(min(PV['struer']['months']))}."),
 "stoevring": ("Støvring i Himmerland: solindstråling og produktion",
  lambda: f"For Støvrings koordinater giver PVGIS 5.3 ca. {tal(PV['stoevring']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, og 6 kWp lander dermed på ca. {tal(PV['stoevring']['syd']*6)} kWh. Øst- og vestvendte tage giver ca. {tal(PV['stoevring']['oest'])} og {tal(PV['stoevring']['vest'])} kWh pr. kWp. Fra maj til juli kommer ca. {tal(sum(PV['stoevring']['months'][4:7]))} kWh pr. kWp, mens november til januar kun giver ca. {tal(PV['stoevring']['months'][10]+PV['stoevring']['months'][11]+PV['stoevring']['months'][0])}. Bedst er {tal(PV['stoevring']['opt_angle'])}° hældning med ca. {tal(PV['stoevring']['opt'])} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"struer": ["pv_struer", "pvo_struer", "pvv_struer"], "stoevring": ["pv_stoevring", "pvo_stoevring", "pvv_stoevring"]})
SOL_ROOF.update({
 "struer": ("Fibercement er det mest almindelige tag i Struer Kommune",
  lambda: f"Struer Kommune har {tal(ROOF['struer']['tot'])} parcel- og rækkehusbygninger i Danmarks Statistiks opgørelse af tagmaterialer. {rp('struer','06')} har <strong>fibercement inkl. asbest</strong>, {rp('struer','10')} <strong>tegl</strong> og {rp('struer','08')} <strong>cementsten</strong>, mens {rp('struer','04')} har tagpap med hældning og {rp('struer','02')} fladt tag. På landsplan er {rp('dk','06')} af tagene fibercement inkl. asbest. Fibercement fra før 1990 kan indeholde asbest, så få taget vurderet, før der bores i det.",
  ["dst_bygb50", "bolius_asb"]),
 "stoevring": ("Over fire ud af ti tage i Rebild Kommune er fibercement",
  lambda: f"Blandt de {tal(ROOF['stoevring']['tot'])} parcel- og rækkehusbygninger i Rebild Kommune er <strong>fibercement inkl. asbest</strong> det mest udbredte tagmateriale med {rp('stoevring','06')}. Derefter kommer <strong>cementsten</strong> med {rp('stoevring','08')}, mens <strong>tegl</strong> kun udgør {rp('stoevring','10')} mod {rp('dk','10')} på landsplan. Tagpap med hældning udgør {rp('stoevring','04')} og flade tage {rp('stoevring','02')}. Indeholder taget fibercement fra før 1990, kan der være asbest i det.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "struer": lambda: f"Struer har {tal(TOWNS['struer'][0][1])} indbyggere ifølge Danmarks Statistik og er den største by i Struer Kommune, foran Bremdal med {tal(town('struer','Bremdal'))} og Hjerm med {tal(town('struer','Hjerm'))}. Kommunen har {tal(STOCK['struer']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['struer']['parcel'], STOCK['struer']['tot'])} er parcelhuse og {pct(STOCK['struer']['raekke'], STOCK['struer']['tot'])} række-, kæde- og dobbelthuse. {pct(STOCK['struer']['B']['1960-1979'], STOCK['struer']['tot'])} er opført i 1960-79 og {pct(STOCK['struer']['B']['før 1960'], STOCK['struer']['tot'])} før 1960, og {pct(STOCK['struer']['ejer'], STOCK['struer']['tot'])} er ejerboliger. Boligtallene er kommunetal for Struer Kommune.",
 "stoevring": lambda: f"Med {tal(TOWNS['stoevring'][0][1])} indbyggere er Støvring den største by i Rebild Kommune, mens Skørping har {tal(town('stoevring','Skørping'))} og Terndrup {tal(town('stoevring','Terndrup'))}. Rebild Kommune har {tal(STOCK['stoevring']['tot'])} beboede parcel- og rækkehuse: {tal(STOCK['stoevring']['parcel'])} parcelhuse ({pct(STOCK['stoevring']['parcel'], STOCK['stoevring']['tot'])}) og {tal(STOCK['stoevring']['raekke'])} række-, kæde- og dobbelthuse ({pct(STOCK['stoevring']['raekke'], STOCK['stoevring']['tot'])}). {pct(STOCK['stoevring']['B']['2000+'], STOCK['stoevring']['tot'])} af husene er opført i 2000 eller senere, og {pct(STOCK['stoevring']['ejer'], STOCK['stoevring']['tot'])} er ejerboliger. Boligtallene er kommunetal for Rebild Kommune.",
})
SOL_HOMES_SRC_NEW.update({"struer": ["dst_by3", "dst_bol101"], "stoevring": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"struer": "Struer er den største by i kommunen: boligerne i Struer Kommune", "stoevring": "Støvring er Rebilds største by: boligerne i Rebild Kommune"})
SOL_XFAQ.update({
 "struer": [("Hvor mange bor i Struer?", lambda: f"Struer har {tal(TOWNS['struer'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Struer Kommune bor der desuden bl.a. {tal(town('struer','Bremdal'))} i Bremdal og {tal(town('struer','Hvidbjerg'))} i Hvidbjerg.", ["dst_by3"]),
            ("Hvor mange af husene i Struer Kommune er parcelhuse?", lambda: f"Danmarks Statistik tæller {tal(STOCK['struer']['parcel'])} beboede parcelhuse og {tal(STOCK['struer']['raekke'])} række-, kæde- og dobbelthuse i Struer Kommune i 2026, i alt {tal(STOCK['struer']['tot'])}.", ["dst_bol101"])],
 "stoevring": [("Hvor mange bor i Støvring?", lambda: f"Støvring har {tal(TOWNS['stoevring'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Rebild Kommune bor der desuden bl.a. {tal(town('stoevring','Skørping'))} i Skørping og {tal(town('stoevring','Suldrup'))} i Suldrup.", ["dst_by3"]),
             ("Hvor mange huse i Rebild Kommune er bygget efter 2000?", lambda: f"{tal(STOCK['stoevring']['B']['2000+'])} af de {tal(STOCK['stoevring']['tot'])} beboede parcel- og rækkehuse i Rebild Kommune ({pct(STOCK['stoevring']['B']['2000+'], STOCK['stoevring']['tot'])}) er opført i 2000 eller senere ifølge Danmarks Statistik, 2026.", ["dst_bol101"])],
})
VP_HEAT.update({
 "struer": ("Fjernvarme i mere end to ud af tre huse i Struer Kommune",
  lambda: f"{tal(HEAT['struer']['FJ'])} af de {tal(hs('struer'))} beboede parcel- og rækkehuse i Struer Kommune ({hp('struer','FJ',1)}) har <strong>fjernvarme</strong>, mod {hp('dk','FJ',1)} på landsplan. {tal(HEAT['struer']['VP'])} ({hp('struer','VP',1)}) har varmepumpe, {tal(HEAT['struer']['CO'])} ({hp('struer','CO',1)}) oliefyr og {tal(HEAT['struer']['CA'])} ({hp('struer','CA',1)}) centralvarme fra anden kilde, mens {tal(HEAT['struer']['CN'])} ({hp('struer','CN',1)}) fyrer med naturgas og {tal(HEAT['struer']['ELV'])} har elvarme. Det er kommunetal for Struer Kommune."),
 "stoevring": ("Fjernvarme, varmepumper og anden centralvarme i Rebild Kommune",
  lambda: f"Af de {tal(hs('stoevring'))} beboede parcel- og rækkehuse i Rebild Kommune har {tal(HEAT['stoevring']['FJ'])} ({hp('stoevring','FJ',1)}) <strong>fjernvarme</strong>, {tal(HEAT['stoevring']['VP'])} ({hp('stoevring','VP',1)}) varmepumpe og {tal(HEAT['stoevring']['CA'])} ({hp('stoevring','CA',1)}) centralvarme fra anden kilde. {tal(HEAT['stoevring']['CO'])} har oliefyr, {tal(HEAT['stoevring']['CN'])} fyrer med naturgas, og {tal(HEAT['stoevring']['ELV'])} har elvarme. Det er kommunetal: Danmarks Statistik opgør ikke Støvring by for sig."),
})
VP_HEAT_SRC_NEW.update({"struer": ["str_fv", "dst_bol102"], "stoevring": ["stv_klima", "dst_bol102"]})
VP_TOWNS.update({
 "struer": [("Struer", "Struer Energi Fjernvarme; udlagt til fjernvarme i Varmeplan 2024", ["str_fv", "str_vp24"]),
            ("Bremdal", "Forsynes af Struer Energi; fjernvarmenettet blev dronetermograferet i oktober 2026", ["str_fv"]),
            ("Hjerm", "Forsynes af Struer Energi", ["str_fv"]),
            ("Humlum", "Forsynes af Struer Energi", ["str_fv"]),
            ("Hvidbjerg", "Hvidbjerg Fjernvarme, som producerer varmen på halm", ["str_vp24"]),
            ("Asp", "Fastholdt som potentielt fjernvarmeområde i Varmeplan 2024", ["str_vp24"])],
 "stoevring": [("Støvring", "Støvring Kraftvarmeværk; tre store varmepumper ifølge Klima Rebild", ["stv_net"]),
             ("Skørping", "Eget værk i Forsyningstilsynets statistik: Skørping Varmeværk", ["ft_aug26"]),
             ("Terndrup", "Eget værk i Forsyningstilsynets statistik: Terndrup Fjernvarme", ["ft_aug26"]),
             ("Øster Hornum", "Eget værk i Forsyningstilsynets statistik: Øster Hornum Varmeværk", ["ft_aug26"])],
})
VP_TOWNS_NOTE.update({
 "struer": "Bor du i Struer, Bremdal, Hjerm, Vejrum eller Humlum, så spørg Struer Energi, om din adresse kan komme på nettet. I Asp fastholder Varmeplan 2024 status som potentielt fjernvarmeområde, og kommunen anbefaler at lease en varmepumpe i områder, hvor der på sigt kommer fjernvarme. Opvarmningstallene er kommunetal for Struer Kommune.",
 "stoevring": "Bor du i Støvring, så spørg Støvring Kraftvarmeværk, om din adresse kan tilsluttes. Bor du i en af de andre byer, så spørg det lokale værk, og tjek din lokalplan, før du vælger varmepumpe. Opvarmningstallene er kommunetal for Rebild Kommune.",
})
VP_XFAQ.update({
 "struer": [("Hvor mange huse i Struer Kommune har varmepumpe?", lambda: f"{tal(HEAT['struer']['VP'])} af {tal(hs('struer'))} beboede parcel- og rækkehuse ({hp('struer','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['struer']['FJ'])} ({hp('struer','FJ',1)}) har fjernvarme.", ["dst_bol102"])],
 "stoevring": [("Hvor mange huse i Rebild Kommune har varmepumpe?", lambda: f"{tal(HEAT['stoevring']['VP'])} af {tal(hs('stoevring'))} beboede parcel- og rækkehuse ({hp('stoevring','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026, mens {tal(HEAT['stoevring']['FJ'])} ({hp('stoevring','FJ',1)}) har fjernvarme. Tallene gælder hele kommunen.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "struer": [("<strong>Varmekilderne:</strong> fjernvarmedeklarationen for 2025 fordeler Struer Energi Fjernvarmes varme på 58,9 % affald, 12,7 % træflis, 11,8 % naturgas, 7,9 % halm, 4,4 % elektricitet, 3,7 % biogas og 0,6 % biobrændsler. Andelen af vedvarende energi var 67 %.", ["str_dek"]),
            ("<strong>Varmeplanens værker:</strong> Varmeplan 2024 nævner, at varmen fra Struer Energi primært kommer fra MEC – BioHeat&Power, som producerer varme fra lokale energikilder som affald, halm og flis, suppleret med gaskedel og -motor samt oliekedler. Hvidbjerg Fjernvarme producerer på halm, og Søndbjerg Fjernvarme er baseret på flis med olie som spids- og reservelast.", ["str_vp24"])],
 "stoevring": [("<strong>El og varmepumper:</strong> Støvring Kraftvarmeværks fjernvarmedeklaration 2025, baseret på data fra 2024, angiver 38,8 % elektricitet, 31,3 % brændselsfrit, 18,5 % naturgas og 11,4 % biogas, og 74,48 % vedvarende energi. Klima Rebild skriver, at Støvring har tre store varmepumper.", ["stv_dek", "stv_net"]),
             ("<strong>Andre værker i kommunen:</strong> Klima Rebild nævner, at Bælum har et solvarmeanlæg, og at Øster Hurup, Terndrup og Blenstrup har halmbaseret varme, og at varmeværkerne har et ledningsnet med større eller mindre varmetab som en af de største udgifter.", ["stv_net"])],
})
FV_SHARE.update({
 "struer": lambda: f"I Struer Kommune har {hp('struer','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('struer','VP',1)} har varmepumpe og {hp('struer','CO',1)} oliefyr.",
 "stoevring": lambda: f"I Rebild Kommune har {hp('stoevring','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('stoevring','VP',1)} har varmepumpe og {hp('stoevring','CA',1)} centralvarme fra anden kilde.",
})
FV_SOURCES_H.update({"struer": "Affald, flis og halm i Struers fjernvarme", "stoevring": "El og varmepumper i Støvrings fjernvarme"})
_reg_age_old43 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "struer":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Struer Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) før 1960. Struer Kommune skriver, at der kan gælde særlige regler for fredede og bevaringsværdige bygninger.", ["str_sol"])
    if c == "stoevring":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Rebild Kommune ({pct(B['før 1960'], t)}) er opført før 1960, og {tal(B['2000+'])} ({pct(B['2000+'], t)}) i 2000 eller senere. Rebild Kommune anbefaler, at du inden byggeriet er opmærksom på lokalplaner, fredninger og tinglysninger.", ["stv_byg"])
    return _reg_age_old43(c, kommune)


# ---------- daglig by-rutine 14. dec. 2026: Humlebæk (Fredensborg Kommune, kommunekode 210 delt med Fredensborg) og Grindsted (Billund Kommune) ----------
SOL_ORDER.update({
 "humlebaek": ["tage", "produktion", "boliger", "lokalt", "faq", "guides"],
 "grindsted": ["produktion", "boliger", "lokalt", "tage", "guides", "faq"],
})
VP_ORDER.update({
 "humlebaek": ["lokale-byer", "lokalt", "opvarmning", "pris", "guides", "faq"],
 "grindsted": ["opvarmning", "lokalt", "pris", "lokale-byer", "faq", "guides"],
})
FV_ORDER.update({
 "humlebaek": ["status", "priser", "varmekilder", "andel", "billigst", "faq"],
 "grindsted": ["varmekilder", "status", "priser", "andel", "billigst", "faq"],
})
SOL_PROD.update({
 "humlebaek": ("Sol ved Øresund: PVGIS-tal for Humlebæk",
  lambda: f"For Humlebæks koordinater beregner PVGIS 5.3 ca. {tal(PV['humlebaek']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, så et anlæg på 6 kWp giver ca. {tal(PV['humlebaek']['syd']*6)} kWh. Vender taget mod øst, er tallet ca. {tal(PV['humlebaek']['oest'])} kWh pr. kWp, og mod vest ca. {tal(PV['humlebaek']['vest'])}. Den bedste hældning er {tal(PV['humlebaek']['opt_angle'])}° med ca. {tal(PV['humlebaek']['opt'])} kWh pr. kWp. Fredensborg Kommune skriver, at den mest optimale placering er mod syd med 45° hældning, men at øst- og vestvendte tage også kan være gode. Soltallene er beregnet for selve Humlebæk."),
 "grindsted": ("Sol i det vestlige Jylland: hvad yder solceller i Grindsted?",
  lambda: f"PVGIS 5.3 giver ca. {tal(PV['grindsted']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning ved Grindsteds koordinater, og 6 kWp giver dermed ca. {tal(PV['grindsted']['syd']*6)} kWh. Østvendte tage giver ca. {tal(PV['grindsted']['oest'])} kWh pr. kWp og vestvendte ca. {tal(PV['grindsted']['vest'])}. Med {tal(PV['grindsted']['opt_angle'])}° hældning når produktionen ca. {tal(PV['grindsted']['opt'])} kWh pr. kWp. Mest giver {_MN[max(range(12), key=lambda i: PV['grindsted']['months'][i])]} med ca. {tal(max(PV['grindsted']['months']))} kWh pr. kWp, mindst {_MN[min(range(12), key=lambda i: PV['grindsted']['months'][i])]} med ca. {tal(min(PV['grindsted']['months']))}."),
})
SOL_PROD_SRC_NEW.update({"humlebaek": ["pv_humlebaek", "pvo_humlebaek", "pvv_humlebaek", "hum_sol"], "grindsted": ["pv_grindsted", "pvo_grindsted", "pvv_grindsted"]})
SOL_ROOF.update({
 "humlebaek": ("Tegl på godt hvert tredje tag i Fredensborg Kommune",
  lambda: f"Danmarks Statistik opgør tagmaterialet på {tal(ROOF['humlebaek']['tot'])} parcel- og rækkehusbygninger i Fredensborg Kommune. <strong>Tegl</strong> er det mest udbredte med {rp('humlebaek','10')}, fulgt af <strong>fibercement inkl. asbest</strong> med {rp('humlebaek','06')} og <strong>cementsten</strong> med {rp('humlebaek','08')}. Tagpap med hældning udgør {rp('humlebaek','04')} og flade tage {rp('humlebaek','02')}. Opgørelsen dækker hele kommunen og er den samme som på Fredensborg-siden, så den siger ikke, hvor mange tage i Humlebæk der har tegl. Er taget af fibercement fra før 1990, kan det indeholde asbest.",
  ["dst_bygb50", "bolius_asb"]),
 "grindsted": ("Cementsten og fibercement dominerer tagene i Billund Kommune",
  lambda: f"Blandt de {tal(ROOF['grindsted']['tot'])} parcel- og rækkehusbygninger i Billund Kommune har {rp('grindsted','08')} <strong>cementsten</strong> og {rp('grindsted','06')} <strong>fibercement inkl. asbest</strong>. <strong>Tegl</strong> udgør kun {rp('grindsted','10')}, mod {rp('dk','10')} på landsplan. Tagpap med hældning står for {rp('grindsted','04')} og flade tage for {rp('grindsted','02')}. Tallene gælder hele Billund Kommune, ikke Grindsted alene. Fibercement fra før 1990 kan indeholde asbest, så få taget vurderet, før der monteres solceller.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "humlebaek": lambda: f"Humlebæk har {tal(TOWNS['humlebaek'][0][1])} indbyggere ifølge Danmarks Statistik og er dermed større end både Fredensborg med {tal(town('humlebaek','Fredensborg'))} og Nivå med {tal(town('humlebaek','Nivå'))}. Fredensborg Kommune har {tal(STOCK['humlebaek']['tot'])} beboede parcel- og rækkehuse, og med {pct(STOCK['humlebaek']['raekke'], STOCK['humlebaek']['tot'])} er over halvdelen række-, kæde- og dobbelthuse. {pct(STOCK['humlebaek']['B']['1960-1979'], STOCK['humlebaek']['tot'])} af husene er opført i 1960-79, og {pct(STOCK['humlebaek']['ejer'], STOCK['humlebaek']['tot'])} er ejerboliger. Boligtallene er kommunetal for Fredensborg Kommune, mens indbyggertallet er Humlebæks eget.",
 "grindsted": lambda: f"Grindsted har {tal(TOWNS['grindsted'][0][1])} indbyggere ifølge Danmarks Statistik og er den største by i Billund Kommune foran Billund med {tal(town('grindsted','Billund'))}. Kommunen har {tal(STOCK['grindsted']['tot'])} beboede parcel- og rækkehuse: {tal(STOCK['grindsted']['parcel'])} parcelhuse ({pct(STOCK['grindsted']['parcel'], STOCK['grindsted']['tot'])}) og {tal(STOCK['grindsted']['raekke'])} række-, kæde- og dobbelthuse ({pct(STOCK['grindsted']['raekke'], STOCK['grindsted']['tot'])}). {pct(STOCK['grindsted']['B']['1960-1979'], STOCK['grindsted']['tot'])} er opført i 1960-79 og {pct(STOCK['grindsted']['B']['før 1960'], STOCK['grindsted']['tot'])} før 1960, og {pct(STOCK['grindsted']['ejer'], STOCK['grindsted']['tot'])} er ejerboliger.",
})
SOL_HOMES_SRC_NEW.update({"humlebaek": ["dst_by3", "dst_bol101"], "grindsted": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"humlebaek": "Humlebæk, Fredensborg og Nivå", "grindsted": "Grindsted er den største by i Billund Kommune"})
SOL_XFAQ.update({
 "humlebaek": [("Hvor mange bor i Humlebæk?", lambda: f"Humlebæk har {tal(TOWNS['humlebaek'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Fredensborg Kommune bor der desuden bl.a. {tal(town('humlebaek','Fredensborg'))} i Fredensborg og {tal(town('humlebaek','Nivå'))} i Nivå.", ["dst_by3"]),
             ("Gælder bolig- og tagtallene på siden kun Humlebæk?", lambda: f"Nej. Danmarks Statistik opgør boliger og tage for hele Fredensborg Kommune, som har {tal(STOCK['humlebaek']['tot'])} beboede parcel- og rækkehuse, heraf {tal(STOCK['humlebaek']['raekke'])} række-, kæde- og dobbelthuse. Indbyggertallet og solindstrålingen er derimod for Humlebæk.", ["dst_bol101", "dst_by3"])],
 "grindsted": [("Hvor mange bor i Grindsted?", lambda: f"Grindsted har {tal(TOWNS['grindsted'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Billund Kommune ligger desuden bl.a. Sønder Omme med {tal(town('grindsted','Sønder Omme'))} og Vorbasse med {tal(town('grindsted','Vorbasse'))} indbyggere.", ["dst_by3"]),
             ("Hvilke tage er mest almindelige i Billund Kommune?", lambda: f"Cementsten med {rp('grindsted','08')} og fibercement inkl. asbest med {rp('grindsted','06')} af de {tal(ROOF['grindsted']['tot'])} parcel- og rækkehusbygninger. Tegl udgør {rp('grindsted','10')}. Tallene gælder hele kommunen.", ["dst_bygb50"])],
})
VP_HEAT.update({
 "humlebaek": ("Gas og fjernvarme næsten lige store i Fredensborg Kommune",
  lambda: f"Af de {tal(hs('humlebaek'))} beboede parcel- og rækkehuse i Fredensborg Kommune fyrer {tal(HEAT['humlebaek']['CN'])} ({hp('humlebaek','CN',1)}) med <strong>naturgas</strong>, mens {tal(HEAT['humlebaek']['FJ'])} ({hp('humlebaek','FJ',1)}) har <strong>fjernvarme</strong>. {tal(HEAT['humlebaek']['VP'])} ({hp('humlebaek','VP',1)}) har varmepumpe, {tal(HEAT['humlebaek']['ELV'])} elvarme og {tal(HEAT['humlebaek']['CO'])} oliefyr. Det er kommunetal for hele Fredensborg Kommune og ikke tal for Humlebæk alene."),
 "grindsted": ("Fjernvarme i syv ud af ti huse i Billund Kommune",
  lambda: f"{tal(HEAT['grindsted']['FJ'])} af de {tal(hs('grindsted'))} beboede parcel- og rækkehuse i Billund Kommune ({hp('grindsted','FJ',1)}) har <strong>fjernvarme</strong>. {tal(HEAT['grindsted']['VP'])} ({hp('grindsted','VP',1)}) har varmepumpe, {tal(HEAT['grindsted']['CA'])} centralvarme fra anden kilde, {tal(HEAT['grindsted']['CN'])} naturgas og {tal(HEAT['grindsted']['CO'])} oliefyr. Tallene er kommunetal for Billund Kommune."),
})
VP_HEAT_SRC_NEW.update({"humlebaek": ["dst_bol102"], "grindsted": ["dst_bol102"]})
VP_TOWNS.update({
 "humlebaek": [("Humlebæk", "Norfors; fem nye fjernvarmeområder godkendt i 2024 venter på produktionskapacitet", ["hum_proj", "hum_tjek"]),
              ("Kokkedal", "Norfors; godkendte områder afventer nye varmeanlæg", ["hum_monrad", "hum_tjek"]),
              ("Nivå", "Norfors; lavtemperaturfjernvarme i Nivå Bymidte", ["hum_tjek"]),
              ("Fredensborg", "Fjernvarmeprojekterne i Fredensborg By og Fredensborg Øst annulleret i oktober 2026", ["fre_es"])],
 "grindsted": [("Grindsted", "GEV Varme A/S; fjernvarme og enkelte gasområder", ["gri_gev", "gri_vp22"]),
              ("Billund", "Billund Varmeværk", ["ft_aug26"]),
              ("Vorbasse", "GEV; byen konverteres fra olie og naturgas til fjernvarme", ["gri_gev"]),
              ("Sønder Omme", "Sdr. Omme Varmeværk", ["ft_aug26"]),
              ("Hejnsvig", "Hejnsvig Varmeværk", ["ft_aug26"])],
})
VP_TOWNS_NOTE.update({
 "humlebaek": "Norfors varetager fjernvarmeforsyningen i Fredensborg Kommune. I juni 2026 var Nivå Bymidte det eneste sted, hvor fjernvarmen blev udvidet, mens projekterne i Humlebæk og Kokkedal afventede produktionskapacitet. Opvarmningstallene er kommunetal for Fredensborg Kommune.",
 "grindsted": "GEV Varme forsyner Grindsted, Stenderup-Krogager og Vorbasse, mens Billund, Sønder Omme og Hejnsvig har egne værker. Se på din varmeregning, hvilket selskab du er kunde hos.",
})
VP_XFAQ.update({
 "humlebaek": [("Hvor mange huse i Fredensborg Kommune fyrer med naturgas?", lambda: f"{tal(HEAT['humlebaek']['CN'])} af {tal(hs('humlebaek'))} beboede parcel- og rækkehuse ({hp('humlebaek','CN',1)}) fyrer med naturgas ifølge Danmarks Statistik, 2026. Tallet gælder hele kommunen, ikke kun Humlebæk.", ["dst_bol102"])],
 "grindsted": [("Hvor mange huse i Billund Kommune har varmepumpe?", lambda: f"{tal(HEAT['grindsted']['VP'])} af {tal(hs('grindsted'))} beboede parcel- og rækkehuse ({hp('grindsted','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026. Tallet gælder hele Billund Kommune.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "humlebaek": [("<strong>Projektet i Humlebæk:</strong> Norfors' projektforslag omfatter fem nye områder i Humlebæk, der skal konverteres fra naturgas til fjernvarme. De første 15.000 MWh om året antages leveret via transmissionsledningen fra Helsingør Kraftvarmeværk, hvor varmen produceres af 97 % flis og 3 % naturgas, og resten forventes produceret af en ny varmepumpe.", ["hum_proj"]),
              ("<strong>Kapaciteten mangler:</strong> Norfors oplyste i juni 2026 til TjekFredensborg, at planerne for produktionskapacitet uden for Usserødværket ikke er gennemført, og at lov 745 og stigende priser på rør, anlæg og arbejdskraft siden har ændret vilkårene.", ["hum_tjek"])],
 "grindsted": [("<strong>Overskudsvarme fra IFF:</strong> Varmeplan 2022 beskriver, at varmen i Grindsted bestod af ca. 74 % overskudsvarme, 12 % fra fliskedel og 10 % fra elpatron, mens resten blev produceret på naturgaskedler. IFF har egen fliskedel og er langt den største bidrager af overskudsvarme.", ["gri_vp22"]),
              ("<strong>Fremtiden:</strong> GEV undersøger, hvordan en varmepumpe kan supplere den nuværende produktion og udnytte overskudsvarme, og arbejder med pilotprojektet CleanLab Grindsted om eventuel overskudsvarme fra elektrolyseoprensningen i Grindsted.", ["gri_gev"])],
})
FV_SHARE.update({
 "humlebaek": lambda: f"I Fredensborg Kommune har {hp('humlebaek','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('humlebaek','CN',1)} bruger naturgas og {hp('humlebaek','VP',1)} har varmepumpe. Tallene er kommunetal for hele Fredensborg Kommune.",
 "grindsted": lambda: f"I Billund Kommune har {hp('grindsted','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('grindsted','VP',1)} har varmepumpe og {hp('grindsted','CN',1)} naturgas.",
})
FV_SOURCES_H.update({"humlebaek": "Flis fra Helsingør og en planlagt varmepumpe", "grindsted": "Overskudsvarme fra IFF i Grindsteds fjernvarme"})
_reg_age_old44 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "humlebaek":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Fredensborg Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79. Tallet er kommunetal. Fredensborg Kommune beder dig undersøge lokalplan, byplanvedtægt, tinglyste deklarationer og om ejendommen er bevaringsværdig, før du går i gang med solceller.", ["hum_sol"])
    if c == "grindsted":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Billund Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) før 1960. Billund Kommune skriver, at krav i en servitut eller lokalplan kan betyde, at du skal søge tilladelse eller dispensation til solceller.", ["gri_sol"])
    return _reg_age_old44(c, kommune)



# ---------- daglig by-rutine 15. dec. 2026: Beder-Malling (Aarhus Kommune, kommunekode 751 delt med Aarhus og Lystrup, vp_page False) og Galten (Skanderborg Kommune, kommunekode 746 delt med Skanderborg) ----------
SOL_ORDER.update({
 "beder-malling": ["produktion", "boliger", "tage", "lokalt", "guides", "faq"],
 "galten": ["boliger", "tage", "produktion", "lokalt", "faq", "guides"],
})
VP_ORDER.update({
 "galten": ["lokale-byer", "opvarmning", "lokalt", "pris", "guides", "faq"],
})
FV_ORDER.update({
 "beder-malling": ["status", "priser", "andel", "lokale-byer", "opvarmning", "varmekilder", "lokalt", "billigst", "faq"],
 "galten": ["priser", "status", "varmekilder", "andel", "billigst", "faq"],
})
SOL_PROD.update({
 "beder-malling": ("Hvad kan et solcelleanlæg producere i Beder-Malling?",
  lambda: f"Solindstrålingen er beregnet i PVGIS 5.3 for et punkt mellem Beder og Malling. Et sydvendt tag med 35° hældning giver ca. {tal(PV['beder-malling']['syd'])} kWh pr. kWp om året, hvilket svarer til ca. {tal(PV['beder-malling']['syd']*6)} kWh for 6 kWp. Vender taget mod øst eller vest, falder produktionen til ca. {tal(PV['beder-malling']['oest'])} kWh pr. kWp. Fra maj til juli kommer ca. {tal(sum(PV['beder-malling']['months'][4:7]))} kWh pr. kWp, mens december kun giver ca. {tal(PV['beder-malling']['months'][11])} kWh pr. kWp. Den optimale hældning er {tal(PV['beder-malling']['opt_angle'])}° med ca. {tal(PV['beder-malling']['opt'])} kWh pr. kWp. Beregningen gælder selve Beder-Malling."),
 "galten": ("Sol mellem Aarhus og Silkeborg: PVGIS-tal for Galten",
  lambda: f"Ved Galtens koordinater beregner PVGIS 5.3 ca. {tal(PV['galten']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning, så 6 kWp giver ca. {tal(PV['galten']['syd']*6)} kWh. Øst- og vestvendte tage giver ca. {tal(PV['galten']['oest'])} kWh pr. kWp. Med {tal(PV['galten']['opt_angle'])}° hældning når produktionen ca. {tal(PV['galten']['opt'])} kWh pr. kWp. Mest giver {_MN[max(range(12), key=lambda i: PV['galten']['months'][i])]} med ca. {tal(max(PV['galten']['months']))} kWh pr. kWp, mindst {_MN[min(range(12), key=lambda i: PV['galten']['months'][i])]} med ca. {tal(min(PV['galten']['months']))}. Solindstrålingen er beregnet for selve Galten."),
})
SOL_PROD_SRC_NEW.update({"beder-malling": ["pv_beder-malling", "pvo_beder-malling", "pvv_beder-malling"], "galten": ["pv_galten", "pvo_galten", "pvv_galten"]})
SOL_ROOF.update({
 "beder-malling": ("Tagmaterialer i Aarhus Kommune – kommunetal",
  lambda: f"Hvilke tage husene i Beder og Malling har, opgør Danmarks Statistik ikke for sig. For hele Aarhus Kommune er der registreret {tal(ROOF['beder-malling']['tot'])} parcel- og rækkehusbygninger, og her er fordelingen: tegl {rp('beder-malling','10')}, fibercement inkl. asbest {rp('beder-malling','06')}, cementsten {rp('beder-malling','08')}, tagpap med hældning {rp('beder-malling','04')} og fladt tag {rp('beder-malling','02')}. På landsplan er fibercement inkl. asbest mere udbredt med {rp('dk','06')}. Tallene er kommunetal og går igen på siderne for Aarhus og Lystrup. Indeholder taget fibercement fra før 1990, kan der være asbest i det.",
  ["dst_bygb50", "bolius_asb"]),
 "galten": ("Tre tagtyper deler tagene i Skanderborg Kommune",
  lambda: f"Af de {tal(ROOF['galten']['tot'])} parcel- og rækkehusbygninger i Skanderborg Kommune har {rp('galten','06')} <strong>fibercement inkl. asbest</strong>, {rp('galten','10')} <strong>tegl</strong> og {rp('galten','08')} <strong>cementsten</strong>. Flade tage udgør {rp('galten','02')} og tagpap med hældning {rp('galten','04')}. Tallene gælder hele Skanderborg Kommune og er de samme som på Skanderborg-siden, ikke en optælling af tagene i Galten. Er taget af fibercement fra før 1990, kan det indeholde asbest.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "beder-malling": lambda: f"Beder-Malling har {tal(TOWNS['beder-malling'][0][1])} indbyggere ifølge Danmarks Statistik og er den næststørste by i Aarhus Kommune uden for Aarhus by, kun overgået af Lystrup med {tal(town('beder-malling','Lystrup'))}. I Aarhus Kommune er der {tal(STOCK['beder-malling']['tot'])} beboede parcel- og rækkehuse, heraf {tal(STOCK['beder-malling']['parcel'])} parcelhuse ({pct(STOCK['beder-malling']['parcel'], STOCK['beder-malling']['tot'])}). {pct(STOCK['beder-malling']['B']['1960-1979'], STOCK['beder-malling']['tot'])} af husene er opført i 1960-79, og {pct(STOCK['beder-malling']['ejer'], STOCK['beder-malling']['tot'])} er ejerboliger. Boligtallene er kommunetal for Aarhus Kommune, mens indbyggertallet er Beder-Mallings eget.",
 "galten": lambda: f"Galten har {tal(TOWNS['galten'][0][1])} indbyggere ifølge Danmarks Statistik og er den næststørste by i Skanderborg Kommune efter Skanderborg med {tal(town('galten','Skanderborg'))}. Skanderborg Kommune har {tal(STOCK['galten']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['galten']['parcel'], STOCK['galten']['tot'])} af dem er parcelhuse, mens {pct(STOCK['galten']['raekke'], STOCK['galten']['tot'])} er række-, kæde- og dobbelthuse. {pct(STOCK['galten']['B']['1960-1979'], STOCK['galten']['tot'])} er opført i 1960-79 og {pct(STOCK['galten']['B']['2000+'], STOCK['galten']['tot'])} i 2000 eller senere, og {pct(STOCK['galten']['ejer'], STOCK['galten']['tot'])} er ejerboliger. Boligtallene gælder hele kommunen, mens indbyggertallet er Galtens eget.",
})
SOL_HOMES_SRC_NEW.update({"beder-malling": ["dst_by3", "dst_bol101"], "galten": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"beder-malling": "Beder og Malling som ét byområde", "galten": "Galten er næststørste by i Skanderborg Kommune"})
SOL_XFAQ.update({
 "beder-malling": [("Hvor mange bor i Beder-Malling?", lambda: f"Beder-Malling har {tal(TOWNS['beder-malling'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). Danmarks Statistik opgør Beder og Malling som ét byområde; Beder og Malling står hver for sig med 0 indbyggere. I nærheden ligger bl.a. Mårslet med {tal(town('beder-malling','Mårslet'))} og Solbjerg med {tal(town('beder-malling','Solbjerg'))} indbyggere.", ["dst_by3"]),
             ("Gælder bolig- og tagtallene på siden kun Beder-Malling?", lambda: f"Nej. Danmarks Statistik opgør boliger og tage for hele Aarhus Kommune, som har {tal(STOCK['beder-malling']['tot'])} beboede parcel- og rækkehuse, heraf {tal(STOCK['beder-malling']['parcel'])} parcelhuse. Indbyggertallet og solindstrålingen er derimod for Beder-Malling.", ["dst_bol101", "dst_by3"])],
 "galten": [("Hvor mange bor i Galten?", lambda: f"Galten har {tal(TOWNS['galten'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Skanderborg Kommune ligger desuden bl.a. Hørning med {tal(town('galten','Hørning'))} og Ry med {tal(town('galten','Ry'))} indbyggere.", ["dst_by3"]),
             ("Gælder boligtallene på siden kun Galten?", lambda: f"Nej. Danmarks Statistik opgør boliger for hele Skanderborg Kommune, som har {tal(STOCK['galten']['tot'])} beboede parcel- og rækkehuse, heraf {tal(STOCK['galten']['parcel'])} parcelhuse. Indbyggertallet og solindstrålingen er derimod for Galten.", ["dst_bol101", "dst_by3"])],
})
VP_HEAT.update({
 "beder-malling": ("Fjernvarme i 93 % af husene i Aarhus Kommune",
  lambda: f"Af de {tal(hs('beder-malling'))} beboede parcel- og rækkehuse i Aarhus Kommune har {tal(HEAT['beder-malling']['FJ'])} ({hp('beder-malling','FJ',1)}) <strong>fjernvarme</strong>. {tal(HEAT['beder-malling']['VP'])} ({hp('beder-malling','VP',1)}) har varmepumpe, {tal(HEAT['beder-malling']['CO'])} oliefyr og {tal(HEAT['beder-malling']['ELV'])} elvarme. Danmarks Statistik opgør ikke Beder-Malling for sig, så tallene er kommunetal for Aarhus Kommune."),
 "galten": ("Fjernvarme i to ud af tre huse i Skanderborg Kommune",
  lambda: f"{tal(HEAT['galten']['FJ'])} af de {tal(hs('galten'))} beboede parcel- og rækkehuse i Skanderborg Kommune ({hp('galten','FJ',1)}) har <strong>fjernvarme</strong>. {tal(HEAT['galten']['VP'])} ({hp('galten','VP',1)}) har <strong>varmepumpe</strong>, {tal(HEAT['galten']['CN'])} ({hp('galten','CN',1)}) fyrer med naturgas, {tal(HEAT['galten']['CA'])} har centralvarme fra anden kilde og {tal(HEAT['galten']['CO'])} oliefyr. Det er kommunetal for hele Skanderborg Kommune og ikke tal for Galten alene."),
})
VP_HEAT_SRC_NEW.update({"beder-malling": ["dst_bol102"], "galten": ["dst_bol102"]})
VP_TOWNS.update({
 "beder-malling": [("Beder", "Kredsløb Fjernvarme", ["bm_lok"]),
             ("Malling", "Malling Varmeværk; varme fra transmissionsnettet", ["bm_lok", "bm_mal_tek"]),
             ("Aarhus", "Kredsløb Fjernvarme", ["bm_fv"]),
             ("Tranbjerg", "Tranbjerg Varmeværk", ["bm_lok"]),
             ("Lystrup", "Lystrup Fjernvarme", ["bm_lok"])],
 "galten": [("Galten", "Galten Varmeværk; Galten nord har fjernvarme, projekterne for Galten syd er stoppet", ["gal_om", "gal_varme"]),
              ("Skovby, Storring og Stjær", "Har fået fjernvarme fra Kredsløb", ["gal_varme"]),
              ("Skanderborg og Hørning", "Skanderborg-Hørning Fjernvarme", ["gal_varme"]),
              ("Ry", "Ry Varmeværk", ["gal_varme"]),
              ("Låsby og Herskind", "Fjernvarmeprojekter stoppet på grund af for få tilmeldinger", ["gal_varme"])],
})
VP_TOWNS_NOTE.update({
 "beder-malling": "Beder-Malling har to forsyninger: Malling Varmeværk i Malling og Kredsløb i Beder. Se på din varmeregning, hvilket selskab du er kunde hos. Opvarmningstallene er kommunetal for Aarhus Kommune.",
 "galten": "Galten Varmeværk forsyner Galten, mens Skanderborg-Hørning Fjernvarme, Ry Varmeværk og Kredsløb forsyner andre dele af Skanderborg Kommune. I flere landsbyer er fjernvarmeprojekter stoppet på grund af for få tilmeldinger. Opvarmningstallene er kommunetal for Skanderborg Kommune.",
})
VP_XFAQ.update({
 "beder-malling": [("Hvor mange huse i Aarhus Kommune har ikke fjernvarme?", lambda: f"{tal(hs('beder-malling') - HEAT['beder-malling']['FJ'])} af {tal(hs('beder-malling'))} beboede parcel- og rækkehuse ({pct(hs('beder-malling') - HEAT['beder-malling']['FJ'], hs('beder-malling'), 1)}) har ikke fjernvarme ifølge Danmarks Statistik, 2026. Tallet gælder hele Aarhus Kommune og ikke kun Beder-Malling.", ["dst_bol102"])],
 "galten": [("Hvor mange huse i Skanderborg Kommune har varmepumpe?", lambda: f"{tal(HEAT['galten']['VP'])} af {tal(hs('galten'))} beboede parcel- og rækkehuse ({hp('galten','VP',1)}) har varmepumpe ifølge Danmarks Statistik, 2026. Tallet gælder hele Skanderborg Kommune, ikke kun Galten.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "beder-malling": [("<strong>Malling Varmeværk:</strong> ved normal drift leveres varmen fra Studstrupværket og affaldsforbrændingen via transmissionsnettet til værkets to vekslerstationer på Dampmøllevej og Balskærvej. Værkets tre oliefyrede kedler bruges kun til spids- eller reservelast.", ["bm_mal_tek"]),
              ("<strong>Kredsløb:</strong> i 2025 blev 44 % af Kredsløbs varme produceret af træpiller, 25 % af affald inkl. biogas og 23 % af halm og flis. 5 % var baseret på el, 3 % var brændselsfrit, fx overskudsvarme og geotermi, og 1 % var olie. Andelen af vedvarende energi var 98 %.", ["bm_kred_miljo"])],
 "galten": [("<strong>Flis og varmepumper:</strong> Galten Varmeværk producerer varmen på to fliskedler på 10 og 8 MW fra 2002 og 2012, to absorptionsvarmepumper og to luft til vand-varmepumper på 3,5 og 7,7 MW fra 2018 og 2021. Gaskedler bruges som reservelast.", ["gal_gron", "gal_om"]),
              ("<strong>Planer:</strong> værket planlægger luft til vand-varmepumper på 20 MW, der skal udfase flis som grundlast, så flis kun bruges til spids- og reservelast. De forventes idriftsat i 2029.", ["gal_gron"])],
})
FV_SHARE.update({
 "beder-malling": lambda: f"I Aarhus Kommune har {hp('beder-malling','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('beder-malling','VP',1)} har varmepumpe og {hp('beder-malling','CO',1)} oliefyr. Tallene er kommunetal for hele Aarhus Kommune.",
 "galten": lambda: f"I Skanderborg Kommune har {hp('galten','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('galten','VP',1)} har varmepumpe og {hp('galten','CN',1)} naturgas. Tallene er kommunetal for hele Skanderborg Kommune.",
})
FV_SOURCES_H.update({"beder-malling": "Transmissionsvarme til Malling og Kredsløbs brændsler", "galten": "Flis og varmepumper i Galtens fjernvarme"})
_reg_age_old45 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "beder-malling":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Aarhus Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) før 1960. Tallene er kommunetal. Aarhus Kommune beder dig undersøge lokalplan, byplanvedtægt og tinglyste servitutter, før du investerer i solceller.", ["bm_sol"])
    if c == "galten":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Skanderborg Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['2000+'])} ({pct(B['2000+'], t)}) i 2000 eller senere. Tallene er kommunetal. Skanderborg Kommune beder dig tjekke lokalplan, byplanvedtægt og deklarationer, før du sætter solceller op.", ["gal_sol"])
    return _reg_age_old45(c, kommune)


# ---------- daglig by-rutine 16. dec. 2026: Sæby (Frederikshavn Kommune, kommunekode 813 delt med Frederikshavn) og Nykøbing Mors (Morsø Kommune, kommunekode 773) ----------
SOL_ORDER.update({
 "saeby": ["lokalt", "boliger", "produktion", "guides", "tage", "faq"],
 "nykoebing-mors": ["boliger", "produktion", "tage", "lokalt", "faq", "guides"],
})
VP_ORDER.update({
 "saeby": ["opvarmning", "lokale-byer", "pris", "lokalt", "guides", "faq"],
 "nykoebing-mors": ["opvarmning", "lokalt", "lokale-byer", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "saeby": ["status", "varmekilder", "priser", "andel", "billigst", "faq"],
 "nykoebing-mors": ["andel", "status", "priser", "varmekilder", "billigst", "faq"],
})
SOL_PROD.update({
 "saeby": ("Hvad kan solceller yde i Sæby?",
  lambda: f"Et 6 kWp-anlæg i Sæby kan efter PVGIS 5.3 producere ca. {tal(PV['saeby']['syd']*6)} kWh på et år, hvis taget vender mod syd og hælder 35°. Pr. kWp svarer det til ca. {tal(PV['saeby']['syd'])} kWh. Et vestvendt tag klarer sig lidt bedre end et østvendt: ca. {tal(PV['saeby']['vest'])} mod ca. {tal(PV['saeby']['oest'])} kWh pr. kWp. Vinteren er kort på strøm: januar, november og december giver tilsammen ca. {tal(sum(PV['saeby']['months'][i] for i in (0,10,11)))} kWh pr. kWp. Hælder taget {tal(PV['saeby']['opt_angle'])}°, stiger årsproduktionen kun lidt, til ca. {tal(PV['saeby']['opt'])} kWh pr. kWp. Tallene er beregnet for et punkt i Sæby."),
 "nykoebing-mors": ("Sol på Mors: hvad PVGIS beregner for Nykøbing",
  lambda: f"PVGIS 5.3 beregner ca. {tal(PV['nykoebing-mors']['syd'])} kWh pr. kWp om året for et sydvendt tag med 35° hældning i Nykøbing Mors, så 6 kWp giver ca. {tal(PV['nykoebing-mors']['syd']*6)} kWh. Mod øst falder produktionen til ca. {tal(PV['nykoebing-mors']['oest'])} kWh pr. kWp og mod vest til ca. {tal(PV['nykoebing-mors']['vest'])} kWh. Med {tal(PV['nykoebing-mors']['opt_angle'])}° hældning når den ca. {tal(PV['nykoebing-mors']['opt'])} kWh pr. kWp. Fra april til september kommer ca. {tal(sum(PV['nykoebing-mors']['months'][3:9]))} kWh pr. kWp, og i december ca. {tal(PV['nykoebing-mors']['months'][11])} kWh pr. kWp. Beregningen gælder selve Nykøbing Mors."),
})
SOL_PROD_SRC_NEW.update({"saeby": ["pv_saeby", "pvo_saeby", "pvv_saeby"], "nykoebing-mors": ["pv_nykoebing-mors", "pvo_nykoebing-mors", "pvv_nykoebing-mors"]})
SOL_ROOF.update({
 "saeby": ("Hvilke tage har husene omkring Sæby?",
  lambda: f"Svaret findes kun som kommunetal: Danmarks Statistik registrerer tagmaterialet på {tal(ROOF['saeby']['tot'])} parcel- og rækkehusbygninger i hele Frederikshavn Kommune. <strong>Fibercement inkl. asbest</strong> er det mest udbredte med {rp('saeby','06')}, efterfulgt af tegl med {rp('saeby','10')}. Cementsten dækker {rp('saeby','08')}, tagpap med hældning {rp('saeby','04')} og flade tage {rp('saeby','02')}. Cementsten er dermed mindre udbredt end på landsplan, hvor andelen er {rp('dk','08')}. Samme kommunetal står på siden for Frederikshavn. Et fibercementtag fra før 1990 kan indeholde asbest, så få det vurderet, inden der monteres solceller.",
  ["dst_bygb50", "bolius_asb"]),
 "nykoebing-mors": ("Over halvdelen af tagene i Morsø Kommune er fibercement",
  lambda: f"I Morsø Kommune er der registreret {tal(ROOF['nykoebing-mors']['tot'])} parcel- og rækkehusbygninger. Heraf har {rp('nykoebing-mors','06')} <strong>fibercement inkl. asbest</strong>, {rp('nykoebing-mors','10')} tegl og {rp('nykoebing-mors','08')} cementsten. Tagpap med hældning udgør {rp('nykoebing-mors','04')} og flade tage {rp('nykoebing-mors','02')}. Til sammenligning er {rp('dk','06')} af tagene på landsplan fibercement inkl. asbest. Indeholder taget fibercement fra før 1990, kan der være asbest i det.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "saeby": lambda: f"Med {tal(TOWNS['saeby'][0][1])} indbyggere er Sæby den næststørste by i Frederikshavn Kommune, kun overgået af Frederikshavn ({tal(town('saeby','Frederikshavn'))}) og lidt større end Skagen ({tal(town('saeby','Skagen'))}), viser Danmarks Statistiks bytal. Boligmassen kan kun beskrives for kommunen som helhed: {tal(STOCK['saeby']['tot'])} beboede parcel- og rækkehuse, hvor parcelhusene udgør {pct(STOCK['saeby']['parcel'], STOCK['saeby']['tot'])}. Syv ud af ti af husene er bygget før 1980 – {pct(STOCK['saeby']['B']['før 1960'], STOCK['saeby']['tot'])} før 1960 og {pct(STOCK['saeby']['B']['1960-1979'], STOCK['saeby']['tot'])} i 1960-79 – og ejerboligerne udgør {pct(STOCK['saeby']['ejer'], STOCK['saeby']['tot'])}. Indbyggertallet ovenfor er Sæbys eget, mens boligtallene er kommunetal.",
 "nykoebing-mors": lambda: f"Nykøbing Mors har {tal(TOWNS['nykoebing-mors'][0][1])} indbyggere ifølge Danmarks Statistik og er langt den største by i Morsø Kommune; den næststørste er Øster Jølby med {tal(town('nykoebing-mors','Øster Jølby'))}. Morsø Kommune har {tal(STOCK['nykoebing-mors']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['nykoebing-mors']['parcel'], STOCK['nykoebing-mors']['tot'])} af dem er parcelhuse. Over halvdelen, {pct(STOCK['nykoebing-mors']['B']['før 1960'], STOCK['nykoebing-mors']['tot'])}, er opført før 1960, mens kun {pct(STOCK['nykoebing-mors']['B']['2000+'], STOCK['nykoebing-mors']['tot'])} er fra 2000 eller senere. {pct(STOCK['nykoebing-mors']['ejer'], STOCK['nykoebing-mors']['tot'])} er ejerboliger.",
})
SOL_HOMES_SRC_NEW.update({"saeby": ["dst_by3", "dst_bol101"], "nykoebing-mors": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"saeby": "Parcelhuse og ældre huse i Sæby og resten af kommunen", "nykoebing-mors": "Ældre parcelhuse på Mors"})
SOL_XFAQ.update({
 "saeby": [("Hvor mange bor i Sæby?", lambda: f"Sæby har {tal(TOWNS['saeby'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Frederikshavn Kommune ligger desuden bl.a. Strandby med {tal(town('saeby','Strandby'))} og Østervrå med {tal(town('saeby','Østervrå'))} indbyggere.", ["dst_by3"]),
           ("Gælder bolig- og tagtallene på siden kun Sæby?", lambda: f"Nej. Danmarks Statistik opgør boliger og tage for hele Frederikshavn Kommune, som har {tal(STOCK['saeby']['tot'])} beboede parcel- og rækkehuse, heraf {tal(STOCK['saeby']['parcel'])} parcelhuse. Indbyggertallet og solindstrålingen er derimod for Sæby.", ["dst_bol101", "dst_by3"])],
 "nykoebing-mors": [("Hvor mange bor i Nykøbing Mors?", lambda: f"Nykøbing Mors har {tal(TOWNS['nykoebing-mors'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026), hvor byen står som 'Nykøbing M'. De næststørste byer i Morsø Kommune er Øster Jølby med {tal(town('nykoebing-mors','Øster Jølby'))} og Vils med {tal(town('nykoebing-mors','Vils'))} indbyggere.", ["dst_by3"]),
           ("Hvor gamle er husene i Morsø Kommune?", lambda: f"{tal(STOCK['nykoebing-mors']['B']['før 1960'])} af de {tal(STOCK['nykoebing-mors']['tot'])} beboede parcel- og rækkehuse i Morsø Kommune ({pct(STOCK['nykoebing-mors']['B']['før 1960'], STOCK['nykoebing-mors']['tot'])}) er opført før 1960, og {tal(STOCK['nykoebing-mors']['B']['1960-1979'])} ({pct(STOCK['nykoebing-mors']['B']['1960-1979'], STOCK['nykoebing-mors']['tot'])}) i 1960-79.", ["dst_bol101"])],
})
VP_HEAT.update({
 "saeby": ("Fjernvarme i 64 % af husene i Frederikshavn Kommune",
  lambda: f"Af de {tal(hs('saeby'))} beboede parcel- og rækkehuse i Frederikshavn Kommune har {tal(HEAT['saeby']['FJ'])} ({hp('saeby','FJ',1)}) <strong>fjernvarme</strong>. {tal(HEAT['saeby']['VP'])} ({hp('saeby','VP',1)}) har <strong>varmepumpe</strong>, {tal(HEAT['saeby']['CN'])} ({hp('saeby','CN',1)}) naturgas, {tal(HEAT['saeby']['CO'])} oliefyr og {tal(HEAT['saeby']['ELV'])} elvarme. Danmarks Statistik opgør ikke Sæby for sig, så tallene er kommunetal for Frederikshavn Kommune."),
 "nykoebing-mors": ("Naturgas i flere huse end fjernvarme i Morsø Kommune",
  lambda: f"I Morsø Kommune har {tal(HEAT['nykoebing-mors']['CN'])} af de {tal(hs('nykoebing-mors'))} beboede parcel- og rækkehuse ({hp('nykoebing-mors','CN',1)}) <strong>naturgas</strong>, mens {tal(HEAT['nykoebing-mors']['FJ'])} ({hp('nykoebing-mors','FJ',1)}) har <strong>fjernvarme</strong>. {tal(HEAT['nykoebing-mors']['VP'])} ({hp('nykoebing-mors','VP',1)}) har varmepumpe, {tal(HEAT['nykoebing-mors']['CA'])} ({hp('nykoebing-mors','CA',1)}) centralvarme fra anden kilde og {tal(HEAT['nykoebing-mors']['CO'])} ({hp('nykoebing-mors','CO',1)}) oliefyr. På landsplan har {hp('dk','FJ',1)} fjernvarme."),
})
VP_HEAT_SRC_NEW.update({"saeby": ["dst_bol102"], "nykoebing-mors": ["dst_bol102"]})
VP_TOWNS.update({
 "saeby": [("Sæby", "Sæby Varmeværk; solvarme, elkedel, varmepumpe og gasmotorer", ["sae_om", "sae_groen"]),
           ("Frederikshavn og Kilden", "Frederikshavn Varme", ["fre_scr"]),
           ("Skagen", "Skagen Varmeværk", ["fre_scr"]),
           ("Strandby", "Strandby Varmeværk", ["fre_scr"]),
           ("Ålbæk og Jerup", "Naturgas-byer uden fjernvarmeplaner i kommunens screening fra 2022", ["fre_scr"])],
 "nykoebing-mors": [("Nykøbing Mors, midtbyen og den nordlige del", "Nykøbing Mors Fjernvarmeværk; 1.992 forbrugere", ["nkm_om"]),
              ("Nykøbing Mors, gasområder", "Individuel naturgas; værket kortlægger, hvor fjernvarme er realistisk", ["nkm_orient", "nkm_sv"]),
              ("Vils, Øster Jølby og Erslev", "Fjernvarmeområder aflyst i revisionen af varmeplanen; tilbage til individuel naturgas", ["nkm_sv"]),
              ("Sundby, Solbjerg, Tødsø, Lødderup og Bjergby", "Udtages som fjernvarmeområder og bliver individuelle varmeforsyningsområder", ["nkm_sv"])],
})
VP_TOWNS_NOTE.update({
 "saeby": "Sæby Varmeværk forsyner Sæby, mens Frederikshavn Varme, Skagen Varmeværk og Strandby Varmeværk forsyner andre byer i Frederikshavn Kommune. Opvarmningstallene er kommunetal for Frederikshavn Kommune.",
 "nykoebing-mors": "Nykøbing Mors Fjernvarmeværk forsyner midtbyen og den nordlige del af Nykøbing. For landsbyerne på Mors har Økonomiudvalget 9. december 2026 tiltrådt, at flere fjernvarmeområder udgår af varmeplanen.",
})
VP_XFAQ.update({
 "saeby": [("Hvor mange huse i Frederikshavn Kommune har ikke fjernvarme?", lambda: f"{tal(hs('saeby') - HEAT['saeby']['FJ'])} af {tal(hs('saeby'))} beboede parcel- og rækkehuse ({pct(hs('saeby') - HEAT['saeby']['FJ'], hs('saeby'), 1)}) har ikke fjernvarme ifølge Danmarks Statistik, 2026. Tallet gælder hele Frederikshavn Kommune og ikke kun Sæby.", ["dst_bol102"])],
 "nykoebing-mors": [("Hvor mange huse i Morsø Kommune har naturgas eller oliefyr?", lambda: f"{tal(HEAT['nykoebing-mors']['CN'] + HEAT['nykoebing-mors']['CO'])} af {tal(hs('nykoebing-mors'))} beboede parcel- og rækkehuse ({pct(HEAT['nykoebing-mors']['CN'] + HEAT['nykoebing-mors']['CO'], hs('nykoebing-mors'), 1)}) har naturgas eller oliefyr ifølge Danmarks Statistik, 2026.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "saeby": [("<strong>Solvarme, el og gasmotorer:</strong> Sæby Varmeværk har to gasmotorer fra 2001, en elkedel på 12 MW fra 2010, en absorptionsvarmepumpe fra 2015 og en luft til vand-varmepumpe på 5,4 MW fra 2023. Solvarmeanlægget blev etableret i 2011 og udbygget i 2019 til i alt 37.179 m², som dengang stod for 20-22 % af varmeproduktionen.", ["sae_groen", "sae_om"]),
              ("<strong>Deklaration 2025:</strong> fjernvarmedeklarationen opgør brændselsfordelingen til 29,3 % elektricitet, 22,5 % brændselsfrit, 17,7 % solenergi, 16,5 % naturgas og 14 % biogas. Andelen af vedvarende energi var 79,1 %.", ["sae_dek"]),
              ("<strong>Planer:</strong> værkets plan for grøn omstilling fra september 2024 nævner overskudsvarme fra et datacenter på 40 MW med planlagt start i 2027.", ["sae_groen"])],
 "nykoebing-mors": [("<strong>Halm, el og gas:</strong> Nykøbing Mors Fjernvarmeværk oplyser, at 24 % af varmen produceres på naturgasdrevne motorer og 27 % af en elkedel. I gode solår leverer 1.326 solpaneler på 16.708 m² op til 15 %, og resten kommer fra et 9 MW halmværk.", ["nkm_om"]),
              ("<strong>Miljødeklaration:</strong> den gennemsnitlige CO₂-udledning for 2025 var 94 g pr. kWh varmeproduktion (28 kg CO₂ pr. GJ), hvilket placerer værket i den gule kategori.", ["nkm_om"])],
})
FV_SHARE.update({
 "saeby": lambda: f"I Frederikshavn Kommune har {hp('saeby','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('saeby','VP',1)} har varmepumpe og {hp('saeby','CN',1)} naturgas. Tallene er kommunetal for hele Frederikshavn Kommune.",
 "nykoebing-mors": lambda: f"I Morsø Kommune har kun {hp('nykoebing-mors','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('nykoebing-mors','CN',1)} har naturgas og {hp('nykoebing-mors','VP',1)} varmepumpe.",
})
FV_SOURCES_H.update({"saeby": "Solvarme, elkedel og gasmotorer i Sæby", "nykoebing-mors": "Halm, elkedel og gasmotorer i Nykøbing Mors"})
_reg_age_old46 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "saeby":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Frederikshavn Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) før 1960. Tallene er kommunetal. Frederikshavn Kommune skriver, at lokalplaner, byplanvedtægter og tinglyste deklarationer kan have bestemmelser om solceller.", ["sae_sol"])
    if c == "nykoebing-mors":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Morsø Kommune ({pct(B['før 1960'], t)}) er opført før 1960, og {tal(B['1960-1979'])} ({pct(B['1960-1979'], t)}) i 1960-79. Morsø Kommune skriver, at en lokalplan, byplanvedtægt eller tinglyst deklaration kan have bestemmelser om bygningernes ydre fremtræden og materialevalg.", ["nkm_bolig"])
    return _reg_age_old46(c, kommune)


# ---------- daglig by-rutine 17. dec. 2026: Nivå (Fredensborg Kommune, kommunekode 210 delt med Fredensborg og Humlebæk) og Aars (Vesthimmerlands Kommune, kommunekode 820) ----------
SOL_ORDER.update({
 "nivaa": ["produktion", "lokalt", "tage", "boliger", "guides", "faq"],
 "aars": ["tage", "boliger", "lokalt", "produktion", "faq", "guides"],
})
VP_ORDER.update({
 "nivaa": ["pris", "guides", "lokalt", "faq", "opvarmning", "lokale-byer"],
 "aars": ["lokale-byer", "opvarmning", "pris", "lokalt", "faq", "guides"],
})
FV_ORDER.update({
 "nivaa": ["billigst", "varmekilder", "priser", "faq", "status", "andel"],
 "aars": ["priser", "varmekilder", "status", "andel", "billigst", "faq"],
})
SOL_PROD.update({
 "nivaa": ("Sol over Øresundskysten: PVGIS-beregning for Nivå",
  lambda: f"PVGIS 5.3 er kørt for Nivås egne koordinater. Et sydvendt tag med 35° hældning giver ca. {tal(PV['nivaa']['syd'])} kWh pr. kWp om året, så et anlæg på 6 kWp giver ca. {tal(PV['nivaa']['syd']*6)} kWh. Østvendte tage giver ca. {tal(PV['nivaa']['oest'])} kWh pr. kWp og vestvendte ca. {tal(PV['nivaa']['vest'])} kWh pr. kWp. Fredensborg Kommune peger på syd med 45° hældning som den mest optimale placering; PVGIS finder {tal(PV['nivaa']['opt_angle'])}° med ca. {tal(PV['nivaa']['opt'])} kWh pr. kWp. Sommerhalvåret fra april til september står for ca. {tal(sum(PV['nivaa']['months'][3:9]))} kWh pr. kWp."),
 "aars": ("Hvad kan solceller producere i Aars?",
  lambda: f"For et punkt i Aars beregner PVGIS 5.3 ca. {tal(PV['aars']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning. Det svarer til ca. {tal(PV['aars']['syd']*6)} kWh for 6 kWp. Et østvendt tag giver ca. {tal(PV['aars']['oest'])} kWh pr. kWp og et vestvendt ca. {tal(PV['aars']['vest'])} kWh pr. kWp. Den optimale hældning er {tal(PV['aars']['opt_angle'])}° med ca. {tal(PV['aars']['opt'])} kWh pr. kWp. {_MN[max(range(12), key=lambda i: PV['aars']['months'][i])].capitalize()} er den bedste måned med ca. {tal(max(PV['aars']['months']))} kWh pr. kWp, mens {_MN[min(range(12), key=lambda i: PV['aars']['months'][i])]} kun giver ca. {tal(min(PV['aars']['months']))} kWh pr. kWp."),
})
SOL_PROD_SRC_NEW.update({"nivaa": ["pv_nivaa", "pvo_nivaa", "pvv_nivaa", "niv_sol"], "aars": ["pv_aars", "pvo_aars", "pvv_aars"]})
SOL_ROOF.update({
 "nivaa": ("Tegltage er de mest udbredte i Fredensborg Kommune",
  lambda: f"For Nivå findes der ingen særskilt opgørelse af tagmaterialer. Danmarks Statistik har registreret {tal(ROOF['nivaa']['tot'])} parcel- og rækkehusbygninger i hele Fredensborg Kommune, og af dem har {rp('nivaa','10')} <strong>tegl</strong>. Derefter følger <strong>fibercement inkl. asbest</strong> med {rp('nivaa','06')} og <strong>cementsten</strong> med {rp('nivaa','08')}. Tagpap med hældning udgør {rp('nivaa','04')}, og {rp('nivaa','14',1)} har stråtag. Tallene er kommunetal og de samme som på siderne for Fredensborg og Humlebæk. Et fibercementtag fra før 1990 kan indeholde asbest.",
  ["dst_bygb50", "bolius_asb"]),
 "aars": ("Fibercement på over halvdelen af tagene i Vesthimmerlands Kommune",
  lambda: f"I Vesthimmerlands Kommune er der registreret {tal(ROOF['aars']['tot'])} parcel- og rækkehusbygninger. <strong>Fibercement inkl. asbest</strong> dækker {rp('aars','06')} af dem, mod {rp('dk','06')} på landsplan. <strong>Cementsten</strong> står for {rp('aars','08')} og <strong>tegl</strong> for {rp('aars','10')}, mens tagpap med hældning udgør {rp('aars','04')} og flade tage {rp('aars','02')}. Indeholder taget fibercement fra før 1990, kan der være asbest i det, så få det vurderet, inden der monteres solceller.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "nivaa": lambda: f"Nivå har {tal(TOWNS['nivaa'][0][1])} indbyggere ifølge Danmarks Statistik og er den fjerdestørste af kommunens byer: Kokkedal-delen af Hørsholm-byområdet har {tal(town('nivaa','Hørsholm-byområdet (delen i Fredensborg Kommune, Kokkedal)'))}, Humlebæk {tal(town('nivaa','Humlebæk'))} og Fredensborg {tal(town('nivaa','Fredensborg'))}. For hele Fredensborg Kommune er der {tal(STOCK['nivaa']['tot'])} beboede parcel- og rækkehuse, og række-, kæde- og dobbelthusene er i overtal med {tal(STOCK['nivaa']['raekke'])} mod {tal(STOCK['nivaa']['parcel'])} parcelhuse. {pct(STOCK['nivaa']['B']['1960-1979'], STOCK['nivaa']['tot'])} af husene er opført i 1960-79, og {pct(STOCK['nivaa']['ejer'], STOCK['nivaa']['tot'])} er ejerboliger. Boligtallene er kommunetal, mens indbyggertallet er Nivås eget.",
 "aars": lambda: f"Med {tal(TOWNS['aars'][0][1])} indbyggere er Aars den største by i Vesthimmerlands Kommune, mere end dobbelt så stor som Løgstør med {tal(town('aars','Løgstør'))} og Farsø med {tal(town('aars','Farsø'))}. Kommunen har {tal(STOCK['aars']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['aars']['parcel'], STOCK['aars']['tot'])} af dem er parcelhuse. {pct(STOCK['aars']['B']['før 1960'], STOCK['aars']['tot'])} er opført før 1960 og {pct(STOCK['aars']['B']['1960-1979'], STOCK['aars']['tot'])} i 1960-79, og {pct(STOCK['aars']['ejer'], STOCK['aars']['tot'])} er ejerboliger.",
})
SOL_HOMES_SRC_NEW.update({"nivaa": ["dst_by3", "dst_bol101"], "aars": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"nivaa": "Nivå blandt kommunens fire store byer", "aars": "Parcelhuse dominerer i Vesthimmerlands Kommune"})
SOL_XFAQ.update({
 "nivaa": [("Hvor mange bor i Nivå?", lambda: f"Nivå har {tal(TOWNS['nivaa'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Fredensborg Kommune bor der desuden bl.a. {tal(town('nivaa','Humlebæk'))} i Humlebæk og {tal(town('nivaa','Fredensborg'))} i Fredensborg.", ["dst_by3"]),
           ("Gælder bolig- og tagtallene på siden kun Nivå?", lambda: f"Nej. Danmarks Statistik opgør boliger og tage for hele Fredensborg Kommune, som har {tal(STOCK['nivaa']['tot'])} beboede parcel- og rækkehuse, heraf {tal(STOCK['nivaa']['raekke'])} række-, kæde- og dobbelthuse. Indbyggertallet og solindstrålingen er derimod for Nivå.", ["dst_bol101", "dst_by3"])],
 "aars": [("Hvor mange bor i Aars?", lambda: f"Aars har {tal(TOWNS['aars'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). De næststørste byer i Vesthimmerlands Kommune er Løgstør med {tal(town('aars','Løgstør'))} og Farsø med {tal(town('aars','Farsø'))} indbyggere.", ["dst_by3"]),
          ("Hvor stor en del af husene i Vesthimmerlands Kommune er parcelhuse?", lambda: f"{tal(STOCK['aars']['parcel'])} af de {tal(STOCK['aars']['tot'])} beboede parcel- og rækkehuse i Vesthimmerlands Kommune ({pct(STOCK['aars']['parcel'], STOCK['aars']['tot'])}) er parcelhuse, og {tal(STOCK['aars']['raekke'])} er række-, kæde- og dobbelthuse.", ["dst_bol101"])],
})
VP_HEAT.update({
 "nivaa": ("Naturgas er den største varmekilde i Fredensborg Kommune",
  lambda: f"I Fredensborg Kommune fyrer {tal(HEAT['nivaa']['CN'])} af de {tal(hs('nivaa'))} beboede parcel- og rækkehuse ({hp('nivaa','CN',1)}) med <strong>naturgas</strong>. {tal(HEAT['nivaa']['FJ'])} ({hp('nivaa','FJ',1)}) har <strong>fjernvarme</strong>, {tal(HEAT['nivaa']['VP'])} ({hp('nivaa','VP',1)}) har varmepumpe, {tal(HEAT['nivaa']['ELV'])} ({hp('nivaa','ELV',1)}) elvarme og {tal(HEAT['nivaa']['CO'])} oliefyr. Danmarks Statistik opgør ikke Nivå for sig, så tallene er kommunetal for Fredensborg Kommune."),
 "aars": ("Seks ud af ti huse i Vesthimmerlands Kommune har fjernvarme",
  lambda: f"{tal(HEAT['aars']['FJ'])} af de {tal(hs('aars'))} beboede parcel- og rækkehuse i Vesthimmerlands Kommune ({hp('aars','FJ',1)}) har <strong>fjernvarme</strong>. {tal(HEAT['aars']['CA'])} ({hp('aars','CA',1)}) har centralvarme fra anden kilde, {tal(HEAT['aars']['VP'])} ({hp('aars','VP',1)}) har <strong>varmepumpe</strong>, {tal(HEAT['aars']['CO'])} ({hp('aars','CO',1)}) oliefyr og {tal(HEAT['aars']['CN'])} ({hp('aars','CN',1)}) naturgas. På landsplan har {hp('dk','FJ',1)} fjernvarme."),
})
VP_HEAT_SRC_NEW.update({"nivaa": ["dst_bol102"], "aars": ["dst_bol102"]})
VP_TOWNS.update({
 "nivaa": [("Nivå", "Norfors; nye fjernvarmerør til Nivå Bymidte, første sektion i brug 26. januar 2026", ["niv_nfby", "niv_tjek"]),
           ("Humlebæk", "Norfors; godkendte nye områder afventer produktionskapacitet", ["niv_tjek"]),
           ("Kokkedal", "Norfors; godkendte områder afventer produktionskapacitet", ["niv_tjek"]),
           ("Fredensborg", "Fjernvarmeplanerne i Fredensborg blev annulleret tidligere i 2026", ["niv_tjek"])],
 "aars": [("Aars", "Aars Fjernvarme; affald, varmepumpe og træpiller", ["aars_2027", "aars_dek"]),
          ("Hornum, Suldrup og Haverslev", "Aars Fjernvarme; samme pris i 2027", ["aars_2027"]),
          ("Løgstør", "Løgstør Fjernvarmeværk", ["ft_aug26"]),
          ("Farsø", "Farsø Varmeværk", ["ft_aug26"]),
          ("Aalestrup", "Aalestrup-Nørager Energi", ["ft_aug26"])],
})
VP_TOWNS_NOTE.update({
 "nivaa": "Norfors varetager fjernvarmeforsyningen i Fredensborg Kommune. I Nivå lægges der nye fjernvarmerør til den nye bymidte, mens de godkendte områder i Humlebæk og Kokkedal i juni 2026 afventede produktionskapacitet. Opvarmningstallene er kommunetal for Fredensborg Kommune.",
 "aars": "Aars Fjernvarme forsyner Aars, Hornum, Suldrup og Haverslev, mens Løgstør, Farsø og Aalestrup har egne værker. Se på din varmeregning, hvilket selskab du er kunde hos.",
})
VP_XFAQ.update({
 "nivaa": [("Hvor udbredt er gasfyr i Fredensborg Kommune?", lambda: f"Naturgas er den største opvarmningsform: {tal(HEAT['nivaa']['CN'])} parcel- og rækkehuse ud af {tal(hs('nivaa'))}, eller {hp('nivaa','CN',1)}, ifølge Danmarks Statistik for 2026. Det er kommunens tal og ikke Nivås alene.", ["dst_bol102"])],
 "aars": [("Hvor mange huse i Vesthimmerlands Kommune har ikke fjernvarme?", lambda: f"{tal(hs('aars') - HEAT['aars']['FJ'])} af {tal(hs('aars'))} beboede parcel- og rækkehuse ({pct(hs('aars') - HEAT['aars']['FJ'], hs('aars'), 1)}) har ikke fjernvarme ifølge Danmarks Statistik, 2026. Heraf har {tal(HEAT['aars']['VP'])} varmepumpe og {tal(HEAT['aars']['CO'])} oliefyr.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "nivaa": [("<strong>Varme fra HØK:</strong> Fredensborg Dagblad skrev 10. december 2026, at kunderne i Humlebæk og Nivå i dag får varme fra HØK. Norfors leverer i dag varme svarende til 300.000 MWh om året.", ["niv_fd"]),
              ("<strong>Ny produktion:</strong> fordi affaldsforbrændingen på Usserødværket i Hørsholm ifølge en lov fra 2023 ikke kan fortsætte, skal Norfors finde en ny måde at lave fjernvarme på. En analyse skal bl.a. se på varmepumper, geotermi, biomasse og gas og ventes afsluttet i begyndelsen af 2028.", ["niv_fd"]),
              ("<strong>Lavtemperatur:</strong> de nye fjernvarmerør til Nivå Bymidte er udlagt til at kunne driftes med en fremløbstemperatur på 60 grader, hvilket reducerer varmetabet til jorden.", ["niv_nfby"])],
 "aars": [("<strong>Affald som grundlast:</strong> fjernvarmedeklarationen for 2026 (data fra 2025) opgør 65,7 % affald, 14,9 % brændselsfrit, 7,1 % elektricitet, 5,6 % træpiller og 4,7 % træ- og biomasseaffald. Andelen af vedvarende energi var 59,44 %.", ["aars_dek"]),
              ("<strong>Varmepumpe siden 2025:</strong> ved årsskiftet til 2025 slukkede Aars Fjernvarme sin affaldsovn nummer et fra 1986 og tog et nyt varmepumpeanlæg på 7,4 MW og en akkumuleringstank i brug.", ["aars_df"]),
              ("<strong>Planer:</strong> værkets grønne omstillingsplan fra januar 2026 viser en luft til vand-varmepumpe på 9 MW i drift og en ny luft til vand-varmepumpe på 3 MW planlagt til 2027.", ["aars_gop"])],
})
FV_SHARE.update({
 "nivaa": lambda: f"Fjernvarme dækker {hp('nivaa','FJ',1)} af de beboede parcel- og rækkehuse i Fredensborg Kommune, mens landsgennemsnittet er {hp('dk','FJ',1)}. Naturgas står for {hp('nivaa','CN',1)} og varmepumper for {hp('nivaa','VP',1)}. Opgørelsen gælder hele kommunen og ikke Nivå alene.",
 "aars": lambda: f"I Vesthimmerlands Kommune har {hp('aars','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('aars','VP',1)} har varmepumpe og {hp('aars','CA',1)} centralvarme fra anden kilde.",
})
FV_SOURCES_H.update({"nivaa": "Varme fra HØK og en analyse af fremtidens produktion", "aars": "Affald og varmepumper i Aars' fjernvarme"})
_reg_age_old47 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "nivaa":
        return (f"Næsten halvdelen, {pct(B['1960-1979'], t)}, af de {tal(t)} beboede parcel- og rækkehuse i Fredensborg Kommune er bygget i årene 1960-79 ({tal(B['1960-1979'])} huse); tallet gælder hele kommunen. Før du bestiller solceller i Nivå, anbefaler kommunen, at du tjekker lokalplan, byplanvedtægt og tinglyste deklarationer og finder ud af, om huset er bevaringsværdigt.", ["niv_sol"])
    if c == "aars":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Vesthimmerlands Kommune ({pct(B['før 1960'], t)}) er opført før 1960, og {tal(B['1960-1979'])} ({pct(B['1960-1979'], t)}) i 1960-79. Vesthimmerlands Kommune skriver, at en lokalplan bl.a. kan indeholde bestemmelser om bebyggelse, placering og arkitektur.", ["aars_lp"])
    return _reg_age_old47(c, kommune)


# ---------- daglig by-rutine 18. dec. 2026: Løgten (Aarhus Kommune, kommunekode 751 delt med Aarhus, Lystrup og Beder-Malling, vp_page False) og Hundested (Halsnæs Kommune, kommunekode 260 delt med Frederiksværk) ----------
SOL_ORDER.update({
 "loegten": ["boliger", "produktion", "lokalt", "tage", "faq", "guides"],
 "hundested": ["produktion", "tage", "lokalt", "boliger", "guides", "faq"],
})
VP_ORDER.update({
 "hundested": ["opvarmning", "lokalt", "lokale-byer", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "loegten": ["priser", "status", "varmekilder", "andel", "lokale-byer", "opvarmning", "billigst", "faq"],
 "hundested": ["status", "varmekilder", "priser", "andel", "billigst", "faq"],
})
SOL_PROD.update({
 "loegten": ("Sol over Djurslandsmotorvejen: PVGIS-tal for Løgten",
  lambda: f"PVGIS 5.3 er kørt for Løgtens egne koordinater. Et sydvendt tag med 35° hældning giver ca. {tal(PV['loegten']['syd'])} kWh pr. kWp om året, så et anlæg på 6 kWp giver ca. {tal(PV['loegten']['syd']*6)} kWh. Østvendte og vestvendte tage giver begge ca. {tal(PV['loegten']['oest'])} kWh pr. kWp. April til september står for ca. {tal(sum(PV['loegten']['months'][3:9]))} kWh pr. kWp, mens december kun giver ca. {tal(PV['loegten']['months'][11])} kWh pr. kWp. Bedst er {tal(PV['loegten']['opt_angle'])}° hældning med ca. {tal(PV['loegten']['opt'])} kWh pr. kWp. Tallene gælder Løgten, ikke hele Aarhus Kommune."),
 "hundested": ("Kystlys ved Kattegat: hvad producerer solceller i Hundested?",
  lambda: f"For et punkt i Hundested beregner PVGIS 5.3 ca. {tal(PV['hundested']['syd'])} kWh pr. kWp om året på et sydvendt tag med 35° hældning, hvilket svarer til ca. {tal(PV['hundested']['syd']*6)} kWh for 6 kWp. Et østvendt tag giver ca. {tal(PV['hundested']['oest'])} kWh pr. kWp og et vestvendt ca. {tal(PV['hundested']['vest'])} kWh pr. kWp, så vest klarer sig lidt bedre end øst her. Den optimale hældning er {tal(PV['hundested']['opt_angle'])}° med ca. {tal(PV['hundested']['opt'])} kWh pr. kWp. {_MN[max(range(12), key=lambda i: PV['hundested']['months'][i])].capitalize()} er den bedste måned med ca. {tal(max(PV['hundested']['months']))} kWh pr. kWp, mens {_MN[min(range(12), key=lambda i: PV['hundested']['months'][i])]} kun giver ca. {tal(min(PV['hundested']['months']))} kWh pr. kWp. Solindstrålingen er beregnet for selve Hundested."),
})
SOL_PROD_SRC_NEW.update({"loegten": ["pv_loegten", "pvo_loegten", "pvv_loegten"], "hundested": ["pv_hundested", "pvo_hundested", "pvv_hundested"]})
SOL_ROOF.update({
 "loegten": ("Tegl, fibercement og cementsten på tagene i Aarhus Kommune",
  lambda: f"Der findes ingen særskilt opgørelse af tagmaterialer for Løgten. I hele Aarhus Kommune har Danmarks Statistik registreret {tal(ROOF['loegten']['tot'])} parcel- og rækkehusbygninger, og {rp('loegten','10')} af dem har <strong>tegl</strong>. <strong>Fibercement inkl. asbest</strong> står for {rp('loegten','06')} og <strong>cementsten</strong> for {rp('loegten','08')}, mens {rp('loegten','04')} har tagpap med hældning og {rp('loegten','02')} fladt tag. Tallene er kommunetal og de samme som på siderne for Aarhus, Lystrup og Beder-Malling. Et fibercementtag fra før 1990 kan indeholde asbest.",
  ["dst_bygb50", "bolius_asb"]),
 "hundested": ("Hvert tredje tag i Halsnæs Kommune er fibercement",
  lambda: f"I Halsnæs Kommune er der registreret {tal(ROOF['hundested']['tot'])} parcel- og rækkehusbygninger. <strong>Fibercement inkl. asbest</strong> dækker {rp('hundested','06')} af dem, mod {rp('dk','06')} på landsplan. Derefter kommer <strong>tegl</strong> med {rp('hundested','10')} og <strong>cementsten</strong> med {rp('hundested','08')}, mens stråtag udgør {rp('hundested','14',1)}. Tallene gælder hele Halsnæs Kommune og er de samme som på Frederiksværk-siden, ikke en optælling af tagene i Hundested. Indeholder taget fibercement fra før 1990, kan der være asbest i det.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "loegten": lambda: f"Løgten har {tal(TOWNS['loegten'][0][1])} indbyggere ifølge Danmarks Statistik og er den fjerdestørste by i Aarhus Kommune efter Aarhus med {tal(town('loegten','Aarhus'))}, Lystrup med {tal(town('loegten','Lystrup'))} og Beder-Malling med {tal(town('loegten','Beder-Malling'))}. I hele Aarhus Kommune er der {tal(STOCK['loegten']['tot'])} beboede parcel- og rækkehuse, heraf {tal(STOCK['loegten']['parcel'])} parcelhuse ({pct(STOCK['loegten']['parcel'], STOCK['loegten']['tot'])}). {pct(STOCK['loegten']['B']['1960-1979'], STOCK['loegten']['tot'])} af husene er opført i 1960-79 og {pct(STOCK['loegten']['B']['2000+'], STOCK['loegten']['tot'])} i 2000 eller senere, og {pct(STOCK['loegten']['ejer'], STOCK['loegten']['tot'])} er ejerboliger. Boligtallene er kommunetal for Aarhus Kommune, mens indbyggertallet er Løgtens eget.",
 "hundested": lambda: f"Hundested har {tal(TOWNS['hundested'][0][1])} indbyggere ifølge Danmarks Statistik og er den næststørste by i Halsnæs Kommune efter Frederiksværk med {tal(town('hundested','Frederiksværk'))}. Halsnæs Kommune har {tal(STOCK['hundested']['tot'])} beboede parcel- og rækkehuse, og {pct(STOCK['hundested']['parcel'], STOCK['hundested']['tot'])} af dem er parcelhuse. {pct(STOCK['hundested']['B']['1960-1979'], STOCK['hundested']['tot'])} er opført i 1960-79 og {pct(STOCK['hundested']['B']['før 1960'], STOCK['hundested']['tot'])} før 1960, og {pct(STOCK['hundested']['ejer'], STOCK['hundested']['tot'])} er ejerboliger. Boligtallene gælder hele kommunen, mens indbyggertallet er Hundesteds eget.",
})
SOL_HOMES_SRC_NEW.update({"loegten": ["dst_by3", "dst_bol101"], "hundested": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"loegten": "Løgten er en af de store byer nord for Aarhus", "hundested": "Parcelhuse dominerer i Halsnæs Kommune"})
SOL_XFAQ.update({
 "loegten": [("Hvor mange bor i Løgten?", lambda: f"Løgten har {tal(TOWNS['loegten'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I nærheden ligger bl.a. Hjortshøj med {tal(town('loegten','Hjortshøj'))} og Studstrup med {tal(town('loegten','Studstrup'))} indbyggere.", ["dst_by3"]),
             ("Gælder bolig- og tagtallene på siden kun Løgten?", lambda: f"Nej. Danmarks Statistik opgør boliger og tage for hele Aarhus Kommune, som har {tal(STOCK['loegten']['tot'])} beboede parcel- og rækkehuse, heraf {tal(STOCK['loegten']['parcel'])} parcelhuse. Indbyggertallet og solindstrålingen er derimod for Løgten.", ["dst_bol101", "dst_by3"])],
 "hundested": [("Hvor mange bor i Hundested?", lambda: f"Hundested har {tal(TOWNS['hundested'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). I Halsnæs Kommune ligger desuden bl.a. Liseleje med {tal(town('hundested','Liseleje'))} og Ølsted med {tal(town('hundested','Ølsted'))} indbyggere.", ["dst_by3"]),
               ("Gælder bolig- og tagtallene på siden kun Hundested?", lambda: f"Nej. Danmarks Statistik opgør boliger og tage for hele Halsnæs Kommune, som har {tal(STOCK['hundested']['tot'])} beboede parcel- og rækkehuse, heraf {tal(STOCK['hundested']['parcel'])} parcelhuse. Indbyggertallet og solindstrålingen er derimod for Hundested.", ["dst_bol101", "dst_by3"])],
})
VP_HEAT.update({
 "loegten": ("Fjernvarme i 93 % af husene i Aarhus Kommune",
  lambda: f"{tal(HEAT['loegten']['FJ'])} af de {tal(hs('loegten'))} beboede parcel- og rækkehuse i Aarhus Kommune ({hp('loegten','FJ',1)}) har <strong>fjernvarme</strong>. Kun {tal(HEAT['loegten']['VP'])} ({hp('loegten','VP',1)}) har varmepumpe, {tal(HEAT['loegten']['CO'])} ({hp('loegten','CO',1)}) oliefyr og {tal(HEAT['loegten']['ELV'])} elvarme, og {tal(HEAT['loegten']['CN'])} {'hus er registreret' if HEAT['loegten']['CN'] == 1 else 'huse er registreret'} med naturgas. Danmarks Statistik opgør ikke Løgten for sig, så tallene er kommunetal for Aarhus Kommune."),
 "hundested": ("Fjernvarme i knap halvdelen af husene i Halsnæs Kommune",
  lambda: f"{tal(HEAT['hundested']['FJ'])} af de {tal(hs('hundested'))} beboede parcel- og rækkehuse i Halsnæs Kommune ({hp('hundested','FJ',1)}) har <strong>fjernvarme</strong>. {tal(HEAT['hundested']['VP'])} ({hp('hundested','VP',1)}) har <strong>varmepumpe</strong>, {tal(HEAT['hundested']['ELV'])} ({hp('hundested','ELV',1)}) elvarme, {tal(HEAT['hundested']['CN'])} ({hp('hundested','CN',1)}) naturgas og {tal(HEAT['hundested']['CO'])} ({hp('hundested','CO',1)}) oliefyr. På landsplan har {hp('dk','FJ',1)} fjernvarme. Danmarks Statistik opgør ikke Hundested for sig, så tallene er kommunetal for Halsnæs Kommune."),
})
VP_HEAT_SRC_NEW.update({"loegten": ["dst_bol102"], "hundested": ["dst_bol102"]})
VP_TOWNS.update({
 "loegten": [("Løgten og Skødstrup", "Løgten-Skødstrup Fjernvarmeværk; lokalt varmeværk på Bakketoften 7 i Skødstrup", ["lg_kred_lok"]),
             ("Lystrup", "Lystrup Fjernvarme", ["lg_kred_lok"]),
             ("Aarhus", "Kredsløb Fjernvarme", ["lg_fv"]),
             ("Tranbjerg", "Tranbjerg Varmeværk", ["lg_kred_lok"]),
             ("Malling", "Malling Varmeværk", ["lg_kred_lok"])],
 "hundested": [("Hundested", "Hundested Varme ApS; fjernvarme i Hundested by og nærmeste omegn", ["hnd_aars25"]),
               ("Lynæs", "Fjernvarmeprojekt vedtaget; de første husstande forventes tilsluttet i slutningen af 2027", ["hnf_lynaes"]),
               ("Frederiksværk", "Halsnæs Varme A/S", ["ft_aug26"]),
               ("Melby og Ølsted", "Områder med fjernvarme ifølge Halsnæs Forsyning", ["hnf_kan"])],
})
VP_TOWNS_NOTE.update({
 "loegten": "Løgten-Skødstrup Fjernvarmeværk forsyner Løgten og Skødstrup, mens Kredsløb og andre lokale værker forsyner resten af Aarhus Kommune. Se på din varmeregning, hvilket selskab du er kunde hos. Opvarmningstallene er kommunetal for Aarhus Kommune.",
 "hundested": "Hundested Varme ApS, en del af Halsnæs Forsyning, står for fjernvarmen i Hundested by og nærmeste omegn, mens Halsnæs Varme A/S forsyner bl.a. Frederiksværk. Se på din varmeregning, hvilket selskab du er kunde hos. Opvarmningstallene er kommunetal for Halsnæs Kommune.",
})
VP_XFAQ.update({
 "hundested": [("Hvor mange huse i Halsnæs Kommune har elvarme?", lambda: f"{tal(HEAT['hundested']['ELV'])} af {tal(hs('hundested'))} beboede parcel- og rækkehuse ({hp('hundested','ELV',1)}) har elvarme ifølge Danmarks Statistik, 2026. Tallet gælder hele kommunen, ikke kun Hundested.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "loegten": [("<strong>Fremtidens fjernvarme:</strong> Aarhus Kommunes Energiplan 2026-2046 beskriver, hvor og hvordan fjernvarmen skal udbygges i kommunen, og suppleres af Kredsløbs plan for, hvordan fjernvarmen skal produceres i fremtiden.", ["lg_ep"]),
              ("<strong>Varmepumpeanlæg ved Skødstrup:</strong> for at erstatte fjernvarmen fra Studstrupværket, når Kredsløbs aftale med Ørsted udløber i 2030, planlægger Kredsløb et luft til vand-varmepumpeanlæg på 60 MW ved Skødstrup. Det skal kun køre i vinterhalvåret.", ["lg_vp25"]),
              ("<strong>Kredsløbs varme i 2025:</strong> i hele Kredsløbs forsyning blev 44 % af varmen produceret af træpiller, 25 % af affald inkl. biogas og 23 % af halm og flis. 5 % var baseret på el, 3 % var brændselsfrit og 1 % olie.", ["lg_kred_miljo"])],
 "hundested": [("<strong>Varmepumper fylder mere:</strong> Hundested Varme ApS skriver i årsrapporten for 2025, at fordelingen af brændslet ændrede sig væsentligt i forhold til 2024: produktionen med varmepumpe steg 82 %, naturgas faldt 54 %, flis faldt 13 %, og solvarme steg 3 %. Varmepumpe 3 blev endeligt afleveret og indgår i driften.", ["hnd_aars25"]),
              ("<strong>Overskudsvarme fra et varehus:</strong> selskabet har indgået en aftale om at købe 500-900 MWh overskudsvarme om året fra kølingen i Meny i Hundested, svarende til ca. 27-50 standardhusstandes årlige varmeforbrug.", ["hnd_aars25"]),
              ("<strong>Formål:</strong> selskabets formål er at varetage fjernvarmeforsyningen i Hundested by og nærmeste omegn.", ["hnd_aars25"])],
})
FV_SHARE.update({
 "loegten": lambda: f"I Aarhus Kommune har {hp('loegten','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('loegten','VP',1)} har varmepumpe og {hp('loegten','CO',1)} oliefyr. Tallene er kommunetal for hele Aarhus Kommune.",
 "hundested": lambda: f"I Halsnæs Kommune har {hp('hundested','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme, mod {hp('dk','FJ',1)} på landsplan, mens {hp('hundested','VP',1)} har varmepumpe og {hp('hundested','ELV',1)} elvarme. Tallene er kommunetal for hele Halsnæs Kommune.",
})
FV_SOURCES_H.update({"loegten": "Fremtidens fjernvarme og varmepumpeanlægget ved Skødstrup", "hundested": "Varmepumper og overskudsvarme i Hundesteds fjernvarme"})
_reg_age_old48 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "loegten":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Aarhus Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['2000+'])} ({pct(B['2000+'], t)}) i 2000 eller senere. Tallene er kommunetal. Aarhus Kommune anbefaler, at du først undersøger lokalplan, byplanvedtægt og tinglyste servitutter.", ["lg_sol"])
    if c == "hundested":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Halsnæs Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) før 1960. Tallene er kommunetal. Halsnæs Kommune skriver, at det er dit ansvar at sikre, at solcelleanlægget overholder gældende lokalplaner, bygningsreglement og tinglyste deklarationer.", ["hn_sol"])
    return _reg_age_old48(c, kommune)


# ---------- tjek af sammenlignende udsagn: bygget fejler, hvis en ny by gør et udsagn forkert ----------
_PVs = lambda c: PV[c]["syd"]; _rt = lambda k: (lambda c: ROOF[c]["T"][k] / ROOF[c]["tot"]); _hf = lambda k: (lambda c: HEAT[c][k] / hs(c)); _sb = lambda k: (lambda c: STOCK[c]["B"][k] / STOCK[c]["tot"])

# ---------- daglig by-rutine 19. dec. 2026: Hørning (Skanderborg Kommune, kommunekode 746 delt med Skanderborg og Galten) og Hadsten (Favrskov Kommune, kommunekode 710 delt med Hinnerup) ----------
SOL_ORDER.update({
 "hoerning": ["tage", "boliger", "produktion", "lokalt", "guides", "faq"],
 "hadsten": ["lokalt", "produktion", "boliger", "tage", "faq", "guides"],
})
VP_ORDER.update({
 "hoerning": ["lokalt", "opvarmning", "pris", "lokale-byer", "guides", "faq"],
 "hadsten": ["pris", "opvarmning", "lokale-byer", "lokalt", "faq", "guides"],
})
FV_ORDER.update({
 "hoerning": ["varmekilder", "priser", "status", "andel", "billigst", "faq"],
 "hadsten": ["priser", "varmekilder", "status", "billigst", "andel", "faq"],
})
SOL_PROD.update({
 "hoerning": ("Solindstråling ved Hørnings egne koordinater",
  lambda: f"PVGIS 5.3 er kørt for et punkt midt i Hørning, uafhængigt af Skanderborg og Galten. Et sydvendt tag med 35° hældning giver ca. {tal(PV['hoerning']['syd'])} kWh pr. kWp om året, altså ca. {tal(PV['hoerning']['syd']*6)} kWh for 6 kWp. På østvendte tage lander udbyttet omkring {tal(PV['hoerning']['oest'])} kWh pr. kWp og på vestvendte omkring {tal(PV['hoerning']['vest'])} kWh pr. kWp. Den optimale taghældning er {tal(PV['hoerning']['opt_angle'])}° med ca. {tal(PV['hoerning']['opt'])} kWh pr. kWp. Topmåneden er {_MN[max(range(12), key=lambda i: PV['hoerning']['months'][i])]} med ca. {tal(max(PV['hoerning']['months']))} kWh pr. kWp, mens {_MN[min(range(12), key=lambda i: PV['hoerning']['months'][i])]} giver ca. {tal(min(PV['hoerning']['months']))} kWh pr. kWp."),
 "hadsten": ("Hvor meget giver solceller i Hadsten?",
  lambda: f"Beregningen i PVGIS 5.3 gælder selve Hadstens koordinater og giver ca. {tal(PV['hadsten']['syd'])} kWh pr. kWp om året for et sydvendt tag i 35° hældning – svarende til ca. {tal(PV['hadsten']['syd']*6)} kWh fra et 6 kWp-anlæg. Østvendte tage giver ca. {tal(PV['hadsten']['oest'])} kWh pr. kWp og vestvendte ca. {tal(PV['hadsten']['vest'])} kWh pr. kWp. Med optimal hældning på {tal(PV['hadsten']['opt_angle'])}° når produktionen ca. {tal(PV['hadsten']['opt'])} kWh pr. kWp. Fra april til september høstes ca. {tal(sum(PV['hadsten']['months'][3:9]))} kWh pr. kWp, mod blot ca. {tal(PV['hadsten']['months'][11])} kWh pr. kWp i december."),
})
SOL_PROD_SRC_NEW.update({"hoerning": ["pv_hoerning", "pvo_hoerning", "pvv_hoerning"], "hadsten": ["pv_hadsten", "pvo_hadsten", "pvv_hadsten"]})
SOL_ROOF.update({
 "hoerning": ("Fibercement, tegl og cementsten i Skanderborg Kommune",
  lambda: f"Danmarks Statistik opgør ikke tagmaterialer for Hørning alene, så tallene gælder alle {tal(ROOF['hoerning']['tot'])} parcel- og rækkehusbygninger i Skanderborg Kommune. Her ligger <strong>fibercement inkl. asbest</strong> øverst med {rp('hoerning','06')}, tæt fulgt af <strong>tegl</strong> ({rp('hoerning','10')}) og <strong>cementsten</strong> ({rp('hoerning','08')}). Flade tage udgør {rp('hoerning','02')} og tagpap med hældning {rp('hoerning','04')}. Det er de samme kommunetal som på siderne for Skanderborg og Galten. Ældre fibercementtage fra før 1990 kan indeholde asbest.",
  ["dst_bygb50", "bolius_asb"]),
 "hadsten": ("Over hvert tredje hus i Favrskov Kommune har fibercementtag",
  lambda: f"Tagtallene kommer fra Danmarks Statistik på kommuneniveau og dækker de {tal(ROOF['hadsten']['tot'])} parcel- og rækkehusbygninger i hele Favrskov Kommune – samme grundlag som på Hinnerup-siden. <strong>Fibercement inkl. asbest</strong> er den mest udbredte tagtype med {rp('hadsten','06')}, efterfulgt af <strong>cementsten</strong> med {rp('hadsten','08')} og <strong>tegl</strong> med {rp('hadsten','10')}. Tagpap med hældning dækker {rp('hadsten','04')} og flade tage {rp('hadsten','02')}. Har dit hus et fibercementtag fra før 1990, skal du regne med mulig asbest før montage.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "hoerning": lambda: f"Selve Hørning har {tal(TOWNS['hoerning'][0][1])} indbyggere pr. 1. januar 2026 og er dermed den tredjestørste by i Skanderborg Kommune efter Skanderborg ({tal(town('hoerning','Skanderborg'))}) og Galten ({tal(town('hoerning','Galten'))}), men foran Ry ({tal(town('hoerning','Ry'))}). Boligtallene gælder derimod hele Skanderborg Kommune, hvor der er {tal(STOCK['hoerning']['tot'])} beboede parcel- og rækkehuse: {pct(STOCK['hoerning']['parcel'], STOCK['hoerning']['tot'])} parcelhuse og {pct(STOCK['hoerning']['raekke'], STOCK['hoerning']['tot'])} række-, kæde- og dobbelthuse. {pct(STOCK['hoerning']['ejer'], STOCK['hoerning']['tot'])} er ejerboliger, og {pct(STOCK['hoerning']['B']['2000+'], STOCK['hoerning']['tot'])} er bygget i 2000 eller senere.",
 "hadsten": lambda: f"Hadsten tæller {tal(TOWNS['hadsten'][0][1])} indbyggere pr. 1. januar 2026 – kun 77 færre end Hinnerup ({tal(town('hadsten','Hinnerup'))}) og klart over Hammel ({tal(town('hadsten','Hammel'))}). Boligmassen opgøres samlet for Favrskov Kommune med {tal(STOCK['hadsten']['tot'])} beboede parcel- og rækkehuse, hvoraf {pct(STOCK['hadsten']['parcel'], STOCK['hadsten']['tot'])} er parcelhuse og {pct(STOCK['hadsten']['raekke'], STOCK['hadsten']['tot'])} rækkehuse. {pct(STOCK['hadsten']['B']['1960-1979'], STOCK['hadsten']['tot'])} er opført i 1960-79 og {pct(STOCK['hadsten']['B']['før 1960'], STOCK['hadsten']['tot'])} før 1960, og {pct(STOCK['hadsten']['ejer'], STOCK['hadsten']['tot'])} er ejerboliger.",
})
SOL_HOMES_SRC_NEW.update({"hoerning": ["dst_by3", "dst_bol101"], "hadsten": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"hoerning": "Hørning er tredjestørste by i Skanderborg Kommune", "hadsten": "Hadsten ligger næsten side om side med Hinnerup"})
SOL_XFAQ.update({
 "hoerning": [("Hvor mange indbyggere bor der i Hørning?", lambda: f"Der bor {tal(TOWNS['hoerning'][0][1])} indbyggere i Hørning ifølge Danmarks Statistik (BY3, 1. januar 2026). Det gør Hørning til tredjestørste by i Skanderborg Kommune efter Skanderborg ({tal(town('hoerning','Skanderborg'))}) og Galten ({tal(town('hoerning','Galten'))}).", ["dst_by3"]),
              ("Er bolig- og tagtallene kun for Hørning?", lambda: f"Nej. Indbyggertallet og PVGIS-solindstrålingen er Hørnings egne, mens Danmarks Statistiks tal for boligmasse ({tal(STOCK['hoerning']['tot'])} parcel- og rækkehuse) og tage gælder hele Skanderborg Kommune.", ["dst_bol101", "dst_by3"])],
 "hadsten": [("Hvor mange bor i Hadsten?", lambda: f"Hadsten har {tal(TOWNS['hadsten'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026) og er den næststørste by i Favrskov Kommune lige efter Hinnerup ({tal(town('hadsten','Hinnerup'))}).", ["dst_by3"]),
             ("Gælder boligtallene kun for Hadsten?", lambda: f"Nej. Folketallet og PVGIS-beregningen gælder selve Hadsten, mens Danmarks Statistik kun opgør boliger ({tal(STOCK['hadsten']['tot'])} parcel- og rækkehuse) og tagmaterialer samlet for hele Favrskov Kommune.", ["dst_bol101", "dst_by3"])],
})
VP_HEAT.update({
 "hoerning": ("Opvarmningen i Skanderborg Kommune: 67,9 % har fjernvarme",
  lambda: f"Danmarks Statistiks opvarmningstal dækker hele Skanderborg Kommune og ikke Hørning alene. Ud af {tal(hs('hoerning'))} beboede parcel- og rækkehuse i kommunen har {tal(HEAT['hoerning']['FJ'])} ({hp('hoerning','FJ',1)}) <strong>fjernvarme</strong>, mens {tal(HEAT['hoerning']['VP'])} ({hp('hoerning','VP',1)}) bruger <strong>varmepumpe</strong>. Derudover har {tal(HEAT['hoerning']['CN'])} naturgas ({hp('hoerning','CN',1)}), {tal(HEAT['hoerning']['CA'])} anden centralvarme, {tal(HEAT['hoerning']['CO'])} olie og {tal(HEAT['hoerning']['ELV'])} elvarme."),
 "hadsten": ("To ud af tre huse i Favrskov Kommune har fjernvarme",
  lambda: f"Opvarmningstallene er kommunetal for hele Favrskov Kommune, ikke kun Hadsten. Af de {tal(hs('hadsten'))} beboede parcel- og rækkehuse har {tal(HEAT['hadsten']['FJ'])} ({hp('hadsten','FJ',1)}) <strong>fjernvarme</strong> og {tal(HEAT['hadsten']['VP'])} ({hp('hadsten','VP',1)}) <strong>varmepumpe</strong>. {tal(HEAT['hadsten']['CA'])} har anden centralvarme (bl.a. pille- eller halmfyr), {tal(HEAT['hadsten']['CN'])} naturgas ({hp('hadsten','CN',1)}), {tal(HEAT['hadsten']['CO'])} olie og {tal(HEAT['hadsten']['ELV'])} elvarme."),
})
VP_HEAT_SRC_NEW.update({"hoerning": ["dst_bol102"], "hadsten": ["dst_bol102"]})
VP_TOWNS.update({
 "hoerning": [("Hørning", "Skanderborg-Hørning Fjernvarme; ny varmecentral på Hvidkildevej 3 styrker forsyningen til Hørning og Stilling", ["hoer_vc", "hoer_skfj"]),
              ("Skanderborg og Stilling", "forsynes af samme selskab, Skanderborg-Hørning Fjernvarme", ["hoer_fakta", "hoer_vc"]),
              ("Galten og Ry", "egne varmeværker i den øvrige del af Skanderborg Kommune", ["ft_aug26"]),
              ("Landsbyer og landzone", "uden for fjernvarmeområderne er varmepumpe eller jordvarme kommunens alternativ", ["hoer_varme"])],
 "hadsten": [("Hadsten", "Hadsten Varmeværk a.m.b.a.; ny 8 MW varmepumpe på Toftegårdsvej 30b planlagt til drift april 2027", ["had_vp", "had_p27"]),
             ("Hadbjerg og Selling", "forsynet via ledningen under jernbanen fra Hadsten Varmeværk", ["had_p26"]),
             ("Hinnerup og Hammel", "selvstændige varmeværker i de øvrige hovedbyer i Favrskov Kommune", ["ft_aug26"]),
             ("Landzone i Favrskov", "individuel varme som luft til vand-varmepumpe eller jordvarme via Byg og Miljø", ["had_skift", "had_jord"])],
})
VP_TOWNS_NOTE.update({
 "hoerning": "Skanderborg-Hørning Fjernvarme driver nettet i både Hørning, Stilling og Skanderborg, mens andre byer i kommunen har egne værker. Opvarmningstallene er kommunetal for hele Skanderborg Kommune.",
 "hadsten": "Hadsten Varmeværk forsyner Hadsten og oplandet mod Hadbjerg og Selling, mens Hinnerup, Hammel og Thorsø har egne værker i Favrskov Kommune. Opvarmningstallene er kommunetal for hele kommunen.",
})
VP_XFAQ.update({
 "hoerning": [("Hvor mange huse har varmepumpe i Hørnings kommune?", lambda: f"I hele Skanderborg Kommune har {tal(HEAT['hoerning']['VP'])} af {tal(hs('hoerning'))} beboede parcel- og rækkehuse ({hp('hoerning','VP',1)}) varmepumpe ifølge Danmarks Statistik 2026. Der findes ikke særskilte BBR-opvarmningstal for Hørning by.", ["dst_bol102"])],
 "hadsten": [("Hvor mange boliger i Favrskov Kommune har fjernvarme og varmepumpe?", lambda: f"Ifølge Danmarks Statistik 2026 har {tal(HEAT['hadsten']['FJ'])} ({hp('hadsten','FJ',1)}) af de {tal(hs('hadsten'))} beboede parcel- og rækkehuse i Favrskov Kommune fjernvarme og {tal(HEAT['hadsten']['VP'])} ({hp('hadsten','VP',1)}) varmepumpe. Tallene gælder hele kommunen, ikke kun Hadsten.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "hoerning": [("<strong>86,20 % vedvarende energi i 2025:</strong> Skanderborg-Hørning Fjernvarmes deklaration for 2025 viser grøn CO2-rangering (lavere udledning end en luft til vand-varmepumpe), primært baseret på lokalt produceret flis og en stor eldrevet varmepumpe.", ["hoer_dek25", "hoer_fakta"]),
              ("<strong>Ny varmecentral på Hvidkildevej 3:</strong> anlægget bygges med en 30 MW elkedel, en 6 MW varmepumpe og en 10.000 m³ akkumuleringstank til Hørning og Stilling, hvor ca. halvdelen af elforbruget er afbrydeligt.", ["hoer_vc"]),
              ("<strong>Takstændring 2027:</strong> forbrugsbidraget stiger 2,5 % fra 1. januar 2027 til 597,00 kr. pr. MWh inkl. moms og effektbidraget til 15,63 kr. pr. m² inkl. moms.", ["hoer_p27", "hoer_takst27"])],
 "hadsten": [("<strong>Halm og gas i 2026:</strong> halm er det primære brændsel hos Hadsten Varmeværk, men en nedslidt halmkedel og kapacitetsbegrænsning under jernbanen mod Hadbjerg og Selling har øget gasforbruget i kolde perioder.", ["had_p26"]),
             ("<strong>8 MW varmepumpe i april 2027:</strong> værket fik 28. august 2026 byggegodkendelse til en 8 MW varmepumpe på Toftegårdsvej 30b, som skal fortrænge en stor del af spidsbelastningsgassen.", ["had_vp", "had_p27"]),
             ("<strong>Næste etape i 2028:</strong> i 2028 forventes både et nyt halmkedelanlæg og en ny elkedel at stå klar.", ["had_p27"])],
})
FV_SHARE.update({
 "hoerning": lambda: f"I Skanderborg Kommune har {hp('hoerning','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme mod {hp('dk','FJ',1)} på landsplan, mens {hp('hoerning','VP',1)} har varmepumpe og {hp('hoerning','CN',1)} naturgas. Tallene er kommunetal for hele Skanderborg Kommune.",
 "hadsten": lambda: f"I Favrskov Kommune har {hp('hadsten','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme mod {hp('dk','FJ',1)} på landsplan, mens {hp('hadsten','VP',1)} har varmepumpe og {hp('hadsten','CN',1)} naturgas. Tallene er kommunetal for hele Favrskov Kommune.",
})
FV_SOURCES_H.update({"hoerning": "Flis, grøn deklaration og ny varmecentral på Hvidkildevej 3", "hadsten": "Fra halm og spidsbelastningsgas til 8 MW varmepumpe i 2027"})
_reg_age_old49 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "hoerning":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Skanderborg Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['2000+'])} ({pct(B['2000+'], t)}) i 2000 eller senere. Tallene er kommunetal for hele Skanderborg Kommune. Tjek kommunens netkort for lokalplaner, deklarationer og bevaringsværdige bygninger før opsætning.", ["hoer_sol"])
    if c == "hadsten":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Favrskov Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) før 1960. Tallene er kommunetal for hele Favrskov Kommune. Husk at melde solceller og solvarme til kommunen via Byg og Miljø eller Digital Post, så BBR bliver opdateret.", ["had_skift"])
    return _reg_age_old49(c, kommune)


# ---------- daglig by-rutine 20. dec. 2026: Sorø (egen kommunekode 340) og Ribe (Esbjerg Kommune, kommunekode 561 delt med Esbjerg) ----------
SOL_ORDER.update({
 "soroe": ["boliger", "lokalt", "produktion", "tage", "guides", "faq"],
 "ribe": ["tage", "produktion", "lokalt", "boliger", "faq", "guides"],
})
VP_ORDER.update({
 "soroe": ["opvarmning", "pris", "lokalt", "lokale-byer", "guides", "faq"],
 "ribe": ["lokale-byer", "lokalt", "opvarmning", "pris", "faq", "guides"],
})
FV_ORDER.update({
 "soroe": ["priser", "andel", "status", "varmekilder", "billigst", "faq"],
 "ribe": ["status", "priser", "varmekilder", "billigst", "andel", "faq"],
})
SOL_PROD.update({
 "soroe": ("Midtsjællandsk sol: PVGIS-tal for Sorø",
  lambda: f"For Sorøs koordinater beregner PVGIS 5.3 ca. {tal(PV['soroe']['syd'])} kWh pr. kWp om året på et sydvendt tag i 35° hældning, altså ca. {tal(PV['soroe']['syd']*6)} kWh for 6 kWp. Vestvendte tage giver ca. {tal(PV['soroe']['vest'])} kWh pr. kWp mod ca. {tal(PV['soroe']['oest'])} kWh pr. kWp mod øst. Den optimale hældning er {tal(PV['soroe']['opt_angle'])}° med ca. {tal(PV['soroe']['opt'])} kWh pr. kWp. Halvåret april til september leverer ca. {tal(sum(PV['soroe']['months'][3:9]))} kWh pr. kWp, mens {_MN[min(range(12), key=lambda i: PV['soroe']['months'][i])]} kun giver ca. {tal(min(PV['soroe']['months']))} kWh pr. kWp."),
 "ribe": ("Solindstråling ved Vadehavet: PVGIS-tal for selve Ribe",
  lambda: f"PVGIS 5.3 er kørt for Ribes egne koordinater, særskilt fra Esbjerg. Et sydvendt tag med 35° hældning giver ca. {tal(PV['ribe']['syd'])} kWh pr. kWp om året, eller ca. {tal(PV['ribe']['syd']*6)} kWh for et 6 kWp-anlæg. Her klarer vestvendte tage sig mærkbart bedre end østvendte: ca. {tal(PV['ribe']['vest'])} mod ca. {tal(PV['ribe']['oest'])} kWh pr. kWp. Ved optimal hældning på {tal(PV['ribe']['opt_angle'])}° når produktionen ca. {tal(PV['ribe']['opt'])} kWh pr. kWp, med top i {_MN[max(range(12), key=lambda i: PV['ribe']['months'][i])]} (ca. {tal(max(PV['ribe']['months']))} kWh pr. kWp) og bund i {_MN[min(range(12), key=lambda i: PV['ribe']['months'][i])]} (ca. {tal(min(PV['ribe']['months']))} kWh pr. kWp)."),
})
SOL_PROD_SRC_NEW.update({"soroe": ["pv_soroe", "pvo_soroe", "pvv_soroe"], "ribe": ["pv_ribe", "pvo_ribe", "pvv_ribe"]})
SOL_ROOF.update({
 "soroe": ("Fibercement topper tagene i Sorø Kommune",
  lambda: f"Ud af de {tal(ROOF['soroe']['tot'])} parcel- og rækkehusbygninger i Sorø Kommune har {rp('soroe','06')} <strong>fibercement inkl. asbest</strong>, {rp('soroe','10')} <strong>tegl</strong> og {rp('soroe','08')} <strong>cementsten</strong>. Metalplader tegner sig for {rp('soroe','16')}, flade tage for {rp('soroe','02')} og tagpap med hældning for {rp('soroe','04')}. På huse med fibercementtag fra før 1990 bør du altid afklare asbest før montering.",
  ["dst_bygb50", "bolius_asb"]),
 "ribe": ("Tegl og cementsten dækker seks ud af ti tage i Esbjerg Kommune",
  lambda: f"Danmarks Statistik opgør tagmaterialer samlet for hele Esbjerg Kommune ({tal(ROOF['ribe']['tot'])} parcel- og rækkehusbygninger), ikke for Ribe alene. Her ligger <strong>tegl</strong> øverst med {rp('ribe','10')}, tæt fulgt af <strong>cementsten</strong> ({rp('ribe','08')}) og <strong>fibercement inkl. asbest</strong> ({rp('ribe','06')}). Flade tage udgør {rp('ribe','02')} og tagpap med hældning {rp('ribe','04')}. Det er de samme kommunetal som på Esbjerg-siden; ældre fibercementtage fra før 1990 kan indeholde asbest.",
  ["dst_bygb50", "bolius_asb"]),
})
SOL_HOMES.update({
 "soroe": lambda: f"Sorø by har {tal(TOWNS['soroe'][0][1])} indbyggere pr. 1. januar 2026 og er kommunens største by foran Frederiksberg ({tal(town('soroe','Frederiksberg'))}), Dianalund ({tal(town('soroe','Dianalund'))}) og Stenlille ({tal(town('soroe','Stenlille'))}). Hele Sorø Kommune rummer {tal(STOCK['soroe']['tot'])} beboede parcel- og rækkehuse: {pct(STOCK['soroe']['parcel'], STOCK['soroe']['tot'])} parcelhuse og {pct(STOCK['soroe']['raekke'], STOCK['soroe']['tot'])} rækkehuse. {pct(STOCK['soroe']['B']['før 1960'], STOCK['soroe']['tot'])} er opført før 1960 og {pct(STOCK['soroe']['B']['1960-1979'], STOCK['soroe']['tot'])} i 1960-79, og {pct(STOCK['soroe']['ejer'], STOCK['soroe']['tot'])} er ejerboliger.",
 "ribe": lambda: f"Selve Ribe har {tal(TOWNS['ribe'][0][1])} indbyggere pr. 1. januar 2026 og er næststørste by i Esbjerg Kommune efter Esbjerg ({tal(town('ribe','Esbjerg'))}), men foran Bramming ({tal(town('ribe','Bramming'))}). Boligtallene gælder hele Esbjerg Kommune med {tal(STOCK['ribe']['tot'])} beboede parcel- og rækkehuse: {pct(STOCK['ribe']['parcel'], STOCK['ribe']['tot'])} parcelhuse og {pct(STOCK['ribe']['raekke'], STOCK['ribe']['tot'])} rækkehuse. {pct(STOCK['ribe']['B']['1960-1979'], STOCK['ribe']['tot'])} er fra 1960-79 og {pct(STOCK['ribe']['B']['før 1960'], STOCK['ribe']['tot'])} fra før 1960, og {pct(STOCK['ribe']['ejer'], STOCK['ribe']['tot'])} er ejerboliger.",
})
SOL_HOMES_SRC_NEW.update({"soroe": ["dst_by3", "dst_bol101"], "ribe": ["dst_by3", "dst_bol101"]})
SOL_HOMES_H.update({"soroe": "Mange ældre huse fra før 1960 i Sorø Kommune", "ribe": "Ribe er næststørste by i Esbjerg Kommune"})
SOL_XFAQ.update({
 "soroe": [("Hvor mange bor i Sorø?", lambda: f"Sorø by har {tal(TOWNS['soroe'][0][1])} indbyggere ifølge Danmarks Statistik (BY3, 1. januar 2026). De næste byer i Sorø Kommune er Frederiksberg ({tal(town('soroe','Frederiksberg'))}), Dianalund ({tal(town('soroe','Dianalund'))}) og Stenlille ({tal(town('soroe','Stenlille'))}).", ["dst_by3"])],
 "ribe": [("Hvor mange indbyggere har Ribe?", lambda: f"Ribe har {tal(TOWNS['ribe'][0][1])} indbyggere pr. 1. januar 2026 (Danmarks Statistik BY3) og er den næststørste by i Esbjerg Kommune efter Esbjerg ({tal(town('ribe','Esbjerg'))}).", ["dst_by3"]),
          ("Gælder bolig- og tagtallene på siden kun Ribe?", lambda: f"Nej. Folketallet og PVGIS-solindstrålingen er beregnet for selve Ribe, mens Danmarks Statistiks tal for boligmasse ({tal(STOCK['ribe']['tot'])} parcel- og rækkehuse) og tagmaterialer gælder hele Esbjerg Kommune.", ["dst_bol101", "dst_by3"])],
})
VP_HEAT.update({
 "soroe": ("Gas og varmepumper fylder mest i Sorø Kommune",
  lambda: f"I Sorø Kommune har {tal(HEAT['soroe']['CN'])} af de {tal(hs('soroe'))} beboede parcel- og rækkehuse ({hp('soroe','CN',1)}) <strong>naturgas</strong>, mens {tal(HEAT['soroe']['VP'])} ({hp('soroe','VP',1)}) allerede har <strong>varmepumpe</strong>. Kun {tal(HEAT['soroe']['FJ'])} ({hp('soroe','FJ',1)}) har <strong>fjernvarme</strong>, og dertil kommer {tal(HEAT['soroe']['CA'])} med anden centralvarme ({hp('soroe','CA',1)}), {tal(HEAT['soroe']['ELV'])} med elvarme og {tal(HEAT['soroe']['CO'])} med oliefyr."),
 "ribe": ("Otte ud af ti huse i Esbjerg Kommune har fjernvarme",
  lambda: f"Opvarmningstallene fra Danmarks Statistik er kommunetal for hele Esbjerg Kommune og ikke for Ribe alene. Af {tal(hs('ribe'))} beboede parcel- og rækkehuse har {tal(HEAT['ribe']['FJ'])} ({hp('ribe','FJ',1)}) <strong>fjernvarme</strong>, {tal(HEAT['ribe']['VP'])} ({hp('ribe','VP',1)}) har <strong>varmepumpe</strong>, {tal(HEAT['ribe']['CN'])} ({hp('ribe','CN',1)}) naturgas, {tal(HEAT['ribe']['CO'])} olie, {tal(HEAT['ribe']['CA'])} anden centralvarme og {tal(HEAT['ribe']['ELV'])} elvarme."),
})
VP_HEAT_SRC_NEW.update({"soroe": ["dst_bol102"], "ribe": ["dst_bol102"]})
VP_TOWNS.update({
 "soroe": [("Sorø by", "Sorø Fjernvarme (AffaldPlus) forsyner dele af byen og udbygger i etaper", ["sfv_priser", "sor_vplan"]),
           ("Frederiksberg og Dianalund", "udpegede områder i kommunens varmeplan – tjek status for din adresse på varmeplanskortet", ["sor_vplan"]),
           ("Øvrige byer og landzone", "udlagt til individuel forsyning, typisk luft til vand-varmepumpe eller vandret jordvarme", ["sor_vplan", "sor_skift"])],
 "ribe": [("Ribe by", "Ribe Fjernvarme Amba; uændret forbrugspris pr. MWh i 2027", ["rib_home", "rib_t27"]),
          ("Egebæk-Hviding og Vester Vedsted", "fjernvarmeprojektet blev stoppet 9. december 2025 – individuel varmepumpe er alternativet", ["rib_ehv"]),
          ("Esbjerg og Bramming", "forsynes af hhv. DIN Forsyning og Bramming Fjernvarme i resten af Esbjerg Kommune", ["ft_aug26"]),
          ("Landzone omkring Ribe", "uden for fjernvarmenettet er luft til vand-varmepumpe eller jordvarme det typiske valg", ["dst_bol102"])],
})
VP_TOWNS_NOTE.update({
 "soroe": "Kun 18,8 % af husene i Sorø Kommune har fjernvarme, og over halvdelen bruger naturgas, olie, træpiller eller varmepumpe. Tjek altid Sorø Kommunes varmeplanskort for din konkrete adresse.",
 "ribe": "Ribe Fjernvarme Amba driver det lokale net i Ribe, mens projektet mod Egebæk-Hviding og Vester Vedsted blev stoppet i december 2025. Opvarmningstallene er kommunetal for hele Esbjerg Kommune.",
})
VP_XFAQ.update({
 "soroe": [("Hvor mange huse i Sorø Kommune har stadig gas- eller oliefyr?", lambda: f"Ifølge Danmarks Statistik 2026 har {tal(HEAT['soroe']['CN'])} beboede parcel- og rækkehuse i Sorø Kommune naturgas ({hp('soroe','CN',1)}) og {tal(HEAT['soroe']['CO'])} har oliefyr ({hp('soroe','CO',1)}), mens {tal(HEAT['soroe']['VP'])} ({hp('soroe','VP',1)}) allerede har varmepumpe.", ["dst_bol102"])],
 "ribe": [("Hvor mange boliger i Esbjerg Kommune har varmepumpe?", lambda: f"I hele Esbjerg Kommune har {tal(HEAT['ribe']['VP'])} af {tal(hs('ribe'))} beboede parcel- og rækkehuse ({hp('ribe','VP',1)}) varmepumpe ifølge Danmarks Statistik 2026. Der findes ikke særskilte BBR-tal for Ribe alene.", ["dst_bol102"])],
})
FV_SOURCES.update({
 "soroe": [("<strong>Sorø Fjernvarme under AffaldPlus:</strong> prisen består af et variabelt forbrugsbidrag og et arealbaseret fast bidrag efter BBR-arealet samt motivationstarif ved returtemperatur under 35 °C eller over 45 °C.", ["sfv_priser"]),
           ("<strong>Prisændring 2027:</strong> fra 1. januar 2027 falder forbrugsbidraget fra 981 til 948,75 kr. pr. MWh inkl. moms, mens det faste bidrag (0-300 m²) hæves fra 35,96 til 46,82 kr. pr. m² – samlet ca. +5 %.", ["sfv_p27"])],
 "ribe": [("<strong>Fleksibelt produktionsmiks:</strong> Ribe Fjernvarme Amba udnytter biomasse, vindstrøm, industriel overskudsvarme (bl.a. fra lokal træemballageproduktion) og naturgas.", ["rib_dek"]),
          ("<strong>Uændret MWh-pris i 2027:</strong> forbrugsbidraget fastholdes på 627,50 kr. pr. MWh inkl. moms i 2027, mens fast abonnement og spidseffektbidrag justeres op.", ["rib_t26", "rib_t27"])],
})
FV_SHARE.update({
 "soroe": lambda: f"I Sorø Kommune har kun {hp('soroe','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme mod {hp('dk','FJ',1)} på landsplan, mens {hp('soroe','CN',1)} har naturgas og {hp('soroe','VP',1)} har varmepumpe.",
 "ribe": lambda: f"I Esbjerg Kommune har {hp('ribe','FJ',1)} af de beboede parcel- og rækkehuse fjernvarme mod {hp('dk','FJ',1)} på landsplan, mens {hp('ribe','VP',1)} har varmepumpe og {hp('ribe','CN',1)} naturgas. Tallene er kommunetal for hele Esbjerg Kommune.",
})
FV_SOURCES_H.update({"soroe": "Takststruktur og 2027-ændring hos Sorø Fjernvarme", "ribe": "Biomasse, vindstrøm og industriel overskudsvarme i Ribe"})
_reg_age_old50 = reg_age_note
def reg_age_note(c, kommune):
    s = STOCK[c]; B = s["B"]; t = s["tot"]
    if c == "soroe":
        return (f"{tal(B['før 1960'])} af de beboede parcel- og rækkehuse i Sorø Kommune ({pct(B['før 1960'], t)}) er opført før 1960, og {tal(B['1960-1979'])} ({pct(B['1960-1979'], t)}) i 1960-79. Især på ældre huse bør du tjekke Sorøkortet for fredninger, kulturmiljøer og lokalplaner før montering.", ["sor_sol"])
    if c == "ribe":
        return (f"{tal(B['1960-1979'])} af de beboede parcel- og rækkehuse i Esbjerg Kommune ({pct(B['1960-1979'], t)}) er opført i 1960-79, og {tal(B['før 1960'])} ({pct(B['før 1960'], t)}) før 1960. Tallene er kommunetal for hele Esbjerg Kommune. I Ribes ældre bydele bør du altid afklare bevarende lokalplan og SAVE-værdi før opsætning.", ["rib_ve"])
    return _reg_age_old50(c, kommune)

CLAIMS = [
# 06/12 2026: Hedehusene og Nyborg
 ("Hedehusene/Høje-Taastrup Kommune 76 pct. FJ, 10 pct. gas, 6 pct. VP, 5 pct. elvarme (vp-intro, vp-fakta, overskrift 'tre ud af fire')", round(100 * HEAT["hedehusene"]["FJ"] / hs("hedehusene")) == 76 and round(100 * HEAT["hedehusene"]["CN"] / hs("hedehusene")) == 10 and round(100 * HEAT["hedehusene"]["VP"] / hs("hedehusene")) == 6 and round(100 * HEAT["hedehusene"]["ELV"] / hs("hedehusene")) == 5 and 0.74 <= HEAT["hedehusene"]["FJ"] / hs("hedehusene") < 0.78),
 ("Hedehusene kommunetal: fibercement mest almindelige tag (overskrift)", max(ROOF["hedehusene"]["T"], key=lambda k: ROOF["hedehusene"]["T"][k]) == "06"),
 ("Hedehusene næsten halvdelen af husene fra 1960-79 (overskrift sol-homes)", 0.46 <= STOCK["hedehusene"]["B"]["1960-1979"] / STOCK["hedehusene"]["tot"] < 0.50),
 ("Hedehusene by er næststørst i kommunen efter Taastrup (sol-homes, FAQ)", TOWNS["hedehusene"][0][0] == "Hedehusene" and TOWNS["hedehusene"][1][0] == "Taastrup" and TOWNS["hedehusene"][0][1] < TOWNS["hedehusene"][1][1]),
 ("Nyborg 61 pct. FJ, 14 pct. gas, 10 pct. VP, 4 pct. olie, 2 pct. elvarme (vp-intro, vp-fakta, overskrift)", round(100 * HEAT["nyborg"]["FJ"] / hs("nyborg")) == 61 and round(100 * HEAT["nyborg"]["CN"] / hs("nyborg")) == 14 and round(100 * HEAT["nyborg"]["VP"] / hs("nyborg")) == 10 and round(100 * HEAT["nyborg"]["CO"] / hs("nyborg")) == 4 and round(100 * HEAT["nyborg"]["ELV"] / hs("nyborg")) == 2),
 ("Nyborg tegl, fibercement og cementsten dækker over 85 pct. af tagene (overskrift)", (ROOF["nyborg"]["T"]["06"] + ROOF["nyborg"]["T"]["08"] + ROOF["nyborg"]["T"]["10"]) / ROOF["nyborg"]["tot"] > 0.85 and sorted(ROOF["nyborg"]["T"], key=lambda k: -ROOF["nyborg"]["T"][k])[:3] == ["06", "10", "08"]),
 ("Nyborg syv ud af ti huse er parcelhuse (overskrift sol-homes)", 0.68 <= STOCK["nyborg"]["parcel"] / STOCK["nyborg"]["tot"] < 0.74),
# 05/12 2026: Vallensbæk og Solrød Strand
 ("Vallensbæk 43 pct. gas, 42 pct. FJ, 6 pct. VP, 7 pct. elvarme (vp-intro, vp-fakta, overskrift 'næsten lige')", round(100 * HEAT["vallensbaek"]["CN"] / hs("vallensbaek")) == 43 and round(100 * HEAT["vallensbaek"]["FJ"] / hs("vallensbaek")) == 42 and round(100 * HEAT["vallensbaek"]["VP"] / hs("vallensbaek")) == 6 and round(100 * HEAT["vallensbaek"]["ELV"] / hs("vallensbaek")) == 7),
 ("Vallensbæk cementsten+fibercement seks ud af ti, tegl under 10 pct. (overskrift)", 0.59 <= (ROOF["vallensbaek"]["T"]["06"] + ROOF["vallensbaek"]["T"]["08"]) / ROOF["vallensbaek"]["tot"] < 0.62 and ROOF["vallensbaek"]["T"]["10"] / ROOF["vallensbaek"]["tot"] < 0.10),
 ("Vallensbæk næsten to ud af tre huse fra 1960-79 (overskrift sol-homes)", 0.64 <= STOCK["vallensbaek"]["B"]["1960-1979"] / STOCK["vallensbaek"]["tot"] < 0.667),
 ("Solrød Strand 44 pct. FJ, 37 pct. gas, 11 pct. VP, 6 pct. elvarme (vp-intro, vp-fakta, overskrift)", round(100 * HEAT["solroed-strand"]["FJ"] / hs("solroed-strand")) == 44 and round(100 * HEAT["solroed-strand"]["CN"] / hs("solroed-strand")) == 37 and round(100 * HEAT["solroed-strand"]["VP"] / hs("solroed-strand")) == 11 and round(100 * HEAT["solroed-strand"]["ELV"] / hs("solroed-strand")) == 6),
 ("Solrød cementsten+fibercement knap to tredjedele (overskrift)", 0.62 <= (ROOF["solroed-strand"]["T"]["06"] + ROOF["solroed-strand"]["T"]["08"]) / ROOF["solroed-strand"]["tot"] < 0.667),
 ("Birkerød seks ud af ti gas og 15 pct. FJ (vp-intro, kommunetal Rudersdal)", round(100 * HEAT["birkeroed"]["CN"] / hs("birkeroed")) == 60 and round(100 * HEAT["birkeroed"]["FJ"] / hs("birkeroed")) == 15 and round(100 * HEAT["birkeroed"]["VP"] / hs("birkeroed")) == 18 and round(100 * HEAT["birkeroed"]["CO"] / hs("birkeroed")) == 3 and round(100 * HEAT["birkeroed"]["ELV"] / hs("birkeroed")) == 3),
 ("Birkerød næsten fire ud af ti tegl (overskrift)", 0.37 <= ROOF["birkeroed"]["T"]["10"] / ROOF["birkeroed"]["tot"] < 0.40),
 ("Farum 36 pct. FJ, 43 pct. gas, 15 pct. VP, 3 pct. elvarme (vp-intro, vp-fakta)", round(100 * HEAT["farum"]["FJ"] / hs("farum")) == 36 and round(100 * HEAT["farum"]["CN"] / hs("farum")) == 43 and round(100 * HEAT["farum"]["VP"] / hs("farum")) == 15 and round(100 * HEAT["farum"]["ELV"] / hs("farum")) == 3),

# 02/12 2026: Nørresundby og Ringsted
 ("Nørresundby/Aalborg Kommune 86,8 pct. FJ (vp-intro, FV-intro, overskrift 'næsten ni ud af ti')", round(10 * HEAT["noerresundby"]["FJ"] / hs("noerresundby")) == 9 and 0.86 <= HEAT["noerresundby"]["FJ"] / hs("noerresundby") < 0.87),
 ("Nørresundby kommunetal: fibercement mest almindelige tag (overskrift)", max(ROOF["noerresundby"]["T"], key=lambda k: ROOF["noerresundby"]["T"][k]) == "06"),
 ("Nørresundby by er næststørst i kommunen efter Aalborg (sol-homes)", TOWNS["noerresundby"][0][0] == "Aalborg" and TOWNS["noerresundby"][1][0] == "Nørresundby"),
 ("Ringsted ca. 34 pct. FJ, 21 pct. gas, 19 pct. VP (vp-intro, FV-intro, overskrift 'kun en tredjedel')", round(100 * HEAT["ringsted"]["FJ"] / hs("ringsted")) == 34 and round(100 * HEAT["ringsted"]["CN"] / hs("ringsted")) == 21 and round(100 * HEAT["ringsted"]["VP"] / hs("ringsted")) == 19),
 ("Ringsted fibercement, cementsten og tegl tilsammen over 80 pct. (overskrift)", (ROOF["ringsted"]["T"]["06"] + ROOF["ringsted"]["T"]["08"] + ROOF["ringsted"]["T"]["10"]) / ROOF["ringsted"]["tot"] > 0.80 and max(ROOF["ringsted"]["T"], key=lambda k: ROOF["ringsted"]["T"][k]) == "06"),
# 01/12 2026: Albertslund og Glostrup
 ("Albertslund 98 pct. FJ (vp-intro, FV-intro, overskrift '98 %'), og højeste FJ-andel (SOL/VP-tekst)", round(100 * HEAT["albertslund"]["FJ"] / hs("albertslund")) == 98 and top(_hf("FJ")) == "albertslund"),
 ("Albertslund næsten otte ud af ti rækkehuse og tre ud af fire fra 1960-79, højeste andel af begge (sol-intro, sol-homes)", 0.77 <= STOCK["albertslund"]["raekke"] / STOCK["albertslund"]["tot"] < 0.80 and 0.74 <= STOCK["albertslund"]["B"]["1960-1979"] / STOCK["albertslund"]["tot"] < 0.78 and top(lambda c: STOCK[c]["raekke"] / STOCK[c]["tot"]) == "albertslund" and top(_sb("1960-1979")) == "albertslund"),
 ("Albertslund mere end hvert andet tag fladt (overskrift), højeste andel", 0.50 < ROOF["albertslund"]["T"]["02"] / ROOF["albertslund"]["tot"] < 0.55 and top(_rt("02")) == "albertslund"),
 ("Albertslund laveste ejerandel (sol-homes) og 10 gasfyr, 48 varmepumper (vp-intro)", top(lambda c: STOCK[c]["ejer"] / STOCK[c]["tot"], rev=True) == "albertslund" and HEAT["albertslund"]["CN"] == 10 and HEAT["albertslund"]["VP"] == 48),
 ("Glostrup 45 pct. gas, 40 pct. FJ, 8 pct. varmepumpe, 85 pct. gas+FJ (vp-intro, FV-intro, overskrift)", round(100 * HEAT["glostrup"]["CN"] / hs("glostrup")) == 45 and round(100 * HEAT["glostrup"]["FJ"] / hs("glostrup")) == 40 and round(100 * HEAT["glostrup"]["VP"] / hs("glostrup")) == 8 and round(100 * (HEAT["glostrup"]["CN"] + HEAT["glostrup"]["FJ"]) / hs("glostrup")) == 85),
 ("Glostrup tegl mest almindelige tag og fibercement over hvert femte (overskrift)", max(ROOF["glostrup"]["T"], key=lambda k: ROOF["glostrup"]["T"][k]) == "10" and ROOF["glostrup"]["T"]["06"] / ROOF["glostrup"]["tot"] > 0.20),
# 30/11 2026: Hillerød og Herlev
 ("Hillerød ca. 57 pct. FJ (vp-intro, FV-intro, overskrift 'næsten seks ud af ti'), varmepumpe ca. lige så mange som gas", 0.57 <= HEAT["hilleroed"]["FJ"] / hs("hilleroed") < 0.60 and abs(HEAT["hilleroed"]["VP"] - HEAT["hilleroed"]["CN"]) / HEAT["hilleroed"]["CN"] < 0.03),
 ("Hillerød tegl+fibercement næsten seks ud af ti (overskrift)", 0.58 <= (ROOF["hilleroed"]["T"]["10"] + ROOF["hilleroed"]["T"]["06"]) / ROOF["hilleroed"]["tot"] < 0.60),
 ("Hillerød mere end hvert femte hus fra 2000 eller senere (sol-homes)", 0.20 <= STOCK["hilleroed"]["B"]["2000+"] / STOCK["hilleroed"]["tot"] < 0.22),
 ("Herlev ca. 52,5 pct. naturgas og mest udbredt (vp-intro, overskrift)", 0.525 <= HEAT["herlev"]["CN"] / hs("herlev") < 0.526 and max(HEAT["herlev"], key=lambda k: HEAT["herlev"][k]) == "CN"),
 ("Herlev 31 pct. FJ og 11 pct. varmepumpe (vp-intro, FV-intro)", round(100 * HEAT["herlev"]["FJ"] / hs("herlev")) == 31 and round(100 * HEAT["herlev"]["VP"] / hs("herlev")) == 11),
 ("Herlev fibercement mest udbredt tag og tegl ca. hvert femte (overskrift)", max(ROOF["herlev"]["T"], key=lambda k: ROOF["herlev"]["T"][k]) == "06" and 0.19 <= ROOF["herlev"]["T"]["10"] / ROOF["herlev"]["tot"] < 0.21),
 ("Herlev flere række- end parcelhuse og over 45 pct. fra 1960-79 (sol-homes)", STOCK["herlev"]["raekke"] > STOCK["herlev"]["parcel"] and STOCK["herlev"]["B"]["1960-1979"] / STOCK["herlev"]["tot"] > 0.45),
 ("Brøndby ca. 65 pct. FJ og ca. 25 pct. gas (vp-intro, FV-intro, overskrift 'to ud af tre')", 0.64 <= HEAT["broendby"]["FJ"] / hs("broendby") < 0.67 and 0.24 <= HEAT["broendby"]["CN"] / hs("broendby") < 0.26),
 ("Brøndby fibercement+cementsten næsten seks ud af ti (overskrift)", 0.58 <= (ROOF["broendby"]["T"]["06"] + ROOF["broendby"]["T"]["08"]) / ROOF["broendby"]["tot"] < 0.61),
 ("Taastrup kommune ca. 76 pct. FJ (vp-intro, overskrift 'tre ud af fire')", 0.75 <= HEAT["taastrup"]["FJ"] / hs("taastrup") < 0.77),
 ("Taastrup kommune over hvert tredje tag fibercement (overskrift)", 0.33 <= ROOF["taastrup"]["T"]["06"] / ROOF["taastrup"]["tot"] < 0.38),
 ("Taastrup kommune næsten halvdelen af husene fra 1960-79 (sol-homes)", 0.45 <= STOCK["taastrup"]["B"]["1960-1979"] / STOCK["taastrup"]["tot"] < 0.50),
 ("Tårnby ca. 72 pct. gas og ca. 5 pct. FJ (vp-intro, FV-intro, overskrift 'næsten tre ud af fire')", 0.70 <= HEAT["taarnby"]["CN"] / hs("taarnby") < 0.75 and round(100 * HEAT["taarnby"]["FJ"] / hs("taarnby")) == 5 and round(100 * HEAT["taarnby"]["CN"] / hs("taarnby")) == 72),
 ("Tårnby fibercement+tegl næsten to tredjedele (overskrift)", 0.60 <= (ROOF["taarnby"]["T"]["06"] + ROOF["taarnby"]["T"]["10"]) / ROOF["taarnby"]["tot"] < 0.67),
 ("Fredericia 86 pct. FJ, over otte ud af ti, næsten ingen gas (vp-intro, FV-intro, overskrift)", round(100 * HEAT["fredericia"]["FJ"] / hs("fredericia")) == 86 and HEAT["fredericia"]["CN"] / hs("fredericia") < 0.01),
 ("Fredericia mere end hvert tredje hus 1960-79 (overskrift)", STOCK["fredericia"]["B"]["1960-1979"] / STOCK["fredericia"]["tot"] > 1 / 3),
 ("Fredericia cementsten mest almindelig (SOL_XFAQ)", max(ROOF["fredericia"]["T"], key=lambda k: ROOF["fredericia"]["T"][k]) == "08"),
 ("Esbjerg top 18 PV (dynamisk tekst; løsnet 17/11 efter Nakskov/Assens)", rank(_PVs, "esbjerg") <= 47),  # løsnet 20/12 efter Sorø/Ribe (Esbjerg nr. 47); løsnet 18/12 efter Løgten/Hundested (Esbjerg nr. 46)  # løsnet 12/12 efter Jyllinge/Lystrup (Esbjerg nr. 45); løsnet 11/12 efter Brønderslev/Dragør (Esbjerg nr. 44); løsnet 10/12 efter Haslev/Frederiksværk (Esbjerg nr. 43); løsnet 09/12 efter Odder/Værløse (Esbjerg nr. 41); løsnet 08/12 efter Korsør/Grenaa (Esbjerg nr. 40); løsnet 03/12 efter Ishøj/Smørumnedre; løsnet 02/12 efter Nørresundby/Ringsted; løsnet 01/12 efter Albertslund/Glostrup; løsnet 29/11 efter Brøndby/Taastrup; løsnet 28/11 efter Tårnby/Fredericia; løsnet 27/11 efter Rødovre/Ballerup; løsnet 20/11 efter Rønne/Hobro, 23/11 efter Ebeltoft/Thisted
 ("Aalborg top 17 juni (dynamisk tekst; løsnet 17/11)", rank(lambda c: PV[c]["months"][5], "aalborg") <= 45),  # løsnet 20/12 efter Sorø/Ribe (Aalborg nr. 45); løsnet 19/12 efter Hørning/Hadsten (Aalborg nr. 44); løsnet 18/12 efter Løgten/Hundested (Aalborg nr. 43)  # løsnet 16/12 efter Sæby/Nykøbing Mors (Aalborg nr. 42);  # løsnet 15/12 efter Beder-Malling/Galten (Aalborg nr. 41);  # løsnet 12/12 efter Jyllinge/Lystrup (Aalborg nr. 40); løsnet 11/12 efter Brønderslev/Dragør (Aalborg nr. 39); løsnet 10/12 efter Haslev/Frederiksværk (Aalborg nr. 37); løsnet 09/12 efter Odder/Værløse (Aalborg nr. 35); løsnet 08/12 efter Korsør/Grenaa (Aalborg nr. 34); løsnet 06/12 efter Hedehusene/Nyborg (Aalborg nr. 32); løsnet 05/12 efter Vallensbæk/Solrød Strand; løsnet 02/12 efter Nørresundby/Ringsted; løsnet 01/12 efter Albertslund/Glostrup; løsnet 28/11 efter Tårnby/Fredericia; løsnet 23/11
 ("Odense top 4 tegl (dynamisk tekst; løsnet 13/11 efter Gladsaxe/Lyngby, 27/11 efter Rødovre)", rank(_rt("10"), "odense") <= 9), ("Aalborg top 5 fibercement (dynamisk tekst)", rank(_rt("06"), "aalborg") <= 13),  # løsnet 17/12 efter Nivå/Aars (Aalborg nr. 13);  # løsnet 16/12 efter Sæby/Nykøbing Mors (Aalborg nr. 12);  # løsnet 13/12 efter Struer/Støvring (Aalborg nr. 10); løsnet 11/12 efter Brønderslev (Aalborg nr. 9); løsnet 08/12 efter Korsør/Grenaa (Aalborg nr. 8); løsnet 23/11 efter Thisted
 ("Vejle ikke nr. 1 nyere huse", rank(_sb("2000+"), "vejle") > 1),
 ("Esbjerg top 6 1960-79 (dynamisk tekst; løsnet 26/11 efter Hørsholm, 27/11 efter Ballerup, 28/11 efter Tårnby/Fredericia, 29/11 efter Brøndby/Taastrup)", rank(_sb("1960-1979"), "esbjerg") <= 23),  # løsnet 17/12 efter Nivå/Aars (Esbjerg nr. 23);  # løsnet 14/12 efter Humlebæk/Grindsted (Esbjerg nr. 22);  # løsnet 11/12 efter Brønderslev/Dragør (Esbjerg nr. 21); løsnet 09/12 efter Odder/Værløse (Esbjerg nr. 20); løsnet 07/12 efter Ikast/Lillerød (Esbjerg nr. 19); løsnet 06/12 efter Hedehusene (deler kommunetal med Taastrup; Esbjerg nr. 18); løsnet 05/12 efter Vallensbæk/Solrød Strand; løsnet 04/12 efter Birkerød/Farum; løsnet 03/12 efter Ishøj/Smørumnedre; løsnet 01/12 efter Albertslund
 ("Aarhus flest huse", top(lambda c: STOCK[c]["tot"]) == "aarhus"), ("Aalborg næstflest huse efter Aarhus (tekst rettet 12/12: Lystrup har samme kommunetal som Aarhus, så kun byer med Aarhus Kommunes tal har flere)", all(STOCK[c]["tot"] <= STOCK["aalborg"]["tot"] for c in NAMES if STOCK[c]["tot"] < STOCK["aarhus"]["tot"]) and STOCK["aalborg"]["tot"] < STOCK["aarhus"]["tot"]),
 ("Horsens top 12 ejerandel (dynamisk tekst; løsnet 13/11, 25/11 efter Gentofte, 26/11 efter Hørsholm, 28/11 efter Tårnby, 30/11 efter Hillerød)", rank(_EJ, "horsens") <= 26),  # løsnet 19/12 efter Hørning/Hadsten (Horsens nr. 26); løsnet 15/12 efter Beder-Malling/Galten (Horsens nr. 25);  # løsnet 12/12 efter Jyllinge/Lystrup (Horsens nr. 24); løsnet 11/12 efter Brønderslev/Dragør (Horsens nr. 23); løsnet 09/12 efter Odder/Værløse (Horsens nr. 22); løsnet 07/12 efter Ikast/Lillerød (Horsens nr. 21); løsnet 05/12 efter Vallensbæk/Solrød Strand; løsnet 04/12 efter Birkerød/Farum; løsnet 03/12 efter Ishøj/Smørumnedre; løsnet 02/12 efter Ringsted; løsnet 30/11 efter Hillerød
 ("Odense top 3 FJ (dynamisk tekst; løsnet 25/11 efter Frederiksberg)", rank(_hf("FJ"), "odense") <= 3), ("Aarhus top 5 FJ (dynamisk tekst; løsnet 25/11 efter Frederiksberg)", rank(_hf("FJ"), "aarhus") <= 5),

 ("Viborg top 9 olie, Randers top 14 (dynamisk tekst; løsnet 17/11)", rank(_hf("CO"), "viborg") <= 20 and rank(_hf("CO"), "randers") <= 31),  # løsnet 20/12 efter Sorø/Ribe (Viborg nr. 20, Randers nr. 31); løsnet 17/12 efter Nivå/Aars (Randers nr. 30);  # løsnet 16/12 efter Sæby/Nykøbing Mors (Viborg nr. 19, Randers nr. 29);  # løsnet 13/12 efter Struer/Støvring (Viborg nr. 18, Randers nr. 28); løsnet 11/12 efter Brønderslev (Viborg nr. 17, Randers nr. 26); løsnet 10/12 efter Haslev/Frederiksværk (Randers nr. 25); løsnet 09/12 efter Odder/Værløse (Randers nr. 24); løsnet 02/12 efter Ringsted; løsnet 19/11 efter Middelfart/Tønder, 23/11 efter Ebeltoft/Thisted
 ("Næstved gas tæt på fjernvarme (overskrift)", abs(HEAT["naestved"]["CN"] - HEAT["naestved"]["FJ"]) / HEAT["naestved"]["FJ"] < 0.05),
 ("Sønderborg tre ud af fem FJ (overskrift)", 0.58 <= HEAT["soenderborg"]["FJ"] / hs("soenderborg") <= 0.62),
 ("Roskilde mere end hvert fjerde gas (overskrift)", HEAT["roskilde"]["CN"] / hs("roskilde") > 0.25),
 ("Holbæk top 10 gasfyr (overskrift 'Mange gasfyr' og dynamisk tekst; løsnet 26/11 efter Hørsholm/Hvidovre, 27/11 efter Ballerup/Rødovre, 28/11 efter Tårnby, 30/11 efter Herlev, 01/12 efter Albertslund) og under 10 % FJ (FV-intro 'under hvert tiende hus'; overskrift uden superlativ efter Tårnby)", rank(_hf("CN"), "holbaek") <= 16 and HEAT["holbaek"]["FJ"] / hs("holbaek") < 0.10),  # løsnet 11/12 efter Dragør (Holbæk nr. 16); løsnet 04/12 efter Birkerød/Farum (dynamisk tekst; overskriften «Mange gasfyr» uden rang)
 ("Køge halvdelen gas, top 5 gasfyr (overskrift, dynamisk tekst)", 0.47 <= HEAT["koege"]["CN"] / hs("koege") <= 0.53 and rank(_hf("CN"), "koege") <= 12),  # løsnet 11/12 efter Dragør (Køge nr. 12); løsnet 04/12 efter Birkerød/Farum; løsnet 30/11 efter Herlev; løsnet 26/11 efter Hørsholm, 27/11 efter Ballerup/Rødovre, 28/11 efter Tårnby
 ("Svendborg hvert fjerde FJ (overskrift)", 0.23 <= HEAT["svendborg"]["FJ"] / hs("svendborg") <= 0.27),
 ("Svendborg top 6 PV (dynamisk tekst; løsnet 17/11)", rank(_PVs, "svendborg") <= 8),  # løsnet 08/12 efter Korsør/Grenaa (Svendborg nr. 8)
 ("Faaborg hvert tredje FJ (tekst)", 0.32 <= HEAT["faaborg"]["FJ"] / hs("faaborg") <= 0.36),
 ("Aabenraa halvdelen FJ (tekst)", 0.48 <= HEAT["aabenraa"]["FJ"] / hs("aabenraa") <= 0.54),
 ("Aabenraa hvert ellevte elvarme (overskrift)", 0.085 <= HEAT["aabenraa"]["ELV"] / hs("aabenraa") <= 0.096),
 ("Aabenraa FJ tæt på landsgennemsnit (tekst)", abs(HEAT["aabenraa"]["FJ"] / hs("aabenraa") - HEAT["dk"]["FJ"] / hs("dk")) < 0.04),
 ("Herning næsten fire ud af fem FJ (overskrift)", 0.76 <= HEAT["herning"]["FJ"] / hs("herning") < 0.80),
 ("Greve over halvdelen gas (overskrift)", HEAT["greve"]["CN"] / hs("greve") > 0.50),
 ("Greve hvert fjerde FJ (tekst)", 0.22 <= HEAT["greve"]["FJ"] / hs("greve") <= 0.27),
 ("Hjørring næsten to ud af tre FJ (overskrift)", 0.60 <= HEAT["hjoerring"]["FJ"] / hs("hjoerring") < 0.667),
 ("Hjørring næsten halvdelen fibercement (overskrift)", 0.45 <= ROOF["hjoerring"]["T"]["06"] / ROOF["hjoerring"]["tot"] < 0.50),
 ("Holte/Rudersdal seks ud af ti gas (overskrift)", 0.57 <= HEAT["holte"]["CN"] / hs("holte") <= 0.63),
 ("Holte/Rudersdal 15 pct. FJ (tekst)", round(100 * HEAT["holte"]["FJ"] / hs("holte")) == 15),
 ("Nykøbing F. top 3 PV (overskrift 'blandt de solrigeste', dynamisk tekst; løsnet 17/11)", rank(_PVs, "nykoebing-falster") <= 4),
 ("Guldborgsund ingen gas, ELV og olie top 3 (overskrift, dynamisk tekst)", HEAT["nykoebing-falster"]["CN"] == 0 and rank(_hf("ELV"), "nykoebing-falster") <= 10 and rank(_hf("CO"), "nykoebing-falster") <= 5),  # løsnet 10/12 efter Frederiksværk (Guldborgsund nr. 9 på elvarme; teksten er dynamisk); løsnet 19/11 efter Tønder, 23/11 efter Ebeltoft  # løsnet 18/12 efter Løgten/Hundested (nr. 10)
 ("Guldborgsund mere end hvert tiende elvarme, næsten lige så mange olie (tekst)", HEAT["nykoebing-falster"]["ELV"] / hs("nykoebing-falster") > 0.10 and 0.85 <= HEAT["nykoebing-falster"]["CO"] / HEAT["nykoebing-falster"]["ELV"] < 1),
 ("Guldborgsund 57 pct. FJ (tekst)", round(100 * HEAT["nykoebing-falster"]["FJ"] / hs("nykoebing-falster")) == 57),
 ("Guldborgsund fibercement og tegl de to største tagtyper (overskrift)", sorted(ROOF["nykoebing-falster"]["T"], key=lambda k: -ROOF["nykoebing-falster"]["T"][k])[:2] == ["06", "10"]),
 ("Haderslev fire ud af ti FJ, hvert fjerde gas (overskrift)", 0.38 <= HEAT["haderslev"]["FJ"] / hs("haderslev") <= 0.42 and 0.23 <= HEAT["haderslev"]["CN"] / hs("haderslev") <= 0.27),
 ("Haderslev tre tagtyper 25-30 pct. (overskrift)", all(0.25 <= ROOF["haderslev"]["T"][k] / ROOF["haderslev"]["tot"] <= 0.30 for k in ("06", "10", "08"))),
 ("Frederikshavn næsten to ud af tre FJ (overskrift/intro)", 0.62 <= HEAT["frederikshavn"]["FJ"] / hs("frederikshavn") <= 0.665),
 ("Frederikshavn over fire ud af ti fibercement (overskrift)", 0.40 < ROOF["frederikshavn"]["T"]["06"] / ROOF["frederikshavn"]["tot"] < 0.50),
 ("Frederikshavn maj/juni/juli næsten lige (overskrift)", max(PV["frederikshavn"]["months"][4:7]) / min(PV["frederikshavn"]["months"][4:7]) < 1.08),
 ("Hedensted hvert femte VP og hvert femte gas (overskrift/intro)", all(0.18 <= HEAT["hedensted"][k] / hs("hedensted") <= 0.22 for k in ("VP", "CN"))),
 ("Hedensted cementsten mest udbredte tag (overskrift)", sorted(ROOF["hedensted"]["T"], key=lambda k: -ROOF["hedensted"]["T"][k])[0] == "08"),
 ("Hedensted 36 pct. FJ (intro)", round(100 * HEAT["hedensted"]["FJ"] / hs("hedensted")) == 36),
 ("Hedensted øst og vest næsten ens (FAQ)", abs(PV["hedensted"]["oest"] - PV["hedensted"]["vest"]) / PV["hedensted"]["syd"] < 0.03),
 ("Ringkøbing oliefyr over landsgennemsnit (overskrift)", HEAT["ringkoebing"]["CO"] / hs("ringkoebing") > HEAT["dk"]["CO"] / hs("dk")),
 ("Ringkøbing tre ud af fem FJ (overskrift/intro)", 0.58 <= HEAT["ringkoebing"]["FJ"] / hs("ringkoebing") <= 0.62),
 ("Ringkøbing fibercement, cementsten og tegl de tre største tagtyper (overskrift)", sorted(ROOF["ringkoebing"]["T"], key=lambda k: -ROOF["ringkoebing"]["T"][k])[:3] == ["06", "08", "10"]),
 ("Helsingør flere naturgas end FJ (overskrift/intro)", HEAT["helsingoer"]["CN"] > HEAT["helsingoer"]["FJ"]),
 ("Helsingør næsten fire ud af ti naturgas (intro)", 0.35 <= HEAT["helsingoer"]["CN"] / hs("helsingoer") < 0.40),
 ("Helsingør 36 pct. FJ (FV-intro)", round(100 * HEAT["helsingoer"]["FJ"] / hs("helsingoer")) == 36),
 ("Helsingør mange flade tage: over landsgennemsnit (overskrift)", _FLs("helsingoer") > _FLs("dk")),
 ("Helsingør mange rækkehuse: over landsgennemsnit (overskrift)", _RKs("helsingoer") > STOCK["dk"]["raekke"] / STOCK["dk"]["tot"]),
 ("Ringkøbing ældre huse: før 1960 over landsgennemsnit (overskrift)", STOCK["ringkoebing"]["B"]["før 1960"] / STOCK["ringkoebing"]["tot"] > STOCK["dk"]["B"]["før 1960"] / STOCK["dk"]["tot"]),
 ("Stenløse/Egedal flere naturgas end FJ (overskrift/intro)", HEAT["stenloese"]["CN"] > HEAT["stenloese"]["FJ"]),
 ("Stenløse/Egedal næsten fire ud af ti naturgas (intro)", 0.37 <= HEAT["stenloese"]["CN"] / hs("stenloese") < 0.42),
 ("Stenløse/Egedal 35 pct. FJ (FV-intro)", round(100 * HEAT["stenloese"]["FJ"] / hs("stenloese")) == 35),
 ("Stenløse/Egedal over halvdelen bygget 1960-79 (overskrift)", STOCK["stenloese"]["B"]["1960-1979"] / STOCK["stenloese"]["tot"] > 0.50),
 ("Stenløse fibercement og cementsten de to største tagtyper (overskrift)", sorted(ROOF["stenloese"]["T"], key=lambda k: -ROOF["stenloese"]["T"][k])[:2] == ["06", "08"]),
 ("Frederikssund næsten fire ud af ti gas (overskrift/intro)", 0.35 <= HEAT["frederikssund"]["CN"] / hs("frederikssund") < 0.40),
 ("Frederikssund 24 pct. FJ (FV-intro)", round(100 * HEAT["frederikssund"]["FJ"] / hs("frederikssund")) == 24),
 ("Frederikssund flere naturgas end FJ (intro)", HEAT["frederikssund"]["CN"] > HEAT["frederikssund"]["FJ"]),
 ("Frederikssund fibercement, cementsten og tegl top 3 (overskrift)", sorted(ROOF["frederikssund"]["T"], key=lambda k: -ROOF["frederikssund"]["T"][k])[:3] == ["06", "08", "10"]),
 ("Skanderborg to ud af tre FJ (overskrift/intro)", 0.64 <= HEAT["skanderborg"]["FJ"] / hs("skanderborg") <= 0.70),
 ("Skanderborg fibercement/tegl/cementsten næsten ligeligt (overskrift)", sorted(ROOF["skanderborg"]["T"], key=lambda k: -ROOF["skanderborg"]["T"][k])[:3] == ["06", "10", "08"]),
 ("Vordingborg højeste elvarme, olie top 3 (overskrift/intro; ændret 17/11 efter Nakskov)", rank(_hf("ELV"), "vordingborg") <= 4 and rank(_hf("CO"), "vordingborg") <= 4),  # løsnet 16/12 efter Sæby/Nykøbing Mors (Vordingborg nr. 4 på olie; teksten er dynamisk og overskriften siger kun "mange");  # løsnet 10/12 efter Frederiksværk (Vordingborg nr. 3 på elvarme; teksten er dynamisk og overskriften siger kun "mange")  # løsnet 18/12 efter Løgten/Hundested (nr. 4)
 ("Vordingborg hvert tredje FJ (intro)", 0.30 <= HEAT["vordingborg"]["FJ"] / hs("vordingborg") <= 0.36),
 ("Vordingborg fire ud af ti fibercement (overskrift)", 0.38 <= ROOF["vordingborg"]["T"]["06"] / ROOF["vordingborg"]["tot"] < 0.43),
 ("Vordingborg næsten hvert andet hus før 1960 (tekst)", 0.45 <= STOCK["vordingborg"]["B"]["før 1960"] / STOCK["vordingborg"]["tot"] < 0.50),
 ("København 94 pct. FJ (intro/FV-intro)", round(100 * HEAT["koebenhavn"]["FJ"] / hs("koebenhavn")) == 94),
 ("København over ni ud af ti FJ (overskrift)", HEAT["koebenhavn"]["FJ"] / hs("koebenhavn") > 0.90),
 ("København tegl største tagtype (tekst)", max(ROOF["koebenhavn"]["T"], key=lambda k: ROOF["koebenhavn"]["T"][k]) == "10"),
 ("Vejen fibercement, cementsten, tegl top 3 (overskrift)", sorted(ROOF["vejen"]["T"], key=lambda k: -ROOF["vejen"]["T"][k])[:3] == ["06", "08", "10"]),
 ("Vejen 45 pct. FJ (intro/FV-intro)", round(100 * HEAT["vejen"]["FJ"] / hs("vejen")) == 45),
 ("Vejen næsten hvert femte naturgas (overskrift/intro)", 0.17 <= HEAT["vejen"]["CN"] / hs("vejen") < 0.20),
 ("Varde 56 pct. FJ (FV-intro)", round(100 * HEAT["varde"]["FJ"] / hs("varde")) == 56),
 ("Varde 8 pct. olie (intro/FAQ)", round(100 * HEAT["varde"]["CO"] / hs("varde")) == 8),
 ("Varde mange oliefyr top 6 (overskrift; løsnet 17/11)", rank(_hf("CO"), "varde") <= 16),  # løsnet 16/12 efter Sæby/Nykøbing Mors (Varde nr. 16; dynamisk tekst);  # løsnet 13/12 efter Struer/Støvring (Varde nr. 15); løsnet 11/12 efter Brønderslev (Varde nr. 14); løsnet 02/12 efter Ringsted; løsnet 19/11 efter Tønder, 23/11 efter Ebeltoft/Thisted
 ("Faxe hvert femte FJ (intro)", 0.18 <= HEAT["faxe"]["FJ"] / hs("faxe") < 0.22),
 ("Faxe næsten hvert tredje naturgas (overskrift/intro)", 0.29 <= HEAT["faxe"]["CN"] / hs("faxe") < 0.334),
 ("Faxe få tegltage (overskrift)", rank(_rt("10"), "faxe", ) >= len(NAMES) - 8),  # løsnet 14/12 efter Grindsted (13,8 % tegl; Faxe nr. 8 laveste, 15,5 % tegl; overskriften "Få tegltage" er ikke et rangord, og teksten bruger dynamisk rk);  # løsnet 13/12 efter Støvring (Faxe nr. 8 laveste, 15,5 % tegl; overskriften "Få tegltage" er ikke et rangord, og teksten bruger dynamisk rk); løsnet 10/12 efter Haslev (deler kommunetal med Faxe; Faxe nr. 7 laveste, 15,5 % tegl); løsnet 07/12 efter Ikast (14,0 % tegl; Faxe nr. 6 laveste); løsnet 05/12 efter Vallensbæk (8,4 % tegl; Faxe 15,5 %, nr. 5 laveste); løsnet 03/12 efter Ishøj (13,6 % tegl)
 ("Faxe solrig top 12 (overskrift; løsnet 25/11 efter Frederiksberg)", rank(_PVs, "faxe") <= 12),
 ("Faxe øst-vest ca. en femtedel mindre (tekst)", 0.17 <= 1 - (PV["faxe"]["oest"] + PV["faxe"]["vest"]) / 2 / PV["faxe"]["syd"] <= 0.25),

 ("Kalundborg top 3 PV (intro/overskrift)", rank(_PVs, "kalundborg") <= 3),
 ("Kalundborg mere end hvert tiende ELV (intro)", 0.10 < HEAT["kalundborg"]["ELV"] / hs("kalundborg") < 0.125),
 ("Kalundborg mange ELV top 3 (overskrift)", rank(_hf("ELV"), "kalundborg") <= 8),  # løsnet 18/12 efter Løgten/Hundested (nr. 8)  # løsnet 10/12 efter Frederiksværk (Kalundborg nr. 7); løsnet 19/11 efter Tønder
 ("Kalundborg mange fibercement top 4 (overskrift)", rank(_rt("06"), "kalundborg") <= 8),  # løsnet 17/12 efter Nivå/Aars (Kalundborg nr. 8; dynamisk tekst);  # løsnet 16/12 efter Sæby/Nykøbing Mors (Kalundborg nr. 7; dynamisk tekst);  # løsnet 08/12 efter Korsør/Grenaa (Kalundborg nr. 6); løsnet 23/11 efter Thisted (dynamisk tekst)
 ("Kalundborg 47 pct. FJ (FV-intro)", round(100 * HEAT["kalundborg"]["FJ"] / hs("kalundborg")) == 47),
 ("Skive hvert femte naturgas (overskrift/intro)", 0.19 <= HEAT["skive"]["CN"] / hs("skive") < 0.21),
 ("Skive 8 pct. olie (intro)", round(100 * HEAT["skive"]["CO"] / hs("skive")) == 8),
 ("Skive hvert andet fibercement (overskrift)", 0.48 <= ROOF["skive"]["T"]["06"] / ROOF["skive"]["tot"] < 0.53),
 ("Skive lav PV, nordligere (tekst)", rank(_PVs, "skive") >= len(NAMES) - 4),
 ("Skive 45 pct. FJ (FV-intro)", round(100 * HEAT["skive"]["FJ"] / hs("skive")) == 45),
 ("Gladsaxe næsten halvdelen gas (overskrift/intro)", 0.46 <= HEAT["gladsaxe"]["CN"] / hs("gladsaxe") < 0.50),
 ("Gladsaxe halvdelen række/dobbelt (sol-intro)", 0.47 <= STOCK["gladsaxe"]["raekke"] / STOCK["gladsaxe"]["tot"] < 0.53),
 ("Gladsaxe 37 pct. FJ (FV-intro)", round(100 * HEAT["gladsaxe"]["FJ"] / hs("gladsaxe")) == 37),
 ("Lyngby top 2 gas (overskrift/intro; dynamisk tekst; løsnet 28/11 efter Tårnby)", rank(_hf("CN"), "kongens-lyngby") <= 3),  # løsnet 11/12 efter Dragør (Lyngby nr. 3);
 ("Lyngby to ud af tre gas (intro)", 0.64 <= HEAT["kongens-lyngby"]["CN"] / hs("kongens-lyngby") < 0.69),
 ("Lyngby over halvdelen tegl (overskrift; rettet 25/11 efter Frederiksberg)", ROOF["kongens-lyngby"]["T"]["10"] / ROOF["kongens-lyngby"]["tot"] > 0.50),
 ("Lyngby 18 pct. FJ (FV-intro)", round(100 * HEAT["kongens-lyngby"]["FJ"] / hs("kongens-lyngby")) == 18),
 ("Lyngby mere end halvdelen tegl (sol-intro)", ROOF["kongens-lyngby"]["T"]["10"] / ROOF["kongens-lyngby"]["tot"] > 0.5),
 ("Holstebro fire ud af fem FJ (overskrift/intro)", 0.78 <= HEAT["holstebro"]["FJ"] / hs("holstebro") < 0.82),
 ("Holstebro 1 pct. gas (intro)", round(100 * HEAT["holstebro"]["CN"] / hs("holstebro")) == 1),
 ("Holstebro godt 1.000 oliefyr (intro)", 1000 <= HEAT["holstebro"]["CO"] < 1100),
 ("Holstebro fibercement+cementsten dominerer (overskrift)", (ROOF["holstebro"]["T"]["06"] + ROOF["holstebro"]["T"]["08"]) / ROOF["holstebro"]["tot"] > 0.55),
 ("Fredensborg over halvdelen rækkehuse, top 3 (dynamisk tekst; overskriften uden superlativ efter Herlev 30/11)", rank(_RK, "fredensborg") <= 5 and _RK("fredensborg") > 0.5),  # løsnet 03/12 efter Ishøj
 ("Fredensborg over halvdelen række (sol-intro)", STOCK["fredensborg"]["raekke"] / STOCK["fredensborg"]["tot"] > 0.5),
 ("Fredensborg knap fire ud af ti gas (intro)", 0.36 <= HEAT["fredensborg"]["CN"] / hs("fredensborg") < 0.40),
 ("Fredensborg gas og FJ næsten lige store, lidt flere gas (overskrift/FV-intro)", 0 < (HEAT["fredensborg"]["CN"] - HEAT["fredensborg"]["FJ"]) / hs("fredensborg") < 0.05),
 ("Fredensborg 36 pct. FJ (FV-intro)", round(100 * HEAT["fredensborg"]["FJ"] / hs("fredensborg")) == 36),
 ("Nakskov næsthøjeste PV efter Rønne (overskrift/intro; ændret 20/11)", rank(_PVs, "nakskov") == 2 and top(_PVs) == "roenne"),
 ("Nakskov højeste andel oliefyr (overskrift/intro)", top(_hf("CO")) == "nakskov"),
 ("Nakskov 0 naturgas (tekst)", HEAT["nakskov"]["CN"] == 0),
 ("Nakskov lidt over halvdelen FJ (intro)", 0.50 < HEAT["nakskov"]["FJ"] / hs("nakskov") < 0.56),
 ("Nakskov fibercement to ud af fem (overskrift)", 0.37 <= ROOF["nakskov"]["T"]["06"] / ROOF["nakskov"]["tot"] <= 0.42),
 ("Nakskov mange gamle huse, over halvdelen før 1960 (overskrift)", STOCK["nakskov"]["B"]["før 1960"] / STOCK["nakskov"]["tot"] > 0.50 and rank(_sb("før 1960"), "nakskov") <= 8),
 ("Assens lidt over halvdelen FJ (overskrift/intro)", 0.50 < HEAT["assens"]["FJ"] / hs("assens") < 0.56),
 ("Assens fibercement+cementsten ca. halvdelen (overskrift)", 0.55 <= (ROOF["assens"]["T"]["06"] + ROOF["assens"]["T"]["08"]) / ROOF["assens"]["tot"] <= 0.65),
 ("Hinnerup to ud af tre FJ (overskrift/intro)", 0.63 <= HEAT["hinnerup"]["FJ"] / hs("hinnerup") <= 0.70),
 ("Hinnerup godt 1.000 naturgas (intro/local_take)", 1000 < HEAT["hinnerup"]["CN"] < 1200),
 ("Hinnerup fibercement og cementsten dominerer (overskrift)", ROOF["hinnerup"]["T"]["06"] + ROOF["hinnerup"]["T"]["08"] > ROOF["hinnerup"]["tot"] / 2),
 ("Hinnerup by: Hinnerup størst (overskrift 'tre jævnstore byer')", TOWNS["hinnerup"][0][0] == "Hinnerup"),
 ("Helsinge højeste andel VP (overskrift/intro/FV)", top(_hf("VP")) == "helsinge"),
 ("Helsinge højeste andel varmepumpe; elvarme-rang dynamisk i overskrift/intro (rettet 18/12)", rank(_hf("VP"), "helsinge") == 1),  # 18/12: Løgten/Hundested flyttede Helsinge til nr. 3 på elvarme; overskrift og vp-intro bruger nu dynamisk rk/above  # 10/12: Frederiksværk (Halsnæs, 17,3 %) overtog højeste elvarme fra Helsinge (16,8 %); overskrift og vp-intro rettet til "højeste varmepumpe, næsthøjeste elvarme"
 ("Helsinge hvert tredje hus FJ (intro)", 0.30 <= HEAT["helsinge"]["FJ"] / hs("helsinge") <= 0.36),
 ("Helsinge mange stråtage, top 3 (overskrift)", rank(_rt("14"), "helsinge") <= 3),
 ("Helsinge 60'erne/70'erne, top 10 (overskrift; løsnet 29/11 efter Brøndby/Taastrup)", rank(_sb("1960-1979"), "helsinge") <= 28),  # løsnet 20/12 efter Sorø/Ribe (Helsinge nr. 28); løsnet 17/12 efter Nivå/Aars (Helsinge nr. 27);  # løsnet 14/12 efter Humlebæk/Grindsted (Helsinge nr. 26);  # løsnet 11/12 efter Brønderslev/Dragør (Helsinge nr. 25); løsnet 09/12 efter Odder/Værløse (Helsinge nr. 24); løsnet 07/12 efter Ikast/Lillerød (Helsinge nr. 23); løsnet 06/12 efter Hedehusene (deler kommunetal med Taastrup; Helsinge nr. 22); løsnet 05/12 efter Vallensbæk/Solrød Strand; løsnet 04/12 efter Birkerød/Farum; løsnet 03/12 efter Ishøj/Smørumnedre; løsnet 01/12 efter Albertslund; løsnet 30/11 efter Hillerød/Herlev
 ("Middelfart lidt over halvdelen FJ (VP-intro)", 0.50 < HEAT["middelfart"]["FJ"] / hs("middelfart") < 0.56),
 ("Middelfart knap hver femte gas (VP-intro)", 0.16 <= HEAT["middelfart"]["CN"] / hs("middelfart") < 0.20),
 ("Middelfart mange cementsten, top 5 (overskrift)", rank(_rt("08"), "middelfart") <= 5),
 ("Toender elvarme top 6 (VP-intro 'en af de højeste')", rank(_hf("ELV"), "toender") <= 6),
 ("Toender oliefyr top 6 (VP-intro/overskrift)", rank(_hf("CO"), "toender") <= 7),  # løsnet 16/12 efter Sæby/Nykøbing Mors (Tønder nr. 7; teksten bruger dynamisk rk og overskriften siger kun "mange")
 ("Toender meget få nye huse, bund 5 (dynamisk tekst; løsnet 25/11 efter Frederiksberg)", rank(_sb("2000+"), "toender") >= len(NAMES) - 4),
 ("Toender stråtag top 8 (overskrift)", rank(_rt("14"), "toender") <= 8),
 ("Roenne højeste PV (overskrift 'Mest sol på sitet')", top(_PVs) == "roenne"),
 ("Roenne næsten hvert ottende elvarme (VP-intro)", 0.105 <= HEAT["roenne"]["ELV"] / hs("roenne") < 0.125),
 ("Roenne næsten ingen naturgas (VP-intro/overskrift)", HEAT["roenne"]["CN"] < 10),
 ("Roenne mange tegltage, top 7 (dynamisk tekst; neutral overskrift; løsnet 26/11 efter Hørsholm)", rank(_rt("10"), "roenne") <= 7),
 ("Hobro lidt over halvdelen FJ (VP-intro)", 0.50 < HEAT["hobro"]["FJ"] / hs("hobro") < 0.56),
 ("Hobro næsten hvert andet tag fibercement (overskrift)", 0.42 <= ROOF["hobro"]["T"]["06"] / ROOF["hobro"]["tot"] < 0.50),
 ("Ebeltoft hvert niende elvarme (VP-intro)", 0.105 <= HEAT["ebeltoft"]["ELV"] / hs("ebeltoft") < 0.118),
 ("Ebeltoft næsten hvert femte VP (VP-intro)", 0.18 <= HEAT["ebeltoft"]["VP"] / hs("ebeltoft") < 0.20),
 ("Ebeltoft ingen naturgas (VP-intro/overskrift/FV-andel)", HEAT["ebeltoft"]["CN"] == 0),
 ("Ebeltoft mange nyere huse, top 15 2000+ (overskrift)", rank(_sb("2000+"), "ebeltoft") <= 21),  # løsnet 19/12 efter Hørning/Hadsten (Ebeltoft nr. 21); løsnet 18/12 efter Løgten/Hundested (nr. 19)  # løsnet 15/12 efter Beder-Malling/Galten (Ebeltoft nr. 18; teksten bruger dynamisk rk);  # løsnet 13/12 efter Støvring (Ebeltoft nr. 16; teksten bruger dynamisk rk)
 ("Thisted seks ud af ti FJ (VP-intro/overskrift)", 0.57 <= HEAT["thisted"]["FJ"] / hs("thisted") < 0.63),
 ("Thisted 1.477 oliefyr (VP-intro)", HEAT["thisted"]["CO"] == 1477),
 ("Thisted mange oliefyr, top 10 (overskrift)", rank(_hf("CO"), "thisted") <= 10),
 ("Thisted højeste andel fibercement (overskrift 'Flest fibercementtage')", top(_rt("06")) == "thisted"),
 ("Thisted over halvdelen fibercement (sol-intro)", ROOF["thisted"]["T"]["06"] / ROOF["thisted"]["tot"] > 0.5),
 ("Thisted ældre huse, top 15 før 1960 (overskrift)", rank(_sb("før 1960"), "thisted") <= 17),  # løsnet 20/12 efter Sorø/Ribe (Thisted nr. 17); løsnet 16/12 efter Sæby/Nykøbing Mors (Thisted nr. 16; overskriften siger kun "Ældre parcelhuse")
# 27/11 2026: Rødovre og Ballerup
 ("Roedovre over seks ud af ti huse før 1960 (sol-intro)", STOCK["roedovre"]["B"]["før 1960"] / STOCK["roedovre"]["tot"] > 0.6),
 ("Roedovre over halvdelen naturgas, 55 % (VP-intro, overskrift)", 0.54 <= HEAT["roedovre"]["CN"] / hs("roedovre") < 0.56),
 ("Roedovre 29 % fjernvarme (VP-intro)", 0.285 <= HEAT["roedovre"]["FJ"] / hs("roedovre") < 0.30),
 ("Roedovre mere end fire ud af ti tegltag (overskrift)", 0.40 <= ROOF["roedovre"]["T"]["10"] / ROOF["roedovre"]["tot"] < 0.50),
 ("Ballerup over halvdelen opført 1960-79 (sol-intro, overskrift)", STOCK["ballerup"]["B"]["1960-1979"] / STOCK["ballerup"]["tot"] > 0.5),
 ("Ballerup næsten hvert tredje tag fibercement (overskrift)", 0.29 <= ROOF["ballerup"]["T"]["06"] / ROOF["ballerup"]["tot"] < 0.333),
 ("Ballerup næsten to tredjedele naturgas, 63 % (overskrift, VP-intro)", 0.625 <= HEAT["ballerup"]["CN"] / hs("ballerup") < 0.635),
 ("Ballerup 21 % fjernvarme (VP-intro)", 0.205 <= HEAT["ballerup"]["FJ"] / hs("ballerup") < 0.215),
# 07/12 2026: Ikast og Lillerød
 ("Ikast 66 pct. FJ, 13 pct. VP, 6 pct. gas, 4 pct. olie, 4 pct. elvarme (vp-intro, vp-fakta, overskrift 'to ud af tre')", round(100 * HEAT["ikast"]["FJ"] / hs("ikast")) == 66 and round(100 * HEAT["ikast"]["VP"] / hs("ikast")) == 13 and round(100 * HEAT["ikast"]["CN"] / hs("ikast")) == 6 and round(100 * HEAT["ikast"]["CO"] / hs("ikast")) == 4 and round(100 * HEAT["ikast"]["ELV"] / hs("ikast")) == 4 and 0.64 <= HEAT["ikast"]["FJ"] / hs("ikast") < 0.69),
 ("Ikast fibercement og cementsten over to tredjedele af tagene (overskrift)", 0.667 <= (ROOF["ikast"]["T"]["06"] + ROOF["ikast"]["T"]["08"]) / ROOF["ikast"]["tot"] < 0.70),
 ("Ikast otte ud af ti huse er parcelhuse (overskrift sol-homes)", 0.78 <= STOCK["ikast"]["parcel"] / STOCK["ikast"]["tot"] < 0.82),
 ("Lillerød/Allerød Kommune 60 pct. gas, 21 pct. VP, 12 pct. FJ, 4 pct. elvarme, 2 pct. olie (vp-intro, vp-fakta, overskrift 'seks ud af ti')", round(100 * HEAT["lilleroed"]["CN"] / hs("lilleroed")) == 60 and round(100 * HEAT["lilleroed"]["VP"] / hs("lilleroed")) == 21 and round(100 * HEAT["lilleroed"]["FJ"] / hs("lilleroed")) == 12 and round(100 * HEAT["lilleroed"]["ELV"] / hs("lilleroed")) == 4 and round(100 * HEAT["lilleroed"]["CO"] / hs("lilleroed")) == 2 and 0.58 <= HEAT["lilleroed"]["CN"] / hs("lilleroed") < 0.62),
 ("Lillerød cementsten, fibercement og tegl er de tre mest almindelige tage (overskrift)", sorted(ROOF["lilleroed"]["T"], key=lambda k: -ROOF["lilleroed"]["T"][k])[:3] == ["08", "06", "10"]),
 ("Lillerød næsten halvdelen af husene fra 1960-79 (overskrift sol-homes)", 0.45 <= STOCK["lilleroed"]["B"]["1960-1979"] / STOCK["lilleroed"]["tot"] < 0.49),
# 08/12 2026: Korsør og Grenaa
 ("Korsør/Slagelse Kommune 30 pct. FJ, 29 pct. gas, 18 pct. VP, 8 pct. elvarme, 6 pct. olie (vp-intro, vp-fakta, overskrift 'hvert tredje hus')", round(100 * HEAT["korsoer"]["FJ"] / hs("korsoer")) == 30 and round(100 * HEAT["korsoer"]["CN"] / hs("korsoer")) == 29 and round(100 * HEAT["korsoer"]["VP"] / hs("korsoer")) == 18 and round(100 * HEAT["korsoer"]["ELV"] / hs("korsoer")) == 8 and round(100 * HEAT["korsoer"]["CO"] / hs("korsoer")) == 6 and 0.28 <= HEAT["korsoer"]["FJ"] / hs("korsoer") < 0.34 and 0.28 <= HEAT["korsoer"]["CN"] / hs("korsoer") < 0.34),
 ("Korsør fibercement og tegl to tredjedele af tagene (overskrift)", 0.65 <= (ROOF["korsoer"]["T"]["06"] + ROOF["korsoer"]["T"]["10"]) / ROOF["korsoer"]["tot"] < 0.69),
 ("Korsør syv ud af ti huse er parcelhuse (overskrift sol-homes)", 0.68 <= STOCK["korsoer"]["parcel"] / STOCK["korsoer"]["tot"] < 0.73),
 ("Grenaa/Norddjurs Kommune 62 pct. FJ, 12 pct. VP, 9 pct. olie, 8 pct. elvarme, 8 pct. anden centralvarme, ingen gas (vp-intro, vp-fakta, overskrift 'seks ud af ti')", round(100 * HEAT["grenaa"]["FJ"] / hs("grenaa")) == 62 and round(100 * HEAT["grenaa"]["VP"] / hs("grenaa")) == 12 and round(100 * HEAT["grenaa"]["CO"] / hs("grenaa")) == 9 and round(100 * HEAT["grenaa"]["ELV"] / hs("grenaa")) == 8 and round(100 * HEAT["grenaa"]["CA"] / hs("grenaa")) == 8 and HEAT["grenaa"]["CN"] == 0 and 0.58 <= HEAT["grenaa"]["FJ"] / hs("grenaa") < 0.66),
 ("Grenaa næsten hvert andet tag er fibercement (overskrift)", 0.46 <= ROOF["grenaa"]["T"]["06"] / ROOF["grenaa"]["tot"] < 0.50),
 ("Grenaa fire ud af ti huse er fra før 1960 (overskrift sol-homes)", 0.39 <= STOCK["grenaa"]["B"]["før 1960"] / STOCK["grenaa"]["tot"] < 0.43),
# 09/12 2026: Odder og Værløse
 ("Odder/Odder Kommune 67 pct. FJ, 14 pct. VP, 7 pct. olie, 6 pct. elvarme, 6 pct. anden centralvarme, 25 huse gas (vp-intro, vp-fakta, overskrift 'to ud af tre')", round(100 * HEAT["odder"]["FJ"] / hs("odder")) == 67 and round(100 * HEAT["odder"]["VP"] / hs("odder")) == 14 and round(100 * HEAT["odder"]["CO"] / hs("odder")) == 7 and round(100 * HEAT["odder"]["ELV"] / hs("odder")) == 6 and round(100 * HEAT["odder"]["CA"] / hs("odder")) == 6 and HEAT["odder"]["CN"] == 25 and 0.64 <= HEAT["odder"]["FJ"] / hs("odder") < 0.69),
 ("Odder hvert tredje tag er fibercement (overskrift)", 0.31 <= ROOF["odder"]["T"]["06"] / ROOF["odder"]["tot"] < 0.35),
 ("Odder tre ud af fire huse er parcelhuse (overskrift sol-homes)", 0.74 <= STOCK["odder"]["parcel"] / STOCK["odder"]["tot"] < 0.79),
 ("Værløse/Furesø Kommune 43 pct. gas, 36 pct. FJ, 15 pct. VP, 3 pct. elvarme (vp-intro, vp-fakta, overskrift 'fire ud af ti')", round(100 * HEAT["vaerloese"]["CN"] / hs("vaerloese")) == 43 and round(100 * HEAT["vaerloese"]["FJ"] / hs("vaerloese")) == 36 and round(100 * HEAT["vaerloese"]["VP"] / hs("vaerloese")) == 15 and round(100 * HEAT["vaerloese"]["ELV"] / hs("vaerloese")) == 3 and 0.41 <= HEAT["vaerloese"]["CN"] / hs("vaerloese") < 0.45),
 ("Værløse hvert syvende tag er fladt (overskrift)", 0.14 <= ROOF["vaerloese"]["T"]["02"] / ROOF["vaerloese"]["tot"] < 0.165),
 ("Værløse næsten hvert andet hus er et rækkehus (overskrift sol-homes)", 0.46 <= STOCK["vaerloese"]["raekke"] / STOCK["vaerloese"]["tot"] < 0.50),
# 10/12 2026: Haslev og Frederiksværk
 ("Haslev/Faxe Kommune 31 pct. gas, 23 pct. VP, 20 pct. FJ, 9 pct. elvarme, 8 pct. anden centralvarme, 6 pct. olie (vp-intro, vp-fakta, overskrift 'næsten hvert fjerde')", round(100 * HEAT["haslev"]["CN"] / hs("haslev")) == 31 and round(100 * HEAT["haslev"]["VP"] / hs("haslev")) == 23 and round(100 * HEAT["haslev"]["FJ"] / hs("haslev")) == 20 and round(100 * HEAT["haslev"]["ELV"] / hs("haslev")) == 9 and round(100 * HEAT["haslev"]["CA"] / hs("haslev")) == 8 and round(100 * HEAT["haslev"]["CO"] / hs("haslev")) == 6 and 0.22 <= HEAT["haslev"]["VP"] / hs("haslev") < 0.25),
 ("Haslev godt hvert tredje tag er fibercement (overskrift)", 0.34 <= ROOF["haslev"]["T"]["06"] / ROOF["haslev"]["tot"] < 0.40),
 ("Haslev syv ud af ti huse er parcelhuse (overskrift sol-homes)", 0.69 <= STOCK["haslev"]["parcel"] / STOCK["haslev"]["tot"] < 0.74),
 ("Frederiksværk/Halsnæs Kommune 48 pct. FJ, 17 pct. VP, 17 pct. elvarme, 10 pct. gas, 5 pct. olie (vp-intro, vp-fakta, overskrift 'næsten hvert andet')", round(100 * HEAT["frederiksvaerk"]["FJ"] / hs("frederiksvaerk")) == 48 and round(100 * HEAT["frederiksvaerk"]["VP"] / hs("frederiksvaerk")) == 17 and round(100 * HEAT["frederiksvaerk"]["ELV"] / hs("frederiksvaerk")) == 17 and round(100 * HEAT["frederiksvaerk"]["CN"] / hs("frederiksvaerk")) == 10 and round(100 * HEAT["frederiksvaerk"]["CO"] / hs("frederiksvaerk")) == 5 and 0.45 <= HEAT["frederiksvaerk"]["FJ"] / hs("frederiksvaerk") < 0.50),
 ("Frederiksværk hvert tredje tag er fibercement (overskrift)", 0.31 <= ROOF["frederiksvaerk"]["T"]["06"] / ROOF["frederiksvaerk"]["tot"] < 0.35),
 ("Frederiksværk tre ud af fire huse er parcelhuse (overskrift sol-homes)", 0.74 <= STOCK["frederiksvaerk"]["parcel"] / STOCK["frederiksvaerk"]["tot"] < 0.79),
# 11/12 2026: Brønderslev og Dragør
 ("Brønderslev/Brønderslev Kommune 66 pct. FJ, 10 pct. VP, 10 pct. anden centralvarme, 9 pct. olie, 2 pct. gas, 2 pct. elvarme (vp-intro, vp-fakta, overskrift 'to ud af tre')", round(100 * HEAT["broenderslev"]["FJ"] / hs("broenderslev")) == 66 and round(100 * HEAT["broenderslev"]["VP"] / hs("broenderslev")) == 10 and round(100 * HEAT["broenderslev"]["CA"] / hs("broenderslev")) == 10 and round(100 * HEAT["broenderslev"]["CO"] / hs("broenderslev")) == 9 and round(100 * HEAT["broenderslev"]["CN"] / hs("broenderslev")) == 2 and round(100 * HEAT["broenderslev"]["ELV"] / hs("broenderslev")) == 2 and 0.64 <= HEAT["broenderslev"]["FJ"] / hs("broenderslev") < 0.69),
 ("Brønderslev over fire ud af ti tage er fibercement (overskrift)", 0.40 <= ROOF["broenderslev"]["T"]["06"] / ROOF["broenderslev"]["tot"] < 0.50),
 ("Brønderslev fem ud af seks huse er parcelhuse (overskrift sol-homes)", 0.81 <= STOCK["broenderslev"]["parcel"] / STOCK["broenderslev"]["tot"] < 0.85),
 ("Dragør/Dragør Kommune 75 pct. gas, 12 pct. VP, 6 pct. elvarme, 4 pct. FJ, 1 pct. olie (vp-intro, vp-fakta, overskrift 'tre ud af fire')", round(100 * HEAT["dragoer"]["CN"] / hs("dragoer")) == 75 and round(100 * HEAT["dragoer"]["VP"] / hs("dragoer")) == 12 and round(100 * HEAT["dragoer"]["ELV"] / hs("dragoer")) == 6 and round(100 * HEAT["dragoer"]["FJ"] / hs("dragoer")) == 4 and round(100 * HEAT["dragoer"]["CO"] / hs("dragoer")) == 1 and 0.72 <= HEAT["dragoer"]["CN"] / hs("dragoer") < 0.78),
 ("Dragør tegl og fibercement hver næsten en tredjedel af tagene (overskrift)", 0.28 <= ROOF["dragoer"]["T"]["10"] / ROOF["dragoer"]["tot"] < 0.32 and 0.28 <= ROOF["dragoer"]["T"]["06"] / ROOF["dragoer"]["tot"] < 0.32),
 ("Dragør to ud af tre huse er parcelhuse (overskrift sol-homes)", 0.65 <= STOCK["dragoer"]["parcel"] / STOCK["dragoer"]["tot"] < 0.70),
# 19/12 2026: Hørning og Hadsten
 ("Hørning kommunetal Skanderborg: 67,9 pct. FJ, 13,0 pct. VP, 6,6 pct. gas (vp-intro, vp-fakta, overskrift)", abs(100 * HEAT["hoerning"]["FJ"] / hs("hoerning") - 67.9) < 0.1 and abs(100 * HEAT["hoerning"]["VP"] / hs("hoerning") - 13.0) < 0.1 and abs(100 * HEAT["hoerning"]["CN"] / hs("hoerning") - 6.6) < 0.1),
 ("Hørning er tredjestørste by i Skanderborg Kommune efter Skanderborg og Galten (sol-homes, FAQ)", TOWNS["hoerning"][0][0] == "Hørning" and TOWNS["hoerning"][0][1] < town("hoerning", "Galten") < town("hoerning", "Skanderborg") and TOWNS["hoerning"][0][1] > town("hoerning", "Ry")),
 ("Hørning kommunetal: fibercement mest udbredte tag (overskrift)", max(ROOF["hoerning"]["T"], key=lambda k: ROOF["hoerning"]["T"][k]) == "06"),
 ("Hadsten kommunetal Favrskov: 67,5 pct. FJ, 11,2 pct. VP, 5,9 pct. gas (vp-intro, vp-fakta, overskrift 'to ud af tre')", abs(100 * HEAT["hadsten"]["FJ"] / hs("hadsten") - 67.5) < 0.1 and abs(100 * HEAT["hadsten"]["VP"] / hs("hadsten") - 11.2) < 0.1 and 0.65 <= HEAT["hadsten"]["FJ"] / hs("hadsten") < 0.70),
 ("Hadsten er næststørste by i Favrskov Kommune lige efter Hinnerup (sol-homes, FAQ)", TOWNS["hadsten"][0][0] == "Hadsten" and 0 < town("hadsten", "Hinnerup") - TOWNS["hadsten"][0][1] < 200 and TOWNS["hadsten"][0][1] > town("hadsten", "Hammel")),
 ("Hadsten kommunetal: over hvert tredje hus har fibercementtag (overskrift)", ROOF["hadsten"]["T"]["06"] / ROOF["hadsten"]["tot"] > 1/3),
# 20/12 2026: Sorø og Ribe
 ("Sorø Kommune: 32,3 pct. gas, 22,3 pct. VP, 18,8 pct. FJ (vp-intro, vp-fakta)", abs(100 * HEAT["soroe"]["CN"] / hs("soroe") - 32.3) < 0.1 and abs(100 * HEAT["soroe"]["VP"] / hs("soroe") - 22.3) < 0.1 and abs(100 * HEAT["soroe"]["FJ"] / hs("soroe") - 18.8) < 0.1),
 ("Sorø Kommune: fibercement mest udbredte tag (overskrift)", max(ROOF["soroe"]["T"], key=lambda k: ROOF["soroe"]["T"][k]) == "06"),
 ("Sorø Kommune: over 40 pct. af husene er fra før 1960 (overskrift)", STOCK["soroe"]["B"]["før 1960"] / STOCK["soroe"]["tot"] > 0.40),
 ("Ribe kommunetal Esbjerg: 80,1 pct. FJ, 7,0 pct. VP, 4,9 pct. gas (vp-intro, vp-fakta, overskrift 'otte ud af ti')", abs(100 * HEAT["ribe"]["FJ"] / hs("ribe") - 80.1) < 0.1 and abs(100 * HEAT["ribe"]["VP"] / hs("ribe") - 7.0) < 0.1 and 0.78 <= HEAT["ribe"]["FJ"] / hs("ribe") < 0.83),
 ("Ribe er næststørste by i Esbjerg Kommune efter Esbjerg (sol-homes, FAQ)", TOWNS["ribe"][0][0] == "Ribe" and TOWNS["ribe"][1][0] == "Esbjerg" and TOWNS["ribe"][0][1] < TOWNS["ribe"][1][1] and TOWNS["ribe"][0][1] > town("ribe", "Bramming")),
 ("Ribe kommunetal: tegl og cementsten dækker ca. seks ud af ti tage (overskrift)", 0.58 <= (ROOF["ribe"]["T"]["10"] + ROOF["ribe"]["T"]["08"]) / ROOF["ribe"]["tot"] < 0.64),
]
_bad = [n for n, ok in CLAIMS if not ok]
assert not _bad, f"Sammenlignende udsagn passer ikke længere: {_bad}"

# keyword-backlog 23/11 2026: 'jordvarme holbæk' (GSC 9 visninger, pos. 73,3) -> FAQ om jordvarme på /varmepumpe/holbaek/
VP_XFAQ["holbaek"] = [("Skal jeg søge om jordvarme i Holbæk Kommune?", lambda: "Ja, i de fleste tilfælde. Et vandret jordvarmeanlæg kan kun anmeldes, hvis det er ikke-industrielt, ligger uden for områder med særlige drikkevandsinteresser og indvindingsoplande og kun bruger de tilladte frostsikringsmidler – og anmeldelsen skal ske mindst 4 uger før. Men meget store dele af Holbæk Kommune ligger i netop de områder, så de fleste skal søge om tilladelse via Byg og Miljø. Kommunen har et kort, der viser, hvor du kan nøjes med at anmelde. Lodrette anlæg med dybe boringer kræver desuden boretilladelse og VVM-screening.", ["hol_jord"]),
                      ("Hvad koster jordvarme i Holbæk?", lambda: "Vi har ikke fundet kilder med en særlig Holbæk-pris. Energisparer.dk angiver ca. 120.000-180.000 kr. inkl. montering for jordvarme og ca. 93.000-153.000 kr. med de 27.000 kr., Varmepumpepuljen gav i 2026 uden for områder med fjernvarme eller planlagt fjernvarme, og altså ikke i etape 1 i Holbæk by. Puljen er lukket nu og forlænges i 2027. Når anlægget er installeret, skal det færdigmeldes med ledningsplan og tæthedsprøvning og efterses af en sagkyndig efter første driftsår.", ["es_vp", "se_vpp", "se_vpp_luk", "kefm_vpp27", "hol_jord"])] + VP_XFAQ["holbaek"]

# 18/12 2026: Helsinges overskrift om elvarme var hardkodet "næsthøjeste"; Løgten/Hundested flyttede Helsinge til nr. 3 på elvarme, så overskriften gøres dynamisk.
_hh, _ht = VP_HEAT["helsinge"]
VP_HEAT["helsinge"] = (f"{rk(_hf('VP'), 'helsinge', 'højeste').capitalize()} andel med varmepumpe, {rk(_hf('ELV'), 'helsinge', 'højeste')} andel med elvarme: opvarmningen i Gribskov", _ht)
