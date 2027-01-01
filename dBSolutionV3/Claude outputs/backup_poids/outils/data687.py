LOT="Lot 687 (1er janv. 2027) : Rattrapage des ecarts de puissance infimes : SEAT, Rover, Saab, Toyota, Daihatsu, Suzuki, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('SEAT', 'Ronda', 'Ronda', '1', '1.6 95', None, 930, 'ADAC Herstellerangabe, Ronda 1.6 GLX 92 PS (ecart de puissance accepte) 1983-1985, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ronda/022/260342/'),
('SEAT', 'Ibiza', '021A', '1', '1.2 63', None, 900, 'ADAC Herstellerangabe, Ibiza 1.2 L 3 portes 60 PS (ecart de puissance accepte) 1985-1989, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ibiza/021/260208/'),
('SEAT', 'Malaga', 'Malaga', '1', '1.2 63', None, 975, 'ADAC Herstellerangabe, Malaga 1.2 L 60 PS (ecart de puissance accepte) 1985-1989, boite manuelle, Leergewicht (EU) : 975 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/malaga/023a/286325/'),
('Rover', '200', 'SD3', '1', '213 1.3 71', None, 890, 'ADAC Herstellerangabe, Rover 213 73 PS (ecart de puissance accepte) 1985-1989, boite manuelle, Leergewicht (EU) : 890 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/200/xh/268969/'),
('Rover', '200', 'SD3', '1', '216 Vitesse 1.6 104', None, 945, 'ADAC Herstellerangabe, Rover 216 Vitesse 102 PS (ecart de puissance accepte) 1985-1989, boite manuelle, Leergewicht (EU) : 945 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/200/xh/268967/'),
('Saab', '9000', '9000', '1', 'i 2.0 16V 130', None, 1305, 'ADAC Herstellerangabe, Saab 9000 i-16 128 PS (ecart de puissance accepte) 1986-1988, boite manuelle, Leergewicht (EU) : 1305 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/saab/9000/1generation/260779/'),
('Saab', '9000', '9000', '1', '2.3 150', None, 1320, 'ADAC Herstellerangabe, Saab 9000 2.3-16 146 PS (ecart de puissance accepte) 1989-1991, boite manuelle, Leergewicht (EU) : 1320 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/saab/9000/1generation/260799/'),
('Toyota', 'Corolla', 'E80', '1', 'GT 1.6 16V 124', None, 910, 'ADAC Herstellerangabe, Corolla Compact 1.6 16V GT 3 portes 121 PS (ecart de puissance accepte) 1985-1987, boite manuelle, Leergewicht (EU) : 910 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/corolla/e8/258823/'),
('Toyota', 'Celica', 'T180', '1', '2.0 GT-Four 208', None, 1525, 'ADAC Herstellerangabe, Celica 2.0 Turbo 4x4 204 PS (ecart de puissance accepte) 1990-1991, boite manuelle, Leergewicht (EU) : 1525 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/celica/t18/258857/'),
('Daihatsu', 'Cuore', 'L80', '1', '0.85 41', None, 600, 'ADAC Herstellerangabe, Cuore 0.8 TS 3 portes 39 PS (ecart de puissance accepte) 1989-1990, boite manuelle, Leergewicht (EU) : 600 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daihatsu/cuore/2generation/262703/'),
('Daihatsu', 'Charade', 'G100', '1', '1.0 TD 46', None, 790, 'ADAC Herstellerangabe, Charade 1.0 Diesel Turbo 3 portes 48 PS (ecart de puissance accepte) 1987-1989, boite manuelle, Leergewicht (EU) : 790 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daihatsu/charade/3generation/262748/'),
('Suzuki', 'Jimny', 'LJ', '1', 'LJ80 0.8 41', None, 750, 'ADAC Herstellerangabe, LJ 80 bache 39 PS (ecart de puissance accepte) 1979-1982, boite manuelle, Leergewicht (EU) : 750 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/suzuki/lj/1generation/294647/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l687"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
