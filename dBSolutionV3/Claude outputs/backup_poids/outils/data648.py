LOT="Lot 648 (1er janv. 2027) : Mazda MX-5, 323, 626, RX-7, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mazda', 'Mazda MX-5', 'NA', '1', '1.6 115', None, 955, 'ADAC Herstellerangabe, MX-5 1.6 16V 116 PS 1990-1994, boite manuelle, Leergewicht (EU) : 955 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/mx-5/na/263782/'),
('Mazda', 'Mazda MX-5', 'NA', '1', '1.6 90', None, 965, 'ADAC Herstellerangabe, MX-5 1.6 16V 90 PS 1995-1998, boite manuelle, Leergewicht (EU) : 965 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/mx-5/na-facelift/983543/'),
('Mazda', 'Mazda MX-5', 'NA', '1', '1.8 131', None, 990, 'ADAC Herstellerangabe, MX-5 1.9 16V (1840 cm3) 131 PS 1994-1998, boite manuelle, Leergewicht (EU) : 990 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/mx-5/na-facelift/983222/'),
('Mazda', 'Mazda 323', 'BA', '1', '1.5 88', None, 1085, 'ADAC Herstellerangabe, 323P 1.5 Comfort 88 PS 3 portes 1997-2000, boite manuelle, Leergewicht (EU) : 1085 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/323/ba/984832/'),
('Mazda', '626', 'GE', '1', '1.8 105', None, 1180, 'ADAC Herstellerangabe, 626 1.9 LX (1840 cm3) 105 PS 5 portes 1992-1995, boite manuelle, Leergewicht (EU) : 1180 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/626/ge/263892/'),
('Mazda', '626', 'GE', '1', '2.0 115', None, 1185, 'ADAC Herstellerangabe, 626 2.0 GLE 115 PS 5 portes 1992-1997, boite manuelle, Leergewicht (EU) : 1185 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/626/ge/263897/'),
('Mazda', '626', 'GE', '1', '2.5 V6 165', None, 1275, 'ADAC Herstellerangabe, 626 2.5 V6 165 PS 5 portes 1992-1994, boite manuelle, Leergewicht (EU) : 1275 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/626/ge/263890/'),
('Mazda', 'Mazda RX-7', 'FC', '1', '13B Rotatif 150', None, 1205, 'ADAC Herstellerangabe, RX-7 150 PS 1986-1988, boite manuelle, Leergewicht (EU) : 1205 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/rx-7/fc/263970/'),
('Mazda', 'Mazda RX-7', 'FC', '1', '13B Turbo 182', None, 1260, 'ADAC Herstellerangabe, RX-7 Turbo Kat. 181 PS 1987-1989, boite manuelle, Leergewicht (EU) : 1260 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/rx-7/fc/263972/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l648"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
