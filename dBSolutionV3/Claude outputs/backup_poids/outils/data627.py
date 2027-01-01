LOT="Lot 627 (1er janv. 2027) : Lancia Dedra, Delta, Thema, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Lancia', 'Dedra', '835', '1', '2.0 Turbo 162', None, 1259, 'ADAC Herstellerangabe, Dedra HF Turbo 162 PS 1991-1994, boite manuelle, Leergewicht (EU) : 1259 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/dedra/835/258442/'),
('Lancia', 'Delta', '836', '1', '1.6 75', None, 1102, 'ADAC Herstellerangabe, Delta 1.6 i.e. 75 PS 5 portes 1993-1996, boite manuelle, Leergewicht (EU) : 1102 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/delta/836/258411/'),
('Lancia', 'Delta', '836', '1', '1.8 16V 113', None, 1170, 'ADAC Herstellerangabe, Delta 1.8 16v LE 113 PS 5 portes 1996-1997, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/delta/836/258402/'),
('Lancia', 'Delta', '836', '1', 'HF Turbo 2.0 186', None, 1330, 'ADAC Herstellerangabe, Delta HPE 2.0 HF turbo 16v 186 PS 3 portes 1995-1996, boite manuelle, Leergewicht (EU) : 1330 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/delta/836/258395/'),
('Lancia', 'Delta', '831', '1', '1.3 75', None, 935, 'ADAC Herstellerangabe, Delta 1300 75 PS 5 portes 1980-1986, boite manuelle, Leergewicht (EU) : 935 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/delta/831/258367/'),
('Lancia', 'Delta', '831', '1', '1.6 GT 105', None, 975, 'ADAC Herstellerangabe, Delta 1600 GT 105 PS 5 portes 1983-1986, boite manuelle, Leergewicht (EU) : 975 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/delta/831/258376/'),
('Lancia', 'Thema', '834', '1', '2.0 i.e. 120', None, 1120, 'ADAC Herstellerangabe, Thema i.e. 120 PS 1985-1987, boite manuelle, Leergewicht (EU) : 1120 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/thema/834/258456/'),
('Lancia', 'Thema', '834', '1', '2.0 Turbo 165', None, 1150, 'ADAC Herstellerangabe, Thema i.e. turbo 166 PS 1985-1987, boite manuelle, Leergewicht (EU) : 1150 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/thema/834/258461/'),
('Lancia', 'Thema', '834', '1', '2.8 V6 150', None, 1160, 'ADAC Herstellerangabe, Thema 6V 2849 cm3 150 PS 1985-1987, boite manuelle, Leergewicht (EU) : 1160 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/thema/834/258458/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l627"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
