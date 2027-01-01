LOT="Lot 684 (1er janv. 2027) : Rattrapage des ecarts de puissance infimes : Renault, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Renault', '19', 'B53', '1', '1.4 60', None, 959, 'ADAC Herstellerangabe, R19 1.4 TR 3 portes 58 PS (ecart de puissance accepte) 1989, boite manuelle, Leergewicht (EU) : 959 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r19/1generation/255726/'),
('Renault', '19', 'B53', '1', '16S 1.8 137', None, 1085, 'ADAC Herstellerangabe, R19 1.8 16V Kat. 3 portes 135 PS (ecart de puissance accepte) 1990-1992, boite manuelle, Leergewicht (EU) : 1085 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r19/1generation/255734/'),
('Renault', 'Clio', '57', '1', '16S 1.8 137', None, 990, 'ADAC Herstellerangabe, Clio 1.8 16V 3 portes 135 PS (ecart de puissance accepte) 1991-1994, boite manuelle, Leergewicht (EU) : 990 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i/255560/'),
('Renault', 'Clio', '57', '1', '1.9 D 64', None, 915, 'ADAC Herstellerangabe, Clio 1.9 D RL 3 portes 64 PS 1990-1993, boite manuelle, Leergewicht (EU) : 915 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i/255561/'),
('Renault', 'Clio', '57', '2', '1.2 55', None, 825, 'ADAC Herstellerangabe, Clio 1.2 RL 3 portes 54 PS (ecart de puissance accepte) 1994-1995, boite manuelle, Leergewicht (EU) : 825 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i/255564/'),
('Renault', '21', 'L48', '1', '1.7 90', None, 990, 'ADAC Herstellerangabe, R21 1.7 GTS 88 PS (ecart de puissance accepte) 1986-1988, boite manuelle, Leergewicht (EU) : 990 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r21/1generation/263472/'),
('Renault', '21', 'L48', '1', '2.1 D 67', None, 1085, 'ADAC Herstellerangabe, R21 2.1 GTD 65 PS (ecart de puissance accepte) 1986-1989, boite manuelle, Leergewicht (EU) : 1085 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r21/1generation/263480/'),
('Renault', '21', 'L48', '1', '2.1 TD 88', None, 1125, 'ADAC Herstellerangabe, R21 2.1 TD 88 PS 1986-1989, boite manuelle, Leergewicht (EU) : 1125 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r21/1generation/263476/'),
('Renault', '25', 'B29', '1', '2.0 103', None, 1140, 'ADAC Herstellerangabe, R25 2.0 GTS 101 PS (ecart de puissance accepte) 1984-1988, boite manuelle, Leergewicht (EU) : 1140 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r25/1generation/263509/'),
('Renault', '25', 'B29', '1', '2.2 123', None, 1235, 'ADAC Herstellerangabe, R25 2.2 GTS 125 PS (ecart de puissance accepte) 1986-1987, boite manuelle, Leergewicht (EU) : 1235 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r25/1generation/263517/'),
('Renault', '25', 'B29', '1', 'V6 2.7 144', None, 1250, 'ADAC Herstellerangabe, R25 2.7 V6 Inj. 141 PS (ecart de puissance accepte) 1984-1987, boite manuelle, Leergewicht (EU) : 1250 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r25/1generation/263510/'),
('Renault', '9', 'L42', '2', '1.7 90', None, 895, 'ADAC Herstellerangabe, R9 1.7 TXE 88 PS (ecart de puissance accepte) 1986-1987, boite manuelle, Leergewicht (EU) : 895 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r9/1generation-facelift/261431/'),
('Renault', 'Laguna', 'B56', '1', '2.2 dT 113', None, 1480, 'ADAC Herstellerangabe, Laguna 2.2 dT RT 113 PS 1996-1998, boite manuelle, Leergewicht (EU) : 1480 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/laguna/i/984378/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l684"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
