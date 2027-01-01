LOT="Lot 602 (1er janv. 2027) : Renault 4, 6, 15, 17, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Renault', '4', 'R1120', '3', '845 34', None, 720, 'ADAC Herstellerangabe, R4 Jogging 34 PS 1983, boite manuelle, Leergewicht (EU) : 720 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r4/1generation-facelift-2/261340/'),
('Renault', '6', 'R1180', '1', '845 34', None, 750, 'ADAC Herstellerangabe, R6 L 34 PS 1975-1979, boite manuelle, Leergewicht (EU) : 750 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r6/1generation-facelift/267945/'),
('Renault', '6', 'R1180', '1', '1.1 47', None, 820, 'ADAC Herstellerangabe, R6 TL 1108 cm3 48 PS 1973-1975, boite manuelle, Leergewicht (EU) : 820 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r6/1generation-facelift/267944/'),
('Renault', '15', 'R1300', '1', '1.3 60', None, 965, 'ADAC Herstellerangabe, R15 TL 60 PS 1971-1976, boite manuelle, Leergewicht (EU) : 965 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r15/1generation/267936/'),
('Renault', '17', 'R1310', '1', 'TL 1.6 90', None, 1015, 'ADAC Herstellerangabe, R17 TL 90 PS 1971-1976, boite manuelle, Leergewicht (EU) : 1015 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r17/1generation/267938/'),
('Renault', '17', 'R1310', '1', 'TS 1.6 108', None, 1050, 'ADAC Herstellerangabe, R17 TS 107 PS 1971-1974, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r17/1generation/267940/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l602"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
