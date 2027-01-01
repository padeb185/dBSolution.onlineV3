LOT="Lot 682 (1er janv. 2027) : Rattrapage des ecarts de puissance infimes : Peugeot, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Peugeot', '405', '15B', '2', '1.8 103', None, 1100, 'ADAC Herstellerangabe, 405 1.8 GR 101 PS (ecart de puissance accepte) 1992-1995, boite manuelle, Leergewicht (EU) : 1100 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/405/1generation/258162/'),
('Peugeot', '405', '15B', '2', '2.0 123', None, 1184, 'ADAC Herstellerangabe, 405 2.0 GR 121 PS (ecart de puissance accepte) 1995, boite manuelle, Leergewicht (EU) : 1184 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/405/1generation/258135/'),
('Peugeot', '405', '15B', '2', 'T16 2.0 Turbo 200', None, 1340, 'ADAC Herstellerangabe, 405 2.0 T16 x4 196 PS (ecart de puissance accepte) 1993-1995, boite manuelle, Leergewicht (EU) : 1340 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/405/1generation/258158/'),
('Peugeot', '405', '15B', '2', '1.9 D 70', None, 1125, 'ADAC Herstellerangabe, 405 1.9 D GL 68 PS (ecart de puissance accepte) 1995, boite manuelle, Leergewicht (EU) : 1125 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/405/1generation/258164/'),
('Peugeot', '306', 'N3', '1', '2.0 123', None, 1081, 'ADAC Herstellerangabe, 306 2.0 XSi 3 portes 121 PS (ecart de puissance accepte) 1994-1997, boite manuelle, Leergewicht (EU) : 1081 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/306/1generation/258028/'),
('Peugeot', '406', 'D8', '1', '2.0 16v 135', None, 1390, 'ADAC Herstellerangabe, 406 2.0 16V ST 132 PS (ecart de puissance accepte) 1996-1999, boite manuelle, Leergewicht (EU) : 1390 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/406/1generation/984489/'),
('Peugeot', '605', 'Z6', '2', '2.0 16v 135', None, 1515, 'ADAC Herstellerangabe, 605 2.0 16V SLi 132 PS (ecart de puissance accepte) 1994-1996, boite manuelle, Leergewicht (EU) : 1515 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation-facelift/985338/'),
('Peugeot', '309', '10C', '1', 'GTI 1.9 130', None, 930, 'ADAC Herstellerangabe, 309 1.9 GTi 3 portes 128 PS (ecart de puissance accepte) 1989, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/309/1generation/258225/'),
('Peugeot', '106', 'S1', '1', '1.5 D 57', None, 830, 'ADAC Herstellerangabe, 106 1.5 D 3 portes 55 PS (ecart de puissance accepte) 1994-1995, boite manuelle, Leergewicht (EU) : 830 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/106/1generation/256545/'),
('Peugeot', '305', '581', '2', '1.9 105', None, 975, 'ADAC Herstellerangabe, 305 1.9 GTX 102 PS (ecart de puissance accepte) 1984-1986, boite manuelle, Leergewicht (EU) : 975 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/305/1generation/263390/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l682"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
