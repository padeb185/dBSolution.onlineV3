LOT="Lot 498 (1er janv. 2027) : Volkswagen, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Volkswagen"
_e=" ; base avec conducteur, comme les voisines de la meme phase"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"Polo","AW","1","GTI 2.0 TSI 207",None,1286,"CONSTRUCTEUR: poids a vide annonce par Volkswagen pour la GTI restylee de 2021 (207 ch) : 1286 kg (caradisiac, motor1) ; auto-data.net 1286 kg ; base non precisee","https://www.caradisiac.com/volkswagen-devoile-la-polo-gti-restylee-190781.htm"),
(M,"Golf","Mk8","2","GTI Clubsport 2.0 TSI 300",None,1459,"carenthusiast (2024) : 1459 kg ; auto-data.net : 1384 kg, soit 75 kg d ecart"+_e,"https://www.carenthusiast.com/reviews/article/13777/-/2024-Volkswagen-Golf/First+drive%3A+GTI+Clubsport.html"),
(M,"Arteon","3H","2","1.5 TSI 150",None,1527,"autotijd.be (2021-2024) et encycarpedia : 1527 kg ; topgear (SE Nav, boite manuelle) : 1452 kg, soit 75 kg d ecart"+_e,"https://autotijd.be/en/weight/volkswagen/arteon/15-tsi-150-hp-manual-2701"),
(M,"Scirocco","13","2","R 2.0 TSI 280",None,1426,"km77 : 1426 kg ; auto-selection.com : 1351 kg, soit 75 kg d ecart"+_e,"https://www.km77.com/coches/volkswagen/scirocco/2014/estandar/r/scirocco-r-20-tsi-280-cv/datos"),
(M,"Touareg","CR","1","R eHybrid 462",None,2533,"CONSTRUCTEUR: volkswagen-newsroom, donnees techniques Touareg R : Kerb weight (DIN) 2533 kg ; auto-data.net 2533 kg","https://www.volkswagen-newsroom.com/en/touareg-ehybrid-and-touareg-r-international-media-drive-6461/the-technical-data-of-the-new-touareg-hybrid-models-6507"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l498"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
