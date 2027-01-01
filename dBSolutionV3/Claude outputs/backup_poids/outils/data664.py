LOT="Lot 664 (1er janv. 2027) : Ford Taunus 17M P3, VW Type 2 T2b, Caddy 14, Taro, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ford', 'Taunus 17M', 'P3', '1', '1.5 55', None, 940, 'ADAC Herstellerangabe, Taunus 17M 1.5 2 portes 55 PS 1960-1964, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/taunus-17m-20m-26m/p3/348432/'),
('Volkswagen', 'Type 2', 'T2', '2', '1.6 50', None, 1360, 'ADAC Herstellerangabe, T2 Bus 1.6 50 PS 1972-1979, carrosserie Bus 7 a 9 places, boite manuelle, Leergewicht (EU) : 1360 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t2-facelift/264849/'),
('Volkswagen', 'Type 2', 'T2', '2', '2.0 70', None, 1380, 'ADAC Herstellerangabe, T2 Bus « 1.9 » (1970 cm3) 70 PS 1975-1979, carrosserie Bus 7 a 9 places, boite manuelle, Leergewicht (EU) : 1380 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t2-facelift/264850/'),
('Volkswagen', 'Caddy', '14', '1', '1.6 75', None, 1000, 'ADAC Herstellerangabe, Caddy Pickup 1.6 75 PS 1982-1992, boite manuelle, Leergewicht (EU) : 1000 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/caddy/i/282778/'),
('Volkswagen', 'Caddy', '14', '1', '1.6 D 54', None, 1020, 'ADAC Herstellerangabe, Caddy Pickup 1.6 D 54 PS 1982-1992, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/caddy/i/282777/'),
('Volkswagen', 'Taro', 'Taro', '1', '2.4 D 83', None, 1355, 'ADAC Herstellerangabe, Taro Standard-Kabine 2.4 D 83 PS 1989-1991, boite manuelle, Leergewicht (EU) : 1355 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/taro/1generation/348769/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l664"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
