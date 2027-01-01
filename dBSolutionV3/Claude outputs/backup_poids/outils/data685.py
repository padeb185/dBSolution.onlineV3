LOT="Lot 685 (1er janv. 2027) : Rattrapage des ecarts de puissance infimes : Renault (fin), Citroen GS, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Renault', '11', 'B37', '2', '1.7 90', None, 895, 'ADAC Herstellerangabe, R11 1.7 TXE 3 portes 88 PS (ecart de puissance accepte) 1986-1987, boite manuelle, Leergewicht (EU) : 895 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r11/1generation-facelift/261394/'),
('Renault', 'Super 5', 'B40', '2', '1.1 47', None, 755, 'ADAC Herstellerangabe, R5 (Supercinq) 1.1 TL 3 portes 45 PS (ecart de puissance accepte) 1987-1989, boite manuelle, Leergewicht (EU) : 755 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r5/ii-facelift/255858/'),
('Renault', 'Super 5', 'B40', '2', '1.7 90', None, 845, 'ADAC Herstellerangabe, R5 (Supercinq) 1.7 GTX 3 portes 87 PS (ecart de puissance accepte) 1987-1988, boite manuelle, Leergewicht (EU) : 845 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r5/ii-facelift/255872/'),
('Renault', '25', 'B29', '2', '2.1 TD 88', None, 1263, 'ADAC Herstellerangabe, R25 2.1 turbo D 86 PS (ecart de puissance accepte) 1988-1992, boite manuelle, Leergewicht (EU) : 1263 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r25/1generation-facelift/255946/'),
('Renault', 'Mégane', 'BA', '1', '1.9 dTi 100', None, 1190, 'ADAC Herstellerangabe, Megane 1.9 dTi RT 98 PS (ecart de puissance accepte) 1996-1999, boite manuelle, Leergewicht (EU) : 1190 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/megane/i/983968/'),
('Renault', 'Frégate', 'R1100', '1', '2.0 58', None, 1230, 'ADAC Herstellerangabe, Fregate 60 PS (ecart de puissance accepte) 1951-1956, boite manuelle, Leergewicht (EU) : 1230 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/fregate/1generation/350105/'),
('Renault', '5', 'R1220', '1', 'Alpine Turbo 1.4 110', None, 870, 'ADAC Herstellerangabe, R5 1.4 Turbo Le Car 107 PS (ecart de puissance accepte) 1984, boite manuelle, Leergewicht (EU) : 870 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r5/i/263449/'),
('Renault', 'Clio', '57', '2', '1.4 75', None, 850, 'ADAC Herstellerangabe, Clio 1.4 RTi 3 portes 75 PS 1993-1996, boite manuelle, Leergewicht (EU) : 850 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i/255563/'),
('Renault', '21', 'L48', '2', '1.7 76', None, 1035, 'ADAC Herstellerangabe, R21 1.7 TL 5 portes 73 PS (ecart de puissance accepte) 1989-1992, boite manuelle, Leergewicht (EU) : 1035 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r21/1generation-facelift/255925/'),
('Renault', 'Twingo', 'C06', '1', '1.2 60', None, 820, 'ADAC Herstellerangabe, Twingo 1.2 58 PS (ecart de puissance accepte) 1997-1998, boite manuelle, Leergewicht (EU) : 820 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/twingo/i/255517/'),
('Citroën', 'GS', 'G', '1', '1.2 60', None, 930, 'ADAC Herstellerangabe, GS 1220 58 PS (ecart de puissance accepte) 1972-1974, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/gs-gsa/1generation/267375/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l685"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
