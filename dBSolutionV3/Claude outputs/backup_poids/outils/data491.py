LOT="Lot 491 (1er janv. 2027) : BMW, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="BMW"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"V12 LMR","V12 LMR","1","6.0 V12 580",None,900,"CONSTRUCTEUR: BMW Group UK, fiche BMW V12 LMR (580 hp) : weight 900 kg ; supercars.net et ultimatecarpage : 900 kg","https://press.bmwgroup.com/united-kingdom/article/attachment/T0261151EN_GB/362384"),
(M,"M3 GTR","E46","C","4.0 V8 450",None,1120,"version course 2001 : supercars.net 1120 kg ; automobile.fandom.com 2450 lb (1111 kg, 330 kW) ; base (pilote, carburant) non precisee ; la version route pese 1350 kg","https://www.supercars.net/blog/2001-bmw-m3-gtr-2/"),
(M,"M6 GT3","F13","C","4.4 V8 Biturbo 585",None,1300,"CONSTRUCTEUR: BMW annonce moins de 1300 kg sans pilote (585 hp) : valeur = borne haute ; Top Gear et carsales : 1300 kg","https://www.press.bmwgroup.com/global/article/detail/T0234285EN/bmw-presents-the-bmw-m6-gt3-at-the-iaa-cars-2015-in-frankfurt"),
(M,"M4 DTM","F82","C","4.0 V8 500",None,1120,"topgear.com : 1120 kg (500 bhp) ; Wikipedia : 1120 kg pilote compris (2015-2016) ; BMW annoncait 1110 kg avec pilote en 2014 ; ATTENTION base differente : pilote compris","https://www.topgear.com/car-reviews/bmw/m4-dtm-2dr/spec"),
(M,"M4 DTM","F82","C","Class One 2.0 Turbo 610",None,981,"CONSTRUCTEUR: BMW, 16/01/2019 : poids minimal reglementaire 981 kg sans pilote ni carburant","https://press.bmwgroup.com/deutschland/article/attachment/T0290204DE/422638"),
(M,"M8 GTE","F92","C","4.0 V8 Biturbo 510",None,1220,"CONSTRUCTEUR: BMW Motorsport, BMW M8 GTE : 1220 kg (plus de 500 hp selon classification) ; evo.co.uk : 1220 kg","https://www.press.bmwgroup.com/global/article/detail/T0289845EN/alessandro-zanardi:-from-sprint-to-marathon-from-the-bmw-m4-dtm-to-the-bmw-m8-gte?language=en"),
(M,"M Hybrid V8","LMDh","1","4.0 V8 Biturbo Hybride 680",None,1030,"CONSTRUCTEUR: BMW M Hybrid V8 Media Guide 2023 : poids minimal 1030 kg sans pilote ; BMW annonce environ 640 hp reglementes, la reference indique 680","https://www.press.bmwgroup.com/global/article/attachment/T0407847EN/572672"),
(M,"iFE","Formule E","1","\u00c9lectrique 340",None,900,"CONSTRUCTEUR: BMW, iFE.18 : poids minimal 900 kg pilote et batterie compris ; ATTENTION base differente : pilote compris","https://www.press.bmwgroup.com/deutschland/article/attachment/T0288480DE/420394"),
(M,"BMW Sauber F1","F1.06 / F1.09","1","2.4 V8 750",None,600,"BMW Sauber F1.06 : f1technical.net 600 kg pilote et camera compris ; Wikipedia : 600 kg pilote compris ; ATTENTION base differente : pilote compris ; F1.07 a F1.09 non verifiees","https://f1technical.net/f1db/cars/901/bmw-sauber-f106"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l491"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
