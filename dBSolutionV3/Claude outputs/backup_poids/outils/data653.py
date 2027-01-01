LOT="Lot 653 (1er janv. 2027) : Subaru Leone, Justy, Suzuki Alto, Daihatsu Charade, Cuore, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Subaru', 'Leone', 'AB', '1', '1.8 82', None, 978, 'ADAC Herstellerangabe, L-Serie 1800 Turismo 4WD 82 PS 3 portes 1982-1984, boite manuelle, Leergewicht (EU) : 978 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/l-serie/ii/350559/'),
('Subaru', 'Justy', 'KA', '1', '1.2 67', None, 765, 'ADAC Herstellerangabe, Justy 1200 Schneekoenig 68 PS 3 portes 1987-1988, boite manuelle, Leergewicht (EU) : 765 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/justy/i/261166/'),
('Suzuki', 'Alto', 'SS80', '1', '0.8 40', None, 616, 'ADAC Herstellerangabe, Alto Economy 40 PS 3 portes 1982-1983, boite manuelle, Leergewicht (EU) : 616 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/suzuki/alto/1generation/258650/'),
('Daihatsu', 'Charade', 'G100', '1', '1.0 52', None, 750, 'ADAC Herstellerangabe, Charade 1.0 U-Kat. TG 52 PS 3 portes 1987-1991, boite manuelle, Leergewicht (EU) : 750 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daihatsu/charade/3generation/262747/'),
('Daihatsu', 'Charade', 'G11', '1', '1.0 52', None, 675, 'ADAC Herstellerangabe, Charade 1.0 TG 52 PS 3 portes 1983-1985, boite manuelle, Leergewicht (EU) : 675 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daihatsu/charade/1generation/262772/'),
('Daihatsu', 'Charade', 'G11', '1', 'Turbo 1.0 68', None, 725, 'ADAC Herstellerangabe, Charade 1.0 Turbo 68 PS 3 portes 1983-1985, boite manuelle, Leergewicht (EU) : 725 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daihatsu/charade/1generation/262779/'),
('Daihatsu', 'Cuore', 'L501', '1', '0.85 42', None, 705, 'ADAC Herstellerangabe, Cuore 0.8 GL 42 PS 3 portes 1995-1999, boite manuelle, Leergewicht (EU) : 705 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daihatsu/cuore/4generation/983357/'),
('Daihatsu', 'Cuore', 'L201', '1', '0.85 42', None, 640, 'ADAC Herstellerangabe, Cuore 0.8 GL 41 PS 3 portes 1990-1992, boite manuelle, Leergewicht (EU) : 640 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daihatsu/cuore/3generation/262708/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l653"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
