LOT="Lot 545 (1er janv. 2027) : marques diverses, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Maybach', 'Mercedes-Maybach Classe S', 'X222', '1', 'S 650 630', None, 2285, 'carsopedia.com, S 650 (630 hp) : 2285 kg ; encycarpedia.com, S 650 (630 ps) : 2360 kg, soit 75 kg d ecart ; meme base que la S 560 ; ATTENTION la S 600 voisine (2335 kg) est peut-etre sur une autre base', 'https://www.encycarpedia.com/mercedes/17-maybach-s-650-limusina'),
('Kia', 'Carnival / Sedona', 'KA4', '1', '2.2 CRDi 202', None, 2108, 'CONSTRUCTEUR: fiche Kia Philippines 2024, Carnival 2.2 Diesel AT (202 ps) : curb weight 2108 kg ; Kia Australie annonce 2082 kg (tare) et 2134 kg (maximum) pour la 148 kW', 'https://kia.com/content/dam/kwcms/ph/en/images/showroom/carnival-new/Carnival_Diesel_2024_Sept20.pdf'),
('Li Auto', 'Li L6', 'L6', '1', 'EREV 51 kWh 408', None, 2520, 'declaration au ministere chinois (MIIT) rapportee par autohome.com.cn : 2520 kg, 190 kg de plus que la version precedente (2330 kg) ; sina.cn donne aussi 2520 kg', 'https://chejiahao.autohome.com.cn/info/25459767'),
('Li Auto', 'Li ONE', 'ONE', '1', 'EREV 41 kWh 333', None, 2300, 'carnewschina.com, Li ONE 2021 (245 kW) : 2300 kg ; zhichepai.com, version 2021 (245 kW, 40,5 kWh) : 2300 kg ; la version 2019 (240 kW) y est a 2270 kg', 'https://data.carnewschina.com/database/ideal-vehicle/li-auto-one/2021'),
('Cadillac V-Series', 'ATS-V.R', 'ATS-V.R', '1', '3.6 V6 Biturbo 600', 2900, 1315, 'cadillacvnet.com : poids a sec 2900 lb / 1315 kg ; conceptcarz.com (600 BHP) et ultimatecarpage.com : meme valeur ; ATTENTION base differente : poids a sec', 'https://www.cadillacvnet.com/?p=7820'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l545"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
