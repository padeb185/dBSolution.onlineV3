LOT="Lot 642 (1er janv. 2027) : Mitsubishi Galant, Colt, Lancer, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mitsubishi', 'Galant', 'E30', '1', '1.8 90', None, 1085, 'ADAC Herstellerangabe, Galant 1800 Kat. GLi 90 PS 5 portes 1991-1992, boite manuelle, Leergewicht (EU) : 1085 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/galant/6generation/259022/'),
('Mitsubishi', 'Galant', 'E30', '1', '2.0 109', None, 1220, 'ADAC Herstellerangabe, Galant 2000 Kat. GLSi 109 PS 5 portes 1989-1993, boite manuelle, Leergewicht (EU) : 1220 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/galant/6generation/259017/'),
('Mitsubishi', 'Galant', 'E50', '1', '1.8 115', None, 1261, 'ADAC Herstellerangabe, Galant 1800 GLSi 116 PS 5 portes 1995-1996, boite manuelle, Leergewicht (EU) : 1261 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/galant/7generation/259040/'),
('Mitsubishi', 'Galant', 'E50', '1', '2.0 V6 150', None, 1378, 'ADAC Herstellerangabe, Galant 2000 V6-24 150 PS 5 portes 1993-1996, boite manuelle, Leergewicht (EU) : 1378 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/galant/7generation/259036/'),
('Mitsubishi', 'Colt', 'C1A', '1', '1.2 55', None, 835, 'ADAC Herstellerangabe, Colt 1200 EL 55 PS 3 portes 1984-1986, boite manuelle, Leergewicht (EU) : 835 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/colt/2generation/258920/'),
('Mitsubishi', 'Colt', 'C1A', '1', '1.5 75', None, 835, 'ADAC Herstellerangabe, Colt 1500 GLX 75 PS 3 portes 1984-1986, boite manuelle, Leergewicht (EU) : 835 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/colt/2generation/258918/'),
('Mitsubishi', 'Colt', 'C1A', '1', '1.6 Turbo 125', None, 945, 'ADAC Herstellerangabe, Colt 1600 Turbo ECI 125 PS 3 portes 1984-1985, boite manuelle, Leergewicht (EU) : 945 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/colt/2generation/258916/'),
('Mitsubishi', 'Lancer', 'CB/CD', '1', '1.3 75', None, 940, 'ADAC Herstellerangabe, Lancer 1300 GLi 75 PS 5 portes 1992-1994, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/lancer/5generation/258979/'),
('Mitsubishi', 'Lancer', 'CB/CD', '1', '1.6 113', None, 1072, 'ADAC Herstellerangabe, Lancer 1600 GLXi 113 PS 5 portes 1992-1994, boite manuelle, Leergewicht (EU) : 1072 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/lancer/5generation/258980/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l642"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
