LOT="Lot 461 (1er janv. 2027) : Toyota USA, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
N="Toyota USA"
R=[ # marque, modele, generation, phase, variante, livres, kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(N,"Matrix","E140","1","2.4 160",3065,1390,_i+", Matrix 2009 S, traction, boite manuelle",I+"2009-toyota-matrix-specs"),
(N,"FJ Cruiser","FJ Cruiser","1","4.0 V6 264",4050,1837,_i+", FJ Cruiser 2010, propulsion",I+"2010-toyota-fj_cruiser-specs"),
(N,"Solara","XV20","1","3.0 V6 203",3230,1465,_i+", Camry Solara coupe 2002 SE V6",I+"2002-toyota-camry_solara-specs"),
(N,"Echo","XP10","1","1.5 110",2055,932,_i+" (coupe a 2035 lb), Echo berline 2002, boite manuelle",I+"2002-toyota-echo-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l461"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+", curb weight %g lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
