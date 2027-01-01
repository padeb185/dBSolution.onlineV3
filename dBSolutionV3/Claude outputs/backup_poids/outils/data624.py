LOT="Lot 624 (1er janv. 2027) : Volvo 850, 740, 940, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Volvo', '850', '850', '1', '2.0 10v 126', None, 1370, 'ADAC Herstellerangabe, 850 2.0 10V 126 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/850/1generation/963257/'),
('Volvo', '850', '850', '1', '2.5 10v 144', None, 1370, 'ADAC Herstellerangabe, 850 2.5 10V 144 PS 1995-1996, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/850/1generation/962364/'),
('Volvo', '850', '850', '1', '2.5 20v 170', None, 1380, 'ADAC Herstellerangabe, 850 2.5 20V 170 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1380 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/850/1generation/961646/'),
('Volvo', '850', '850', '1', 'T5 225', None, 1410, 'ADAC Herstellerangabe, 850 T-5 225 PS 1993-1996, boite manuelle, Leergewicht (EU) : 1410 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/850/1generation/962801/'),
('Volvo', '850', '850', '1', 'R 250', None, 1460, 'ADAC Herstellerangabe, 850 2.3 R 250 PS 1996, boite manuelle, Leergewicht (EU) : 1460 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/850/1generation/964018/'),
('Volvo', '850', '850', '1', '2.5 TDI 140', None, 1457, 'ADAC Herstellerangabe, 850 2.5 TDI 140 PS 1995-1996, boite manuelle, Leergewicht (EU) : 1457 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/850/1generation/963831/'),
('Volvo', '740 / 760', '700', '1', '740 2.3 115', None, 1315, 'ADAC Herstellerangabe, 740 2.3 GL 114 PS 1987-1988, boite manuelle, Leergewicht (EU) : 1315 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/740-760/1generation/261092/'),
('Volvo', '740 / 760', '700', '1', '740 Turbo 2.3 165', None, 1345, 'ADAC Herstellerangabe, 740 2.3 Turbo Kat. 165 PS 1989-1990, boite manuelle, Leergewicht (EU) : 1345 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/740-760/1generation/261091/'),
('Volvo', '740 / 760', '700', '1', '740 TD 2.4 109', None, 1385, 'ADAC Herstellerangabe, 740 2.4 TD GL 109 PS 1989-1990, boite manuelle, Leergewicht (EU) : 1385 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/740-760/1generation/261093/'),
('Volvo', '940 / 960', '900', '1', '940 2.3 131', None, 1375, 'ADAC Herstellerangabe, 940 2.3i 131 PS 1993-1995, boite manuelle, Leergewicht (EU) : 1375 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/940-960/1generation/951421/'),
('Volvo', '940 / 960', '900', '1', '940 Turbo 2.3 165', None, 1400, 'ADAC Herstellerangabe, 940 2.3i Turbo Intercooler 165 PS 1993-1995, boite manuelle, Leergewicht (EU) : 1400 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/940-960/1generation/951423/'),
('Volvo', '940 / 960', '900', '1', '940 TD 2.4 122', None, 1500, 'ADAC Herstellerangabe, 940 2.4 Turbo D Intercooler GL 122 PS 1992-1993, boite manuelle, Leergewicht (EU) : 1500 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/940-960/1generation/268842/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l624"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
