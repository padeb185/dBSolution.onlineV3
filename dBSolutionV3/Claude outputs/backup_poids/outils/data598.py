LOT="Lot 598 (1er janv. 2027) : Renault 21, 25, 4, Safrane, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Renault', '21', 'L48', '2', '2.1 TD 88', None, 1175, 'ADAC Herstellerangabe, R21 2.1 dT 88 PS carrosserie 5 portes a hayon 1989-1992, boite manuelle, Leergewicht (EU) : 1175 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r21/1generation-facelift/255924/'),
('Renault', '25', 'B29', '2', '2.2 108', None, 1218, 'ADAC Herstellerangabe, R25 2.2 Manoir 107 PS 5 portes 1989, boite manuelle, Leergewicht (EU) : 1218 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r25/1generation-facelift/255948/'),
('Renault', '25', 'B29', '2', 'V6 Turbo 2.5 205', None, 1388, 'ADAC Herstellerangabe, R25 2.5 V6 Turbo 205 PS 5 portes 1990-1991, boite manuelle, Leergewicht (EU) : 1388 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r25/1generation-facelift/255955/'),
('Renault', '4', 'R1120', '2', '845 34', None, 665, 'ADAC Herstellerangabe, R4 845 cm3 34 PS 1970-1977, boite manuelle, Leergewicht (EU) : 665 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r4/1generation-facelift/347104/'),
('Renault', '4', 'R1120', '3', 'GTL 1.1 34', None, 720, 'ADAC Herstellerangabe, R4 GTL 1108 cm3 34 PS 1977-1989, boite manuelle, Leergewicht (EU) : 720 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r4/1generation-facelift-2/261339/'),
('Renault', 'Safrane', 'B54', '1', '2.1 TD 88', None, 1575, 'ADAC Herstellerangabe, Safrane 2.1 dT RN 88 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1575 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/safrane/1generation/255817/'),
('Renault', 'Safrane', 'B54', '1', '2.2 108', None, 1380, 'ADAC Herstellerangabe, Safrane 2.2i RN 107 PS 1993-1996, boite manuelle, Leergewicht (EU) : 1380 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/safrane/1generation/255802/'),
('Renault', 'Safrane', 'B54', '1', '2.2 137', None, 1410, 'ADAC Herstellerangabe, Safrane 2.2 Si RN 136 PS 1993-1994, boite manuelle, Leergewicht (EU) : 1410 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/safrane/1generation/255804/'),
('Renault', 'Safrane', 'B54', '1', 'V6 3.0 167', None, 1465, 'ADAC Herstellerangabe, Safrane 3.0 V6i Limited 167 PS 1993-1994, boite manuelle, Leergewicht (EU) : 1465 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/safrane/1generation/255812/'),
('Renault', 'Safrane', 'B54', '1', 'Biturbo 3.0 262', None, 1675, 'ADAC Herstellerangabe, Safrane 3.0 Bi-Turbo 4x4 262 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1675 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/safrane/1generation/255815/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l598"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
