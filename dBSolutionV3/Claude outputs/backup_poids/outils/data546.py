LOT="Lot 546 (1er janv. 2027) : marques diverses, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Lancia', 'Gamma', 'STLA M', '1', 'LX Hybrid 1.2 145', None, 1556, 'italpassion.fr, Gamma II 145 CV : 1556 kg, finition non precisee ; hdmotori.it, Gamma Hybrid LS : 1558 kg', 'https://www.italpassion.fr/it/auto/lancia-gamma-ii/'),
('Lancia', 'Ypsilon Rally4 HF', 'Ypsilon (2024)', 'R', '1.2 Turbo 212', None, 1050, 'hdmotori.it, avvenire.it et topgearitalia.com, Ypsilon Rally4 HF (212 CV) : 1050 kg annonces au lancement, sans doute d un meme communique ; ATTENTION base differente : les autres Rally4 sont au minimum reglementaire de 1080 kg', 'https://www.hdmotori.it/lancia/articoli/n597326/lancia-y-hf-rally-4-prezzo-ufficiale-campionato/'),
('Chery', 'Tiggo 7', 'Tiggo 7', '1', 'Super Hybrid 1.5 TGDI 279', None, 1870, 'CONSTRUCTEUR: ADAC, fiche Tiggo 7 1.5 PHEV DHT (279 PS, modele annonce pour 03/27, Herstellerangabe) : 1870 kg EU ; ATTENTION base differente de la 204 voisine (1795 kg)', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/chery/tiggo-7/1generation/353660/'),
('Chery', 'Tiggo 8', 'Tiggo 8', '1', 'Super Hybrid 1.5 TGDI 279', None, 1991, 'CONSTRUCTEUR: ADAC, fiche Tiggo 8 1.5 PHEV DHT (279 PS, modele annonce pour 03/27) : 1991 kg EU ; ATTENTION base differente de la 204 voisine (1916 kg)', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/chery/tiggo-8/1generation/353662/'),
('Li Auto', 'Li L8', 'L8', '1', 'EREV 52 kWh 449', None, 2530, 'autohome.com.cn, L8 2025 Max et Ultra : 2530 kg (Pro : 2490 kg) ; carnewschina.com, L8 2025 (330 kW) : 2530 kg ; capacite de batterie non affichee dans ces extraits', 'https://www.autohome.com.cn/ask/22383569.html'),
('Land Rover', 'Defender Dakar D7X-R', 'L663', 'R', '4.4 V8 Biturbo 550', None, 2485, 'Poids homologue : worldrallyraidchampionship.com, 2485 kg - Homologated ; pistonheads.com donne aussi 2485 kg ; puissance non publiee par cette fiche', 'https://www.worldrallyraidchampionship.com/es/corredor/3563ba92-a614-4eab-8a26-78ed2ad29a18'),
('Geely', 'Starray EM-i', 'Starray', '1', 'Super Hybrid 1.5 262', None, 1730, 'whatcar.com, EM-i 18.4kWh Pro (262 ps) : 1730 kg ; auto-data.net, 18.4 kWh (262 Hp) : 1730 a 1770 kg selon finition', 'https://www.whatcar.com/geely/starray/suv/15-em-i-184kwh-pro-suv-5dr-petrol-plug-in-hybrid-auto-euro-6-ss-262-ps/version'),
('Geely', 'Starray EM-i', 'Starray', '1', 'Super Hybrid Ultra 1.5 262', None, 1815, 'whatcar.com, EM-i 29.8kWh Ultra (262 ps) : 1815 kg ; parkers.co.uk, EM-i Ultra : 1815 kg', 'https://www.whatcar.com/geely/starray/suv/15-em-i-298kwh-ultra-suv-5dr-petrol-plug-in-hybrid-auto-euro-6-ss-262-ps/version'),
('Mazzanti', 'Evantra 771', 'Evantra', '2', '7.0 V8 771', None, 1300, 'ice.it, presentation de Mazzanti Automobili (771 ch) : 1300 kg ; Wikipedia, Evantra 771 : 1300 kg', 'https://www.ice.it/en/my-home/find-your-italian-partner/company-details/544490/MAZZANTI-AUTOMOBILI'),
('Mazzanti', 'Evantra Millecavalli R', 'Millecavalli', 'R', '7.4 V8 Biturbo 1121', None, 1380, 'auto-data.net, Millecavalli R (1121 Hp) : 1380 kg ; Wikipedia : 1380 kg, 80 kg de plus que la Millecavalli ; independance des deux sources non verifiee', 'https://www.auto-data.net/en/mazzanti-evantra-millecavalli-r-7.4-v8-1121hp-44968'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l546"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
