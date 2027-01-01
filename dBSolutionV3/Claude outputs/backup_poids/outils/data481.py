LOT="Lot 481 (1er janv. 2027) : Plymouth, Jeep, Lexus et Chrysler, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
V="Plymouth"; J="Jeep"; X="Lexus"; C="Chrysler"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(V,"Voyager","NS","1","2.4 152",3537,1604,"2000 version courte de base, 150 hp : 3537 lb chez cars.com et iSeeCars","https://www.cars.com/research/plymouth-voyager-2000/specs"),
(V,"Neon","PL","2","2.0 134",2559,1161,"2000, 132 hp : 2559 lb chez cars.com et iSeeCars ; KBB : 2567","https://www.cars.com/research/plymouth-neon-2000/specs/"),
(V,"Breeze","JA","1","2.0 134",2942,1334,"2000, 132 hp : 2942 lb chez KBB, 2945 chez cars.com et iSeeCars","https://www.kbb.com/plymouth/breeze/2000/specs"),
(V,"Prowler","PR","1","3.5 V6 257",2838,1287,"2000, 253 hp : 2838 lb chez cars.com, Edmunds, KBB et iSeeCars","https://www.cars.com/research/plymouth-prowler-2000/specs/"),
(J,"Cherokee","KM","1","1.6T Hybrid 213",4295,1948,"2026 4x4, 210 hp : 4295 lb chez cars.com, Auto123 et KBB","https://www.cars.com/research/jeep-cherokee-2026/specs/479524"),
(J,"Grand Cherokee","WL","2","2.0T 329",4413,2002,"2026 4x4, 324 hp : 4413 lb chez cars.com et KBB ; KBB affiche 4266 pour la version 2.0 la plus legere","https://cars.com/research/jeep-grand_cherokee-2026/specs/481460/"),
(J,"Wrangler","TJ","1","2.5 I4 122",3094,1403,"2000 SE, 120 hp : 3094 lb chez cars.com, Edmunds, KBB et iSeeCars ; Quadratec : 3045","https://www.cars.com/research/jeep-wrangler-2000/specs"),
(J,"Recon","KR","1","AWD 659",6112,2772,"CONSTRUCTEUR: fiche Jeep Recon Moab 2026, 650 hp : 6112 lb (estimation constructeur)","https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/2026_JP_Recon_SPr6smtuph2d3ggbf6vn6sejdcii.pdf"),
(X,"SC","Z30","1","SC 300 3.0 I6 228",3560,1615,"2000, 225 hp : 3560 lb dans la fiche Lexus 2000 reproduite par clublexus.com et chez Edmunds","https://www.clublexus.com/forums/attachments/sc-1st-gen-1992-2000/297394d1378955986-if-you-had-a-2000-sc400-2000scspecs.pdf"),
(X,"IS","XE30","1","IS 250 2.5 V6 208",3461,1570,"2014 propulsion, 204 hp : 3461 lb chez cars.com, autopadre, Edmunds et iSeeCars","https://www.cars.com/research/lexus-is_250-2014/specs/360922"),
(C,"Aspen","HG","1","4.7 V8 307",4866,2207,"2008 2 roues motrices, 303 hp : 4866 lb chez cars.com et Edmunds","https://edmunds.com/chrysler/aspen/2008/features-specs"),
(C,"Sebring","JS","1","2.4 174",3310,1501,"CONSTRUCTEUR: fiche Chrysler Sebring 2007, 173 hp : 3310 lb (1501 kg)","https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/07SebringSpecifications.pdf"),
(C,"Sebring","JS","1","3.5 V6 239",3525,1599,"CONSTRUCTEUR: fiche Chrysler Sebring 2007, Limited 235 hp : 3525 lb (1599 kg)","https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/07SebringSpecifications.pdf"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l481"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
