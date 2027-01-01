LOT="Lot 656 (1er janv. 2027) : Talbot Samba, Horizon, 1510, Solara, Tagora, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Talbot', 'Samba', 'Samba', '1', '1.1 50', None, 725, 'ADAC Herstellerangabe, Samba 1.1 LS 50 PS 1982-1985, boite manuelle, Leergewicht (EU) : 725 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/talbot/samba/1generation/266854/'),
('Talbot', 'Samba', 'Samba', '1', '1.4 72', None, 782, 'ADAC Herstellerangabe, Samba 1.4 GLS 72 PS 1982-1983, boite manuelle, Leergewicht (EU) : 782 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/talbot/samba/1generation/266856/'),
('Talbot', 'Horizon', 'Horizon', '2', '1.9 D 65', None, 994, 'ADAC Herstellerangabe, Horizon 1.9 LD 65 PS 1982-1985, boite manuelle, Leergewicht (EU) : 994 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/talbot/horizon/1generation/266882/'),
('Talbot', 'Horizon', 'Horizon', '2', '1.5 83', None, 947, 'ADAC Herstellerangabe, Horizon 1.4 Special (1442 cm3) 83 PS 1980, boite manuelle, Leergewicht (EU) : 947 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/talbot/horizon/1generation/266875/'),
('Talbot', '1510', 'C6', '1', '1.5 85', None, 1035, 'ADAC Herstellerangabe, Simca 1510 1.5 GLS 85 PS 1979-1980, boite manuelle, Leergewicht (EU) : 1035 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/talbot/simca-1510/1generation/266918/'),
('Talbot', '1510', 'C6', '1', '1.6 90', None, 1080, 'ADAC Herstellerangabe, Simca 1510 1.6 GLS 90 PS 1980-1982, boite manuelle, Leergewicht (EU) : 1080 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/talbot/simca-1510/1generation/266921/'),
('Talbot', 'Solara', 'C6', '2', 'SX 1.6 90', None, 1085, 'ADAC Herstellerangabe, Solara 1.6 GL 5 vitesses 90 PS 1984-1986, boite manuelle, Leergewicht (EU) : 1085 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/talbot/solara/1generation/266901/'),
('Talbot', 'Tagora', 'Tagora', '1', '2.2 115', None, 1227, 'ADAC Herstellerangabe, Tagora 2.2 GL 115 PS 1981-1982, boite manuelle, Leergewicht (EU) : 1227 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/talbot/tagora/1generation/266902/'),
('Talbot', 'Tagora', 'Tagora', '1', 'SX 2.7 V6 165', None, 1285, 'ADAC Herstellerangabe, Tagora 2.6 V6 SX (2664 cm3) 165 PS 1981-1983, boite manuelle, Leergewicht (EU) : 1285 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/talbot/tagora/1generation/266904/'),
('Talbot', 'Tagora', 'Tagora', '1', '2.3 TD 80', None, 1332, 'ADAC Herstellerangabe, Tagora 2.3 DT 80 PS 1981-1983, boite manuelle, Leergewicht (EU) : 1332 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/talbot/tagora/1generation/266905/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l656"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
