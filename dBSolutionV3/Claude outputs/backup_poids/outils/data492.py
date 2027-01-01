LOT="Lot 492 (1er janv. 2027) : Audi, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Audi"
_d=" ; base DIN (sans conducteur), comme les variantes voisines"
_p=" ; ATTENTION base differente : pilote compris"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"A2 e-tron","MEB+","1","A2 e-tron 326",None,1930,"CONSTRUCTEUR: fiche technique Audi A2 e-tron 240 kW : 1930 kg sans conducteur, 2005 kg avec ; base DIN (sans conducteur)","https://uploads.audi.com/system/production/car_motorizations/1751/file_en/26997d9095d63c61b476a74039c4b4f4eba2e4db/eTD-Audi-A2-e-tron-240kW_261001.pdf"),
(M,"A6 e-tron","PPE","1","A6 e-tron quattro 428",None,2285,"CONSTRUCTEUR: Audi A6 Sportback e-tron, donnees techniques : 2285 kg sans conducteur, 2360 avec ; autotijd.be (quattro 315 kW, 428 PS) : memes valeurs"+_d,"https://www.audi.com/en/a6-sportback-e-tron-909/technical-data"),
(M,"A4 DTM","DTM 2004","1","4.0 V8 460",None,1080,"CONSTRUCTEUR: Audi, A4 DTM (saison 2004, environ 460 hp) : 1080 kg pilote compris ; ultimatecarpage : 1080 kg ; 1050 a 1070 kg les saisons suivantes selon Wikipedia"+_p,"https://audi-mediacenter.com/en/press-releases/audi-a4-dtm-a-masterpiece-8582"),
(M,"RS 5 Turbo DTM","DTM Class One","1","2.0 Turbo 610",None,986,"CONSTRUCTEUR: Audi in the 2019 DTM, RS 5 DTM (plus de 610 hp) : poids minimal 986 kg sans pilote","https://www.audi-mediacenter.com/en/audi-in-the-2019-dtm-11408/download"),
(M,"R8 LMP","R8 (LMP900)","1","3.6 V8 Biturbo 610",None,900,"supercars.net (Audi R8 2002, 610 bhp) et totalmotorsport.com (610 hp) : 900 kg, lest compris","https://www.supercars.net/blog/2002-audi-r8"),
(M,"R10 TDI","R10","1","5.5 V12 TDI 650",None,925,"supercars.net (Audi R10 2006, 650 hp) : 925 kg ; Wikipedia : 925 kg, minimum LMP1 2006, pilote compris selon cette page","https://supercars.net/blog/2006-audi-r10"),
(M,"R18","R18","1","3.7 V6 TDI 540",None,900,"fiawec.com : minimum LMP1 de 900 kg ; Wikipedia : Audi R18 900 kg, lest compris","https://www.fiawec.com/en/news/audis-weight-saving-programme/159"),
(M,"R18","R18","1","e-tron quattro 3.7 V6 TDI Hybride 1000",None,875,"CONSTRUCTEUR: Audi Sport Factbook 2016, R18 (728 kW hybride compris) : 875 kg, minimum LMP1 hybride 2016 ; 915 kg de minimum annonce avant 2014","https://audi-mediacenter.com/en/publications/motorsport/audi-sport-factbook-2016-314/download"),
(M,"R8 LMS","GT3","1","5.2 V10 500",None,1250,"CONSTRUCTEUR: Audi, poids homologue passe de 1250 kg (premiere generation) a 1225 kg (2015)","https://www.audi-mediacenter.com/en/audi-in-gt-racing-2015-3797/the-new-audi-r8-lms-lighter-and-safer-than-ever-before-3803"),
(M,"R8 LMS","GT3","1","5.2 V10 585",None,1225,"CONSTRUCTEUR: Audi, R8 LMS 2015 : poids homologue 1225 kg ; auto-data.net (585 hp) : 1225 kg ; evo II (2022) : 1235 kg","https://www.audi-mediacenter.com/en/audi-in-gt-racing-2015-3797/the-new-audi-r8-lms-lighter-and-safer-than-ever-before-3803"),
(M,"RS Q e-tron","Dakar","1","EREV 2.0 Turbo 390",None,2100,"CONSTRUCTEUR: Audi, RS Q e-tron (Dakar 2023 et 2024) : poids minimal 2100 kg sans equipage ; 2000 kg en 2022 selon motorsport.com","https://www.audi-mediacenter.com/en/publications/motorsport/technical-data-audi-rs-q-e-tron-e2-1177/download"),
(M,"R26","F1","1","1.6 V6 Turbo Hybride 1000",None,768,"f1-fansite.com (Audi R26) : minimum 768 kg ; redbullracing.com : 768 kg pilote compris, sans carburant"+_p,"https://www.f1-fansite.com/f1-cars/audi-r26-specs-facts/"),
("Mercedes-Benz","Classe C","W202","2","C 200 Kompressor 192",None,1410,"CONSTRUCTEUR: archives publiques Mercedes-Benz, C 200 Kompressor / W 202 E 20 ML (1997-2000) : 1410 kg selon EG 92/21 ; auto-data.net : 1410 kg ; ATTENTION base differente : EG (conducteur 68 kg et bagages 7 kg compris)","https://mercedes-benz-publicarchive.com/marsClassic/de/instance/ko/C-200-Kompressor.xhtml?oid=5499"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l492"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
