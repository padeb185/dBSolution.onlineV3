LOT="Lot 668 (1er janv. 2027) : NSU Prinz, Autobianchi A112 et Primula, Glas 1700 et 1300 GT, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('NSU', 'Prinz', 'Prinz I-III', '1', '0.6 20', None, 510, 'ADAC Herstellerangabe, Prinz I 20 PS 1958-1960, boite manuelle, Leergewicht (EU) : 510 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nsu/prinz/i-ii-30-30e/283456/'),
('NSU', 'Prinz', 'Prinz I-III', '1', '0.6 23', None, 520, 'ADAC Herstellerangabe, Prinz III 23 PS 1960-1962, boite manuelle, Leergewicht (EU) : 520 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nsu/prinz/iii-30e-facelift/283460/'),
('NSU', 'Prinz', 'Prinz I-III', '1', '0.6 30', None, 540, 'ADAC Herstellerangabe, Prinz 30 30 PS 1960-1962, boite manuelle, Leergewicht (EU) : 540 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nsu/prinz/iii-30e-facelift/283461/'),
('Autobianchi', 'A112', 'A112', '1', '0.9 44', None, 670, 'ADAC Herstellerangabe, A112 44 PS 1969-1973, boite manuelle, Leergewicht (EU) : 670 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/autobianchi/a112/1generation/350126/'),
('Autobianchi', 'A112', 'A112', '1', 'Elegant 0.97 48', None, 675, 'ADAC Herstellerangabe, A112 Elegant 48 PS 1977-1979, boite manuelle, Leergewicht (EU) : 675 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/autobianchi/a112/1generation-facelift-3/350135/'),
('Autobianchi', 'Primula', 'Primula', '1', '1.2 59', None, 855, 'ADAC Herstellerangabe, Primula 4 portes 58 PS 1964-1968, boite manuelle, Leergewicht (EU) : 855 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/autobianchi/primula/1generation/350124/'),
('Glas', '1700', '1700', '1', '1.7 80', None, 1020, 'ADAC Herstellerangabe, Glas 1700 80 PS 1964-1965, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/glas/1700/1generation/283648/'),
('Glas', '1700', '1700', '1', 'TS 1.7 100', None, 1040, 'ADAC Herstellerangabe, Glas 1700 TS 100 PS 1965-1967, boite manuelle, Leergewicht (EU) : 1040 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/glas/1700/1generation/283649/'),
('Glas', '1300 GT', 'GT', '1', '1.3 75', None, 830, 'ADAC Herstellerangabe, Glas 1300 Coupe 75 PS 1964-1965, boite manuelle, Leergewicht (EU) : 830 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/glas/gt/1generation/283660/'),
('Glas', '1300 GT', 'GT', '1', '1.3 85', None, 900, 'ADAC Herstellerangabe, Glas 1300 Coupe 85 PS 1965-1967, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/glas/gt/1generation/283662/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l668"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
