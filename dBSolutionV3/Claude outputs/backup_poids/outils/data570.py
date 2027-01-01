LOT="Lot 570 (1er janv. 2027) : Volkswagen Karmann Ghia, 411, 412, 181, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Volkswagen', 'Karmann Ghia', 'Type 14', '1', '1.2 34', None, 810, 'ADAC Herstellerangabe, Karmann Ghia Coupe 1200 1960, 34 PS, boite manuelle, Leergewicht (EU) : 810 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/karmann-ghia/typ-14-typ-34/282344/'),
('Volkswagen', 'Karmann Ghia', 'Type 14', '1', '1.3 40', None, 820, 'ADAC Herstellerangabe, Karmann Ghia Coupe 1300 1965, 40 PS, boite manuelle, Leergewicht (EU) : 820 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/karmann-ghia/typ-14-typ-34/282346/'),
('Volkswagen', 'Karmann Ghia', 'Type 14', '1', '1.5 44', None, 870, 'ADAC Herstellerangabe, Karmann Ghia Coupe 1500 1966, 44 PS, boite manuelle, Leergewicht (EU) : 870 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/karmann-ghia/typ-14-typ-34/282348/'),
('Volkswagen', 'Karmann Ghia', 'Type 14', '1', '1.6 50', None, 870, 'ADAC Herstellerangabe, Karmann Ghia Coupe 1600 1970, 50 PS, boite manuelle, Leergewicht (EU) : 870 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/karmann-ghia/typ-14-typ-34/282350/'),
('Volkswagen', 'Type 4', '411 / 412', '1', '411 1.7 68', None, 1020, 'ADAC Herstellerangabe, 411 1968, 68 PS, 2 portes, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/411/typ-4/282365/'),
('Volkswagen', 'Type 4', '411 / 412', '1', '411 E 1.7 80', None, 1020, 'ADAC Herstellerangabe, 411 E 1969, 80 PS, 2 portes, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/411/typ-4/282367/'),
('Volkswagen', 'Type 4', '411 / 412', '1', '412 1.8 75', None, 1080, 'ADAC Herstellerangabe, 412 1973, 75 PS, 2 portes, boite manuelle, Leergewicht (EU) : 1080 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/412/typ-4/264825/'),
('Volkswagen', 'Type 181', '181', '1', '1.5 44', None, 910, 'ADAC Herstellerangabe, 181 Kurierwagen 1500 1969, 44 PS, boite manuelle, Leergewicht (EU) : 910 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/181-kurierwagen/typ-181/348561/'),
('Volkswagen', 'Type 181', '181', '1', '1.6 44', None, 910, 'ADAC Herstellerangabe, 181 Kurierwagen 1600 1970, 44 PS, boite manuelle, Leergewicht (EU) : 910 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/181-kurierwagen/typ-181/348562/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l570"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
