LOT="Lot 497 (1er janv. 2027) : Citroen, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Citro\u00ebn"
_d=" ; base sans conducteur"
_a=" ; base EU (avec conducteur) ; ATTENTION base differente des voisines cars-data"
_u="https://www.citroen.fr/content/dam/citroen/france/brochures/b2b/cbook/CT-CITROEN-JUMPY-E-JUMPY-JANVIER-2026.pdf"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"Berlingo","K9","1","1.5 BlueHDi 75",None,1398,"auto-data.net (taille M, 76 hp) : 1398 kg ; km77 (Talla M Live) : 1473 kg, soit 75 kg d ecart"+_d,"https://www.auto-data.net/en/citroen-berlingo-iii-m-phase-i-2018-1.5-bluehdi-76hp-34398"),
(M,"Jumpy","G9","1","2.0 HDi 120",None,1702,"Fourgon L1H1 : auto-data.net 1702 kg ; largus.fr (1200 L1H1 HDi120) : PTAC 2902 moins charge utile 1200 = 1702 (la fiche affiche 1852 a vide)"+_d,"https://www.auto-data.net/fr/citroen-jumpy-ii-2.0-hdi-120hp-l1h1-46276"),
(M,"Jumpy","G9","1","2.0 HDi 136",None,1717,"Fourgon L1H1 : auto-data.net 1717 kg ; largus.fr (1200 L1H1 HDi140) : PTAC 2917 moins charge utile 1200 = 1717 (la fiche affiche 1867 a vide)"+_d,"https://www.auto-data.net/fr/citroen-jumpy-ii-2.0-hdi-136hp-l1h1-dpf-18267"),
(M,"Jumpy","K0","2","\u00eb-Jumpy 136",None,1845,"CONSTRUCTEUR: caracteristiques techniques Citroen janvier 2026, fourgon taille M, 49 kWh : masse a vide mini CEE sans conducteur 1845 kg en 3 places (1837 en 2 places)",_u),
(M,"Jumpy","K0","2","\u00eb-Jumpy 136 75 kWh",None,2020,"CONSTRUCTEUR: caracteristiques techniques Citroen janvier 2026, fourgon taille M, 75 kWh : masse a vide mini CEE sans conducteur 2020 kg en 3 places (2010 en 2 places) ; auto-selection.com : 2020 kg",_u),
(M,"SpaceTourer","K0","1","\u00eb-SpaceTourer 136 75 kWh",None,2131,"CONSTRUCTEUR: ADAC (Herstellerangabe), e-Spacetourer M 75 kWh Feel (11/20 - 03/24) : Leergewicht (EU) 2131 kg, avec conducteur, comme les voisines ADAC","https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/spacetourer/1generation/316188/"),
(M,"Jumper","250","2","2.2 BlueHDi 180",None,2145,"CONSTRUCTEUR: ADAC (Herstellerangabe), fourgon L2H2 35 Heavy 2.2 BlueHDi 180 : Leergewicht (EU) 2145 kg ; largus.fr (L2H2 3.5 180ch Max, 2026) : 2155 kg"+_a,"https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/jumper/2generation-facelift-2/338282/"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l497"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
