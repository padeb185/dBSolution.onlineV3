LOT="Lot 622 (1er janv. 2027) : Alfa Romeo Alfetta, Giulietta, Giulia, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Alfa Romeo', 'Alfetta', '116', '1', '1.6 109', None, 1076, 'ADAC Herstellerangabe, Alfetta 1600 108 PS 1975-1977, boite manuelle, Leergewicht (EU) : 1076 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/alfetta/116-facelift/263005/'),
('Alfa Romeo', 'Alfetta', '116', '1', '2.0 130', None, 1139, 'ADAC Herstellerangabe, Alfetta 2000 L 130 PS 1978-1982, boite manuelle, Leergewicht (EU) : 1139 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/alfetta/116-facelift-2/263013/'),
('Alfa Romeo', 'Giulietta', '116', '1', '1.6 109', None, 1070, 'ADAC Herstellerangabe, Giulietta 1.6 109 PS 1978-1981, boite manuelle, Leergewicht (EU) : 1070 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/giulietta/116/262368/'),
('Alfa Romeo', 'Giulietta', '116', '1', '1.8 122', None, 1100, 'ADAC Herstellerangabe, Giulietta 1.8 122 PS 1979-1981, boite manuelle, Leergewicht (EU) : 1100 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/giulietta/116/262365/'),
('Alfa Romeo', 'Giulietta', '116', '1', '2.0 130', None, 1100, 'ADAC Herstellerangabe, Giulietta 2.0 130 PS 1980-1981, boite manuelle, Leergewicht (EU) : 1100 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/giulietta/116/262366/'),
('Alfa Romeo', 'Giulia', '105', '1', '1300 TI 82', None, 1010, 'ADAC Herstellerangabe, Giulia 1300 Ti 83 PS 1966-1972, boite manuelle, Leergewicht (EU) : 1010 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/giulia/105-115/283231/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l622"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
