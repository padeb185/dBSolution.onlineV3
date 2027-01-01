LOT="Lot 672 (1er janv. 2027) : Yugo, Gutbrod, Heinkel, Zundapp, Amphicar, Melkus, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Yugo', '45 / 55 / 65', 'Koral', '1', '65 1.3 65', None, 825, 'ADAC Herstellerangabe, Yugo 65 EFI Kat. 65 PS 1989-1993, boite manuelle, Leergewicht (EU) : 825 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/yugo/60-65/1generation/299595/'),
('Gutbrod', 'Superior', 'Superior', '1', 'Injection 0.66 2T 30', None, 760, 'ADAC Herstellerangabe, Superior 700 Luxus a injection 30 PS 1952-1954, boite manuelle, Leergewicht (EU) : 760 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/gutbrod/superior/1generation/349631/'),
('Heinkel', 'Kabine', 'Typ 153', '1', '0.17 9', None, 250, 'ADAC Herstellerangabe, Kabine 175 (174 cm3, appelee Typ 150 par l ADAC) 9 PS 1956-1957, boite manuelle, Leergewicht (EU) : 250 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/heinkel/kabine/1generation/349634/'),
('Heinkel', 'Kabine', 'Typ 154', '1', '0.2 10', None, 290, 'ADAC Herstellerangabe, Kabine 200 Typ 154 10 PS 1957-1958, boite manuelle, Leergewicht (EU) : 290 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/heinkel/kabine/1generation/349636/'),
('Zündapp', 'Janus', 'Janus', '1', '2T 0.25 14', None, 440, 'ADAC Herstellerangabe, Janus 250 14 PS 1957-1958, boite manuelle, Leergewicht (EU) : 440 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/zuendapp/janus/1generation/349467/'),
('Amphicar', '770', '770', '1', '1.15 38', None, 1050, 'ADAC Herstellerangabe, Amphicar 770 38 PS 1961-1968, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/amphicar/770/1generation/349468/'),
('Melkus', 'RS 1000', 'RS 1000', '1', '1.0 70', None, 690, 'ADAC Herstellerangabe, RS 1000 Strassenversion 70 PS 1969-1971, boite manuelle, Leergewicht (EU) : 690 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/melkus/rs-1000/1generation/349596/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l672"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
