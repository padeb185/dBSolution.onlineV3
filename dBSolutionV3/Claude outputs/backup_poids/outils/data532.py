LOT="Lot 532 (1er janv. 2027) : Opel, Renault, Citroen, Ford, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Opel', 'Grandland', 'Grandland (2024)', '1', 'Electric Long Range 230', None, 2255, 'CONSTRUCTEUR: ADAC (Herstellerangabe), Edition, 170 kW : 2255 kg EU ; ATTENTION base differente : conducteur compris', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/grandland/2generation/345307/'),
('Opel', 'Frontera', 'Frontera (2024)', '1', 'Electric Extended Range 113', None, 1610, 'CONSTRUCTEUR: ADAC (Herstellerangabe), Edition, 83 kW : 1610 kg EU ; ATTENTION base differente : conducteur compris', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/frontera/3generation/341326/'),
('Renault', 'Mégane', 'B9A', '2', 'RS 1.8 TCe 300', None, 1447, 'planeterenault.com (essai RS 300 EDC) et encycarpedia.com (RS 300, 300 PS) : 1447 kg sans conducteur ; km77.com : 1509 kg en ordre de marche', 'https://www.encycarpedia.com/us/renault/21-megane-r-s-300-hatch'),
('Citroën', 'C-Elysée', 'DD', '2', '1.5 BlueHDi 100', None, 1165, 'syrsa.com (1499 cm3, 2019) et autocosmos.cl (1.5L BlueHDi Feel Pack) : 1165 kg ; ATTENTION base incertaine : peut-etre conducteur compris, et meme valeur que l ancien 1.6', 'https://www.autocosmos.cl/catalogo/comparar?v1=177073'),
('Ford', 'Raptor T1+', 'T1+', '1', '5.0 V8 400', None, 2010, 'CONSTRUCTEUR: communique Ford du 12/07/2024 : poids minimum 2010 kg ; puissance publiee ailleurs : 360 ch', 'https://www.fromtheroad.ford.com/eur/en/articles/2024/new-ford-raptor-t1--ready-for-rally-raid-terrains---including-da.html'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l532"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
