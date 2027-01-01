LOT="Lot 636 (1er janv. 2027) : Saab 900, Rover 200 et 400, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Saab', '900', '900 classique', '1', 'i 2.0 118', None, 1220, 'ADAC Herstellerangabe, 900 2.0 CC EMS 118 PS 3 portes 1978-1980, boite manuelle, Leergewicht (EU) : 1220 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/saab/900/1generation/268174/'),
('Rover', '200', 'R3', '1', '216 1.6 112', None, 1100, 'ADAC Herstellerangabe, 216Si Lux 111 PS 5 portes 1996-1999, boite manuelle, Leergewicht (EU) : 1100 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/200/rf/984382/'),
('Rover', '200', 'R3', '1', '218 VVC 1.8 145', None, 1135, 'ADAC Herstellerangabe, 200Vi 146 PS 3 portes 1996-1997, boite manuelle, Leergewicht (EU) : 1135 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/200/rf/268934/'),
('Rover', '200', 'R3', '1', '220 D 2.0 86', None, 1120, 'ADAC Herstellerangabe, 220 D 86 PS 3 portes 1998-1999, boite manuelle, Leergewicht (EU) : 1120 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/200/rf/984386/'),
('Rover', '200', 'R8', '1', '214 1.4 75', None, 1020, 'ADAC Herstellerangabe, 214i 75 PS 3 portes 1993-1995, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/200/xw/268954/'),
('Rover', '200', 'R8', '1', '216 1.6 112', None, 1080, 'ADAC Herstellerangabe, 216 GSi 112 PS 5 portes 1990-1994, boite manuelle, Leergewicht (EU) : 1080 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/200/xw/268947/'),
('Rover', '200', 'R8', '1', '220 GTi 2.0 16V 136', None, 1175, 'ADAC Herstellerangabe, 220 GSi 136 PS 3 portes 1994-1995, boite manuelle, Leergewicht (EU) : 1175 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/200/xw/268951/'),
('Rover', '400', 'R8', '1', '416 1.6 112', None, 1075, 'ADAC Herstellerangabe, 416GSi 112 PS 4 portes 1991-1994, boite manuelle, Leergewicht (EU) : 1075 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/400/r8/268973/'),
('Rover', '400', 'HH-R', '1', '414 1.4 103', None, 1120, 'ADAC Herstellerangabe, 414i 103 PS 5 portes 1998-1999, boite manuelle, Leergewicht (EU) : 1120 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/400/hh-r/985566/'),
('Rover', '400', 'HH-R', '1', '416 1.6 112', None, 1120, 'ADAC Herstellerangabe, 416Si 111 PS 5 portes 1996-1999, boite manuelle, Leergewicht (EU) : 1120 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/400/hh-r/983980/'),
('Rover', '400', 'HH-R', '1', '420 2.0 136', None, 1265, 'ADAC Herstellerangabe, 420Si Lux 136 PS 5 portes 1996-1999, boite manuelle, Leergewicht (EU) : 1265 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/400/hh-r/984184/'),
('Rover', '400', 'HH-R', '1', '420 D 2.0 86', None, 1240, 'ADAC Herstellerangabe, 420 D 86 PS 5 portes 1996-1998, boite manuelle, Leergewicht (EU) : 1240 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/400/hh-r/990483/'),
('Rover', '400', 'HH-R', '1', '420 SDi 2.0 105', None, 1295, 'ADAC Herstellerangabe, 420 SDi 105 PS 5 portes 1998-1999, boite manuelle, Leergewicht (EU) : 1295 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/400/hh-r/985565/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l636"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
