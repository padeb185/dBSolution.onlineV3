LOT="Lot 659 (1er janv. 2027) : Jaguar E-Type Series 2, Lotus Esprit GT3, Jeep Wrangler YJ, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Jaguar', 'E-Type', 'Series 2', '1', '4.2 269', None, 1321, 'ADAC Herstellerangabe, E-Type Coupe Fixed Head 4.2 269 PS 1968-1971, boite manuelle, Leergewicht (EU) : 1321 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/jaguar/e-type/serie-ii-facelift/266639/'),
('Lotus', 'Esprit', 'X180', '1', 'GT3 2.0 Turbo 243', None, 1310, 'ADAC Herstellerangabe, Esprit GT3 243 PS 1996-2001, boite manuelle, Leergewicht (EU) : 1310 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lotus/esprit/s3/985438/'),
('Jeep', 'Wrangler', 'YJ', '1', '4.0 I6 183', None, 1455, 'ADAC Herstellerangabe, Wrangler Hard Top 4.0 184 PS 1993-1996, boite manuelle, Leergewicht (EU) : 1455 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/jeep/wrangler/yj/282953/'),
('Jeep', 'Wrangler', 'YJ', '1', '2.5 I4 119', None, 1395, 'ADAC Herstellerangabe, Wrangler Hard Top 2.5 120 PS 1996, boite manuelle, Leergewicht (EU) : 1395 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/jeep/wrangler/yj/282946/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l659"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
