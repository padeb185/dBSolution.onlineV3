LOT="Lot 608 (1er janv. 2027) : Peugeot 406, Citroen AX, BX, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Peugeot', '406', 'D8', '1', '2.1 TD 110', None, 1490, 'ADAC Herstellerangabe, 406 2.1 DT ST 109 PS 1996-1998, boite manuelle, Leergewicht (EU) : 1490 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/406/1generation/984490/'),
('Peugeot', '406', 'D8', '1', '2.0 HDi 110', None, 1485, 'ADAC Herstellerangabe, 406 2.0 HDi ST 109 PS 1998-1999, boite manuelle, Leergewicht (EU) : 1485 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/406/1generation/988451/'),
('Citroën', 'AX', 'ZA', '1', '1.1 55', None, 645, 'ADAC Herstellerangabe, AX 11 Platin 55 PS 3 portes 1988, boite manuelle, Leergewicht (EU) : 645 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ax/1generation/262491/'),
('Citroën', 'AX', 'ZA', '1', '1.4 D 53', None, 710, 'ADAC Herstellerangabe, AX 14 Diesel Monpti 52 PS 3 portes 1991, boite manuelle, Leergewicht (EU) : 710 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ax/1generation/262480/'),
('Citroën', 'AX', 'ZA', '1', 'GT 1.4 85', None, 720, 'ADAC Herstellerangabe, AX 14 GT 84 PS 3 portes 1988-1989, boite manuelle, Leergewicht (EU) : 720 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ax/1generation/262503/'),
('Citroën', 'AX', 'ZA', '2', '1.1 60', None, 687, 'ADAC Herstellerangabe, AX 1.1 Hit 60 PS 3 portes 1992, boite manuelle, Leergewicht (EU) : 687 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ax/1generation-facelift/281015/'),
('Citroën', 'AX', 'ZA', '2', '1.4 75', None, 768, 'ADAC Herstellerangabe, AX 1.4 TZX Tecnic 75 PS 5 portes 1991-1992, boite manuelle, Leergewicht (EU) : 768 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ax/1generation-facelift/254458/'),
('Citroën', 'BX', 'XB', '1', '1.4 62', None, 885, 'ADAC Herstellerangabe, BX 14 61 PS 1983-1986, boite manuelle, Leergewicht (EU) : 885 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/bx/1generation/262596/'),
('Citroën', 'BX', 'XB', '1', '1.4 72', None, 930, 'ADAC Herstellerangabe, BX 14 Leader 72 PS 1985, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/bx/1generation/262583/'),
('Citroën', 'BX', 'XB', '1', '1.9 D 65', None, 990, 'ADAC Herstellerangabe, BX 19 Diesel Leader 64 PS 1986, boite manuelle, Leergewicht (EU) : 990 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/bx/1generation/262580/'),
('Citroën', 'BX', 'XB', '2', '1.4 72', None, 930, 'ADAC Herstellerangabe, BX 14 E 72 PS 1986, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/bx/1generation-facelift/262600/'),
('Citroën', 'BX', 'XB', '2', '1.8 TD 90', None, 1025, 'ADAC Herstellerangabe, BX 17 Turbo Diesel TRD Tecnic 1769 cm3 90 PS 1988-1989, boite manuelle, Leergewicht (EU) : 1025 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/bx/1generation-facelift/262626/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l608"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
