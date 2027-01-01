"""Liste les fiches ADAC connues qui ont de bonnes chances de donner le CO2. Usage : python3 -B prometteuses.py [N] (apres couverture_co2.py)"""
import json,re,sys,os
N=int(sys.argv[1]) if len(sys.argv)>1 else 20
vus=set(re.findall(r'/(\d{5,6})\b',open(os.path.join(os.path.dirname(__file__),'NOTES_CO2.md'),encoding='utf-8').read()))
O=['Peugeot','Renault','Citroën','Volkswagen','Audi','BMW','Mercedes-Benz','Toyota','Opel','Ford','Fiat']
R=[]
for e in json.load(open('/tmp/co2_adac.json')):
    i=re.search(r'/(\d+)/?$',e[7]).group(1); fin=e[6] or 2026; n=int(i)
    if fin<1996 or i in vus: continue
    if any(t in e[7] for t in ('peugeot/205/','renault/clio/i-facelift/','fiat/punto/176/25','lancia/delta/836/')): continue
    if n>=980000 or 299000<=n<345000 or 205000<=n<250500 or 280900<=n<299000 or fin>=1998: R.append(e)
R.sort(key=lambda e:(e[5]<1997, re.search(r"/(25|26|27|94|95|96)\d{4}/?$",e[7]) is not None or (bool(re.search(r"/(28|29)\d{4}/?$",e[7])) and e[5]<1997), O.index(e[0]) if e[0] in O else 99))
print('prometteuses',len(R))
for e in R[:N]: print('|'.join(map(str,e[:7])),e[7].split('marken-modelle/')[1])
