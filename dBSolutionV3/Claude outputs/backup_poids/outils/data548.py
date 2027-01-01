LOT="Lot 548 (1er janv. 2027) : marques diverses, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Cupra', 'Leon', 'KL', '1', 'VZ 2.0 TSI 4Drive 310', None, 1624, 'CONSTRUCTEUR: ADAC, fiche Leon Sportstourer 2.0 TSI VZ Cup 4Drive DSG (310 PS, 01/22-07/24) : 1624 kg EU ; autoplenum.de, Leon Kombi VZ 310 PS : 1624 kg ; break', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/cupra/leon/1generation/322776'),
('Fiat', 'Punto Evo', '199', '2', '1.3 Multijet 95', None, 1235, 'CONSTRUCTEUR: ADAC, fiche Punto EVO 1.3 JTD 16V Multijet Start&Stopp Racing 5 portes (95 PS, Herstellerangabe) : 1235 kg EU ; ATTENTION base differente : les voisines sont plus basses (1.6 Multijet 120 : 1165 kg)', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/punto/199-facelift/220430'),
('Pagani', 'Zonda', 'F', '1', 'F Clubsport 7.3 V12 650', None, 1230, 'CONSTRUCTEUR: pagani.com, Zonda F (version Clubsport 650 hp en option) : dry weight 1230 kg ; zeperfs.com, Zonda F Clubsport 650 : 1230 kg a sec ; meme base que la Zonda F voisine', 'https://www.pagani.com/zonda-f/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l548"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
