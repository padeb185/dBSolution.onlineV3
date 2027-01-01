LOT="Lot 652 (1er janv. 2027) : Subaru Legacy, XT, Leone, SVX, Suzuki SJ, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Subaru', 'Legacy', 'BD', '1', '2.0 115', None, 1375, 'ADAC Herstellerangabe, Legacy 2.0 GL 115 PS 1995-1999, boite manuelle, Leergewicht (EU) : 1375 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/legacy/ii/982931/'),
('Subaru', 'Legacy', 'BD', '1', '2.5 150', None, 1525, 'ADAC Herstellerangabe, Legacy 2.5 GX Automatik 150 PS 1996-1999, boite automatique, Leergewicht (EU) : 1525 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/legacy/ii/984647/'),
('Subaru', 'XT', 'XT / Alcyone', '1', '1.8 Turbo 136', None, 1225, 'ADAC Herstellerangabe, XT 1800 Turbo Automatik 136 PS 1984-1987, boite automatique, Leergewicht (EU) : 1225 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/xt/1generation/286298/'),
('Subaru', 'SVX', 'CX', '1', '3.3 H6 230', None, 1685, 'ADAC Herstellerangabe, SVX Automatik 230 PS 1992-1994, boite automatique, Leergewicht (EU) : 1685 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/svx/1generation/228663/'),
('Subaru', 'Leone', 'AA', '1', '1.8 90', None, 920, 'ADAC Herstellerangabe, L 1800 90 PS 4 portes 1984-1990, boite manuelle, Leergewicht (EU) : 920 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/l-serie/iii/286301/'),
('Subaru', 'Leone', 'AA', '1', '1.8 Turbo 136', None, 1080, 'ADAC Herstellerangabe, L 1800 Turbo DR 136 PS 4 portes 1985-1987, boite manuelle, Leergewicht (EU) : 1080 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/l-serie/iii/286305/'),
('Suzuki', 'Jimny', 'SJ', '1', 'SJ410 1.0 45', None, 870, 'ADAC Herstellerangabe, SJ 410 Plane 45 PS 1985-1986, boite manuelle, Leergewicht (EU) : 870 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/suzuki/sj-samurai/1generation/294639/'),
('Suzuki', 'Jimny', 'SJ', '1', 'Samurai 1.3 70', None, 930, 'ADAC Herstellerangabe, Samurai Plane 1.3 Kat. 70 PS 1990-1992, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/suzuki/sj-samurai/1generation-facelift/294631/'),
('Suzuki', 'Jimny', 'SJ', '1', '1.9 D 63', None, 1105, 'ADAC Herstellerangabe, Samurai 1.9 Diesel 63 PS 1999-2001, boite manuelle, Leergewicht (EU) : 1105 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/suzuki/sj-samurai/1generation-facelift/989640/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l652"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
