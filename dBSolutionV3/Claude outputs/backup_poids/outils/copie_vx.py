# Lot 549 : correspondances Vauxhall -> Opel (generation rebadgee, moteur identique)
import sys; sys.path.insert(0,'.')
from voiture.voiture_modele.data.modeles import MODELES
from voiture.voiture_modele.data.poids import poids_variante as P
G={"Astra Mk4 (G)":("Astra","Astra G"),"Astra Mk5 (H)":("Astra","Astra H"),"Astra Mk6 (J)":("Astra","Astra J"),"Astra Mk7 (K)":("Astra","Astra K"),"Astra Mk8 (L)":("Astra","Astra L")}
def K(x): return (x["modele"],str(x["generation"]),str(x["phase"]),x["variante"])
def paires():
    op=MODELES["Opel"]; ok=[]; reste=[]
    for x in MODELES["Vauxhall"]:
        if (x.get("annee_debut") or 0)<2000 or P("Vauxhall",x): continue
        k=K(x); mo,ge=G.get(k[1],(k[0],k[1]))
        c=[o for o in op if o["variante"]==k[3] and o["modele"]==mo and str(o["generation"])==ge and str(o["phase"])==k[2]]
        if len(c)==1 and c[0].get("moteurs")==x.get("moteurs") and abs(c[0]["annee_debut"]-x["annee_debut"])<=1 and P("Opel",c[0]): ok.append((x,c[0]))
        else: reste.append((x,[(K(o),o["annee_debut"],P("Opel",o)) for o in op if o.get("moteurs")==x.get("moteurs") and abs(o["annee_debut"]-x["annee_debut"])<=1 and o["variante"].split()[-1]==k[3].split()[-1]]))
    return ok,reste
if __name__=="__main__":
    ok,r=paires(); print(len(ok),len(r))
    for x,c in r: print(K(x),x["annee_debut"],"->",c[:6])
