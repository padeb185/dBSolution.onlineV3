LOT="Lot 465 (1er janv. 2027) : Ford USA, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
F="Ford USA"; CC="https://www.cars.com/research/"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(F,"Mustang","SN95","1","Cobra 4.6 V8 DOHC 309",3430,1556,"iseecars.com, edmunds.com et kbb.com (3379 lb chez cars.com), Mustang SVT Cobra coupe 2001 (320 hp annonces, soit environ 324 ch)",I+"2001-ford-mustang_svt_cobra-specs"),
(F,"Fusion","CD3","1","3.0 V6 243",3638,1650,_i+", Fusion SEL V6 2011, 4 roues motrices (traction V6 non trouvee)",I+"2011-ford-fusion-specs"),
(F,"Escape","ZC / ZD","1","Hybrid 2.5 179",3663,1662,_i+" (3669 lb), Escape Hybrid 2010, traction",I+"2010-ford-escape_hybrid-specs"),
(F,"F-150","P415","1","SVT Raptor 6.2 V8 417",6006,2724,_i+", F-150 SVT Raptor SuperCab 2011, 4 roues motrices",I+"2011-ford-f__150-specs"),
(F,"F-150 Lightning","P702 EV","1","Électrique 98 kWh 458",6015,2728,"iseecars.com et cars.com (6171 lb chez tfltruck.com), F-150 Lightning 2022 XLT, PTAC 8250 lb (batterie standard)",I+"2022-ford-f__150_lightning-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l465"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
