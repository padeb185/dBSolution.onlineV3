LOT="Lot 578 (1er janv. 2027) : Opel Diplomat, Admiral V8, Ford Fiesta Mk1, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Opel', 'Diplomat', 'Diplomat A', '1', '4.6 V8 190', None, 1530, 'ADAC Herstellerangabe, Diplomat A 4.6 V8 Automatic 190 PS 1964-1968, boite automatique (seule version listee par ADAC), Leergewicht (EU) : 1530 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/diplomat/a/282817/'),
('Opel', 'Diplomat', 'Diplomat A', '1', '5.4 V8 230', None, 1570, 'ADAC Herstellerangabe, Diplomat A 5.4 V8 Automatic 230 PS 1966-1968, boite automatique (seule version listee par ADAC), Leergewicht (EU) : 1570 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/diplomat/a/282827/'),
('Opel', 'Diplomat', 'Diplomat B', '1', '2.8 E 165', None, 1530, 'ADAC Herstellerangabe, Diplomat B 2800 E Automatic 165 PS 1969-1975, boite automatique (seule version listee par ADAC), Leergewicht (EU) : 1530 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/diplomat/b/266194/'),
('Opel', 'Diplomat', 'Diplomat B', '1', '5.4 V8 230', None, 1690, 'ADAC Herstellerangabe, Diplomat B 5.4 V8 Automatic 230 PS 1969-1977, boite automatique (seule version listee par ADAC), Leergewicht (EU) : 1690 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/diplomat/b/266195/'),
('Opel', 'Admiral', 'Admiral A', '1', '4.6 V8 190', None, 1530, 'ADAC Herstellerangabe, Admiral A 4.6 V8 Automatic 190 PS 1965-1968, boite automatique (seule version listee par ADAC), Leergewicht (EU) : 1530 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/admiral/a/282825/'),
('Ford', 'Fiesta', 'Mk1', '1', '1.0 40', None, 730, 'ADAC Herstellerangabe, Fiesta 1.0 40 PS 3 portes 1976-1981, boite manuelle, Leergewicht (EU) : 730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/fiesta/i/262867/'),
('Ford', 'Fiesta', 'Mk1', '1', '1.1 53', None, 730, 'ADAC Herstellerangabe, Fiesta 1.1 53 PS 3 portes 1976-1981, boite manuelle, Leergewicht (EU) : 730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/fiesta/i/262875/'),
('Ford', 'Fiesta', 'Mk1', '1', '1.3 66', None, 775, 'ADAC Herstellerangabe, Fiesta 1.3 GL 66 PS 3 portes 1980-1981, boite manuelle, Leergewicht (EU) : 775 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/fiesta/i/262883/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l578"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
