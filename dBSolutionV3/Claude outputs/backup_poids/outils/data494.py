LOT="Lot 494 (1er janv. 2027) : Renault, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Renault"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"M\u00e9gane","Z","2","1.5 dCi 95",None,1215,"auto-data.net (phase III 2014, 95 hp) : 1215 kg ; largus.fr (1.5 dCi 95 Life eco2) : 1290 kg, soit 75 kg d ecart ; base sans conducteur","https://www.auto-data.net/en/renault-megane-iii-phase-iii-2014-1.5-dci-95hp-fap-20164"),
(M,"Trafic","X82","2","E-Tech Electric 122",None,1848,"CONSTRUCTEUR: ADAC (Herstellerangabe), fourgon L1H1 E-Tech Electric 90 kW (04/25) : Leergewicht (EU) 1848 kg, PTAC 3070 kg ; automobile-propre : 1846 kg au minimum ; base EU (avec conducteur) ; A VERIFIER : L argus annonce environ 300 kg de plus que le diesel, ce qui donnerait davantage","https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/trafic/iii-facelift-2/342139/"),
(M,"Master","X90","1","E-Tech Electric 143",None,2368,"CONSTRUCTEUR: liste de prix Renault Suisse, fourgon L2H2 3,5 t 87 kWh, 105 kW : poids a vide en ordre de marche 2368 a 2656 kg selon equipement ; valeur = bas de la fourchette","https://cdn.group.renault.com/ren/ch/renault-new-cars/pricelists/Renault_New_Master_Kastenwagen_E-Tech_electric_f.pdf"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l494"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
