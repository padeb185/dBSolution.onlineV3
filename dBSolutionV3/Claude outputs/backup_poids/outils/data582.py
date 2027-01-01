LOT="Lot 582 (1er janv. 2027) : Ford Capri Mk2, Escort Mk2, Granada, Taunus TC, Orion, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ford', 'Capri', 'Mk2', '1', '2.3 V6 108', None, 1120, 'ADAC Herstellerangabe, Capri 2300 S 107 PS 1976-1977, boite manuelle, Leergewicht (EU) : 1120 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/capri/ii/265910/'),
('Ford', 'Escort', 'Mk2', '1', '1.6 84', None, 925, 'ADAC Herstellerangabe, Escort 1.6 Sport 84 PS 2 portes 1974-1979, boite manuelle, Leergewicht (EU) : 925 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/escort/ii/265975/'),
('Ford', 'Granada', 'Mk1 / Mk2', '1', '2.3 V6 114', None, 1260, 'ADAC Herstellerangabe, Granada 2.3 V6 114 PS 4 portes 1979-1981, boite manuelle, Leergewicht (EU) : 1260 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/granada/2generation/265172/'),
('Ford', 'Granada', 'Mk1 / Mk2', '1', '2.8i V6 160', None, 1350, 'ADAC Herstellerangabe, Granada 2.8i V6 GL 160 PS 4 portes 1977-1981, boite manuelle, Leergewicht (EU) : 1350 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/granada/2generation/265152/'),
('Ford', 'Taunus', 'TC', '1', '1.6 72', None, 1045, 'ADAC Herstellerangabe, Taunus TC 1600 S 72 PS 2 portes 1970-1973, boite manuelle, Leergewicht (EU) : 1045 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/taunus-tc/1generation/348147/'),
('Ford', 'Taunus', 'TC', '1', '2.3 V6 108', None, 1140, 'ADAC Herstellerangabe, Taunus TC 2300 S GT 108 PS 2 portes 1971-1973, boite manuelle, Leergewicht (EU) : 1140 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/taunus-tc/1generation/348153/'),
('Ford', 'Orion', 'Orion', '1', '1.3 69', None, 875, 'ADAC Herstellerangabe, Orion 1.3 L 69 PS 4 portes 1984-1986, boite manuelle, Leergewicht (EU) : 875 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/orion/i/262815/'),
('Ford', 'Orion', 'Orion', '1', '1.6i 105', None, 920, 'ADAC Herstellerangabe, Orion 1.6 Injection 105 PS 4 portes 1983-1986, boite manuelle, Leergewicht (EU) : 920 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/orion/i/262819/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l582"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
