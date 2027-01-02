import csv
from collections import Counter
R=[r for r in csv.DictReader(open('/tmp/epa/vehicles.csv',encoding='utf-8')) if int(r['year'])>=2013]
if __name__=='__main__':
    print(len(R),Counter(r['year'] for r in R)); print(list(R[0].keys())); print(Counter((r['atvType'],r['fuelType']) for r in R).most_common(30))
    print(sum(float(r['co2TailpipeGpm'])<=0 for r in R))
