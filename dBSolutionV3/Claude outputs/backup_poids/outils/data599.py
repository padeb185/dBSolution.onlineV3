LOT="Lot 599 (1er janv. 2027) : Renault Espace, 9, 11, Fuego, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Renault', 'Espace', 'J11', '1', '2.2 108', None, 1200, 'ADAC Herstellerangabe, Espace 2.2 Kat. TSE 107 PS 1986-1988, boite manuelle, Leergewicht (EU) : 1200 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/espace/i/255974/'),
('Renault', 'Espace', 'J11', '1', '2.1 TD 88', None, 1240, 'ADAC Herstellerangabe, Espace 2.1 dT 88 PS 1985-1988, boite manuelle, Leergewicht (EU) : 1240 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/espace/i/255970/'),
('Renault', 'Espace', 'J63', '1', '2.2 108', None, 1345, 'ADAC Herstellerangabe, Espace 2.2 Family 107 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1345 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/espace/ii/964735/'),
('Renault', 'Espace', 'J63', '1', 'V6 2.9 150', None, 1496, 'ADAC Herstellerangabe, Espace V6 Limited 2849 cm3 150 PS 1993-1996, boite manuelle, Leergewicht (EU) : 1496 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/espace/ii/961547/'),
('Renault', 'Espace', 'J63', '1', '2.1 TD 88', None, 1417, 'ADAC Herstellerangabe, Espace 2.1 dT Helios 88 PS 1993, boite manuelle, Leergewicht (EU) : 1417 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/espace/ii/942401/'),
('Renault', '9', 'L42', '1', '1.1 48', None, 820, 'ADAC Herstellerangabe, R9 1.1 C 48 PS 4 portes 1981-1985, boite manuelle, Leergewicht (EU) : 820 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r9/1generation/261415/'),
('Renault', '9', 'L42', '1', '1.4 60', None, 850, 'ADAC Herstellerangabe, R9 1.4 GTL 60 PS 4 portes 1981-1985, boite manuelle, Leergewicht (EU) : 850 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r9/1generation/261417/'),
('Renault', '11', 'B37', '1', '1.4 60', None, 860, 'ADAC Herstellerangabe, R11 1.4 GTL 60 PS 3 portes 1983-1985, boite manuelle, Leergewicht (EU) : 860 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r11/1generation/261364/'),
('Renault', '11', 'B37', '1', '1.4 72', None, 860, 'ADAC Herstellerangabe, R11 1.4 TSE 72 PS 5 portes 1983-1984, boite manuelle, Leergewicht (EU) : 860 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r11/1generation/261366/'),
('Renault', '11', 'B37', '1', 'Turbo 1.4 105', None, 905, 'ADAC Herstellerangabe, R11 1.4 Turbo 105 PS 3 portes 1984-1986, boite manuelle, Leergewicht (EU) : 905 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r11/1generation/261376/'),
('Renault', 'Fuego', 'R136', '1', '2.0 110', None, 1050, 'ADAC Herstellerangabe, Fuego 2.0 TX 110 PS 1980-1983, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/fuego/1generation/263532/'),
('Renault', 'Fuego', 'R136', '1', 'Turbo 1.6 132', None, 1050, 'ADAC Herstellerangabe, Fuego Turbo 132 PS 1983-1986, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/fuego/1generation/263524/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l599"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
