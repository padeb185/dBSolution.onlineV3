LOT="Lot 472 (1er janv. 2027) : GMC, Chevrolet et Ram, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
G="GMC"; C="Chevrolet"; D="Ram"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(G,"Sierra 1500","GMT900","1","4.8 V8 306",4448,2018,"kbb.com, iseecars.com et auto123.com (2018 kg), Sierra 1500 cabine simple benne courte 2007, 2 roues motrices (kbb.com donne le meme poids au 4.3 V6)","https://www.kbb.com/gmc/sierra-1500-regular-cab/2007/specs"),
(G,"Sierra 1500","GMT900","1","Denali 6.2 V8 409",5383,2442,"edmunds.com et kbb.com, Sierra 1500 Denali 2007, double cabine, 4 roues motrices","https://www.edmunds.com/gmc/sierra-1500/2007/st-100860095/features-specs"),
(G,"Sierra 1500","K2XX","1","4.3 V6 289",4387,1990,"edmunds.com et kbb.com, Sierra 1500 cabine simple benne courte 2014, 2 roues motrices","https://www.kbb.com/gmc/sierra-1500-regular-cab/2014/specs"),
(C,"Suburban","T1XX","S","6.2 V8 426",5797,2629,"edmunds.com et iseecars.com (5475 lb chez cars.com, poids du 5.3, non retenu), Suburban High Country 2021, 2 roues motrices","https://www.edmunds.com/chevrolet/suburban/2021/st-401851443/features-specs"),
(D,"1500","DS","1","3.7 V6 218",4548,2063,"autopadre.com et kbb.com (4519 lb chez edmunds.com), Ram 1500 ST cabine simple 2011, 2 roues motrices","https://www.kbb.com/ram/1500-regular-cab/2011/specs"),
(D,"1500 Classic","DS","2","3.6 V6 309",4518,2049,"jdpower.com, Ram 1500 Classic Express cabine simple 2019, 2 roues motrices, recoupe par le tableau Ram 2018 du meme modele (4523.9 lb)","https://www.jdpower.com/cars/2019/ram/ram-1500-classic/regular-cab-express-2wd/specs"),
(D,"1500","DT","2","3.6 V6 eTorque 309",4789,2172,"edmunds.com et autos.yahoo.com (4820 et 4838 lb chez cars.com), Ram 1500 HFE Quad Cab 2025, 2 roues motrices","https://www.edmunds.com/ram/1500/2025/st-402033953/features-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l472"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
