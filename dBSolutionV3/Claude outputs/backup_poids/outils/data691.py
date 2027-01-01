LOT="Lot 691 (1er janv. 2027) : Volkswagen Transporter T4, carrosserie Multivan, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Volkswagen', 'Transporter', 'T4', '1', '2.0 84', None, 1705, 'ADAC Herstellerangabe, T4 Multivan 2.0 84 PS 1991-1995 (Multivan, plus lourd que le fourgon), boite manuelle, Leergewicht (EU) : 1705 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t4/264157/'),
('Volkswagen', 'Transporter', 'T4', '1', '2.5 110', None, 1780, 'ADAC Herstellerangabe, T4 Multivan 2.5 110 PS 1991-1995 (Multivan, plus lourd que le fourgon), boite manuelle, Leergewicht (EU) : 1780 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t4/264158/'),
('Volkswagen', 'Transporter', 'T4', '2', '2.0 84', None, 1780, 'ADAC Herstellerangabe, T4 Multivan 2.0 84 PS 1996-2002 (Multivan, plus lourd que le fourgon), boite manuelle, Leergewicht (EU) : 1780 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t4-facelift/974389/'),
('Volkswagen', 'Transporter', 'T4', '2', '2.5 115', None, 1941, 'ADAC Herstellerangabe, T4 Multivan 2.5 115 PS 1996-2003 (Multivan, plus lourd que le fourgon), boite manuelle, Leergewicht (EU) : 1941 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t4-facelift/987104/'),
('Volkswagen', 'Transporter', 'T4', '2', 'VR6 2.8 204', None, 2031, 'ADAC Herstellerangabe, T4 Multivan 2.8 V6 Automatik 204 PS 2000-2003 (Multivan, plus lourd que le fourgon), boite automatique (seule listee), Leergewicht (EU) : 2031 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t4-facelift/992559/'),
('Volkswagen', 'Transporter', 'T4', '2', '2.5 TDI 102', None, 1971, 'ADAC Herstellerangabe, T4 Multivan 2.5 TDI 102 PS 1996-2003 (Multivan, plus lourd que le fourgon), boite manuelle, Leergewicht (EU) : 1971 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t4-facelift/987120/'),
('Volkswagen', 'Transporter', 'T4', '2', '2.5 TDI 150', None, 2001, 'ADAC Herstellerangabe, T4 Multivan 2.5 TDI 150 PS 1999-2003 (Multivan, plus lourd que le fourgon), boite manuelle, Leergewicht (EU) : 2001 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t4-facelift/987124/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l691"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
