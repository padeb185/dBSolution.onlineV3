LOT="Lot 529 (1er janv. 2027) : Nissan, Toyota USA, Shelby, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Nissan', 'Skyline', 'R34', '1', 'GT-R 2.6 L6 Biturbo 280', None, 1540, 'gazoo.com (GF-BNR34, GT-R de base) et newnissanskyline.blogspot.com : 1540 kg ; V-spec II 1560 kg selon Nissan Heritage', 'https://gazoo.com/catalog/maker/NISSAN/SKYLINE/199805/1501420/'),
('Toyota USA', 'Tacoma', 'Tacoma IV', '1', '2.4 Turbo 282', 4145, 1880, 'kbb.com (XtraCab PreRunner 278 hp) et auto-data.net (XtraCab 278 Hp, 147.9 hp/t) : 4145 lb ; meme carrosserie que la 231 deja remplie', 'https://www.kbb.com/toyota/tacoma-xtracab/2024/specs'),
('Toyota USA', 'Tundra', 'Tundra I', '1', '4.7 V8 286', 4765, 2161, 'kbb.com (Double Cab, 282 hp) 4765 lb et auto-data.net (Double Cab SR5) 4764 lb ; cabine plus lourde que celle des voisines', 'https://www.kbb.com/toyota/tundra-double-cab/2005/specs'),
('Shelby', 'GT500', 'S197', '1', '5.8 V8 Compresseur 671', 3850, 1746, 'edmunds.com (662 hp) 3850 lb et autoblog.com 3852 lb', 'https://www.edmunds.com/ford/shelby-gt500/2013/features-specs'),
('Shelby', 'Super Snake', 'S197', '1', '5.8 V8 Compresseur 862', 3850, 1746, 'conceptcarz.com (Super Snake Wide Body) 3850 lb et fastestlaps.com (862 ps) 3854 lb ; peut-etre repris de la GT500 de base', 'https://www.conceptcarz.com/s22396/ford-gt500-super-snake-wide-body.aspx'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l529"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
