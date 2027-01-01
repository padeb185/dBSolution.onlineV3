LOT="Lot 629 (1er janv. 2027) : Lancia Gamma, Trevi, Kappa, Fulvia, SEAT Toledo, Ibiza, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Lancia', 'Gamma', '830', '1', '2.5 140', None, 1320, 'ADAC Herstellerangabe, Gamma Berlina 2500 140 PS 1980-1981, boite manuelle, Leergewicht (EU) : 1320 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/gamma/830/264110/'),
('Lancia', 'Trevi', '828 T', '1', '2.0 i.e. 122', None, 1165, 'ADAC Herstellerangabe, Trevi 2000 i.e. 122 PS 1982-1984, boite manuelle, Leergewicht (EU) : 1165 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/trevi/828/264124/'),
('Lancia', 'Trevi', '828 T', '1', 'VX 2.0 Volumex 135', None, 1195, 'ADAC Herstellerangabe, Trevi Volumex 135 PS 1983-1984, boite manuelle, Leergewicht (EU) : 1195 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/trevi/828/264125/'),
('Lancia', 'Kappa', '838', '1', '2.4 TDS 124', None, 1485, 'ADAC Herstellerangabe, Kappa 2.4 tds LE 124 PS 1994-1998, boite manuelle, Leergewicht (EU) : 1485 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/kappa/838/983286/'),
('Lancia', 'Fulvia', 'Fulvia', '1', '1.3 V4 87', None, 1050, 'ADAC Herstellerangabe, Fulvia Berlina GTE 1298 cm3 87 PS 1968-1969, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/fulvia/818/282975/'),
('SEAT', 'Toledo', '1L', '1', '1.6 75', None, 985, 'ADAC Herstellerangabe, Toledo 1.6i Anfora 75 PS 1993-1996, boite manuelle, Leergewicht (EU) : 985 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/toledo/1l/961746/'),
('SEAT', 'Toledo', '1L', '1', '1.8 90', None, 1020, 'ADAC Herstellerangabe, Toledo 1.8i Anfora 90 PS 1993-1995, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/toledo/1l/951747/'),
('SEAT', 'Toledo', '1L', '1', '2.0 115', None, 1080, 'ADAC Herstellerangabe, Toledo 2.0i GL 115 PS 1991-1994, boite manuelle, Leergewicht (EU) : 1080 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/toledo/1l/942455/'),
('SEAT', 'Toledo', '1L', '1', '2.0 16V 150', None, 1150, 'ADAC Herstellerangabe, Toledo 2.0i 16V GT 150 PS 1995-1996, boite manuelle, Leergewicht (EU) : 1150 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/toledo/1l/256362/'),
('SEAT', 'Ibiza', '6K', '1', '1.4 60', None, 870, 'ADAC Herstellerangabe, Ibiza 1.4 CL Cala 60 PS 3 portes 1994-1995, boite manuelle, Leergewicht (EU) : 870 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ibiza/6k/278216/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l629"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
