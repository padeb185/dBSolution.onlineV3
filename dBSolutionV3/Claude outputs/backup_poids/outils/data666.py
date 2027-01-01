LOT="Lot 666 (1er janv. 2027) : Land Rover Discovery I, Triumph Acclaim, Austin Metro, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Land Rover', 'Discovery', 'Series I', '1', '300Tdi 113', None, 1975, 'ADAC Herstellerangabe, Discovery Tdi 113 PS 5 portes 1994-1998, boite manuelle, Leergewicht (EU) : 1975 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/land-rover/discovery/i/982929/'),
('Land Rover', 'Discovery', 'Series I', '1', '3.9 V8 182', None, 1925, 'ADAC Herstellerangabe, Discovery V8 ES 182 PS 5 portes 1994-1998, boite manuelle, Leergewicht (EU) : 1925 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/land-rover/discovery/i/986607/'),
('Triumph', 'Acclaim', 'Acclaim', '1', '1.3 70', None, 830, 'ADAC Herstellerangabe, Acclaim 1.3 HL 69 PS 1981-1984, boite manuelle, Leergewicht (EU) : 830 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/triumph/acclaim/1generation/351428/'),
('Austin', 'Metro', 'ADO88', '1', '1.0 45', None, 745, 'ADAC Herstellerangabe, Metro 1000 45 PS 3 portes 1981-1984, boite manuelle, Leergewicht (EU) : 745 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/austin/metro/1generation/269023/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l666"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
