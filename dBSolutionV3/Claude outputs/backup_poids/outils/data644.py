LOT="Lot 644 (1er janv. 2027) : Mitsubishi Colt, Galant, Starion, 3000 GT, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mitsubishi', 'Colt', 'CA', '1', '1.5 84', None, 935, 'ADAC Herstellerangabe, Colt 1500 Kat. GLXi 84 PS 3 portes 1988-1990, boite manuelle, Leergewicht (EU) : 935 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/colt/3generation/258926/'),
('Mitsubishi', 'Colt', 'CA', '1', '1.6 GTi 16v 125', None, 1040, 'ADAC Herstellerangabe, Colt 1600 16V Kat. GTi 125 PS 3 portes 1988-1990, boite manuelle, Leergewicht (EU) : 1040 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/colt/3generation/258929/'),
('Mitsubishi', 'Colt', 'A150', '1', '1.2 55', None, 800, 'ADAC Herstellerangabe, Colt 1200 GL 55 PS 3 portes 1979-1982, boite manuelle, Leergewicht (EU) : 800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/colt/1generation/349988/'),
('Mitsubishi', 'Colt', 'A150', '1', '1.4 70', None, 810, 'ADAC Herstellerangabe, Colt 1400 GLX 70 PS 3 portes 1979-1982, boite manuelle, Leergewicht (EU) : 810 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/colt/1generation/349989/'),
('Mitsubishi', 'Starion', 'A180', '1', '2.6 Turbo 156', None, 1325, 'ADAC Herstellerangabe, Starion 2600 Turbo Kat. ECi 155 PS 1987-1990, boite manuelle, Leergewicht (EU) : 1325 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/starion/1generation/259076/'),
('Mitsubishi', '3000 GT', 'Z16A', '2', '3.0 V6 Biturbo 286', None, 1755, 'ADAC Herstellerangabe, 3000 GT 286 PS 1995-2000, boite manuelle, Leergewicht (EU) : 1755 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/3000-gt/1generation-facelift/982189/'),
('Mitsubishi', 'Galant', 'E10', '1', '1.6 75', None, 1065, 'ADAC Herstellerangabe, Galant 1600 GLX 75 PS 1984-1987, boite manuelle, Leergewicht (EU) : 1065 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/galant/5generation/258998/'),
('Mitsubishi', 'Galant', 'E10', '1', '2.0 102', None, 1120, 'ADAC Herstellerangabe, Galant 2000 GLS 102 PS 1984-1987, boite manuelle, Leergewicht (EU) : 1120 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/galant/5generation/258999/'),
('Mitsubishi', 'Galant', 'E10', '1', '2.0 Turbo 150', None, 1145, 'ADAC Herstellerangabe, Galant 2000 Turbo ECi 150 PS 1984-1985, boite manuelle, Leergewicht (EU) : 1145 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/galant/5generation/259001/'),
('Mitsubishi', 'Space Runner', 'N10', '1', '1.8 122', None, 1185, 'ADAC Herstellerangabe, Space Runner 1800 GLi 122 PS 1991-1996, boite manuelle, Leergewicht (EU) : 1185 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/space-runner/1generation/258939/'),
('Mitsubishi', 'Lancer', 'C10', '1', '1.5 75', None, 860, 'ADAC Herstellerangabe, Lancer 1500 GLX 75 PS 4 portes 1984-1986, boite manuelle, Leergewicht (EU) : 860 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/lancer/3generation/258949/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l644"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
