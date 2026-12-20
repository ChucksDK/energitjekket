"""Genererer src/data_local_gen.py ud fra rådata hentet 24/10 2026 (PVGIS 5.3 og Danmarks Statistik)."""
import json, itertools, pprint
CODE={"461":"odense","561":["esbjerg","ribe"],"621":"kolding","630":"vejle","615":"horsens","730":"randers","851":["aalborg","noerresundby"],"751":["aarhus","lystrup","beder-malling","loegten"],"791":"viborg","370":"naestved","740":"silkeborg","316":"holbaek","330":["slagelse","korsoer"],"265":["roskilde","jyllinge"],"540":"soenderborg","259":"koege","479":"svendborg","430":"faaborg","580":"aabenraa","657":"herning","253":"greve","860":"hjoerring","230":["holte","birkeroed"],"190":["farum","vaerloese"],"450":"nyborg","756":"ikast","201":"lilleroed","187":"vallensbaek","269":"solroed-strand","376":"nykoebing-falster","510":"haderslev","813":["frederikshavn","saeby"],"766":"hedensted","760":"ringkoebing","217":"helsingoer","240":["stenloese","smoerumnedre"],"183":"ishoej","250":"frederikssund","746":["skanderborg","galten","hoerning"],"390":"vordingborg","101":"koebenhavn","575":"vejen","573":"varde","320":["faxe","haslev"],"326":"kalundborg","779":"skive","159":"gladsaxe","173":"kongens-lyngby","661":"holstebro","210":["fredensborg","humlebaek","nivaa"],"360":"nakskov","420":"assens","710":["hinnerup","hadsten"],"270":"helsinge","410":"middelfart","550":"toender","400":"roenne","846":"hobro","706":"ebeltoft","787":"thisted","147":"frederiksberg","157":"gentofte","167":"hvidovre","223":"hoersholm","175":"roedovre","151":"ballerup","185":"taarnby","607":"fredericia","153":"broendby","169":["taastrup","hedehusene"],"219":"hilleroed","163":"herlev","329":"ringsted","000":"dk","165":"albertslund","707":"grenaa","161":"glostrup","727":"odder","260":["frederiksvaerk","hundested"],"810":"broenderslev","155":"dragoer","671":"struer","840":"stoevring","530":"grindsted","773":"nykoebing-mors","820":"aars","340":"soroe"}
pv=json.load(open("pvgis.json"))
PV={c:{"syd":round(v["syd35"]["E_y"]),"oest":round(v["oest_vest"]["E_y"]),"vest":round(v["vest"]["E_y"]),
       "opt":round(v["opt"]["E_y"]),"opt_angle":v["opt"]["angle"],"months":[round(m) for m in v["syd35"]["months"]],
       "url_syd":v["syd35"]["url"],"url_oest":v["oest_vest"]["url"],"url_vest":v["vest"]["url"],"db":v["syd35"]["db"]} for c,v in pv.items()}
# BOL102: opvarmning
d=json.load(open("bol102_2026.json"))["dataset"]; dm=d["dimension"]; ids=dm["id"]
cats=[list(dm[i]["category"]["index"]) for i in ids]
res={combo:(d["value"][n] or 0) for n,combo in enumerate(itertools.product(*cats))}
def slugs(code):
    v=CODE[code]
    return v if isinstance(v,list) else [v]
HEAT={}
for a in cats[0]:
    H={}
    for combo,val in res.items():
        if combo[0]==a: H[combo[3]]=H.get(combo[3],0)+val
    for s in slugs(a):
        HEAT[s]=H
# BOL101: bestand
b=json.load(open("bol101_summary.json"))
STOCK={}
for a,v in b.items():
    rec={"tot":v["tot"],"parcel":v["P"]["125"],"raekke":v["P"]["130"],"ejer":v["ej"],"B":v["B"]}
    for s in slugs(a):
        STOCK[s]=rec
# BYGB50: tag
r=json.load(open("bygb50_2026.json")); tl=r["labels"]
ROOF={}
for a,v in r["data"].items():
    rec={"tot":v["tot"],"T":v["T"]}
    for s in slugs(a):
        ROOF[s]=rec
