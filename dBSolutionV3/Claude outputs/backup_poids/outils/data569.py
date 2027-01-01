LOT="Lot 569 (1er janv. 2027) : Volkswagen Scirocco, Corrado, Coccinelle, K 70, Karmann Ghia, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Volkswagen', 'Scirocco', '53', '1', '1.5 70', None, 800, 'ADAC Herstellerangabe, Scirocco 1.5 S 1977, 70 PS, meme poids pour toute la gamme, boite manuelle, Leergewicht (EU) : 800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/scirocco/i-facelift/257792/'),
('Volkswagen', 'Scirocco', '53', '1', '1.6 85', None, 800, 'ADAC Herstellerangabe, Scirocco 1.6 S 1978, 85 PS, meme poids pour toute la gamme, boite manuelle, Leergewicht (EU) : 800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/scirocco/i-facelift/257796/'),
('Volkswagen', 'Scirocco', '53B', '1', '1.6 75', None, 875, 'ADAC Herstellerangabe, Scirocco 1.6 CL 1983, 75 PS, boite manuelle, Leergewicht (EU) : 875 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/scirocco/ii/257778/'),
('Volkswagen', 'Scirocco', '53B', '1', 'GTI 1.8 112', None, 920, 'ADAC Herstellerangabe, Scirocco 1.8 GLI 1982, 112 PS, boite manuelle, Leergewicht (EU) : 920 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/scirocco/ii/257784/'),
('Volkswagen', 'Scirocco', '53B', '1', 'GT 16v 1.8 139', None, 1000, 'ADAC Herstellerangabe, Scirocco 1.8 16V GT 1985, 139 PS, boite manuelle, Leergewicht (EU) : 1000 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/scirocco/ii/251942/'),
('Volkswagen', 'Corrado', '50', '1', '2.0 115', None, 1210, 'ADAC Herstellerangabe, Corrado 2.0 1993, 115 PS, boite manuelle, Leergewicht (EU) : 1210 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/corrado/1generation-facelift/952579/'),
('Volkswagen', 'Corrado', '50', '1', '2.0 16v 136', None, 1250, 'ADAC Herstellerangabe, Corrado 2.0 16V 1991, 136 PS, boite manuelle, Leergewicht (EU) : 1250 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/corrado/1generation-facelift/941670/'),
('Volkswagen', 'Corrado', '50', '1', 'VR6 2.9 190', None, 1285, 'ADAC Herstellerangabe, Corrado 2.9 VR6 Exclusiv 1992, 190 PS, boite manuelle, Leergewicht (EU) : 1285 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/corrado/1generation-facelift/272124/'),
('Volkswagen', 'Coccinelle', 'Type 1', '1', '1.1 25', None, 730, 'ADAC Herstellerangabe, Kaefer 1100 Standard 1946, 25 PS, boite manuelle, Leergewicht (EU) : 730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/kaefer/typ-11-14-15/282322/'),
('Volkswagen', 'K 70', 'K 70', '1', '1.6 75', None, 1050, 'ADAC Herstellerangabe, K 70 1600 1970, 75 PS, 4 portes, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/k-70/1generation/264815/'),
('Volkswagen', 'Karmann Ghia', 'Type 14', '1', '1.2 30', None, 810, 'ADAC Herstellerangabe, Karmann Ghia Coupe 1200 1955, 30 PS, boite manuelle, Leergewicht (EU) : 810 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/karmann-ghia/typ-14-typ-34/282342/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l569"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
