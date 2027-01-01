LOT="Lot 655 (1er janv. 2027) : Daewoo Lanos, Nubira, Daihatsu Feroza, Move, Hyundai Sonata, Lexus LS, SsangYong Korando, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Daewoo', 'Lanos', 'KLAT', '1', '1.3 75', None, 1005, 'ADAC Herstellerangabe, Lanos 1.4 SE (1349 cm3) 75 PS 3 portes 1997-2000, boite manuelle, Leergewicht (EU) : 1005 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daewoo/lanos/1generation/985085/'),
('Daewoo', 'Nubira', 'J100', '1', '2.0 16V 133', None, 1155, 'ADAC Herstellerangabe, Nubira 2.0 CDX 133 PS 5 portes 1997-1999, boite manuelle, Leergewicht (EU) : 1155 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daewoo/nubira/1generation/985207/'),
('Daihatsu', 'Feroza', 'F300', '1', '1.6 95', None, 1195, 'ADAC Herstellerangabe, Feroza DX 95 PS 1993-1998, boite manuelle, Leergewicht (EU) : 1195 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daihatsu/feroza/1generation/982698/'),
('Daihatsu', 'Move', 'L601', '1', '0.85 42', None, 820, 'ADAC Herstellerangabe, Move GXL 42 PS 1997-1999, boite manuelle, Leergewicht (EU) : 820 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daihatsu/move/1generation/985088/'),
('Hyundai', 'Sonata', 'Y3', '1', '2.0 139', None, 1300, 'ADAC Herstellerangabe, Sonata 2.0 16V GLS 139 PS 1993-1996, boite manuelle, Leergewicht (EU) : 1300 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/hyundai/sonata/2generation/260946/'),
('Hyundai', 'Sonata', 'Y3', '1', '3.0 V6 146', None, 1400, 'ADAC Herstellerangabe, Sonata 3.0 V6 GLS Automatik 146 PS 1993-1996, boite automatique, Leergewicht (EU) : 1400 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/hyundai/sonata/2generation/260947/'),
('Lexus', 'LS', 'XF10', '1', 'LS 400 4.0 V8 245', None, 1785, 'ADAC Herstellerangabe, LS 400 Automatik 245 PS 1990-1995, boite automatique, Leergewicht (EU) : 1785 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lexus/ls/usf10/985480/'),
('Lexus', 'LS', 'XF20', '1', 'LS 400 4.0 V8 264', None, 1670, 'ADAC Herstellerangabe, LS 400 Automatik 264 PS 1995-1997, boite automatique, Leergewicht (EU) : 1670 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lexus/ls/usf20/266652/'),
('SsangYong', 'Korando', 'KJ', '1', '2.9 D 98', None, 1860, 'ADAC Herstellerangabe, Korando EL 98 PS 1997-1998, boite manuelle, Leergewicht (EU) : 1860 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ssangyong/korando/1generation/985284/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l655"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
