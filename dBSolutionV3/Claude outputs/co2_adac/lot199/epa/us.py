import sys; sys.path.insert(0,'.'); sys.path.insert(0,'Claude outputs/co2_adac')
from couverture_co2 import MODELES,co2_variante
US="Ford USA,Toyota USA,Chevrolet,Chevrolet Corvette,Acura,Dodge,Dodge SRT,GMC,Buick,Lincoln,Cadillac,Cadillac V-Series,Jeep,Ram,Chrysler,Shelby,Honda,Nissan,Volkswagen,Mazda,Hyundai,Kia,Genesis,Subaru,Infiniti,Lexus,Mitsubishi,Saleen,Hennessey,Rezvani,Lucid,Rivian,Karma,Fisker,Ford,SRT,Roush,Scion,Hummer,Panoz,SSC,Rossion,Callaway,Mercury,Pontiac,Saturn".split(',')
for b in US:
  for i,d in enumerate(MODELES.get(b,[])):
    if d.get('variante') and (d.get('annee_fin') or 2026)>=2013 and co2_variante(b,d) is None:
      print(b,d['modele'],d.get('generation'),d.get('phase'),d['variante'],d.get('annee_debut'),d.get('annee_fin'),sep='|')
