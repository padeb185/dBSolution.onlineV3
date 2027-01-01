LOT="Lot 589 (1er janv. 2027) : Audi 200, V8, quattro, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Audi', '200', 'C2', '1', '2.1 136', None, 1260, 'ADAC Herstellerangabe, Audi 200 2.1 5E 136 PS 1979-1982, boite manuelle, Leergewicht (EU) : 1260 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/200/c2/262916/'),
('Audi', '200', 'C2', '1', 'Turbo 2.1 170', None, 1325, 'ADAC Herstellerangabe, Audi 200 2.1 5T 170 PS 1979-1982, boite manuelle, Leergewicht (EU) : 1325 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/200/c2/262917/'),
('Audi', '200', 'C3', '1', 'Turbo 2.1 182', None, 1290, 'ADAC Herstellerangabe, Audi 200 2.1 Turbo 182 PS traction avant 1983-1988, boite manuelle, Leergewicht (EU) : 1290 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/200/c3/253931/'),
('Audi', '200', 'C3', '1', 'Turbo 2.2 165', None, 1300, 'ADAC Herstellerangabe, Audi 200 2.2 Turbo Kat. 165 PS traction avant 1985-1988, boite manuelle, Leergewicht (EU) : 1300 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/200/c3/253932/'),
('Audi', '200', 'C3', '1', '20V Turbo 2.2 220', None, 1520, 'ADAC Herstellerangabe, Audi 200 2.2 20V Turbo quattro 220 PS 1989-1991, boite manuelle, Leergewicht (EU) : 1520 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/200/c3-facelift/253933/'),
('Audi', 'V8', 'D11', '1', '3.6 V8 250', None, 1785, 'ADAC Herstellerangabe, Audi V8 3.6 250 PS 6 vitesses 1991-1994, boite manuelle, Leergewicht (EU) : 1785 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/v8/d11/941532/'),
('Audi', 'V8', 'D11', '1', '4.2 V8 280', None, 1785, 'ADAC Herstellerangabe, Audi V8 4.2 280 PS 6 vitesses 1991-1994, boite manuelle, Leergewicht (EU) : 1785 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/v8/d11/286732/'),
('Audi', 'quattro', 'Ur-quattro', '1', '2.2 Turbo 200', None, 1300, 'ADAC Herstellerangabe, Audi quattro 2.2 200 PS 1987-1989, boite manuelle, Leergewicht (EU) : 1300 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/quattro/b2-facelift/253747/'),
('Audi', 'quattro', 'Ur-quattro', '1', '2.2 20V Turbo 220', None, 1380, 'ADAC Herstellerangabe, Audi quattro 2.2 20V Kat. 220 PS 1989-1991, boite manuelle, Leergewicht (EU) : 1380 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/quattro/b2-facelift/253746/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l589"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
