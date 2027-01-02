"""Usage (depuis dBSolutionV3) : python3 -B ajout_co2.py NUM  < lignes  marque|modele|generation|phase|variante|co2|NEDC ou WLTP
L'adresse de la fiche est reprise de poids.py ; ajouter |chemin ADAC en 8e champ si elle differe."""
import sys,json,os
sys.path.insert(0,'.'); sys.dont_write_bytecode=True
from voiture.voiture_modele.data.modeles import MODELES
from voiture.voiture_modele.data import poids as P, co2 as C
F='voiture/voiture_modele/data/co2_adac.py'
L=dict()
if os.path.exists(F):
    ns={}; exec(compile(open(F,encoding='utf-8').read(),F,'exec'),ns); L=ns['CO2_ADAC']
idx={}
for m,l in P.POIDS.items():
    for r in l: idx[(P._cle(m),)+tuple(P._cle(t) for t in r[:4])]=P.SOURCES[r[5]][1]
B='https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/'
n=0
for ligne in sys.stdin.read().strip().split('\n'):
    c=ligne.split('|'); b,mo,g,p,v,co2,norme=c[:7]; co2=int(co2)
    assert norme in('NEDC','WLTP') and 0<=co2<=700,ligne
    d=[x for x in MODELES[b] if (x['modele'],x.get('generation') or '',str(x.get('phase')),x.get('variante'))==(mo,g,p,v)]
    assert len(d)==1,('variante introuvable',ligne)
    assert C.co2_variante(b,d[0]) is None,('deja rempli',ligne)
    u=(c[7] if c[7].startswith('https://') else B+c[7].strip('/')+'/') if len(c)>7 else idx[(P._cle(b),)+tuple(P._cle(t) for t in(mo,g,p,v))]
    assert any(h in u for h in('adac.de','press.bmwgroup.com','newsroom.bmwgroup.com','newsroom.porsche.com','mercedes-benz','ferrari.com','astonmartin','lamborghini.com','mclaren.com','cars.mclaren.press','mini','media.jaguar.com','presse.dacia.de','media.renaultgroup.com','www.volkswagen.co.uk','www.citroen.de','caterhamcars.com','brabus.com','ruf-automobile.de','dacia.ro','press.renault.co.uk','byd.com','seat-cupra-mediacenter.com','media.audi.com','www.mg.co.uk','media.toyota.co.uk','www.renault.fr','www.hyundai.com','lancia.it','porsche.com','morgan-motor.com','dacia.com','dacia.es','vauxhall.co.uk','subaru-presse.de','nissannews.com','newsroom.toyota.eu','bentleymotors.com','bugatti.com','peugeot.com','alfaromeo.com','skoda-storyboard.com','media.ford.com','alpinecars.com','rolls-roycemotorcars.com','genesisnewseurope.com','media.landrover.com','media.jaguarlandrover.com','media.daimler.com','audi-mediacenter.com','volkswagen-newsroom.com','press.renault.co.uk','media.renaultgroup.com','hyundai.news','kia.com','seat.com','media.renault','media.stellantis.com')) and u.startswith('https://'),ligne
    assert not any(tuple(r[:4])==(mo,g,p,v) for r in L.get(b,[])),('doublon',ligne)
    L.setdefault(b,[]).append((mo,g,p,v,co2,norme,u)); n+=1
T='''"""
Taux de CO2 (g/km) des variantes : valeurs du constructeur lues sur les fiches et PDF de l'ADAC ou, depuis le
lot 183, dans les documents de presse officiels des constructeurs (BMW PressClub, Porsche Newsroom...).
Fourchette publiée : valeur la plus basse (pneus et options de base), avec la boîte de série.

FICHIER GÉNÉRÉ par Claude outputs/co2_adac/ajout_co2.py. Ne remplit que les variantes sans autre source :
les valeurs saisies (co2.py) et celles de la VCA (co2_vca.py) priment.
NEDC (« NEFZ ») jusqu'en 2018 environ, WLTP ensuite. Rien avant 1996 environ : pas de valeur officielle.
Dernier champ : adresse de la fiche.
"""

CO2_ADAC = {
'''
for b in sorted(L):
    T+=f'    {json.dumps(b,ensure_ascii=False)}: [\n'+''.join('        ('+', '.join(json.dumps(y,ensure_ascii=False) for y in r)+'),\n' for r in L[b])+'    ],\n'
open(F,'w',encoding='utf-8').write(T+'}\n'); print('ok',n,'total ADAC',sum(map(len,L.values())))
