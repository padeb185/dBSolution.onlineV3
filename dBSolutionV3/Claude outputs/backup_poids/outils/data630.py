LOT="Lot 630 (1er janv. 2027) : SEAT Ibiza, Toledo, Marbella, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('SEAT', 'Ibiza', '6K', '1', '1.0 50', None, 910, 'ADAC Herstellerangabe, Ibiza 1.0 White 50 PS 3 portes 1996-1997, boite manuelle, Leergewicht (EU) : 910 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ibiza/6k-facelift/278195/'),
('SEAT', 'Ibiza', '6K', '1', '1.6 75', None, 885, 'ADAC Herstellerangabe, Ibiza 1.6 S 75 PS 3 portes 1994-1995, boite manuelle, Leergewicht (EU) : 885 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ibiza/6k/278222/'),
('SEAT', 'Ibiza', '6K', '1', '1.8 90', None, 935, 'ADAC Herstellerangabe, Ibiza 1.8 CLX 90 PS 3 portes 1993-1994, boite manuelle, Leergewicht (EU) : 935 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ibiza/6k/256301/'),
('SEAT', 'Ibiza', '6K', '1', '1.9 D 64', None, 970, 'ADAC Herstellerangabe, Ibiza 1.9 D CL Cala 64 PS 3 portes 1994, boite manuelle, Leergewicht (EU) : 970 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ibiza/6k/278212/'),
('SEAT', 'Ibiza', '6K', '1', '1.9 TD 75', None, 985, 'ADAC Herstellerangabe, Ibiza 1.9 TD GLX 75 PS 3 portes 1993-1996, boite manuelle, Leergewicht (EU) : 985 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ibiza/6k/256310/'),
('SEAT', 'Ibiza', '6K', '1', '1.9 TDI 90', None, 1050, 'ADAC Herstellerangabe, Ibiza 1.9 TDI SXE 90 PS 3 portes 1996-1998, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ibiza/6k-facelift/984740/'),
('SEAT', 'Toledo', '1L', '1', '1.9 TDI 90', None, 1142, 'ADAC Herstellerangabe, Toledo 1.9 TDI Fresh Klima 90 PS 1996, boite manuelle, Leergewicht (EU) : 1142 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/toledo/1l-facelift/278320/'),
('SEAT', 'Ibiza', '021A', '1', '1.5 85', None, 925, 'ADAC Herstellerangabe, Ibiza 1.5 GL 86 PS 3 portes 1985-1989, boite manuelle, Leergewicht (EU) : 925 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ibiza/021/260282/'),
('SEAT', 'Ibiza', '021A', '1', '1.5 i 100', None, 925, 'ADAC Herstellerangabe, Ibiza 1.5 SXi 101 PS 3 portes 1989, boite manuelle, Leergewicht (EU) : 925 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ibiza/021/260243/'),
('SEAT', 'Ibiza', '021A', '1', '1.7 D 55', None, 950, 'ADAC Herstellerangabe, Ibiza 1.7 D L 54 PS 3 portes 1985-1989, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/ibiza/021/260210/'),
('SEAT', 'Marbella', 'Marbella', '1', '0.9 40', None, 710, 'ADAC Herstellerangabe, Marbella 900 L 40 PS 1987-1989, boite manuelle, Leergewicht (EU) : 710 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/seat/marbella/028/260207/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l630"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
