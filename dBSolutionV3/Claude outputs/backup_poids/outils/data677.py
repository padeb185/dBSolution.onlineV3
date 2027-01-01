LOT="Lot 677 (1er janv. 2027) : Ferrari Mondial 3.2, 400i, 365 GT4 BB, Triumph TR4, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ferrari', 'Mondial', 'Mondial', '1', '3.2 270', None, 1410, 'CONSTRUCTEUR: ferrari.com, fiche du modele (coupe) : 1410 kg dry ; ATTENTION base differente des autres marques : poids a sec, sans fluides ; ADAC donne aussi 1410', 'https://www.ferrari.com/en-EN/auto/3.2-mondial'),
('Ferrari', 'Mondial', 'F108', '1', '3.2 V8 270', None, 1410, 'CONSTRUCTEUR: ferrari.com, fiche du modele (coupe) : 1410 kg dry ; ATTENTION base differente des autres marques : poids a sec, sans fluides ; ADAC donne aussi 1410', 'https://www.ferrari.com/en-EN/auto/3.2-mondial'),
('Ferrari', '400', '400', '1', '400i 310', None, 1830, 'CONSTRUCTEUR: ferrari.com, fiche 400 GTi : 1830 kg dry ; ATTENTION base differente des autres marques : poids a sec, sans fluides ; meme chiffre pour la 400 Automatic i et a l ADAC', 'https://www.ferrari.com/en-EN/auto/400-gti'),
('Ferrari', '365 GT4 BB', 'BB', '1', 'BB 360', None, 1160, 'CONSTRUCTEUR: ferrari.com, fiche du modele, 360 hp au tableau technique : 1160 kg dry ; ATTENTION base differente des autres marques : poids a sec, sans fluides', 'https://www.ferrari.com/en-EN/auto/365-gt4-bb'),
('Triumph', 'TR4', 'TR4', '1', '2.1 105', None, 1016, 'ADAC Herstellerangabe, TR4A 104 PS 2138 cm3 1965-1967, boite manuelle, Leergewicht (EU) : 1016 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/triumph/tr/tr4/351468/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l677"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
