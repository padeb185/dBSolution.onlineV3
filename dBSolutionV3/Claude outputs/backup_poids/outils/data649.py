LOT="Lot 649 (1er janv. 2027) : Mazda RX-7, 323, 626, 121, MX-3, Xedos 6, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mazda', 'Mazda RX-7', 'FC', '1', '13B Turbo 200', None, 1300, 'ADAC Herstellerangabe, RX-7 Turbo Kat. 200 PS 1989-1992, boite manuelle, Leergewicht (EU) : 1300 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/rx-7/fc-facelift/263973/'),
('Mazda', 'Mazda RX-7', 'SA/FB', '1', '12A Rotatif 115', None, 1045, 'ADAC Herstellerangabe, RX-7 FB 116 PS 1984-1986, boite manuelle, Leergewicht (EU) : 1045 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/rx-7/fb/263975/'),
('Mazda', 'Mazda 323', 'BG', '1', '1.3 73', None, 935, 'ADAC Herstellerangabe, 323 1.4 16V LX (1324 cm3) 73 PS 3 portes 1991-1995, boite manuelle, Leergewicht (EU) : 935 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/323/bg-bw/263692/'),
('Mazda', 'Mazda 323', 'BG', '1', '1.6 88', None, 955, 'ADAC Herstellerangabe, 323 1.6 16V GLX 88 PS 3 portes 1991-1994, boite manuelle, Leergewicht (EU) : 955 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/323/bg-bw/263686/'),
('Mazda', '626', 'CB / GC', '1', '2.0 101', None, 1050, 'ADAC Herstellerangabe, 626 2.0 GLX 101 PS 5 portes 1983-1987, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/626/gc/263949/'),
('Mazda', 'Mazda 121', 'DA', '1', '1.1 55', None, 725, 'ADAC Herstellerangabe, 121 1.1 L 54 PS 3 portes 1989-1990, boite manuelle, Leergewicht (EU) : 725 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/121/da/263632/'),
('Mazda', 'MX-3', 'EC', '1', '1.6 107', None, 1060, 'ADAC Herstellerangabe, MX-3 1.6 16V 107 PS 1994-1998, boite manuelle, Leergewicht (EU) : 1060 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/mx-3/ec/984871/'),
('Mazda', 'MX-3', 'EC', '1', '1.8 V6 133', None, 1115, 'ADAC Herstellerangabe, MX-3 1.9 V6 24V (1845 cm3) 133 PS 1992-1994, boite manuelle, Leergewicht (EU) : 1115 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/mx-3/ec/263779/'),
('Mazda', 'Xedos 6', 'CA', '1', '2.0 V6 144', None, 1220, 'ADAC Herstellerangabe, Xedos 6 2.0 V6 144 PS 1992-1994, boite manuelle, Leergewicht (EU) : 1220 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/xedos-6/ca/263967/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l649"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
