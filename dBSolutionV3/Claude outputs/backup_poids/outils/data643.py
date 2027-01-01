LOT="Lot 643 (1er janv. 2027) : Mitsubishi Pajero, Space Wagon, 3000 GT, Starion, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mitsubishi', 'Pajero', 'V20', '1', '3.5 V6 208', None, 1855, 'ADAC Herstellerangabe, Pajero 3500 V6/24V 208 PS 3 portes 1994-1998, boite manuelle, Leergewicht (EU) : 1855 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/pajero/1generation/985448/'),
('Mitsubishi', 'Pajero', 'V20', '1', '2.5 TD 99', None, 1765, 'ADAC Herstellerangabe, Pajero 2500 TD GL 99 PS 3 portes 1991-1998, boite manuelle, Leergewicht (EU) : 1765 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/pajero/1generation/985446/'),
('Mitsubishi', 'Pajero', 'V20', '1', '2.8 TD 125', None, 1845, 'ADAC Herstellerangabe, Pajero 2800 TD GLS 125 PS 3 portes 1994-1998, boite manuelle, Leergewicht (EU) : 1845 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/pajero/1generation/985447/'),
('Mitsubishi', 'Space Wagon', 'N30', '1', '1.8 122', None, 1280, 'ADAC Herstellerangabe, Space Wagon 1800 GLXi 122 PS 1991-1992, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/space-wagon/2generation/286154/'),
('Mitsubishi', 'Space Wagon', 'N30', '1', '2.0 133', None, 1285, 'ADAC Herstellerangabe, Space Wagon 2000 GLXi 133 PS 1992-1995, boite manuelle, Leergewicht (EU) : 1285 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/space-wagon/2generation/982201/'),
('Mitsubishi', 'Space Wagon', 'D00', '1', '1.8 90', None, 1070, 'ADAC Herstellerangabe, Space Wagon 1800 GLX 90 PS 1984-1987, boite manuelle, Leergewicht (EU) : 1070 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/space-wagon/1generation/259052/'),
('Mitsubishi', 'Space Wagon', 'D00', '1', '2.0 102', None, 1160, 'ADAC Herstellerangabe, Space Wagon 2000 Kat. GLXi 101 PS traction 1988-1991, boite manuelle, Leergewicht (EU) : 1160 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/space-wagon/1generation/259055/'),
('Mitsubishi', 'Space Wagon', 'D00', '1', '1.8 TD 75', None, 1170, 'ADAC Herstellerangabe, Space Wagon 1800 TD GLX 75 PS 1986-1991, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/space-wagon/1generation/259054/'),
('Mitsubishi', '3000 GT', 'Z16A', '1', '3.0 V6 Biturbo 286', None, 1740, 'ADAC Herstellerangabe, 3000 GT 286 PS 1992-1995, boite manuelle, Leergewicht (EU) : 1740 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/3000-gt/1generation/259051/'),
('Mitsubishi', 'Starion', 'A180', '1', '2.0 Turbo 170', None, 1220, 'ADAC Herstellerangabe, Starion Turbo ECi 170 PS 1982-1985, boite manuelle, Leergewicht (EU) : 1220 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/starion/1generation/259077/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l643"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
