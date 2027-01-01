LOT="Lot 460 (1er janv. 2027) : Infiniti, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
N="Infiniti"
R=[ # marque, modele, generation, phase, variante, livres, kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(N,"G","V36","1","G25 2.5 V6 222",3534,1603,_i+", G25 berline 2011 de base, propulsion",I+"2011-infiniti-g25-specs"),
(N,"FX","S51","1","FX35 3.5 V6 307",4094,1857,_i+", FX35 2009, propulsion",I+"2009-infiniti-fx35-specs"),
(N,"QX50","J55","1","2.0 VC-Turbo AWD 272",3940,1787,_i+", QX50 2019 Pure, 4 roues motrices",I+"2019-infiniti-qx50-specs"),
(N,"QX55","J55C","1","2.0 VC-Turbo AWD 272",4015,1821,_i+", QX55 2022 Luxe, 4 roues motrices",I+"2022-infiniti-qx55-specs"),
(N,"QX60","L50","1","3.5 V6 269",4280,1941,_i+", QX60 2014, traction",I+"2014-infiniti-qx60-specs"),
(N,"QX60","L50","1","3.5 V6 AWD 269",4419,2004,_i+", QX60 2014, 4 roues motrices",I+"2014-infiniti-qx60-specs"),
(N,"QX60","L51","1","3.5 V6 AWD 299",4555,2066,_i+", QX60 2022 Pure, 4 roues motrices",I+"2022-infiniti-qx60-specs"),
(N,"QX60","L51","1","2.0 VC-Turbo AWD 272",4645,2107,_i+", QX60 2025 Pure, 4 roues motrices",I+"2025-infiniti-qx60-specs"),
(N,"QX80","Z63","1","3.5 V6 Biturbo AWD 456",6005,2724,_i+", QX80 2025 Pure, 4 roues motrices",I+"2025-infiniti-qx80-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l460"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+", curb weight %g lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
