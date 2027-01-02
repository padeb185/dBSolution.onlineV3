import sys; sys.path.insert(0,'.'); sys.path.insert(0,'Claude outputs/co2_adac'); sys.dont_write_bytecode=True
from couverture_co2 import per,MODELES,co2_variante
for b in ['Volkswagen','Renault','Ford','Citroën','Hyundai','Porsche','BMW','Toyota','Honda','Mercedes-Benz','Mazda','Audi','Nissan','Peugeot','SEAT','Kia','Genesis','SsangYong','Subaru','Bentley','Lamborghini','Opel OPC','Dacia','Volvo','Suzuki','Mitsubishi','Fiat','Abarth','Alfa Romeo','Land Rover','MINI','smart','Smart','Lexus','MG','Alpina','Maserati','McLaren','Lotus','Rover','Opel','Cupra','Mercedes-AMG']:
  for x in MODELES.get(b,[]):
    if not x.get('variante') or str(x.get('phase')) not in '123456789': continue
    p=per(x)
    if p and p not in('fin 1987-1995','fin 1996-1999') and co2_variante(b,x) is None: print(b,x['modele'],x.get('generation'),x['phase'],x['variante'],x.get('annee_debut'),x.get('annee_fin'),sep='|')