# BY3: byer
t=json.load(open("by3_2026.json"))
TOWNS={c:[(n.split(" ",1)[1].replace(" (del af flere kommuner)",""),p) for n,p in lst if p] for c,lst in t.items()}
# 2/11 2026: Hørsholm-byområdet strækker sig ind i Rudersdal Kommune (DST BY3 "del af flere kommuner"); tydeligere navn på Holte-siden
TOWNS["holte"]=[("Hørsholm-byområdet (delen i Rudersdal)" if n=="Hørsholm" else n,p) for n,p in TOWNS["holte"]]
# 5/11 2026: DST BY3 har lagt Espergærde ind under Helsingør-byområdet (Espergærde 0 indbyggere 1/1 2026)
TOWNS["helsingoer"]=[("Helsingør-byområdet (inkl. Espergærde)" if n=="Helsingør" else n,p) for n,p in TOWNS["helsingoer"]]
# 6/11 2026: Stenløse alene har 0 i BY3 (lagt under Ølstykke-Stenløse)
TOWNS["stenloese"]=[(n,p) for n,p in TOWNS["stenloese"]]  # Ølstykke-Stenløse allerede korrekt navngivet
# 10/11 2026: Københavns Kommune har kun ét BY3-byområde (kommunens del af Hovedstadsområdet)
TOWNS["koebenhavn"]=[("København (kommunens del af hovedstadsområdet)" if n.startswith("København") else n,p) for n,p in TOWNS["koebenhavn"]]
# 13/11 2026: Gladsaxe og Lyngby-Taarbæk har kun ét BY3-byområde hver (kommunens del af Hovedstadsområdet; Skodsborg 0 indbyggere)
TOWNS["gladsaxe"]=[("Gladsaxe (kommunens del af hovedstadsområdet)" if n.startswith("Gladsaxe") else n,p) for n,p in TOWNS["gladsaxe"]]
TOWNS["kongens-lyngby"]=[("Lyngby-Taarbæk (kommunens del af hovedstadsområdet)" if n.startswith("Lyngby-Taarbæk") else n,p) for n,p in TOWNS["kongens-lyngby"]]
# 16/11 2026: Hørsholm-byområdet strækker sig ind i Fredensborg Kommune (DST BY3 "del af flere kommuner"; Kokkedal); Helsingør/Hillerød-delene er småbrøker
TOWNS["fredensborg"]=[("Hørsholm-byområdet (delen i Fredensborg Kommune, Kokkedal)" if n=="Hørsholm" else n,p) for n,p in TOWNS["fredensborg"] if n not in ("Helsingør","Hillerød")]
TOWNS["frederiksberg"]=[("Frederiksberg (del af hovedstadsområdet)" if n.startswith("Frederiksberg") else n,p) for n,p in TOWNS["frederiksberg"]]
TOWNS["gentofte"]=[("Gentofte (kommunens del af hovedstadsområdet)" if n.startswith("Gentofte") else n,p) for n,p in TOWNS["gentofte"]]
# 26/11 2026: Hvidovre har kun ét BY3-byområde (kommunens del af Hovedstadsområdet); Hørsholm-byområdet (48.797 i alt) går på tværs af Hørsholm, Rudersdal og Fredensborg – kun delen i Hørsholm Kommune hører til her; Trørød 0 indbyggere (lagt under Hørsholm-byområdet)
TOWNS["hvidovre"]=[("Hvidovre (kommunens del af hovedstadsområdet)" if n.startswith("Hvidovre") else n,p) for n,p in TOWNS["hvidovre"]]
TOWNS["hoersholm"]=[("Hørsholm-byområdet (delen i Hørsholm Kommune)" if n=="Hørsholm" else n,p) for n,p in TOWNS["hoersholm"]]
# 27/11 2026: Rødovre har kun ét BY3-byområde (kommunens del af Hovedstadsområdet)
TOWNS["roedovre"]=[("Rødovre (kommunens del af hovedstadsområdet)" if n.startswith("Rødovre") else n,p) for n,p in TOWNS["roedovre"]]
# 27/11 2026: Ballerup-byområdet er kommunens del af Hovedstadsområdet; Smørumnedre-byområdet (8.663 i alt) går på tværs af flere kommuner (DST BY3 "del af flere kommuner")
TOWNS["ballerup"]=[("Ballerup (kommunens del af hovedstadsområdet)" if n.startswith("Ballerup") else ("Smørumnedre-byområdet (på tværs af flere kommuner)" if n=="Smørumnedre" else n),p) for n,p in TOWNS["ballerup"]]
# 28/11 2026: Tårnby har kun ét BY3-byområde (kommunens del af Hovedstadsområdet)
TOWNS["taarnby"]=[("Tårnby (kommunens del af hovedstadsområdet)" if n.startswith("Tårnby") else n,p) for n,p in TOWNS["taarnby"]]
# 29/11 2026: Brøndby har kun ét BY3-byområde (kommunens del af Hovedstadsområdet)
TOWNS["broendby"]=[("Brøndby (kommunens del af hovedstadsområdet)" if n.startswith("Brøndby") else n,p) for n,p in TOWNS["broendby"]]
# 30/11 2026: Hillerød-byområdet (36.863 i alt) går på tværs af flere kommuner (DST BY3 "del af flere kommuner"); Herlev har kun ét BY3-byområde (kommunens del af Hovedstadsområdet)
TOWNS["hilleroed"]=[("Hillerød-byområdet (på tværs af flere kommuner)" if n=="Hillerød" else n,p) for n,p in TOWNS["hilleroed"]]
TOWNS["herlev"]=[("Herlev (kommunens del af hovedstadsområdet)" if n.startswith("Herlev") else n,p) for n,p in TOWNS["herlev"]]
# 01/12 2026
TOWNS["albertslund"]=[("Albertslund (kommunens del af hovedstadsområdet)" if n.startswith("Albertslund") else n,p) for n,p in TOWNS["albertslund"]]
TOWNS["glostrup"]=[("Glostrup (kommunens del af hovedstadsområdet)" if n.startswith("Glostrup") else n,p) for n,p in TOWNS["glostrup"]]
# 03/12 2026: Ishøj har ét BY3-byområde (kommunens del af Hovedstadsområdet); Smørumnedre-byområdet (21.918 i alt) går på tværs af Ballerup, Egedal og Furesø – kun delen i Egedal Kommune (10.835) hører til her
TOWNS["ishoej"]=[("Ishøj (kommunens del af hovedstadsområdet)" if n.startswith("Ishøj (del") else n,p) for n,p in TOWNS["ishoej"]]
TOWNS["smoerumnedre"]=[("Smørumnedre-byområdet (delen i Egedal Kommune)" if n.startswith("Smørumnedre") else n,p) for n,p in TOWNS["smoerumnedre"]]
# 04/12 2026: Birkerød-byområdet (21.242 i alt) strækker sig ind i andre kommuner – kun delen i Rudersdal Kommune (21.211) hører til her; Rudersdal har kun ét BY3-byområde (kommunens del af Hovedstadsområdet); Hørsholm-byområdet går på tværs af Hørsholm, Rudersdal og Fredensborg. Farum er et selvstændigt byområde i Furesø Kommune (Smørumnedre-byområdet går på tværs af Ballerup, Egedal og Furesø)
TOWNS["birkeroed"]=[("Birkerød-byområdet (delen i Rudersdal Kommune)" if n=="Birkerød" else ("Rudersdal (kommunens del af hovedstadsområdet)" if n.startswith("Rudersdal") else ("Hørsholm-byområdet (delen i Rudersdal)" if n=="Hørsholm" else n)),p) for n,p in TOWNS["birkeroed"]]
TOWNS["farum"]=[("Furesø (kommunens del af hovedstadsområdet)" if n.startswith("Furesø") else ("Smørumnedre-byområdet (delen i Furesø Kommune)" if n=="Smørumnedre" else n),p) for n,p in TOWNS["farum"] if n!="Birkerød"]
# 05/12 2026: Vallensbæk har ét BY3-byområde (kommunens del af Hovedstadsområdet) og Vallensbæk Landsby. Solrød Strand er selvstændigt byområde i Solrød Kommune; Havdrup (4.597) og Lille Skensved (66) er de dele af byområderne, der ligger i Solrød Kommune (DST BY3 "del af flere kommuner")
TOWNS["vallensbaek"]=[("Vallensbæk (kommunens del af hovedstadsområdet)" if n.startswith("Vallensbæk (del") else n,p) for n,p in TOWNS["vallensbaek"]]
TOWNS["solroed-strand"]=[("Havdrup-byområdet (delen i Solrød Kommune)" if n.startswith("Havdrup") else n,p) for n,p in TOWNS["solroed-strand"] if not n.startswith("Lille Skensved")]
# 06/12 2026: Hedehusene deler kommunekode 169 med Taastrup (1:mange). Hedehusene-byområdet (17.953) skal stå først på sin egen side; Taastrup beholder sin rækkefølge. Tallene for opvarmning, boligmasse og tage er kommunetal for Høje-Taastrup Kommune og deles med Taastrup.
TOWNS["hedehusene"]=sorted(TOWNS["hedehusene"],key=lambda x:(x[0]!="Hedehusene",-x[1]))
# 07/12 2026: Lillerød har kun 27 indbyggere i Birkerød-byområdets del i Allerød Kommune (DST BY3 "del af flere kommuner"); udeladt. Ikast og Lillerød er selvstændige byområder med egen kommunekode (756, 201) uden andre byer i repoet.
TOWNS["lilleroed"]=[(n,p) for n,p in TOWNS["lilleroed"] if n!="Birkerød"]
# 8/12 2026: Korsør deler kommunekode 330 med Slagelse; Korsør (byens egne tal) skal stå først, Slagelse-byområdet bagefter
TOWNS["korsoer"]=sorted(TOWNS["korsoer"],key=lambda x:(x[0]!="Korsør",-x[1]))
# 9/12 2026: Værløse deler kommunekode 190 (Furesø Kommune) med Farum (1:mange). Værløse (byens egne tal) skal stå først på sin side; opvarmning, boligmasse og tage er kommunetal for Furesø Kommune og vises som sådan. Farum beholder sin rækkefølge.
TOWNS["vaerloese"]=[("Furesø (kommunens del af hovedstadsområdet)" if n.startswith("Furesø") else ("Smørumnedre-byområdet (delen i Furesø Kommune)" if n=="Smørumnedre" else n),p) for n,p in TOWNS["vaerloese"] if n!="Birkerød"]
TOWNS["vaerloese"]=sorted(TOWNS["vaerloese"],key=lambda x:(not x[0].startswith("Værløse"),-x[1]))
# 12/12 2026: Jyllinge deler kommunekode 265 med Roskilde, og Lystrup deler kommunekode 751 med Aarhus (1:mange). Byens egen by skal stå først på sin side; opvarmning, boligmasse og tage er kommunetal for hhv. Roskilde og Aarhus Kommune og vises som sådan. Roskilde og Aarhus beholder deres rækkefølge.
TOWNS["jyllinge"]=sorted(TOWNS["jyllinge"],key=lambda x:(x[0]!="Jyllinge",-x[1]))
TOWNS["lystrup"]=sorted(TOWNS["lystrup"],key=lambda x:(x[0]!="Lystrup",-x[1]))
# 14/12 2026: Humlebæk deler kommunekode 210 med Fredensborg (1:mange). Humlebæk (byens egne tal) skal stå først på sin side; opvarmning, boligmasse og tage er kommunetal for Fredensborg Kommune og vises som sådan. Fredensborg beholder sin rækkefølge. Hørsholm-byområdet (delen i Fredensborg Kommune, Kokkedal) og de små Helsingør/Hillerød-dele håndteres som på Fredensborg-siden.
TOWNS["humlebaek"]=[("Hørsholm-byområdet (delen i Fredensborg Kommune, Kokkedal)" if n=="Hørsholm" else n,p) for n,p in TOWNS["humlebaek"] if n not in ("Helsingør","Hillerød")]
TOWNS["humlebaek"]=sorted(TOWNS["humlebaek"],key=lambda x:(x[0]!="Humlebæk",-x[1]))
# 15/12 2026: Beder-Malling deler kommunekode 751 med Aarhus og Lystrup (1:mange), og Galten deler kommunekode 746 med Skanderborg (1:mange). Byens egen by skal stå først på sin side; opvarmning, boligmasse og tage er kommunetal for hhv. Aarhus og Skanderborg Kommune og vises som sådan. Aarhus, Lystrup og Skanderborg beholder deres rækkefølge. DST BY3 har Beder og Malling med 0 indbyggere (lagt sammen i Beder-Malling).
TOWNS["beder-malling"]=sorted(TOWNS["beder-malling"],key=lambda x:(x[0]!="Beder-Malling",-x[1]))
TOWNS["galten"]=sorted(TOWNS["galten"],key=lambda x:(x[0]!="Galten",-x[1]))
# 16/12 2026: Sæby deler kommunekode 813 med Frederikshavn (1:mange). Sæby (byens egne tal) skal stå først på sin side; opvarmning, boligmasse og tage er kommunetal for Frederikshavn Kommune og vises som sådan. Frederikshavn beholder sin rækkefølge. Nykøbing Mors har egen kommunekode 773 (Morsø Kommune); DST BY3 skriver bynavnet "Nykøbing M".
TOWNS["saeby"]=sorted(TOWNS["saeby"],key=lambda x:(x[0]!="Sæby",-x[1]))
TOWNS["nykoebing-mors"]=[("Nykøbing Mors" if n=="Nykøbing M" else n,p) for n,p in TOWNS["nykoebing-mors"]]
# 17/12 2026: Nivå deler kommunekode 210 med Fredensborg og Humlebæk (1:mange). Nivå (byens egne tal) skal stå først på sin side; opvarmning, boligmasse og tage er kommunetal for Fredensborg Kommune og vises som sådan. Fredensborg og Humlebæk beholder deres rækkefølge. Hørsholm-byområdet (delen i Fredensborg Kommune, Kokkedal) og de små Helsingør/Hillerød-dele håndteres som på Fredensborg-siden. Aars har egen kommunekode 820 (Vesthimmerlands Kommune).
TOWNS["nivaa"]=[("Hørsholm-byområdet (delen i Fredensborg Kommune, Kokkedal)" if n=="Hørsholm" else n,p) for n,p in TOWNS["nivaa"] if n not in ("Helsingør","Hillerød")]
TOWNS["nivaa"]=sorted(TOWNS["nivaa"],key=lambda x:(x[0]!="Nivå",-x[1]))
# 18/12 2026: Løgten deler kommunekode 751 med Aarhus, Lystrup og Beder-Malling (1:mange), og Hundested deler kommunekode 260 (Halsnæs Kommune) med Frederiksværk (1:mange), selvom køen angiver same_kommune_as_existing null. Byens egen by skal stå først på sin side; opvarmning, boligmasse og tage er kommunetal for hhv. Aarhus og Halsnæs Kommune og vises som sådan. Aarhus, Lystrup, Beder-Malling og Frederiksværk beholder deres rækkefølge.
TOWNS["loegten"]=sorted(TOWNS["loegten"],key=lambda x:(x[0]!="Løgten",-x[1]))
TOWNS["hundested"]=sorted(TOWNS["hundested"],key=lambda x:(x[0]!="Hundested",-x[1]))
# 19/12 2026: Hørning deler kommunekode 746 med Skanderborg og Galten (1:mange), og Hadsten deler kommunekode 710 med Hinnerup (1:mange). Byens egen by skal stå først på sin side; opvarmning, boligmasse og tage er kommunetal for hhv. Skanderborg og Favrskov Kommune og vises som sådan. Skanderborg, Galten og Hinnerup beholder deres rækkefølge.
TOWNS["hoerning"]=sorted(TOWNS["hoerning"],key=lambda x:(x[0]!="Hørning",-x[1]))
TOWNS["hadsten"]=sorted(TOWNS["hadsten"],key=lambda x:(x[0]!="Hadsten",-x[1]))
# 20/12 2026: Sorø har egen kommunekode 340 (Sorø Kommune), mens Ribe deler kommunekode 561 med Esbjerg (1:mange). Ribe (byens egne tal) skal stå først på sin side; opvarmning, boligmasse og tage er kommunetal for Esbjerg Kommune og vises som sådan. Esbjerg beholder sin rækkefølge.
TOWNS["ribe"]=sorted(TOWNS["ribe"],key=lambda x:(x[0]!="Ribe",-x[1]))
with open("../../src/data_local_gen.py","w",encoding="utf-8") as f:
    f.write('# -*- coding: utf-8 -*-\n"""GENERERET af research/v4/make_local.py (data hentet 24/10 2026). Redigér ikke i hånden.\n'
            'PV: PVGIS 5.3 (SARAH3), kWh pr. kWp pr. år, 35° hældning, 14 % systemtab. HEAT: DST BOL102 2026, beboede parcel/stuehuse + række/kæde/dobbelthuse.\n'
            'STOCK: DST BOL101 2026 (samme boligtyper). ROOF: DST BYGB50 2026, antal parcel- og rækkehusbygninger efter tagmateriale. TOWNS: DST BY3 folketal 1/1 2026."""\n')
    for name,obj in (("PV",PV),("HEAT",HEAT),("STOCK",STOCK),("ROOF",ROOF),("ROOF_LABELS",tl),("TOWNS",TOWNS)):
        f.write(f"{name} = "+pprint.pformat(obj,width=200,sort_dicts=False)+"\n")
print("ok", {c:PV[c]["syd"] for c in PV})
