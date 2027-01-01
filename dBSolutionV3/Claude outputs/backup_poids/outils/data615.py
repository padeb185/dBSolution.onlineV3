LOT="Lot 615 (1er janv. 2027) : Fiat Croma, 126, 127, 128, 131, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Fiat', 'Croma', '154', '1', '2.5 TD 115', None, 1316, 'ADAC Herstellerangabe, Croma 2.5 TD S 115 PS 1991-1993, boite manuelle, Leergewicht (EU) : 1316 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/croma/154-facelift/255129/'),
('Fiat', '126', '126', '1', '126 23', None, 580, 'ADAC Herstellerangabe, 126 594 cm3 23 PS 1972-1976, boite manuelle, Leergewicht (EU) : 580 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/126/1generation/263184/'),
('Fiat', '127', '127', '1', '900 45', None, 730, 'ADAC Herstellerangabe, 127 903 cm3 45 PS 4 portes 1974-1977, boite manuelle, Leergewicht (EU) : 730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/127/1generation/265231/'),
('Fiat', '127', '127', '1', '1050 50', None, 730, 'ADAC Herstellerangabe, 127 1050 L 50 PS 3 portes 1977-1979, boite manuelle, Leergewicht (EU) : 730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/127/1generation-facelift/265220/'),
('Fiat', '128', '128', '1', '1100 55', None, 785, 'ADAC Herstellerangabe, 128 1100 55 PS 2 portes 1969-1975, boite manuelle, Leergewicht (EU) : 785 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/128/1generation/265351/'),
('Fiat', '128', '128', '1', '1300 60', None, 785, 'ADAC Herstellerangabe, 128 1300 Special 60 PS 2 portes 1974-1975, boite manuelle, Leergewicht (EU) : 785 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/128/1generation/265348/'),
('Fiat', '131', '131', '1', '1600 TC 96', None, 1050, 'ADAC Herstellerangabe, 131 Supermirafiori 1585 cm3 96 PS 4 portes 1978-1979, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/131/1generation-facelift/265259/'),
('Fiat', '131', '131', '1', '2.5 D 72', None, 1200, 'ADAC Herstellerangabe, 131 2500 Diesel L 72 PS 4 portes 1979-1980, boite manuelle, Leergewicht (EU) : 1200 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/131/1generation-facelift/265257/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l615"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
