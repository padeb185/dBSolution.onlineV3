"""
Cotes constructeur (alésage × course, mm) des moteurs anciens ajoutés au référentiel en décembre 2026
(lots Fiat, Lancia, Ferrari, Pegaso, Mercedes-Benz, Ford, Opel, BMC, Rootes, britanniques, Chrysler, GM, Japon, pays de l'Est).

Valeurs des fiches techniques usuelles (monographies et articles des familles de moteurs), contrôlées par le calcul
de la cylindrée (π/4 × alésage² × course × cylindres). Elles servent à deux choses :
  - REGLES_ANCIENS, ajoutées aux règles de cotes.py (alésage et course posés par create_moteur) ;
  - cylindree_exacte(motoriste, famille), qui remplace la cylindrée arrondie de la famille par la cylindrée
    calculée (au cm³ près) dans les moteurs produits par les fichiers detail/.
Les moteurs dont les cotes ne sont pas connues avec certitude ne figurent pas ici (rien n'est inventé).
"""
import math
import re

# (motoriste, famille, carburant, cylindres, alésage, course, libellé)
D = [
 # Fiat / Sofim / Lancia / Ferrari
 ("Fiat","FIAT-ZERO-L4-1.8","ESS",4,70,120,"Fiat Zero 1.8"),("Fiat","FIAT-520-I6-2.2","ESS",6,68,103,"Fiat 520"),
 ("Fiat","FIAT-514-L4-1.4","ESS",4,67,102,"Fiat 514"),("Fiat","FIAT-522-I6-2.5","ESS",6,72,103,"Fiat 522"),
 ("Fiat","FIAT-518-L4-1.8","ESS",4,78,92,"Fiat 518 1.8"),("Fiat","FIAT-518-L4-2.0","ESS",4,82,92,"Fiat 518 2.0"),
 ("Fiat","FIAT-108B-I6-1.5","ESS",6,65,75,"Fiat 1500 (108B)"),("Fiat","FIAT-TOPO-L4-0.57","ESS",4,52,67,"Fiat 500 A 569"),
 ("Fiat","FIAT-100B-L4-0.57","ESS",4,52,67,"Fiat 500 B / C 569"),("Fiat","FIAT-103-L4-1.1","ESS",4,68,75,"Fiat 103 1089"),
 ("Fiat","FIAT-103-L4-1.2","ESS",4,72,75,"Fiat 103 1221"),("Fiat","FIAT-1400-L4-1.4","ESS",4,82,66,"Fiat 1400"),
 ("Fiat","FIAT-1400D-L4-1.9","DSL",4,82,90,"Fiat 1400 Diesel 1901"),("Fiat","FIAT-1900-L4-1.9","ESS",4,82,90,"Fiat 1900"),
 ("Fiat","FIAT-8V-V8-2.0","ESS",8,72,61.3,"Fiat 8V"),("Fiat","FIAT-100-L4-0.6","ESS",4,60,56,"Fiat 600 633"),
 ("Fiat","FIAT-100D-L4-0.77","ESS",4,62,63.5,"Fiat 600 D 767"),("Fiat","FIAT-100G-L4-0.85","ESS",4,65,63.5,"Fiat 850 843"),
 ("Fiat","FIAT-112-I6-1.8","ESS",6,72,73.5,"Fiat 1800"),("Fiat","FIAT-112-I6-2.1","ESS",6,77,73.5,"Fiat 2100"),
 ("Fiat","FIAT-112-I6-2.3","ESS",6,78,79.5,"Fiat 2300"),("Fiat","FIAT-116-L4-1.3","ESS",4,72,79.5,"Fiat 1300"),
 ("Fiat","FIAT-116-L4-1.5","ESS",4,77,79.5,"Fiat 1500 (116)"),("Fiat","FIAT-124-L4-1.2","ESS",4,73,71.5,"Fiat 124 1197"),
 ("Fiat","FIAT-124A-L4-1.4","ESS",4,80,71.5,"Fiat 124 1438"),("Fiat","FTC-1.8","ESS",4,84,79.2,"Fiat double arbre 1756"),
 ("Fiat","FIAT-DINO-V6-2.0","ESS",6,86,57,"Dino 2.0"),("Fiat","FIAT-DINO-V6-2.4","ESS",6,92.5,60,"Dino 2.4"),
 ("Fiat","FIAT-130-V6-2.8","ESS",6,96,66,"Fiat 130 2.8"),("Fiat","FIAT-130-V6-3.2","ESS",6,102,66,"Fiat 130 3.2"),
 ("Fiat","FIAT-D-2.5","DSL",4,93,90,"Fiat 2.5 Diesel 2445"),("Fiat","FIAT-D-1.3","DSL",4,76.1,71.5,"Fiat 127 Diesel 1301"),
 ("Fiat","D-1.9","DSL",4,82.6,90,"Fiat 1.9 Diesel 1929"),("Fiat","F128-1.5","ESS",4,86.4,63.9,"Fiat 128 1498"),
 ("Fiat","F100-0.98","ESS",4,65,74,"Fiat 100 982 (A112 Abarth)"),("Sofim","SOFIM-2.5D","DSL",4,93,90,"Sofim 8144 2.5 D"),
 ("Lancia","LANCIA-L4-2.5","ESS",4,90,100,"Lancia Alpha"),("Lancia","LANCIA-L4-3.5","ESS",4,100,110,"Lancia Gamma 20 HP"),
 ("Lancia","LANCIA-L4-4.9","ESS",4,110,130,"Lancia Theta / Kappa"),("Lancia","LANCIA-V8-4.6","ESS",8,75,130,"Lancia Trikappa"),
 ("Lancia","LANCIA-V4-1.9","ESS",4,82.55,90,"Lancia Artena"),("Lancia","LANCIA-V8-2.6","ESS",8,69.85,85,"Lancia Astura 2.6"),
 ("Lancia","LANCIA-V8-3.0","ESS",8,74.61,85,"Lancia Astura 3.0"),("Ferrari","FERRARI-V8-2.0","ESS",8,66.8,71,"Ferrari 208"),
 ("Pegaso","PEGASO-V8-2.5","ESS",8,75,70,"Pegaso Z-102 2.5"),("Pegaso","PEGASO-V8-2.8","ESS",8,80,70,"Pegaso Z-102 2.8"),
 ("Pegaso","PEGASO-V8-3.2","ESS",8,85,70,"Pegaso Z-102 3.2"),
 # Mercedes-Benz
 ("Mercedes-Benz","MB-M02-L6-2.0","ESS",6,65,100,"M02 Stuttgart 200"),("Mercedes-Benz","MB-M11-L6-2.6","ESS",6,74,100,"M11 Stuttgart 260"),
 ("Mercedes-Benz","MB-M10-L6-3.7","ESS",6,82.5,115,"M10 Mannheim"),("Mercedes-Benz","MB-M15-L6-1.7","ESS",6,65,85,"M15 170"),
 ("Mercedes-Benz","MB-M21-L6-2.0","ESS",6,70,85,"M21 200"),("Mercedes-Benz","MB-M23-L4-1.3","ESS",4,70,85,"M23 130 H"),
 ("Mercedes-Benz","MB-M30-L4-1.5","ESS",4,75,85,"M30 150 H"),("Mercedes-Benz","MB-M136-L4-1.7","ESS",4,73.5,100,"M136 170 H / V"),
 ("Mercedes-Benz","MB-M18-L6-2.9","ESS",6,78,102,"M18 290"),("Mercedes-Benz","MB-M22-L8-3.8","ESS",8,78,100,"M22 380"),
 ("Mercedes-Benz","MB-M22-L8-3.8C","ESS",8,78,100,"M22 380 compresseur"),("Mercedes-Benz","MB-M24-L8-5.0C","ESS",8,86,108,"M24 500 K"),
 ("Mercedes-Benz","MB-M143-L6-2.2","ESS",6,72.5,90,"M143 230"),("Mercedes-Benz","MB-OM138-L4-2.6D","DSL",4,90,100,"OM138 260 D"),
 ("Mercedes-Benz","MB-M142-L6-3.2","ESS",6,82.5,100,"M142 320 3.2"),("Mercedes-Benz","MB-M142-L6-3.4","ESS",6,85,100,"M142 320 3.4"),
 # Ford (Cologne, Grande-Bretagne, États-Unis)
 ("Ford","FORD-TAUNUS-1.2","ESS",4,63.5,92.5,"Ford 1172 soupapes latérales"),("Ford","FORD-TAUNUS-1.5","ESS",4,84,67.5,"Taunus 15M 1.5"),
 ("Ford","FORD-TAUNUS-1.7","ESS",4,84,76.5,"Taunus 17M 1.7"),("Ford","FORD-V4-1.2","ESS",4,80,58.86,"V4 Cologne 1.2"),
 ("Ford","FORD-V4-1.3","ESS",4,84,58.86,"V4 Cologne 1.3"),("Ford","FORD-V4-1.5","ESS",4,90,58.86,"V4 Cologne 1.5"),
 ("Ford","FORD-V4-1.7","ESS",4,90,66.8,"V4 Cologne 1.7"),("Ford","COLOGNE-2.0","ESS",6,84,60.14,"V6 Cologne 2.0"),
 ("Ford","COLOGNE-2.6","ESS",6,90,66.8,"V6 Cologne 2.6"),("Ford","FORD-260-4.3","ESS",8,96.52,72.9,"Windsor 260"),
 ("Ford","FORD-289-4.7","ESS",8,101.6,72.9,"Windsor 289"),("Ford","FORD-428-7.0","ESS",8,104.9,101.1,"FE 428"),
 ("Ford","FORD-FE-427-7.0","ESS",8,107.7,96.0,"FE 427"),("Ford","FORD-V8-3.6","ESS",8,77.8,95.25,"Flathead V8 221"),
 ("Ford","FORD-I6-3.5","ESS",6,90.4,91.4,"Six 215"),
 # Opel
 ("Opel","OPEL-SV-1.0","ESS",4,58,90,"Opel 4/12 PS 951"),("Opel","OPEL-SV-1.1","ESS",4,65,81,"Opel P4 1074"),
 ("Opel","OPEL-6-2.5","ESS",6,80,82,"Opel 2.5 six cylindres"),("Opel","OPEL-6-3.6","ESS",6,90,95,"Opel Admiral 3.6"),
 ("Opel","CIH6-2.6","ESS",6,85,76.5,"CIH 2.6 six cylindres"),
 # BMC, Austin, Morris, British Leyland, Perkins, MG
 ("Austin","AUSTIN-OHV-1.2","ESS",4,65.48,88.9,"Austin 1200 culbuté"),("Austin","AUSTIN-L4-2.7","ESS",4,87.3,111.1,"Austin 2.6 litres (A90 / Healey 100)"),
 ("Morris","MORRIS-L4-0.9","ESS",4,57,90,"Morris 918 soupapes latérales"),("Morris","MORRIS-SV-1.5","ESS",4,73.5,87,"Morris Oxford MO 1476"),
 ("BMC","BMC-A-0.8","ESS",4,58,76,"Série A 803"),("BMC","BMC-B-1.2","ESS",4,65.48,88.9,"Série B 1200"),
 ("BMC","BMC-B-1.5D","DSL",4,73.025,88.9,"Série B 1.5 Diesel"),("BMC","BMC-B-2.2D","DSL",4,82.55,101.6,"Série B 2.2 Diesel"),
 ("BMC","BMC-C-2.6","ESS",6,79.4,88.9,"Série C 2.6"),("BMC","BMC-C-2.9","ESS",6,83.36,88.9,"Série C 2.9"),
 ("BMC","BMC-E-1.5","ESS",4,76.2,81.28,"Série E 1.5"),("BMC","BMC-E-1.75","ESS",4,76.2,95.75,"Série E 1750"),
 ("BMC","BMC-E6-2.2","ESS",6,76.2,81.28,"Série E6 2.2"),("BMC","AUSTIN-D-4.0","ESS",6,87.3,111.1,"Austin série D 4 litres"),
 ("British Leyland","BL-O-1.7","ESS",4,84.45,75.8,"Série O 1700"),("British Leyland","BL-O-2.0","ESS",4,84.45,89.0,"Série O 2000"),
 ("British Leyland","BL-S-1.6","ESS",4,76.2,87.6,"Série S 1.6"),("Perkins","PERKINS-PRIMA-2.0D","DSL",4,84.5,88.9,"Perkins Prima 2.0"),
 ("Perkins","PERKINS-PRIMA-2.0TD","DSL",4,84.5,88.9,"Perkins Prima 2.0 turbo"),("MG","MG-XPAG-1.25","ESS",4,66.5,90,"XPAG 1250"),
 # Rootes, Chrysler UK, Humber
 ("Rootes","ROOTES-SV-1.2","ESS",4,63,95,"Minx 1185 soupapes latérales"),("Rootes","ROOTES-SV-1.3","ESS",4,65,95,"Minx 1265 soupapes latérales"),
 ("Rootes","ROOTES-OHV-1.4","ESS",4,76.2,76.2,"Rootes 1390"),("Rootes","ROOTES-OHV-1.5","ESS",4,79,76.2,"Rootes 1494"),
 ("Rootes","ROOTES-OHV-1.6","ESS",4,81.5,76.2,"Rootes 1592"),("Rootes","ROOTES-1.7","ESS",4,81.5,82.55,"Rootes 1725"),
 ("Rootes","IMP-0.9","ESS",4,68,60.375,"Imp 875"),("Rootes","ROOTES-AV-1.25","ESS",4,78.6,64.3,"Avenger 1248"),
 ("Rootes","ROOTES-AV-1.5","ESS",4,86.1,64.3,"Avenger 1498"),("Chrysler UK","ROOTES-1.3","ESS",4,78.6,66.7,"Avenger 1295"),
 ("Chrysler UK","ROOTES-1.6","ESS",4,87.3,66.7,"Avenger 1598"),("Rootes","ROOTES-L4-2.3","ESS",4,81,110,"Rootes 2267"),
 ("Rootes","HUMBER-SV-1.9","ESS",4,75,110,"Humber Hawk 1944"),("Rootes","HUMBER-L6-2.7","ESS",6,82.55,82.55,"Humber 2.6 six cylindres"),
 ("Rootes","HUMBER-L6-3.0","ESS",6,87.3,82.55,"Humber 3.0 six cylindres"),
 # Autres britanniques
 ("Chrysler","B-5.9","ESS",8,104.6,85.9,"Mopar B 361"),("Chrysler","POLY-5.2","ESS",8,99.3,84.1,"Mopar Poly 318"),
 ("AC","AC-L6-2.0","ESS",6,65,100,"AC 2 litres"),("Bristol","BRISTOL-L6-2.0","ESS",6,66,96,"Bristol 2 litres"),
 ("Bristol","BRISTOL-L6-2.2","ESS",6,68.69,99.64,"Bristol 2.2"),("Reliant","RELIANT-SV-0.75","ESS",4,56,76,"Reliant 747 soupapes latérales"),
 ("Reliant","RELIANT-0.6","ESS",4,55.88,60.96,"Reliant 598"),("Reliant","RELIANT-0.75","ESS",4,62.5,60.96,"Reliant 748"),
 ("Reliant","RELIANT-0.85","ESS",4,62.5,69.1,"Reliant 848"),("Standard","STANDARD-0.8","ESS",4,58,76,"Standard 803"),
 ("Standard","STANDARD-0.95","ESS",4,63,76,"Standard 948"),("Standard","STANDARD-1.7","ESS",4,76,92,"Standard 1670"),
 ("Standard","STANDARD-2.1","ESS",4,85,92,"Standard Vanguard 2088"),("Standard","STANDARD-L6-2.0","ESS",6,74.7,76,"Standard six cylindres 1998"),
 ("Wolseley","WOLSELEY-L6-2.2","ESS",6,73.5,87,"Wolseley 6/80"),("Jowett","JOWETT-B2-1.0","ESS",2,79.4,101.6,"Jowett bicylindre"),
 ("Jowett","JOWETT-B4-1.5","ESS",4,72.5,90,"Jowett Javelin"),("Armstrong Siddeley","AS-L6-2.0","ESS",6,65,100,"Armstrong Siddeley 16 HP"),
 ("Armstrong Siddeley","AS-L6-2.3","ESS",6,70,100,"Armstrong Siddeley 18 HP"),("Armstrong Siddeley","AS-L4-2.3","ESS",4,90,90,"Armstrong Siddeley 234"),
 ("Armstrong Siddeley","AS-L6-3.4","ESS",6,90,90,"Armstrong Siddeley Sapphire"),("Armstrong Siddeley","AS-L6-4.0","ESS",6,97,90,"Armstrong Siddeley Star Sapphire"),
 # Chrysler, Dodge, Cummins, GM
 ("Chrysler","CHR-B70-3.3","ESS",6,76.2,120.65,"Chrysler Six B-70"),("Chrysler","CHR-I6-4.1","ESS",6,87.3,114.3,"Chrysler six 250"),
 ("Chrysler","CHR-L8-4.9","ESS",8,82.55,114.3,"Chrysler huit 299"),("Chrysler","FIREPOWER-5.8","ESS",8,100.1,92.2,"Hemi FirePower 354"),
 ("Chrysler","DODGE-HEMI-3.9","ESS",8,87.3,82.55,"Hemi Red Ram 241"),("Chrysler","DODGE-L4-3.5","ESS",4,98.4,114.3,"Dodge quatre 212"),
 ("Chrysler","FLATHEAD6-3.8","ESS",6,82.55,117.5,"Mopar six 230"),("Cummins","CUMMINS-6BT-5.9","DSL",6,102,120,"Cummins 6BT"),
 ("Chevrolet","CHV-DSL-6.2","DSL",8,101.1,96.5,"Detroit Diesel 6.2"),("Chevrolet","CHV-DSL-6.5TD","DSL",8,103,97,"Detroit Diesel 6.5 turbo"),
 ("Chevrolet","CHV-I6-4.8","ESS",6,98.4,104.8,"Chevrolet six 292"),("GMC","GMC-I6-3.7","ESS",6,90.5,96.8,"GMC six 228"),
 ("GMC","GMC-I6-4.4","ESS",6,96,101.6,"GMC six 270"),("GMC","GMC-V6-5.0","ESS",6,108,90.9,"GMC V6 305"),
 ("Pontiac","PONT-V8-5.2","ESS",8,100,82.55,"Pontiac V8 316"),
 # Japon
 ("Nissan","A10","ESS",4,73,59,"Nissan A10"),("Nissan","E13","ESS",4,76,70,"Nissan E13"),("Nissan","E15","ESS",4,76,82,"Nissan E15"),
 ("Nissan","E15ET","ESS",4,76,82,"Nissan E15ET"),("Nissan","E16","ESS",4,76,88,"Nissan E16"),("Nissan","CA16S","ESS",4,78,83.6,"Nissan CA16"),
 ("Nissan","CA16DE","ESS",4,78,83.6,"Nissan CA16DE"),("Nissan","CD17","DSL",4,80,83.6,"Nissan CD17"),("Nissan","L18","ESS",4,85,78,"Nissan L18"),
 ("Nissan","Z18","ESS",4,85,78,"Nissan Z18"),("Nissan","LD20","DSL",4,85,86,"Nissan LD20"),("Nissan","LD28","DSL",6,84.5,83,"Nissan LD28"),
 ("Honda","HONDA-EB-1.2","ESS",4,70,76,"Honda EB 1170"),("Honda","HONDA-ED-1.5","ESS",4,74,86.5,"Honda CVCC 1488"),
 ("Honda","HONDA-EJ-1.3","ESS",4,72,82,"Honda EJ 1335"),("Honda","HONDA-EM-1.5","ESS",4,74,86.5,"Honda EM 1488"),
 ("Honda","HONDA-EV-1.3","ESS",4,74,78,"Honda EV 1342"),("Honda","HONDA-EW-1.5","ESS",4,74,86.5,"Honda EW 1488"),
 ("Honda","HONDA-ZC-1.6","ESS",4,75,90,"Honda ZC / D16A 1590"),("Honda","HONDA-EF-1.6","ESS",4,77,86,"Honda EF 1602"),
 ("Honda","HONDA-ES-1.8","ESS",4,77,94,"Honda ES 1751"),("Honda","HONDA-ET-1.8","ESS",4,80,91,"Honda ET 1829"),
 ("Honda","HONDA-A20-2.0","ESS",4,82.7,91,"Honda A20 1955"),("Honda","HONDA-B20A-2.0","ESS",4,81,95,"Honda B20A 1958"),
 ("Honda","HONDA-ER-1.2","ESS",4,66,90,"Honda ER 1231"),("Honda","HONDA-N-0.35","ESS",2,62.5,57.8,"Honda N360"),
 ("Honda","HONDA-N-0.6","ESS",2,74,69.6,"Honda N600"),
 ("Toyota","TOY-K-1.1","ESS",4,75,61,"Toyota K"),("Toyota","TOY-3K-1.2","ESS",4,75,66,"Toyota 3K"),("Toyota","TOY-4K-1.3","ESS",4,75,73,"Toyota 4K"),
 ("Toyota","TOY-T-1.4","ESS",4,80,70,"Toyota T"),("Toyota","TOY-2T-1.6","ESS",4,85,70,"Toyota 2T"),("Toyota","TOY-2TG-1.6","ESS",4,85,70,"Toyota 2T-G"),
 ("Toyota","TOY-18R-2.0","ESS",4,88.5,80,"Toyota 18R"),("Toyota","TOY-18RG-2.0","ESS",4,88.5,80,"Toyota 18R-G"),("Toyota","TOY-12R-1.6","ESS",4,86,68.3,"Toyota 12R"),
 ("Toyota","TOY-2A-1.3","ESS",4,76,71.4,"Toyota 2A"),("Toyota","TOY-4AC-1.6","ESS",4,81,77,"Toyota 4A-C"),("Toyota","TOY-1S-1.8","ESS",4,80.5,90,"Toyota 1S"),
 ("Toyota","TOY-2S-2.0","ESS",4,84,90,"Toyota 2S"),("Toyota","TOY-2E-1.3","ESS",4,73,77.4,"Toyota 2E"),("Toyota","TOY-1C-1.8D","DSL",4,83,85,"Toyota 1C"),
 ("Toyota","TOY-L-2.2D","DSL",4,90,86,"Toyota L"),("Toyota","TOY-2VZ-2.5","ESS",6,78,87.5,"Toyota 2VZ"),
 ("Mitsubishi","4G33-1.4","ESS",4,73,86,"Mitsubishi 4G33"),("Mitsubishi","4G11-1.2","ESS",4,69.5,82,"Mitsubishi 4G11"),
 ("Mitsubishi","4G12-1.4","ESS",4,74,82,"Mitsubishi 4G12"),("Mitsubishi","4G52-2.0","ESS",4,84,90,"Mitsubishi 4G52"),
 ("Mitsubishi","4G54-2.6","ESS",4,91.1,98,"Mitsubishi 4G54"),("Mitsubishi","4G62-1.8","ESS",4,80.6,88,"Mitsubishi 4G62"),
 ("Mitsubishi","4G62T-1.8","ESS",4,80.6,88,"Mitsubishi 4G62 turbo"),("Mitsubishi","4D65T-1.8","DSL",4,80.6,88,"Mitsubishi 4D65 turbo"),
 ("Daihatsu","CL-1.0TD","DSL",3,76,73,"Daihatsu CL"),("Daihatsu","ED-0.85","ESS",3,66.6,81,"Daihatsu ED 847"),
 # Pays de l'Est
 ("ZAZ","ZAZ-V4-0.75","ESS",4,66,54.5,"MeMZ-965"),("ZAZ","ZAZ-V4-0.9","ESS",4,72,54.5,"MeMZ-966"),("ZAZ","ZAZ-V4-1.2","ESS",4,76,66,"MeMZ-968"),
 ("ZAZ","MEMZ-245-1.1","ESS",4,72,67,"MeMZ-245"),("FSO","FSO-1.5","ESS",4,77,79.5,"FSO 1500"),("FSO","FSO-1.6","ESS",4,77,85.8,"FSO 1600"),
 ("FSO","FSO-S21-2.1","ESS",4,82,100,"FSO S-21"),("GAZ","GAZ-M20-2.1","ESS",4,82,100,"GAZ M20"),
 # Lots précédents : Cadillac, Chevrolet, Buick, Pontiac, Oldsmobile (pouces convertis en mm)
 ("Cadillac","CAD-V8-5.1","ESS",8,79.4,130.2,"Cadillac V8 314"),("Cadillac","CAD-V8-5.3","ESS",8,85.7,114.3,"Cadillac V8 322"),
 ("Cadillac","CAD-V8-5.6","ESS",8,84.1,125.4,"Cadillac V8 341"),("Cadillac","CAD-V8-5.8","ESS",8,85.7,125.4,"Cadillac V8 353"),
 ("Cadillac","CAD-V8-5.7","ESS",8,88.9,114.3,"Cadillac V8 346"),("Cadillac","CAD-V8-5.4","ESS",8,96.8,92.1,"Cadillac V8 331"),
 ("Cadillac","CAD-V8-6.0","ESS",8,101.6,92.1,"Cadillac V8 365"),("Cadillac","CAD-V8-6.4","ESS",8,101.6,98.4,"Cadillac V8 390"),
 ("Cadillac","CAD-V8-7.0","ESS",8,104.9,101.6,"Cadillac V8 429"),("Cadillac","CAD-V8-7.7","ESS",8,109.2,103.1,"Cadillac V8 472"),
 ("Cadillac","CAD-V8-8.2","ESS",8,109.2,109.3,"Cadillac V8 500"),("Cadillac","CAD-V8-7.0-425","ESS",8,103.7,103.1,"Cadillac V8 425"),
 ("Cadillac","CAD-V8-6.0-368","ESS",8,96.5,103.1,"Cadillac V8 368 (V8-6-4)"),("Cadillac","CAD-V12-6.0","ESS",12,79.4,101.6,"Cadillac V12 368"),
 ("Cadillac","CAD-V16-7.4","ESS",16,76.2,101.6,"Cadillac V16 452"),("Cadillac","CAD-V16-7.1","ESS",16,82.55,82.55,"Cadillac V16 431"),
 ("Chevrolet","GM-I4-1.8","ESS",4,84,81,"GM 1.8 culbuté"),("Chevrolet","CHV-I4-2.5","ESS",4,101.6,76.2,"Iron Duke 151"),
 ("Chevrolet","CHV-I6-3.2","ESS",6,84.1,95.25,"Chevrolet six 194 (1929)"),("Chevrolet","CHV-I6-3.2-194","ESS",6,90.5,82.6,"Chevrolet six 194 (1962)"),
 ("Chevrolet","CHV-I6-3.4","ESS",6,84.1,101.6,"Chevrolet six 207"),("Chevrolet","CHV-I6-3.5","ESS",6,88.9,95.25,"Chevrolet six 216"),
 ("Chevrolet","CHV-L4-2.8","ESS",4,93.7,101.6,"Chevrolet 490 171"),("Chevrolet","CHV-L4-3.7","ESS",4,93.7,133.4,"Chevrolet FB 224"),
 ("Chevrolet","CHV-SBC-4.4","ESS",8,88.9,88.4,"Small Block 267"),("Chevrolet","CHV-SBC-5.0-302","ESS",8,101.6,76.2,"Small Block 302 (Z28)"),
 ("Chevrolet","CHV-V6-3.3","ESS",6,88.9,88.4,"Chevrolet V6 200"),("Chevrolet","CHV-V6-3.8","ESS",6,94.9,88.4,"Chevrolet V6 229"),
 ("Chevrolet","CHV-W-5.7","ESS",8,104.8,82.6,"W 348"),("Chevrolet","CHV-W-6.7","ESS",8,109.5,88.9,"W 409"),
 ("Chevrolet","CHV-I4-1.6","ESS",4,82,75.7,"Chevette 1.6"),
 ("Buick","BUICK-L8-3.6","ESS",8,73,108,"Buick huit 220"),("Buick","BUICK-L8-4.1","ESS",8,78.6,104.8,"Buick huit 248"),
 ("Buick","BUICK-L8-4.3","ESS",8,81,104.8,"Buick huit 263"),("Buick","BUICK-L8-5.2","ESS",8,87.3,109.5,"Buick huit 320"),
 ("Buick","BUICK-L8-5.6","ESS",8,84.1,127,"Buick huit 344"),("Buick","BUICK-V6-3.0","ESS",6,96.5,66.8,"Buick V6 3.0"),
 ("Buick","BUICK-V6-3.2","ESS",6,92.1,81.3,"Buick Fireball V6 198"),("Buick","BUICK-V8-3.5","ESS",8,88.9,71.1,"Buick V8 215"),
 ("Buick","BUICK-V8-4.3","ESS",8,92.1,81.3,"Nailhead 264"),("Buick","BUICK-V8-4.9","ESS",8,95.25,86.4,"Buick V8 300"),
 ("Buick","BUICK-V8-5.3","ESS",8,101.6,81.3,"Nailhead 322"),("Buick","BUICK-V8-5.6","ESS",8,95.25,97.8,"Buick V8 340"),
 ("Buick","BUICK-V8-5.7","ESS",8,96.5,97.8,"Buick V8 350"),("Buick","BUICK-V8-5.9","ESS",8,104.8,86.4,"Nailhead 364"),
 ("Buick","BUICK-V8-6.6","ESS",8,106.4,92.5,"Nailhead 401"),("Buick","BUICK-V8-6.6-400","ESS",8,102.6,99.1,"Buick V8 400"),
 ("Buick","BUICK-V8-7.0","ESS",8,109.5,92.5,"Nailhead 425"),("Buick","BUICK-V8-7.0-430","ESS",8,106.4,99.1,"Buick V8 430"),
 ("Buick","BUICK-V8-7.5","ESS",8,109.5,99.1,"Buick V8 455"),
 ("Pontiac","PONT-L6-3.1","ESS",6,82.55,95.25,"Pontiac six 186"),("Pontiac","PONT-L6-3.3","ESS",6,84.1,98.4,"Pontiac six 200"),
 ("Pontiac","PONT-I6-3.9","ESS",6,90.5,101.6,"Pontiac six 239"),("Pontiac","PONT-I8-3.7","ESS",8,81,88.9,"Pontiac huit 223"),
 ("Pontiac","PONT-I8-4.1","ESS",8,82.55,95.25,"Pontiac huit 249"),("Pontiac","PONT-I4-3.2","ESS",4,103.1,95.25,"Trophy 4 195"),
 ("Pontiac","PONT-OHC-3.8","ESS",6,98.4,82.55,"Pontiac OHC 230"),("Pontiac","PONT-OHC-4.1","ESS",6,98.4,89.7,"Pontiac OHC 250"),
 ("Oldsmobile","OLDS-L6-3.9","ESS",6,88.9,104.8,"Oldsmobile six 238"),("Oldsmobile","OLDS-L8-4.2","ESS",8,82.55,98.4,"Oldsmobile huit 257"),
 # Lots précédents : Peugeot, Indenor, Renault, Simca
 ("Peugeot","PEU-XC-1.6","ESS",4,84,73,"Peugeot XC 1618"),("Peugeot","PEU-XC-1.6-INJ","ESS",4,84,73,"Peugeot XC 1618 injection"),
 ("Peugeot","PEU-XM-1.8","ESS",4,84,81,"Peugeot XM 1796"),("Peugeot","PEU-403-1.5","ESS",4,80,73,"Peugeot TCV 1468"),
 ("Peugeot","PEU-403-1.3","ESS",4,75,73,"Peugeot TCV7 1290"),("Peugeot","PEU-402-2.0","ESS",4,83,92,"Peugeot 402 1991"),
 ("Peugeot","PEU-302-1.8","ESS",4,78,92,"Peugeot 302 1758"),("Peugeot","PEU-401-1.7","ESS",4,78,90,"Peugeot 401 1720"),
 ("Peugeot","PEU-301-1.5","ESS",4,72,90,"Peugeot 301 1465"),("Peugeot","PEU-601-2.1","ESS",6,72,88,"Peugeot 601 2148"),
 ("Peugeot","PEU-153-3.0","ESS",4,85,130,"Peugeot 153 2951"),("Peugeot","PEU-172-0.72","ESS",4,55,76,"Peugeot 172 BS 720"),
 ("Peugeot","PEU-QUAD-0.67","ESS",4,50,85,"Peugeot Quadrilette 667"),("Peugeot","PEU-BEBE-0.86","ESS",4,55,90,"Bébé Peugeot 855"),
 ("Peugeot","INDENOR-1.8D","DSL",4,85,80,"Indenor 1816"),("Peugeot","INDENOR-XD88-1.9D","DSL",4,88,80,"Indenor XD88"),
 ("Peugeot","INDENOR-XD90-2.1D","DSL",4,90,83,"Indenor XD90"),("Peugeot","INDENOR-XD2-2.3D","DSL",4,94,83,"Indenor XD2"),
 ("Peugeot","INDENOR-XD2S-2.3TD","DSL",4,94,83,"Indenor XD2S turbo"),
 ("Renault","RENAULT-NN-0.95","ESS",4,58,90,"Renault NN 951"),("Renault","RENAULT-85-2.4","ESS",4,85,105,"Renault type 85 2383"),
 ("Renault","RENAULT-668-2.0","ESS",4,85,88,"Frégate 1997"),("Renault","RENAULT-ETENDARD-2.1","ESS",4,88,88,"Frégate Étendard 2141"),
 ("Renault","RENAULT-L6-3.2","ESS",6,75,120,"Vivastella 3181"),("Renault","RENAULT-L6-4.1","ESS",6,85,120,"Viva Grand Sport 4085"),
 ("Fiat","FIAT-1.1-SIMCA","ESS",4,68,75,"Simca 8 1089"),
]

ANCIENS = D
REGLES_ANCIENS = [({m.casefold()}, r"^" + re.escape(f.upper()) + r"-\d+CH$", c, n, float(d), float(s), lib) for m, f, c, n, d, s, lib in D]
_CYL = {(m.casefold(), f): round(math.pi / 4 * d * d * s * n / 1000) / 1000 for m, f, c, n, d, s, lib in D}


def cylindree_exacte(motoriste, famille):
    """Cylindrée en litres (au cm³ près) calculée des cotes, ou None si la famille n'est pas documentée ici."""
    return _CYL.get(((motoriste or "").casefold(), famille))
