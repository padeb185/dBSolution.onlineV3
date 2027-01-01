LOT="Lot 679 (1er janv. 2027) : Matra Bagheera et Rancho, Trabant 1.1, BMW Z1 et 3200 CS, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Matra', 'Matra Bagheera', 'Bagheera', '1', '1.3 84', None, 960, 'ADAC Herstellerangabe, Matra Bagheera 84 PS 1973-1976, boite manuelle, Leergewicht (EU) : 960 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/matra-bagheera/1generation/351296/'),
('Matra', 'Matra Rancho', 'Rancho', '1', '1.4 80', None, 1129, 'ADAC Herstellerangabe, Matra Rancho 80 PS 1977-1979, boite manuelle, Leergewicht (EU) : 1129 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/matra-rancho/1generation/351307/'),
('Trabant', '1.1', '1.1', '1', '1.1 40', None, 700, 'ADAC Herstellerangabe, Trabant 1.1 berline 40 PS 1990-1991, boite manuelle, Leergewicht (EU) : 700 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/sachsenring-aw/trabant/p-11-facelift-3/275907/'),
('BMW', 'Z1', 'E30/Z', '1', 'Z1 170', None, 1250, 'ADAC Herstellerangabe, Z1 Roadster 2.5i 170 PS 1989-1991, boite manuelle, Leergewicht (EU) : 1250 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/z1/e30-z/252426/'),
('BMW', '3200 CS', '3200 CS', '1', '3.2 V8 160', None, 1450, 'ADAC Herstellerangabe, 3200 CS 160 PS 1962-1965, boite manuelle, Leergewicht (EU) : 1450 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/3200-cs/532/265010/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l679"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
