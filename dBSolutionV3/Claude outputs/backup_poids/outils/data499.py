LOT="Lot 499 (1er janv. 2027) : Volkswagen, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Volkswagen"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"Golf","Mk3","2","2.0 115",None,1205,"Golf Cabriolet 1998-2002, boite manuelle ; zeperfs : 1205 kg DIN (1280 kg UE) ; auto-data.net 1205 kg ; base sans conducteur","https://zeperfs.com/fiche6949-vw-golf-iv-cabrio-2-0.htm"),
(M,"Golf","Mk3","2","1.9 TDI 90",None,1225,"Golf Cabriolet 1998-2002, boite manuelle ; auto-abc.eu (PTAC 1640, charge 415) et auto-data.net : 1225 kg ; meme base que la 2.0 115 (sans conducteur)","https://www.auto-abc.eu/volkswagen-golf/v6285-1998"),
(M,"Transporter","T5","1","1.9 TDI 86",None,1725,"fourgon court L1H1 2,6 t ; largus.fr : PTAC 2600 moins charge utile 875 = 1725 kg, poids affiche 1800 kg avec conducteur ; auto-data.net L1H1 : a partir de 1800 kg ; base sans conducteur","https://www.largus.fr/fiche-technique/Volkswagen/Transporter+Fg/V+T5/2006/Fourgon/19+TDI+85ch+Court+2t6-6323.html"),
(M,"Transporter","T5","1","2.5 TDI 130",None,1800,"fourgon court L1H1 2,8 t ; auto-selection.com : 1800 kg (PTAC 2800, charge 1000) ; auto-data.net L1H1 Tiptronic : a partir de 1875 kg, soit 75 kg d ecart ; base sans conducteur","https://www.auto-selection.com/fiche-technique/volkswagen/transporter-fg/2004/25-tdi-130ch-court-6383"),
(M,"Crafter","SY","1","2.0 TDI 122",None,2449,"CONSTRUCTEUR: brochure Volkswagen Autriche, annee-modele 2019 : Crafter 50 fourgon L3H2, propulsion a roues jumelees, 2449 kg conducteur compris (75 kg) ; ATTENTION base differente des voisines, qui correspondent au Crafter 35 traction","https://cf-cdn-v6.volkswagen.at/media/Kwc_Basic_DownloadTag_Component/33472-paragraphs-387705-text-d2/default/674f937d/1701230073/technische-daten-vw-crafter.pdf"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l499"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
