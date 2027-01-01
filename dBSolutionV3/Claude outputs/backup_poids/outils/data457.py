LOT="Lot 457 (1er janv. 2027) : Acura, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
Z="https://www.acuranews.com/en-US/releases/release-50763955e7ef98f595b7e8fb0e005c30-2024-acura-zdx-zdx-type-s-specifications-features"
H="https://hondanews.com/en-US/releases/release-eeea4d9b6f582c23005184004c34c8a7-2001-acura-integra-specifications"
TR="https://acuranews.com/en-US/releases/release-038578562975f17ab17410004c34c8a5-2001-acura-integra-type-r-specifications"
R=[ # marque, modele, generation, phase, variante, livres, kg, note (prefixe CONSTRUCTEUR : si site constructeur), url
("Acura","RSX","DC5","1","2.0 162",2694,1222,_i+", RSX 2002 de base",I+"2002-acura-rsx-specs"),
("Acura","RSX","DC5","1","Type-S 2.0 203",2766,1255,_i+" (2767 lb chez autopadre.com), RSX 2002 Type-S",I+"2002-acura-rsx-specs"),
("Acura","RSX","DC5","1","Type-S 2.0 213",2840,1288,_i+", RSX 2005 Type-S",I+"2005-acura-rsx-specs"),
("Acura","RL","KA9","1","3.5 V6 228",3920,1778,_i+" (version avec navigation a 3869 lb), RL 2002 3.5 de base",I+"2002-acura-rl-specs"),
("Acura","NSX","NA1","1","3.2 V6 294",3153,1430,_i+", NSX 2002",I+"2002-acura-nsx-specs"),
("Acura","MDX","YD1","1","3.5 V6 243",4328,1963,_i+" (4332 lb chez iseecars.com), MDX 2002 de base, 4 roues motrices",I+"2002-acura-mdx-specs"),
("Acura","MDX","YD1","1","3.5 V6 269",4420,2005,_i+", MDX 2003 de base, 4 roues motrices",I+"2003-acura-mdx-specs"),
("Acura","ADX","RV","1","1.5 VTEC Turbo 193",3369,1528,_i+", ADX 2025 de base, traction",I+"2025-acura-adx-specs"),
("Acura","ZDX","BEV3","1","A-Spec RWD 363",5421,2459,"CONSTRUCTEUR:ZDX 2024 A-Spec, propulsion",Z),
("Acura","ZDX","BEV3","1","Type S AWD 507",6052,2745,"CONSTRUCTEUR:ZDX 2024 Type S, 4 roues motrices",Z),
("Acura","Integra","DC2","1","LS 1.8 144",2643,1199,"CONSTRUCTEUR:Integra coupe 2001 LS, boite manuelle (140 hp)",H),
("Acura","Integra","DC2","1","GS-R 1.8 VTEC 172",2672,1212,"CONSTRUCTEUR:Integra coupe 2001 GS-R (170 hp ; le constructeur imprime 1212 kg et 2572 lb, coquille : 2672 lb chez cars.com)",H),
("Acura","Integra","DC2","1","Type R 1.8 197",2639,1197,"CONSTRUCTEUR:Integra 2001 Type R (195 hp)",TR),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l457"%(b.lower(),i)
    S.append((k,("Constructeur (Acura/Honda, site de presse), lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
