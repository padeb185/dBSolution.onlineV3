LOT="Lot 631 (1er janv. 2027) : SEAT Malaga, Ronda, Toledo, Porsche 924, 944, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('SEAT', 'Malaga', 'Malaga', '1', '1.5 85', None, 995, 'ADAC Herstellerangabe, Malaga 1.5 GL 86 PS 1985-1989, boite manuelle, Leergewicht (EU) : 995 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/malaga/023a/286326/'),
('SEAT', 'Malaga', 'Malaga', '1', '1.7 D 55', None, 1015, 'ADAC Herstellerangabe, Malaga 1.7 D L 54 PS 1985-1989, boite manuelle, Leergewicht (EU) : 1015 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/malaga/023a/286328/'),
('SEAT', 'Ronda', 'Ronda', '1', '1.2 63', None, 880, 'ADAC Herstellerangabe, Ronda 1.2 L 64 PS 1983-1985, boite manuelle, Leergewicht (EU) : 880 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ronda/022/260333/'),
('SEAT', 'Ronda', 'Ronda', '1', '1.7 D 55', None, 950, 'ADAC Herstellerangabe, Ronda 1.7 D L 56 PS 1983-1985, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ronda/022/260343/'),
('SEAT', 'Toledo', '1L', '1', '1.9 TD 75', None, 1102, 'ADAC Herstellerangabe, Toledo 1.9 turbo diesel 75 PS (fiche intitulee 1.9 TDI SE) 1996-1997, boite manuelle, Leergewicht (EU) : 1102 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/toledo/1l-facelift/974144/'),
('Porsche', '924', '924', '1', '924 2.0 125', None, 1205, 'ADAC Herstellerangabe, 924 125 PS 1976-1985, boite manuelle, Leergewicht (EU) : 1205 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/924/1generation/253472/'),
('Porsche', '924', '924', '1', '924 S 150', None, 1265, 'ADAC Herstellerangabe, 924 S 150 PS 1985-1987, boite manuelle, Leergewicht (EU) : 1265 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/924/1generation/253473/'),
('Porsche', '924', '924', '1', '924 S 160', None, 1315, 'ADAC Herstellerangabe, 924 S 160 PS 1987-1988, boite manuelle, Leergewicht (EU) : 1315 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/924/1generation/253474/'),
('Porsche', '924', '924', '1', '924 Turbo 170', None, 1255, 'ADAC Herstellerangabe, 924 turbo 170 PS 1979-1980, boite manuelle, Leergewicht (EU) : 1255 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/924/1generation/253475/'),
('Porsche', '924', '924', '1', '924 Turbo 177', None, 1255, 'ADAC Herstellerangabe, 924 turbo 177 PS 1980-1982, boite manuelle, Leergewicht (EU) : 1255 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/924/1generation/253476/'),
('Porsche', '944', '944', '1', '944 163', None, 1285, 'ADAC Herstellerangabe, 944 Coupe 163 PS 1985-1988, boite manuelle, Leergewicht (EU) : 1285 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/944/1generation/253459/'),
('Porsche', '944', '944', '1', '944 2.7 165', None, 1365, 'ADAC Herstellerangabe, 944 Coupe 2.7 165 PS 1988-1989, boite manuelle, Leergewicht (EU) : 1365 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/944/1generation/253460/'),
('Porsche', '944', '944', '1', '944 Turbo 250', None, 1425, 'ADAC Herstellerangabe, 944 Coupe turbo 250 PS 1988-1989, boite manuelle, Leergewicht (EU) : 1425 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/944/1generation/253466/'),
('Porsche', '944', '944', '1', '944 Turbo S 250', None, 1425, 'ADAC Herstellerangabe, 944 Coupe turbo S Kat. 250 PS 1988, boite manuelle, Leergewicht (EU) : 1425 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/944/1generation/253471/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l631"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
