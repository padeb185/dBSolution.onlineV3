LOT="Lot 479 (1er janv. 2027) : Cadillac et Mercury, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
V="Cadillac V-Series"; C="Cadillac"; M="Mercury"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(V,"Escalade-V","T1XX","1","Escalade-V 6.2 V8 Compresseur 691",6217,2820,"CONSTRUCTEUR: Cadillac, Escalade-V 2023, 682 hp : 6217 lb (2820 kg) ; ESV : 6407 lb","https://news.cadillac.com/newsroom.detail.html/Pages/news/us/en/2022/may/0511-escaladev.html"),
(C,"Optiq","BEV3","O","AWD 304",5192,2355,"2025 AWD, 300 hp : 5192 lb chez cars.com et iSeeCars","https://www.cars.com/research/cadillac-optiq-2025/specs"),
(C,"Vistiq","BEV3","V","AWD 622",6326,2869,"2026 AWD, 615 hp : 6326 lb chez cars.com, KBB, Edmunds et iSeeCars","https://www.cars.com/research/cadillac-vistiq-2026/specs"),
(C,"XT5","C1XX","1","2.0 Turbo 241",3915,1776,"2020 Luxury traction, 237 hp : 3915 lb chez TrueCar et Autoblog","https://www.truecar.com/cadillac/xt5/2020/specs/"),
(C,"XT6","C1XX","6","2.0 Turbo 241",4362,1979,"2021 Luxury traction, 235 hp : 4362 lb chez cars.com ; borne basse Autoblog identique","https://www.cars.com/research/cadillac-xt6-2021/specs"),
(C,"CT6","Omega","1","Platinum 4.2 V8 Twin Turbo 507",4634,2102,"500 hp AWD : 4634 lb chez iSeeCars (2019), KBB et Auto123 (2020) ; cars.com 2020 affiche 5617","https://www.auto123.com/en/specs/cadillac/ct6/cadillac-ct6-2020-platinum-4dr-sdn-407261/"),
(C,"CT6","Omega","1","Plug-in 340",4537,2058,"hybride rechargeable propulsion, 335 hp : 4537 lb chez Edmunds et KBB (2018), Autoblog (2017) et CarGurus","https://www.edmunds.com/cadillac/ct6/2018/plug-in-hybrid/features-specs"),
(C,"STS","Sigma","S","3.6 V6 306",3973,1802,"propulsion, 302 hp : 3973 lb chez cars.com (2009) et KBB (2008 et 2009) ; iSeeCars 2008 : 3921","https://www.cars.com/research/cadillac-sts-2009/specs/301616/"),
(C,"Escalade","GMT800","1","5.3 V8 289",5333,2419,"2002 2 roues motrices, 285 hp : 5333 lb chez cars.com, Edmunds et iSeeCars","https://www.edmunds.com/cadillac/escalade/2002/st-100002005/features-specs"),
(C,"Catera","V-body","1","3.0 V6 203",3770,1710,"200 hp : 3770 lb chez cars.com (2001), KBB et iSeeCars (2000)","https://www.cars.com/research/cadillac-catera-2001/specs"),
(M,"Grand Marquis","Panther","2","4.6 V8 203",3958,1795,"2000 GS, 200 hp : 3958 lb chez cars.com et KBB ; Edmunds et iSeeCars : 3917","https://www.cars.com/research/mercury-grand_marquis-2000/specs"),
(M,"Villager","Villager","1","3.3 V6 172",3847,1745,"2000 version de base, 170 hp : 3847 lb chez cars.com et iSeeCars","https://www.cars.com/research/mercury-villager-2000/specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l479"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
