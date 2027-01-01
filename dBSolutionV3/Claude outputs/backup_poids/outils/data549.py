LOT="Lot 549 (1er janv. 2027) : Vauxhall et Holden, poids copies des jumelles Opel / Chevrolet (accord utilisateur du 01/01/2027)"
import sys
sys.path[:0]=["Claude outputs/backup_poids/outils","."]
from copie_vx import paires,K,P,MODELES
from voiture.voiture_modele.data.poids import POIDS as _PO, SOURCES as _SO
C=[("Vauxhall",x,"Opel",o) for x,o in paires()[0]]
def un(b,mo,ge,v,ph=None):
    l=[o for o in MODELES[b] if o["modele"]==mo and str(o["generation"])==ge and o["variante"]==v and (ph is None or str(o["phase"])==ph)]
    assert len(l)==1,(b,mo,ge,v,len(l)); return l[0]
REB={("Zafira Tourer","Zafira Tourer"):("Zafira","Zafira C"),("Viva","Viva (2015)"):("Karl","Karl"),("VX220","VX220"):("Speedster","Speedster"),
     ("Mokka","Mokka / Mokka X"):("Mokka","Mokka A"),("Crossland","Crossland X / Crossland"):("Crossland","Crossland")}
for x in MODELES["Vauxhall"]:
    if x["annee_debut"]<2000 or P("Vauxhall",x): continue
    r=REB.get((x["modele"],str(x["generation"])))
    if r: C.append(("Vauxhall",x,"Opel",un("Opel",r[0],r[1],x["variante"],str(x["phase"])))); continue
    mo=x["modele"].replace("VXR","OPC"); ge=str(x["generation"]).replace("VXR","OPC")
    if x["modele"]=="Zafira GSi": mo,ge="Zafira OPC","Zafira A OPC"
    l=[o for o in MODELES["Opel OPC"] if o["modele"]==mo and str(o["generation"])==ge and o["variante"]==x["variante"]]
    if l and P("Opel OPC",l[0]): assert len(l)==1; C.append(("Vauxhall",x,"Opel OPC",l[0]))
H=[("Commodore","ZB","2.0 Turbo 260","Opel","Insignia","Insignia B","2.0 Turbo 260"),("Commodore","ZB","2.0 D 170","Opel","Insignia","Insignia B","2.0 CDTI 170"),
("Barina","XC","1.4 90","Opel","Corsa","Corsa C","1.4 90"),("Barina","XC","SRi 1.8 125","Opel","Corsa","Corsa C","1.8 125"),
("Barina","TM","1.6 115","Chevrolet","Aveo","T300","1.6 115"),("Barina","TM","RS 1.4 Turbo 140","Chevrolet","Sonic","Gamma II","1.4 Turbo 140"),
("Astra","TS","2.2 16V 147","Opel","Astra","Astra G","2.2 16V 147"),("Astra","AH","1.9 CDTi 150","Opel","Astra","Astra H","1.9 CDTI 150"),
("Astra","BK","1.4 Turbo 150","Opel","Astra","Astra K","1.4 Turbo 150"),("Astra","BK","RS 1.6 Turbo 200","Opel","Astra","Astra K","1.6 Turbo 200"),
("Vectra","JR / JS","2.2 16V 147","Opel","Vectra","Vectra B","2.2 16V 147"),("Vectra","ZC","2.2 155","Opel","Vectra","Vectra C","2.2 155"),("Vectra","ZC","3.2 V6 211","Opel","Vectra","Vectra C","3.2 V6 211"),
("Viva","JF","1.8 122","Chevrolet","Lacetti","J200","1.8 122"),
("Epica","EP","2.0 144","Chevrolet","Epica","V250","2.0 144"),("Epica","EP","2.5 156","Chevrolet","Epica","V250","2.5 156"),("Epica","EP","2.0 VCDi 150","Chevrolet","Epica","V250","2.0 VCDi 150"),
("Cruze","JG / JH","1.8 140","Chevrolet","Cruze","J300","1.8 141"),("Cruze","JG / JH","1.4 Turbo 140","Chevrolet","Cruze","J300","1.4 Turbo 140"),("Cruze","JG / JH","2.0 VCDi 150","Chevrolet","Cruze","J300","2.0 VCDi 150"),
("Captiva","CG","2.4 167","Chevrolet","Captiva","C140","2.4 167"),("Captiva","CG","2.2 CDTi 184","Chevrolet","Captiva","C140","2.2 VCDi 184"),("Captiva","CG","2.0 VCDi 150","Chevrolet","Captiva","C100","2.0 VCDi 150"),
("Malibu","EM","2.4 167","Chevrolet","Malibu","V300","2.4 167"),("Malibu","EM","2.0 VCDi 160","Chevrolet","Malibu","V300","2.0 VCDi 160"),
("Trax","TJ","1.4 Turbo 140","Chevrolet","Trax","Gamma II","1.4 Turbo 140"),
("Equinox","EQ","1.5 Turbo 173","Chevrolet","Equinox","D2XX","1.5 Turbo 172"),("Equinox","EQ","2.0 Turbo 256","Chevrolet","Equinox","D2XX","2.0 Turbo 256")]
for mo,ge,v,b,m2,g2,v2 in H:
    o=un(b,m2,g2,v2) if (m2,g2)!=("Insignia","Insignia B") else un(b,m2,g2,v2,"1")
    C.append(("Holden",un("Holden",mo,ge,v),b,o))
def _k(b,o):  # cle de source de la jumelle
    c=lambda t:" ".join(str(t or "").lower().split())
    for z in _PO[b]:
        if (c(z[0]),c(z[3]))==(c(o["modele"]),c(o["variante"])) and c(z[1]) in("",c(o["generation"])) and c(z[2]) in("",c(o["phase"])) and z[4]==P(b,o): return z[5]
    raise AssertionError((b,K(o)))
S=[];V={};_v={}
for b,x,b2,o in C:
    assert not P(b,x),K(x)
    k0=_k(b2,o); k="%s_%s_l549"%(b.lower(),k0)
    if k not in _v:
        _v[k]=1; t,u=_SO[k0]; S.append((k,"Poids copie de la jumelle "+b2+" (meme voiture vendue sous un autre nom ; copie acceptee par l utilisateur le 01/01/2027) ; source d origine : "+t,u))
    V.setdefault(b,[]).append(K(x)+(P(b2,o),k))
print({b:len(l) for b,l in V.items()})
