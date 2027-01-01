LOT="Lot 478 (1er janv. 2027) : Cadillac V-Series et Buick, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
V="Cadillac V-Series"; B2="Buick"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(V,"CTS-V","Sigma","1","CTS-V 5.7 V8 406",3850,1746,"2004, 400 hp, boite manuelle : 3850 lb chez Edmunds, KBB, iSeeCars et Autobytel","https://www.edmunds.com/cadillac/cts-v/2004/features-specs"),
(V,"CTS-V","Sigma","1","CTS-V 6.0 V8 406",3850,1746,"2006, 400 hp : 3850 lb chez cars.com, iSeeCars et KBB","https://www.cars.com/research/cadillac-cts_v-2006/specs/"),
(V,"CTS-V","Sigma II","1","CTS-V 6.2 V8 Compresseur 564",4222,1915,"556 hp : 4222 lb chez Edmunds, KBB et Autoblog (2009) et cars.com (2010) ; cars.com et Autobytel affichent pour 2009 3850 lb, valeur de la generation precedente","https://www.edmunds.com/cadillac/cts-v/2009/trims"),
(V,"Lyriq-V","BEV3","1","Lyriq-V 624",5980,2712,"CONSTRUCTEUR: GM Canada, Lyriq-V 2026, 615 hp : 5980 lb (2713 kg) ; KBB et Edmunds : 5990 lb","https://news.gm.ca/en/home.detail.html/Pages/news/ca/en/2025/jan/0123_cadillac-lyriq-v.html"),
(V,"Optiq-V","BEV3","O","Optiq-V 527",5445,2470,"CONSTRUCTEUR: GM, Optiq-V 2026, 519 hp : 5445 lb (2470 kg)","https://news.gm.com/home.detail.html/Pages/news/us/en/2025/jun/0609-optiq-v.html"),
(B2,"Regal","E2XX","1","Sportback 2.0 Turbo 254",3748,1700,"2018 Sportback traction, 250 hp : 3748 lb chez cars.com et iSeeCars","https://www.cars.com/research/buick-regal_sportback-2018/specs"),
(B2,"Regal","E2XX","1","TourX 2.0 Turbo 254",3708,1682,"2018 TourX AWD version de base, 250 hp : 3708 lb chez cars.com et iSeeCars (TrueDelta : 3906)","https://www.cars.com/research/buick-regal_tourx-2018/specs"),
(B2,"Regal","E2XX","1","GS 3.6 V6 314",4270,1937,"2018 Sportback GS AWD, 310 hp : 4270 lb chez cars.com ; iSeeCars donne aussi 4270 pour une finition du meme modele","https://www.cars.com/research/buick-regal_sportback-2018/specs/396873"),
(B2,"Verano","Delta II","1","2.4 182",3300,1497,"2013, 180 hp : 3300 lb chez cars.com, KBB et Edmunds (meme poids affiche pour le 2.0 Turbo)","https://www.cars.com/research/buick-verano-2013/specs/352947/"),
(B2,"Enclave","Lambda","1","3.6 V6 292",4780,2168,"2009 traction, 288 hp : 4780 lb chez Edmunds, KBB et iSeeCars ; Auto123 : 2168 kg","https://www.edmunds.com/buick/enclave/2009/features-specs/?sub=suv"),
(B2,"Enclave","C1XX","2","2.5 Turbo 333",4537,2058,"2025 traction, 328 hp : 4537 lb chez cars.com et Edmunds","https://www.cars.com/research/buick-enclave-2025/specs/458994/"),
(B2,"Century","W-body","1","3.1 V6 177",3368,1528,"2000 Custom, 175 hp : 3368 lb chez Edmunds et KBB, 3369 chez cars.com","https://www.edmunds.com/buick/century/2000/sedan/features-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l478"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
