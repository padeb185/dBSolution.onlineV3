LOT="Lot 497b (1er janv. 2027) : Citroen, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Citro\u00ebn"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"SpaceTourer","K0","2","\u00eb-SpaceTourer 136",None,2211,"CONSTRUCTEUR: ADAC (Herstellerangabe), e-Spacetourer M Extended-Range Plus 75 kWh (ab 03/24) : Leergewicht (EU) 2211 kg, avec conducteur ; ev-database : 2211 kg","https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/spacetourer/1generation-facelift/333801/"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l497b"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
