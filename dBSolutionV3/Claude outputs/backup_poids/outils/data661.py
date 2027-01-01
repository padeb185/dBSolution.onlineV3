LOT="Lot 661 (1er janv. 2027) : Skoda Favorit, Rapid, Lada Samara, Lexus GS, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Skoda', 'Favorit', '781', '1', '1.3 62', None, 890, 'ADAC Herstellerangabe, Favorit 136 L 61 PS 1989-1990, boite manuelle, Leergewicht (EU) : 890 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/skoda/favorit/1generation/269051/'),
('Skoda', 'Rapid', '743', '1', 'Rapid 130 58', None, 890, 'ADAC Herstellerangabe, Rapid 130 58 PS 1984-1988, boite manuelle, Leergewicht (EU) : 890 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/skoda/rapid/1generation/269100/'),
('Lada', 'Samara 3 portes', '2108', '1', '1.1 54', None, 925, 'ADAC Herstellerangabe, Samara 1.1 53 PS 3 portes 1995-1996, boite manuelle, Leergewicht (EU) : 925 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lada/samara/1generation/299029/'),
('Lexus', 'GS', 'S140', '1', 'GS 300 3.0 I6 212', None, 1720, 'ADAC Herstellerangabe, GS 300 Automatik 212 PS 1993-1997, boite automatique, Leergewicht (EU) : 1720 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lexus/gs/s14/266648/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l661"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
