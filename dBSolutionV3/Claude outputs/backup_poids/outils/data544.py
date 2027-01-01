LOT="Lot 544 (1er janv. 2027) : marques diverses, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Maybach', 'Mercedes-Maybach Classe S', 'X222', '1', 'S 560 469', None, 2220, 'auto-data.net, S 560 4MATIC (469 Hp) : 2220 kg ; encycarpedia.com, S 560 4MATIC (463 BHP) : 2295 kg, soit 75 kg d ecart ; base de la S 500 voisine conservee', 'https://www.encycarpedia.com/mercedes/17-maybach-s-560-4matic-limo'),
('Maybach', 'Mercedes-Maybach Classe S', 'Z223', '1', 'S 680 612', None, 2365, 'CONSTRUCTEUR: ADAC, fiche Maybach S 680 4MATIC 04/25-01/26 (Herstellerangabe) : 2365 kg EU, meme base que S 580 et S 580 e', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/s-klasse/223/339772'),
('Volvo', 'S60 / V60', 'SPA', '1', 'B4 Diesel 197', None, 1803, 'CONSTRUCTEUR: ADAC, fiche V60 B4 Diesel (197 PS, Herstellerangabe) : 1803 kg EU, break ; ATTENTION base differente du B4 essence voisin (1614 kg, contre 1734 kg EU chez ADAC)', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/s60-v60/3generation/322999'),
('Abarth', '600e', '600', '2', '600e Turismo 240', None, 1700, 'CONSTRUCTEUR: ADAC, fiche 600e Turismo (240 PS, Herstellerangabe) : 1700 kg EU, meme base que la 600e Competizione', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/abarth/600/1generation/337357/'),
('Lancia HF', 'Ypsilon HF', 'V5', '1', 'HF Elettrica 280', None, 1706, 'automoto.it (massa in ordine di marcia) et auto.it, Ypsilon 54kWh HF 280cv : 1706 kg', 'https://www.automoto.it/catalogo/lancia/ypsilon/54kwh-hf-280cv/189346'),
('Ferrari', '488 GT3 / GTE', 'F142M', 'C', 'GTE 3.9 V8 Biturbo 670', None, 1240, 'Minimum reglementaire LMGTE 2016 : 1240 kg pour la 488 GTE, hors ajustement BoP (decision FIA 16-D00018 et fiawec.com) ; puissance 670 non verifiee', 'https://www.fia.com/sites/default/files/16-d00018-lmgte-bop_updated_160601.pdf'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l544"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
