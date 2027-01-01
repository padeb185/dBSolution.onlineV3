import sys; sys.path.insert(0,'.'); sys.dont_write_bytecode=True
from voiture.voiture_modele.data.modeles import MODELES
O="Claude outputs/backup_poids/outils/"
FE="https://www.fiaformulae.com/en/news/2439/gen3-facts-performance-x-efficiency-x-sustainability"
TC="https://www.tcr-series.com/news/item/bop-the-minimum-weight-was-reduced-by-20kg"
WT="https://fia.com/node/6689"
WR="https://EN.wikipedia.com/wiki/World_Rally_Car"
GT="https://www2.motorauthority.com/news/1107386_2017-nissan-gt-r-super-gt-racer-revealed"
g3="Minimum reglementaire Formule E Gen3 (350 kW, 476 ch) : 840 kg (fiaformulae.com) ; ATTENTION base differente : pilote compris"
tc="Minimum reglementaire TCR, boite sequentielle : 1265 kg (tcr-series.com) ; ATTENTION base differente : pilote compris, comme la Hyundai i30 N TCR ; ballast d equilibrage en plus"
wt="Minimum reglementaire WTCC : 1100 kg (FIA) ; ATTENTION base differente : pilote compris, comme la C-Elysee WTCC"
wr="Minimum reglementaire World Rally Car 1997-2010 : 1230 kg (Wikipedia) ; equipage non mentionne, comme les autres WRC"
gt="Minimum reglementaire de la classe GT500 : 1020 kg (motorauthority.com, saison 2017 ; fiche Honda NSX-GT : plus de 1020 sans pilote ni carburant)"
W=[
("Alpine","A110 Cup / Rally / GT4","1.8 Turbo 270",2018,None,1050,"largus.fr (environ 1050 kg) et motor1.com, A110 Cup 270 ch : 1050 kg ; la brochure Alpine 2024 garde 1050 kg en 300 ch","https://fr.motor1.com/news/184908/a110-cup-alpine-competition-europe/"),
("Alpine","A110 Cup / Rally / GT4","GT4 Evo 1.8 Turbo 345",2023,None,1050,"CONSTRUCTEUR: brochure Alpine A110 GT4 evo : 1050 kg, selon equilibrage des performances ; puissance non lue dans l extrait","https://cdn.group.renault.com/alp/fr/pdf/competitions/Alpine-A110-GT4-evo_FR.pdf"),
("Cadillac V-Series","DPi-V.R","5.5 V8 600",2017,None,930,"Wikipedia et ultimatecarpage : 930 kg ; Wikipedia dit pilote et carburant compris","https://www.ultimatecarpage.com/car/6709/Cadillac-DPi-V.R.html"),
("Cadillac V-Series","V-Series.R","5.5 V8 Hybride 680",2023,None,1030,"Minimum reglementaire de la classe Hypercar (LMDh) 1030 kg, repris par Wikipedia pour la V-Series.R ; meme base que les autres LMDh ; cadillac.com annonce 1080 kg","https://en.wikipedia.org/wiki/Cadillac_V-Series.R"),
("Chevrolet Corvette","Corvette C8.R","5.5 V8 500",2020,None,1245,"Wikipedia 1245 kg et lemansultimate.com 1240 kg sans carburant ni pilote, 500 bhp","https://en.wikipedia.org/wiki/Chevrolet_Corvette_C8.R"),
("Lamborghini","Huracán Super Trofeo","5.2 V10 620",2014,None,1270,"CONSTRUCTEUR: lamborghini.com, Huracan LP 620-2 Super Trofeo : poids a sec 1270 kg, 620 ch","https://www.lamborghini.com/en-en/motorsport/motorsport-models/heritage"),
("Lamborghini","Huracán GT3","5.2 V10 585",2015,None,1239,"pmw-magazine.com et caradvice.com.au : 1239 kg ; lambocars.com : 1230 kg ; equilibrage des performances en plus","https://www.pmw-magazine.com/uncategorized/lamborghini-squadra-corse-unveils-huracan-gt3.html"),
("McLaren","Senna GTR","4.0 V8 Biturbo 825",2019,None,1188,"evo.co.uk et supercars.net : poids a sec le plus bas 1188 kg, 825 PS","https://www.supercars.net/blog/mclaren-senna-gtr/"),
("Mercedes-AMG","AMG GT3","6.3 V8 550",2016,None,1285,"autobild.de et more-cars.net : 1285 kg, 550 PS","https://www.autobild.de/artikel/mercedes-amg-gt3-2016--13204381.html"),
("DS Automobiles","DS E-Tense FE","Électrique 476",2015,None,840,g3,FE),
("Jaguar","I-Type","Électrique 476",2016,None,840,g3,FE),
("Nissan","Formule E","Électrique 476",2018,None,840,g3,FE),
("Mercedes-Benz","EQ Silver Arrow","Électrique 340",2019,None,900,"Minimum reglementaire Formule E Gen2 (250 kW) : 900 kg (fiaformulae.com) ; ATTENTION base differente : pilote compris",FE),
("Maserati","Tipo Folgore","Électrique 476",2023,None,850,"CONSTRUCTEUR: maserati.com, Tipo Folgore 350 kW : 850 kg ; ATTENTION base differente : pilote compris","https://maserati.com/gb/en/corse/formula-e/car"),
("Audi","R15 TDI","5.5 V10 TDI 600",2009,None,900,"Minimum reglementaire LMP1 2009 : 900 kg (Wikipedia ; 930 kg en 2010)","https://en.wikipedia.org/wiki/Audi_R15_TDI"),
("Skoda","Octavia WRC","2.0 Turbo 300",1999,None,1230,"CONSTRUCTEUR: skoda.co.uk, Octavia WRC 300 hp : 1230 kg, minimum du reglement","https://skoda.co.uk/news/details/skoda-celebrates-25-years-since-world-rally-championship-debut"),
("Skoda","Fabia WRC","2.0 Turbo 300",2003,None,1230,"crash.net (fiche technique) et juwra.com : 1230 kg","https://www.crash.net/wrc/news/110919/1/skoda-fabia-wrc-technical-specifications"),
("Skoda","Fabia RS Rally2","1.6 Turbo 290",2015,None,1230,"CONSTRUCTEUR: skoda-motorsport.com, Fabia Rally2 et Rally2 evo : poids minimum 1230 kg ; RS Rally2 : 1230 kg selon Wikipedia","https://www.skoda-motorsport.com/en/skoda-fabia-rally2-a-rally2-evo/"),
("Subaru","Impreza WRC","2.0 Turbo 300",1997,None,1230,"juwra.com (WRC2000 a WRC2008) et supercars.net (2002 et 2007) : 1230 kg, 300 hp ; equipage non mentionne","https://www.supercars.net/blog/2007-subaru-impreza-wrc2007"),
("Mitsubishi","Lancer WRC","2.0 Turbo 300",2001,None,1230,wr,WR),
("Suzuki","SX4 WRC","2.0 Turbo 320",2007,None,1230,wr,WR),
("SEAT","Córdoba WRC","2.0 Turbo 300",1998,None,1230,wr,WR),
("Aston Martin","Vantage GT3","4.0 V8 Biturbo 535",2019,None,1245,"CONSTRUCTEUR: media.astonmartin.com, 14/06/2018, Vantage GT3 535 bhp : 1245 kg a sec","https://media.astonmartin.com/?p=27587"),
("Aston Martin","Vantage GTE","4.5 V8 470",2012,None,1240,"CONSTRUCTEUR: media.astonmartin.com, collection Legacy, V8 Vantage GTE : poids a sec 1240 kg, selon equilibrage des performances ; puissance donnee : plus de 500 bhp","https://media.astonmartin.com/?p=61803"),
("Aston Martin","Vantage GTE","4.0 V8 Biturbo 510",2018,None,1245,"ultimatecarpage.com et lemansultimate.com (500 bhp, sans carburant ni pilote) : 1245 kg ; poids de base ACO","https://lemansultimate.com/?p=1603"),
("Brabham","BT62","BT62 5.4 V8 710",2018,None,972,"auto-data.net et auto-motor-und-sport.de, BT62 710 PS : 972 kg ; a sec selon carsales.com.au","https://www.auto-motor-und-sport.de/marken-modelle/brabham/bt-62/"),
("Honda","Civic Type R TCR","2.0 Turbo 340",2018,None,1265,tc,TC),
("SEAT","Leon Cupra TCR","2.0 Turbo 330",2015,None,1265,tc,TC),
("Peugeot Sport","308 TCR","TCR 1.6 Turbo 350",2018,None,1265,tc,TC),
("Volkswagen","Golf GTI TCR","2.0 Turbo 350",2016,None,1265,tc+" ; 1230 kg en DSG",TC),
("Honda","Civic WTCC","1.6 Turbo 380",2012,None,1100,wt+" ; 1150 kg en 2013",WT),
("Lada","Vesta WTCC","1.6 Turbo 380",2015,None,1100,wt,WT),
("Lada","Granta WTCC","1.6 Turbo 380",2014,None,1100,wt,WT),
("Volvo","S60 Polestar TC1","1.6 Turbo 380",2014,None,1100,wt,WT),
("Honda","NSX-GT","2.0 Turbo 650",2014,None,1020,"CONSTRUCTEUR: honda.racing, NSX-GT 2023 : plus de 1020 kg sans pilote ni carburant, minimum de la classe GT500 ; puissance donnee : plus de 550 ch","https://honda.racing/super-gt/machines/nsx-gt"),
("Honda","NSX JGTC / Super GT","3.5 V6 500",1997,None,1140,"CONSTRUCTEUR: honda.co.jp, NSX-GT 2008 (3.5 V6) : 1140 kg ou plus ; poids de 2008, peut differer les autres saisons","https://www.honda.co.jp/SuperGT/spcontents2008/nsx-gt/spec/"),
("Lexus","LC 500 GT500","2.0 Turbo 650",2017,None,1020,"CONSTRUCTEUR: newsroom.lexus.eu, LC 500 de Super GT 2017 : poids minimum 1020 kg","https://newsroom.lexus.eu/all-new-lexus-race-car-revealed-for-2017-super-gt-series/"),
("Nissan","GT-R GT500","2.0 Turbo 650",2008,None,1020,gt,GT),
("Chevrolet","NASCAR Cup","5.86 V8 750",1955,3200,0,"Minimum reglementaire NASCAR Cup Next Gen (depuis 2022) : 3200 lb sans pilote ni carburant, 3400 lb avec (evo.co.uk, Wikipedia)","https://www.evo.co.uk/racing/207725/the-anatomy-of-a-nascar-cup-car-under-the-skin-of-the-200mph-v8-racer"),
("Ford USA","NASCAR Cup","5.86 V8 750",1955,3200,0,"Minimum reglementaire NASCAR Cup Next Gen (depuis 2022) : 3200 lb sans pilote ni carburant, 3400 lb avec (evo.co.uk, Wikipedia)","https://www.evo.co.uk/racing/207725/the-anatomy-of-a-nascar-cup-car-under-the-skin-of-the-200mph-v8-racer"),
]
R=[]
for b0,m,k,y,lb,kg,n,u in W:
    if lb: kg=round(lb*0.45359237)
    h=[x for x in MODELES[b0] if x.get("modele")==m and x.get("annee_debut")==y and x.get("variante")==k]
    if len(h)!=1: print("??",b0,m,k,len(h)); continue
    h=h[0]; R.append((b0,m,h["generation"],str(h["phase"]),h["variante"],lb,kg,n,u))
t=open(O+"data523.py").read()
a=t.index('R=[ #'); b=t.index("\nS=[]")
t=t[:a]+"R=[ # marque, modele, generation, phase, variante, livres, kg, note, url\n"+"".join(repr(r)+",\n" for r in R)+"]"+t[b:]
t=t.replace("Lot 523","Lot 524").replace("_l523","_l524").replace(" : Toyota, Porsche et BMW, fiches"," : voitures de course de 24 marques, fiches")
open(O+"data524.py","w").write(t); print(len(R),len(W),len({r[0] for r in R}))
