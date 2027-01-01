LOT="Lot 547 (1er janv. 2027) : marques diverses, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('SEAT', 'Leon WTCC', 'Leon II', 'C', '2.0 Turbo 280', None, 1140, 'Minimum reglementaire WTCC de la Leon TFSI avant juillet 2008 : 1140 kg (touringcartimes.com) ; ATTENTION base differente : pilote compris', 'https://www.touringcartimes.com/2008/07/10/minus-15-kilos-for-petrol-seat-cars/'),
('Lamborghini', 'Gallardo Super Trofeo / GT3', 'Gallardo', 'C', '5.2 V10 570', None, 1300, 'CONSTRUCTEUR: communique Lamborghini d octobre 2008 repris par autoblog.com, Super Trofeo 570 hp : 1300 kg ; valeur de la Super Trofeo, pas de la GT3', 'https://www.autoblog.com/2008/10/28/pics-aplenty-lamborghini-super-trofeo-in-action'),
('Subaru', 'WRX STI Nürburgring', 'VAB', 'C', '2.0 Turbo 340', None, 1225, 'CONSTRUCTEUR: sti.jp, WRX STI NBR Challenge 2016 (340 ps) : 1225 kg ; la voiture de 2011 y est a 1220 kg ; annees 2009 et 2010 non vues', 'https://www.sti.jp/en/motorsports/nbr/2016.html'),
('Mitsubishi', 'Racing Lancer', 'Dakar', 'R', '3.0 V6 D 280', None, 1900, 'CONSTRUCTEUR: communique Mitsubishi de juillet 2008 repris par autoblog.com, Racing Lancer MRX09 : 1900 kg ; puissance annoncee : plus de 190 kW (260 hp)', 'https://www.autoblog.com/2008/07/16/mitsubishi-mrx09-racing-lancer-to-tackle-dakar-in-09/'),
('Alfa Romeo', '156 Super 2000', '156 ETCC', '1', '2.0 285', None, 1140, 'gtplanet.net, 156 WTCC Super 2000 : 1140 kg, comme le minimum WTCC de la SEAT Leon ; 51gt3.com, 156 S2000 (275 hp) : 1150 kg ; ATTENTION base differente : minimum probablement pilote compris', 'https://www.gtplanet.net/forum/threads/alfa-romeo-156-s2000-wtcc-n-technology-15-james-thompson-2007.338463/latest'),
('9ff', 'GTurbo', '997 GT3', '1', 'GTurbo 1000', None, 1210, 'CONSTRUCTEUR: 9ff.com, GTurbo sur base 997 GT3 : 1210 kg ; poids unique pour la gamme, palier de puissance non precise dans l extrait lu', 'https://www.9ff.com/en/pages/9ff-gturbo'),
('Subaru STI', 'Impreza WRX STI', 'GDB', '1', '2.0 Turbo 265', None, 1470, 'auto-data.net, WRX STi 2.0 (265 Hp) : 1470 kg ; topgear.com, Impreza 2.0 WRX STi : minimum 1475 kg', 'https://www.auto-data.net/en/compare?carId1=16082'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l547"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
