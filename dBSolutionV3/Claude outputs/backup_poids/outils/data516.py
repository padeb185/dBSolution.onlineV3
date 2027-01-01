LOT="Lot 516 (1er janv. 2027) : Volkswagen et Citroen, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Volkswagen', 'Golf', 'Mk8', '1', 'R 2.0 TSI 333', None, 1555, 'CONSTRUCTEUR: ADAC (Herstellerangabe), Golf R 333 Limited Edition DSG : 1555 kg EU, conducteur compris ; angurten.de : 1555 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/viii/328733'),
('Citroën', 'C4', 'L', '2', '2.0 16v 143', None, 1262, 'fiches-auto.fr (2.0 boite 5, 140 ch) : 1262 kg sans conducteur ; largus.fr (2.0i 16v 143ch, fiche de 2005) : 1337 kg, soit 75 kg de plus', 'https://www.largus.fr/fiche-technique/Citroen/C4/I/2005/Berline+5+Portes/20i+16v+143ch+Exclusive-887154.html'),
('Citroën', 'Jumpy', 'U64', '1', '1.9 D 70', None, 1380, 'auto-data.net (Jumpy a partir de 2000) : 1380 kg sans conducteur ; largus.fr, Peugeot Expert 220C 1.9d de meme caisse : 1455 kg, soit 75 kg de plus ; auto-data.net : 1310 kg en 1995', 'https://www.largus.fr/fiche-technique/Peugeot/Expert+Fg/I/2004/Fourgon+4+Portes/220C+(4m3)+19d+Std-4873.html'),
('Citroën', 'Jumpy', 'U64', '1', '2.0 HDi 90', None, 1400, 'auto-selection.com (220C HDi95, 94 ch) : 1400 kg ; auto-data.net (94 ch) : 1401 kg, sans conducteur ; puissance reelle 94 ch', 'https://www.auto-selection.com/fiche-technique/citroen/jumpy-fg/2005/220c-hdi95-club-entr-pack-837110'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l516"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
