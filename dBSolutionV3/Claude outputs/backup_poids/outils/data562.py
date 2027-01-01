LOT="Lot 562 (1er janv. 2027) : Volkswagen, Wartburg, Trabant avant 2000, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Wartburg', '311', '311', '1', '2T 1.0 45', None, 930, 'ADAC Herstellerangabe, 311 1000 Limousine 1962, 45 PS, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/wartburg/311/1generation-facelift/349570/'),
('Wartburg', '312', '312', '1', '2T 1.0 45', None, 935, 'ADAC Herstellerangabe, 312 Limousine 1965, 45 PS, boite manuelle, Leergewicht (EU) : 935 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/wartburg/312/1generation/349576/'),
('Wartburg', '1.3', '1.3', '1', '1.3 58', None, 900, 'ADAC Herstellerangabe, 1.3 S-Limousine 1988, 58 PS, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/wartburg/13/1generation/349540/'),
('Trabant', 'P50', 'P50', '1', '0.5 2T 18', None, 620, 'ADAC Herstellerangabe, P 50Z Standard 1958, 18 PS, boite manuelle, Leergewicht (EU) : 620 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/sachsenring-aw/trabant/p-50/348070/'),
('Trabant', 'P60', 'P60', '1', '0.6 2T 23', None, 620, 'ADAC Herstellerangabe, 600 P 600 Standard 1962, 23 PS, boite manuelle, Leergewicht (EU) : 620 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/sachsenring-aw/trabant/p-60-facelift/348081/'),
('Volkswagen', 'Golf', 'Mk2', '1', '1.3 55', None, 845, 'ADAC Herstellerangabe, Golf II 1.3 C 1983, 55 PS, 3 portes, boite manuelle, Leergewicht (EU) : 845 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/ii/257492/'),
('Volkswagen', 'Golf', 'Mk2', '1', '1.6 TD 70', None, 920, 'ADAC Herstellerangabe, Golf II 1.6 GTD 1983, 70 PS, 3 portes, boite manuelle, Leergewicht (EU) : 920 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/ii/257522/'),
('Volkswagen', 'Golf', 'Mk3', '1', '1.4 60', None, 1075, 'ADAC Herstellerangabe, Golf III 1.4 CL 1991, 60 PS, 3 portes, boite manuelle, Leergewicht (EU) : 1075 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/iii/951684/'),
('Volkswagen', 'Golf', 'Mk3', '1', '1.6 75', None, 1090, 'ADAC Herstellerangabe, Golf III 1.6 GL 1991, 75 PS, 3 portes, boite manuelle, Leergewicht (EU) : 1090 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/iii/267657/'),
('Volkswagen', 'Golf', 'Mk3', '1', '1.8 90', None, 1110, 'ADAC Herstellerangabe, Golf III 1.8 GL 1991, 90 PS, 3 portes, boite manuelle, Leergewicht (EU) : 1110 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/iii/962588/'),
('Volkswagen', 'Golf', 'Mk3', '1', '1.9 SDI 64', None, 1190, 'ADAC Herstellerangabe, Golf III 1.9 SDI CL 1995, 64 PS, 5 portes, boite manuelle, Leergewicht (EU) : 1190 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/iii/963555/'),
('Volkswagen', 'Golf', 'Mk3', '1', '1.6 100', None, 1110, 'ADAC Herstellerangabe, Golf III 1.6 1996, 100 PS, 5 portes, boite manuelle, Leergewicht (EU) : 1110 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/iii/974220/'),
('Volkswagen', 'Passat', 'B3', '1', 'VR6 2.8 174', None, 1280, 'ADAC Herstellerangabe, Passat VR6 GL 1991, 174 PS, berline, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/passat/b3/252002/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l562"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
