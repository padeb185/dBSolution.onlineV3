# total ; puis avec arguments : <annee min> "Marque"... liste les variantes sans poids
import sys; sys.path.insert(0,'.'); sys.dont_write_bytecode=True
from voiture.voiture_modele.data.modeles import MODELES
from voiture.voiture_modele.data.poids import poids_variante
print(sum(1 for m,L in MODELES.items() for d in L if poids_variante(m,d)),sum(map(len,MODELES.values())))
if len(sys.argv)>1:
    d0=next(iter(MODELES.values()))[0]; print(sorted(d0))
    for m in sys.argv[2:]:
        for d in MODELES[m]:
            if not poids_variante(m,d):
                fin=d.get('annee_fin') 
                if fin and int(fin)<int(sys.argv[1]): continue
                print(m,'|',d.get('modele'),d.get('generation'),d.get('phase'),d.get('annee_debut'),fin,':',d.get('variante'))
