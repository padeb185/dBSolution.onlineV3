LOT="Lot 640 (1er janv. 2027) : Toyota Starlet, Nissan Primera, Sunny, 200SX, 300ZX, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Toyota', 'Starlet', 'P60-P90', '1', '1.3 75', None, 905, 'ADAC Herstellerangabe, Starlet 1.3 J 75 PS 3 portes 1996-1999, boite manuelle, Leergewicht (EU) : 905 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/starlet/p9/984102/'),
('Nissan', 'Primera', 'P10', '1', '2.0 115', None, 1175, 'ADAC Herstellerangabe, Primera 2.0 SLX Special 115 PS 5 portes 1993, boite manuelle, Leergewicht (EU) : 1175 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/primera/p10/259500/'),
('Nissan', 'Sunny', 'N14', '1', '1.6 90', None, 1057, 'ADAC Herstellerangabe, Sunny 1.6 U-Kat. SLX 90 PS 5 portes 1991-1993, boite manuelle, Leergewicht (EU) : 1057 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/sunny/n14-y10/259415/'),
('Nissan', 'Sunny', 'B12', '1', '1.7 D 54', None, 1020, 'ADAC Herstellerangabe, Sunny 1.7 Diesel SLX 54 PS 3 portes 1986-1989, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/sunny/n13-b12/259453/'),
('Nissan', '200SX', 'S13', '1', '200SX 1.8 Turbo 169', None, 1220, 'ADAC Herstellerangabe, 200SX 1.8 Turbo 16V 169 PS 1989-1991, boite manuelle, Leergewicht (EU) : 1220 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/200sx/s13/259474/'),
('Nissan', '200SX', 'S14', '1', '200SX 2.0 Turbo 200', None, 1340, 'ADAC Herstellerangabe, 200SX 2.0 Turbo 16V 200 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1340 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/200sx/s14/983312/'),
('Nissan', '300ZX', 'Z32', '1', '300ZX Twin Turbo 283', None, 1620, 'ADAC Herstellerangabe, 300ZX Twin Turbo Kat. 283 PS 1990-1995, boite manuelle, Leergewicht (EU) : 1620 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/300zx/z32/259476/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l640"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
