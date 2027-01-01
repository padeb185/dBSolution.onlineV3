LOT="Lot 512 (1er janv. 2027) : Opel OPC et GSe, Opel de rallye, Formula Ford Duratec, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Opel OPC', 'Vectra OPC', 'Vectra C OPC', '1', '2.8 V6 Turbo 280', None, 1505, 'automobile-sportive.com : 1505 kg, donnee constructeur, 5,37 kg/ch pour 280 ch ; auto-data.net : 1510 kg pour une Vectra de memes dimensions que l OPC 5 portes, version non nommee dans l extrait ; break 1590 kg (caroom.fr)', 'https://www.automobile-sportive.com/guide/opel/vectra_opc.php'),
('Opel OPC', 'Insignia OPC', 'Insignia A OPC', '1', '2.8 V6 Turbo 325', None, 1735, 'berline 4 portes : caroom.fr 1735 kg, auto-data.net 1810 kg, ecart de 75 kg exactement, donc 1735 DIN ; zeperfs.com donne 1750 DIN et 1825 UE', 'https://www.caroom.fr/fiche-technique/opel/insignia-opc/poids'),
('Opel OPC', 'Insignia GSi', 'Insignia B GSi', '1', '2.0 Turbo 260', None, 1641, 'break Sports Tourer : auto-data.net 1641 kg, km77 1716 kg, ecart de 75 kg exactement, donc 1641 DIN ; berline Grand Sport 1608 kg chez auto-data.net seul', 'https://www.km77.com/coches/opel/insignia/2017/sports-tourer/gsi/insignia-gsi-sports-tourer-20-turbo-191-kw-260-cv-4x4-at82/datos'),
('Opel OPC', 'Zafira OPC', 'Zafira A OPC', '1', '2.0 Turbo 200', None, 1465, 'zeperfs.com : 1465 kg DIN ; autoplenum.de : 1540 kg, ecart de 75 kg exactement', 'https://zeperfs.com/en/fiche1089-opel-zafira-opc.htm'),
('Opel OPC', 'Grandland GSe', 'Grandland X GSe', '1', 'Hybrid4 300', None, 1867, 'CONSTRUCTEUR: ADAC Autokatalog (Herstellerangabe), Grandland GSe Automatik 11/23 - 09/24, 300 PS : Leergewicht (EU) 1867 kg ; ATTENTION base differente des OPC : poids EU', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/grandland/1generation-facelift/330813'),
('Opel OPC', 'Mokka GSE', 'Mokka B GSE', '1', 'Electric 281', None, 1672, 'CONSTRUCTEUR: ADAC Autokatalog (Herstellerangabe), Mokka GSE des 10/25, 281 PS : Leergewicht (EU) 1672 kg ; ev-database.org : 1672 kg EG ; ATTENTION base differente des OPC : poids EU', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/mokka/b-facelift/341462/'),
('Opel OPC', 'Corsa GSE', 'Corsa F GSE', '1', 'Electric 281', None, 1554, 'electrive.com : 1554 kg a vide ; ev-database.org : 1629 kg EG, ecart de 75 kg exactement', 'https://ev-database.org/de/pkw/3722/Opel-Corsa-Electric-GSE'),
('Opel', 'Corsa Rally4', 'Corsa F', 'R', '1.2 Turbo 212', None, 1080, 'CONSTRUCTEUR: Opel Motorsport, Corsa Rally4 : 1080 kg minimum, 1250 kg avec equipage', 'https://shop.opel-motorsport.com/en/documentations/files/30-Opel-Corsa-Rally4'),
('Opel', 'Corsa e-Rally', 'Corsa F', 'E', 'Électrique 136', None, 1475, 'CONSTRUCTEUR: Opel Motorsport, Corsa-e Rally 136 ch : environ 1475 kg a vide (1480 sur une autre page Opel Motorsport)', 'https://shop.opel-motorsport.com/en/blog/documentation-opel/18-opel-corsa-e-rally'),
('Opel', 'Adam R2', 'Adam', '1', '1.6 16V 185', None, 1030, 'more-cars.net : 1030 kg ; minimum de la classe R2B 1030 kg selon Wikipedia (Group Rally4) ; equipage non mentionne', 'https://more-cars.net/opel-adam-r2__104941'),
('Ford', 'Formula Ford', 'Duratec 1.6', '1', '1.6 Duratec 155', None, 530, 'Minimum reglementaire : 530 kg (reglement sud-africain 2024, annonce comme fonde sur le reglement britannique 2009) ; ATTENTION base differente des Kent et Zetec : pilote compris', 'https://www.motorsport.co.za/wp-content/uploads/2024/01/2024-MSA-National-Formula-1600-Duratec-Technical-Regulations-163148.pdf'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l512"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
