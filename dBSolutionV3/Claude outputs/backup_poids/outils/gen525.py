import sys; sys.path.insert(0,'.'); sys.dont_write_bytecode=True
from voiture.voiture_modele.data.modeles import MODELES
O="Claude outputs/backup_poids/outils/"
AS="https://www.as-web.jp/supergt/367334/2"
s2="Minimum reglementaire FIA Super 2000 rallye 2009 (annexe J, art. 254A) : 1150 kg sans equipage en roues de 16 ou 18 pouces (asphalte), 1200 kg en roues de 15 pouces ; 1200 kg pour toutes en 2013"
S2="https://argent.fia.com/web/fia-public.nsf/E1999939AD85DCBCC125751D0052A020/$FILE/254A%20(09-10)-121208.pdf"
W=[
("Aston Martin","DBR9","6.0 V12 600",2005,None,1100,"conceptcarz.com et astonmartins.com, DBR9 600 bhp : 1100 kg ; Wikipedia : 1170 kg","https://astonmartins.com/?p=831"),
("Aston Martin","Lola-Aston B09/60","6.0 V12 650",2009,None,900,"Minimum reglementaire LMP1 2009 : 900 kg (Wikipedia, fiche Audi R15) ; 930 kg en 2010","https://en.wikipedia.org/wiki/Audi_R15_TDI"),
("Saleen","S7R","7.0 V8 600",2001,None,1150,"ultimatecarpage.com et supercars.net : 1150 kg ; more-cars.net : 1150 kg, 600 bhp","https://www.ultimatecarpage.com/spec/450/Saleen-S7-R.html"),
("Lamborghini","Murciélago R-GT","6.0 V12 600",2004,None,1100,"CONSTRUCTEUR: communique Lamborghini repris par supercars.net : poids de la classe, 1100 kg ; fastestlaps.com : 1100 kg","https://www.supercars.net/blog/?p=226755"),
("Maserati","MC12 GT1","6.0 V12 600",2004,None,1100,"supercars.net (MC12 Competizione, 620 bhp) et fastestlaps.com (MC12 GT1) : 1100 kg","https://www.supercars.net/blog/2004-maserati-mc12-competizione/"),
("Chevrolet Corvette","Corvette C6.R","GT1 7.0 V8 600",2005,None,1100,"Wikipedia et iRacing, C6.R GT1 590 hp : 1100 kg ; supercars.net : 1200 kg","https://en.wikipedia.org/wiki/Chevrolet_Corvette_C6.R"),
("Chevrolet Corvette","Corvette C6.R","GT2 5.5 V8 470",2009,None,1245,"Minimum reglementaire GTE : 1245 kg (gmauthority.com ; Wikipedia pour la C6.R GT2) ; ATTENTION base differente : pilote compris selon gmauthority","https://en.wikipedia.org/wiki/Chevrolet_Corvette_C6.R"),
("Chevrolet Corvette","Corvette C7.R","5.5 V8 500",2014,None,1245,"Minimum reglementaire GTE : 1245 kg (gmauthority.com ; Wikipedia) ; ATTENTION base differente : pilote et carburant compris ; 1110 kg sans, selon Wikipedia","https://en.wikipedia.org/wiki/Chevrolet_Corvette_C7.R"),
("Chevrolet Corvette","Corvette Z06 GT3.R","5.5 V8 600",2024,None,1250,"Poids d homologation FIA GT3 : 1250 kg (Balance de Performance du 05/04/2024, GT3-057) ; ballast en plus","https://www.Fia.com/sites/default/files/2024-04-05_fia_bop_gt3.pdf"),
("Chrysler","Viper GTS-R","8.0 V10 750",1996,None,1150,"Wikipedia (600 a 770 hp) et supercars.net (1997-2000) : 1150 kg","https://supercars.net/blog/1997-chrysler-viper-gts-r"),
("Chrysler","Chrysler LMP","6.0 V8 650",2000,None,900,"Minimum reglementaire LMP900 : 900 kg (revsinstitute.org)","https://automedia.revsinstitute.org/?p=87212"),
("Bentley","Speed 8","4.0 V8 Biturbo 600",2001,None,900,"Minimum reglementaire du Mans, categorie GTP : 900 kg, poids donne pour la Speed 8 600 hp (netcarshow.com)","https://www.netcarshow.com/bentley/2001-exp_speed_8/1024x768/wallpaper_01.htm"),
("MG","Lola-MG EX257","2.0 Turbo 500",2001,None,675,"Minimum reglementaire LMP675 : 675 kg (revsinstitute.org ; supercars.net) ; environ 690 kg au lancement selon Wikipedia","https://www.supercars.net/blog/2002-mg-ex257/"),
("Lola","B05/40","AER P07 2.0 Turbo 507",2005,None,750,"Minimum reglementaire LMP2 2004 : 750 kg (tntsports.co.uk)","https://www.tntsports.co.uk/sports-car/le-mans-24-hour/2004/_sto600343/story.shtml"),
("Bentley","Continental GT3","4.0 V8 Biturbo 600",2013,None,1300,"supercars.net (a sec) et whichcar.com.au, 600 bhp : 1300 kg ; poids d homologation FIA 1300 kg (as-web.jp)","https://www.supercars.net/cars/6146.html"),
("Nissan","GT-R Nismo GT3","3.8 V6 Biturbo 550",2012,None,1285,"Poids d homologation FIA GT3-048 (2018) : 1285 kg (as-web.jp) ; lapmeta.com : 1285 kg, 550 hp ; 1290 kg pour la version 2015",AS),
("Lexus","RC F GT3","5.4 V8 540",2017,None,1300,"Poids d homologation FIA GT3-046 : 1300 kg (as-web.jp) ; ballast en plus",AS),
("Acura","NSX GT3","3.5 V6 Biturbo 550",2017,None,1240,"Poids d homologation FIA GT3-047 : 1240 kg (as-web.jp) ; lapmeta.com : 1240 kg, 550 hp",AS),
("BMW","M4 GT3","3.0 L6 Biturbo 590",2022,None,1265,"Poids d homologation FIA GT3-053, version de janvier 2022 : 1265 kg (Balance de Performance du 27/10/2023) ; 1288 kg pour l Evo 2025","https://www.fia.com/sites/default/files/2023_fia_gt_world_cup_bop_27.10.23.pdf"),
("Holden","Commodore V8 Supercar","5.0 V8 650",1993,None,1355,"Minimum reglementaire V8 Supercars avant 2013 : 1355 kg (autosport.com) ; 1350 kg selon carmag.co.za ; 1400 kg pilote compris en 2013","https://www.autosport.com/supercars/news/car-of-the-future-details-announced-4437453/4437453/"),
("MG","MG6 GT BTCC","2.0 Turbo 350",2012,None,1270,"Minimum reglementaire BTCC NGTC, traction : 1270 kg (btcc.net ; autosport 2018) ; ATTENTION base differente : pilote compris","https://btcc.net/?p=95222"),
("MG","MG ZS BTCC","2.0 300",2001,None,1150,"Minimum reglementaire BTC Touring : 1150 kg (autosport.com ; Wikipedia) ; ATTENTION base differente : pilote compris","https://en.wikipedia.org/wiki/BTC-T_MG_ZS_EX259"),
("Peugeot Sport","2008 DKR","DKR 3.0 V6 Biturbo Diesel 340",2015,None,1280,"Minimum reglementaire Dakar deux roues motrices : 1280 kg, atteint par la 2008 DKR 340 ch (autofacil.es)","https://www.autofacil.es/peugeot/2014/10/04/peugeot-2008-dkr-vuelta-dakar/20604.html"),
("Skoda","Fabia S2000","2.0 270",2009,None,1150,s2,S2),
("Fiat","Grande Punto S2000","2.0 270",2006,None,1150,s2,S2),
("Peugeot Sport","207 S2000","S2000 2.0 280",2007,None,1150,s2,S2),
]
R=[]
for b0,m,k,y,lb,kg,n,u in W:
    if lb: kg=round(lb*0.45359237)
    h=[x for x in MODELES[b0] if x.get("modele")==m and x.get("annee_debut")==y and x.get("variante")==k]
    if len(h)!=1: print("??",b0,m,k,len(h)); continue
    h=h[0]; R.append((b0,m,h["generation"],str(h["phase"]),h["variante"],lb,kg,n,u))
t=open(O+"data524.py").read()
a=t.index('R=[ #'); b=t.index("\nS=[]")
t=t[:a]+"R=[ # marque, modele, generation, phase, variante, livres, kg, note, url\n"+"".join(repr(r)+",\n" for r in R)+"]"+t[b:]
t=t.replace("Lot 524","Lot 525").replace("_l524","_l525").replace("voitures de course de 27 marques","voitures de course, suite")
open(O+"data525.py","w").write(t); print(len(R),len(W),len({r[0] for r in R}))
