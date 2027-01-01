LOT="Lot 563 (1er janv. 2027) : Volkswagen Golf I, II, III, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Volkswagen', 'Golf', 'Mk1', '1', '1.1 50', None, 750, 'ADAC Herstellerangabe, Golf I 1.1 1974, 50 PS, 3 portes, boite manuelle, Leergewicht (EU) : 750 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/i/257724/'),
('Volkswagen', 'Golf', 'Mk1', '1', '1.5 70', None, 800, 'ADAC Herstellerangabe, Golf I 1.5 S 1974, 70 PS, 3 portes, boite manuelle, Leergewicht (EU) : 800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/i/257738/'),
('Volkswagen', 'Golf', 'Mk1', '1', '1.5 D 50', None, 820, 'ADAC Herstellerangabe, Golf I 1.5 D 1976, 50 PS, 3 portes, boite manuelle, Leergewicht (EU) : 820 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/i/257718/'),
('Volkswagen', 'Golf', 'Mk1', '2', '1.1 50', None, 750, 'ADAC Herstellerangabe, Golf I 1.1 1978, 50 PS, 3 portes, boite manuelle, Leergewicht (EU) : 750 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/i-facelift/257690/'),
('Volkswagen', 'Golf', 'Mk1', '2', '1.3 60', None, 750, 'ADAC Herstellerangabe, Golf I 1.3 S 1979, 60 PS, 3 portes, boite manuelle, Leergewicht (EU) : 750 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/i-facelift/257692/'),
('Volkswagen', 'Golf', 'Mk1', '2', '1.5 70', None, 780, 'ADAC Herstellerangabe, Golf I 1.5 S 1978, 70 PS, 3 portes, boite manuelle, Leergewicht (EU) : 780 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/i-facelift/257695/'),
('Volkswagen', 'Golf', 'Mk2', '1', '1.6 75', None, 870, 'ADAC Herstellerangabe, Golf II 1.6 C 1983, 75 PS, 3 portes, boite manuelle, Leergewicht (EU) : 870 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/ii/257501/'),
('Volkswagen', 'Golf', 'Mk2', '1', '1.6 D 54', None, 900, 'ADAC Herstellerangabe, Golf II 1.6 D C 1983, 54 PS, 3 portes, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/ii/257516/'),
('Volkswagen', 'Golf', 'Mk3', '1', '1.9 D 64', None, 1160, 'ADAC Herstellerangabe, Golf III 1.9 D CL 1991, 64 PS, 3 portes, boite manuelle, Leergewicht (EU) : 1160 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/iii/961695/'),
('Volkswagen', 'Golf', 'Mk3', '1', '1.9 TD 75', None, 1170, 'ADAC Herstellerangabe, Golf III 1.9 TD CL 1991, 75 PS, 3 portes, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/iii/961826/'),
('Volkswagen', 'Golf', 'Mk3', '1', '1.9 TDI 90', None, 1195, 'ADAC Herstellerangabe, Golf III 1.9 TDI New Orleans 1993, 90 PS, 3 portes ; 1270 kg en 5 portes CL, boite manuelle, Leergewicht (EU) : 1195 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/iii/271504/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l563"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
