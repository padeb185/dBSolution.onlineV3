"""
Taux de CO2 relevés dans le registre public néerlandais des immatriculations (RDW, opendata.rdw.nl).
Source : jeux « Gekentekende voertuigen » (m9d7-ebf2) et « brandstof » (8ys7-d773), CO2 d'homologation par voiture ;
rapprochement par marque, modèle, cylindrée, puissance, carburant et années. Aucune plaque n'est conservée.

"Marque": [(modele, generation, phase, variante, co2 g/km, "WLTP" ou "NEDC", nombre de voitures à cette valeur), ...]
"""

CO2_RDW = {
    'Alpina': [
        ('B10', 'E39', '1', 'B10 V8 4.6 340', 320, 'NEDC', 5),
    ],
    'Audi': [
        ('A6', 'C8', '1', '40 TFSI 204', 163, 'WLTP', 6),
    ],
    'Audi S': [
        ('S3', '8Y', '1', 'S3 310', 186, 'WLTP', 202),
        ('SQ8', '4M', '1', 'SQ8 TDI 435', 239, 'WLTP', 46),
        ('S8', 'D2', '1', 'S8 4.2 V8 340', 360, 'NEDC', 22),
    ],
    'BMW': [
        ('Série 3', 'G20', '1', '316d 122', 118, 'WLTP', 5),
        ('Série 7', 'G11', '2', '740i 333', 197, 'WLTP', 3),
        ('X1', 'F48', '1', 'sDrive16d 116', 104, 'NEDC', 9),
        ('Z3', 'E36/7', '1', '1.8 115', 184, 'NEDC', 13),
        ('Z3', 'E36/7', '1', '1.9 140', 182, 'NEDC', 5),
        ('Z3', 'E36/7', '1', 'M Roadster 321', 268, 'NEDC', 124),
        ('Z3', 'E36/7', '2', 'M Roadster 325', 268, 'NEDC', 124),
    ],
    'BMW M': [
        ('M Roadster', 'E36/7', '1', 'M Roadster 321', 268, 'NEDC', 101),
        ('M Coupé', 'E36/8', '1', 'M Coupé 321', 268, 'NEDC', 101),
        ('M3', 'E36', '1', 'M3 3.2 321', 270, 'NEDC', 6),
    ],
    'Bentley': [
        ('Continental GT', '3S', '1', 'Continental Supersports W12 630', 388, 'NEDC', 11),
    ],
    'Chevrolet': [
        ('Aveo', 'T250', '1', '1.4 94', 160, 'NEDC', 144),
    ],
    'Chevrolet Corvette': [
        ('Corvette', 'C5', '1', '5.7 V8 350', 306, 'NEDC', 107),
        ('Corvette', 'C6', '1', '6.0 V8 405', 293, 'NEDC', 36),
    ],
    'Chrysler': [
        ('Stratus', 'JA', '1', '2.5 V6 165', 273, 'NEDC', 37),
    ],
    'Citroën': [
        ('Nemo', 'AA', '1', '1.3 HDi 80', 115, 'NEDC', 28),
        ('Berlingo', 'B9', '2', '1.6 BlueHDi 75', 112, 'NEDC', 129),
    ],
    'DS Automobiles': [
        ('DS3', 'A55', '2', 'Performance 1.6 THP 208', 125, 'NEDC', 25),
    ],
    'Daewoo': [
        ('Nubira', 'J100', '1', '1.6 16V 106', 206, 'NEDC', 3),
    ],
    'Dodge': [
        ('Journey', 'JC', '1', '2.7 V6 187', 246, 'NEDC', 30),
    ],
    'Ferrari': [
        ('456', 'F116', '1', '456 GT 442', 495, 'NEDC', 4),
        ('F355', 'F129', '1', 'Berlinetta 380', 470, 'NEDC', 42),
        ('F355', 'F129', '1', 'GTS 380', 470, 'NEDC', 42),
        ('F355', 'F129', '1', 'Spider 380', 470, 'NEDC', 42),
    ],
    'Fiat': [
        ('Doblò', 'K9', '1', '1.2 PureTech 110', 149, 'WLTP', 14),
    ],
    'Ford': [
        ('Escort', 'CE14', '2', '1.4 75', 203, 'NEDC', 8),
        ('Escort', 'CE14', '2', '1.8 16V 115', 190, 'NEDC', 5),
    ],
    'Genesis': [
        ('Genesis Coupe', 'BK', '1', '2.0 Turbo 213', 220, 'NEDC', 23),
        ('Genesis Coupe', 'BK', '1', '3.8 V6 303', 235, 'NEDC', 36),
    ],
    'Honda': [
        ('Accord', 'CE', '1', '2.0 131', 220, 'NEDC', 32),
        ('Accord', 'CG', '1', '1.6 116', 195, 'NEDC', 40),
        ('Prelude', 'BB5', '1', '2.2 Type-S 200', 234, 'NEDC', 5),
    ],
    'Honda S2000': [
        ('S2000', 'AP1', '1', '2.0 VTEC 240', 235, 'NEDC', 199),
    ],
    'Honda Type R': [
        ('Integra Type R', 'DC2', '1', '1.8 VTEC 190', 208, 'NEDC', 59),
        ('Civic Type R', 'EP3', '1', '2.0 i-VTEC 200', 212, 'NEDC', 212),
    ],
    'Hyundai': [
        ('Elantra', 'AD', '1', '1.6 128', 153, 'NEDC', 3),
        ('ix20', 'JC', '1', '1.4 CRDi 77', 110, 'NEDC', 3),
    ],
    'Jaguar R': [
        ('XJR', 'X308', '1', 'XJR 4.0 V8 SC 370', 305, 'NEDC', 49),
        ('XJR', 'X350', '1', 'XJR 4.2 V8 SC 400', 289, 'NEDC', 50),
        ('XKR', 'X100', '1', 'XKR 4.0 V8 SC 370', 299, 'NEDC', 24),
        ('XKR', 'X100', '2', 'XKR 4.2 V8 SC 400', 304, 'NEDC', 84),
        ('S-Type R', 'X200', '1', 'S-Type R 4.2 V8 SC 400', 314, 'NEDC', 3),
    ],
    'Jeep': [
        ('Grand Cherokee', 'WJ', '1', '4.0 I6 198', 350, 'NEDC', 40),
    ],
    'Land Rover': [
        ('Defender', '90/110/130', '1', 'V8 50th 4.0 182', 372, 'NEDC', 23),
        ('Freelander', 'L314', '1', '2.0 Di 98', 208, 'NEDC', 11),
    ],
    'Lotus': [
        ('340R', '340R', '1', '1.8 177', 225, 'NEDC', 3),
    ],
    'Lotus Exige': [
        ('Exige', 'S1', '1', '1.8 VHPD 177', 225, 'NEDC', 4),
        ('Exige', 'S2', '1', 'S 240 1.8 Compresseur 243', 216, 'NEDC', 6),
    ],
    'MG': [
        ('MG7', 'ZT', '1', 'ZT 1.8 Turbo 160', 194, 'NEDC', 5),
        ('MG7', 'ZT', '1', 'ZT 2.5 V6 190', 235, 'NEDC', 25),
    ],
    'Maserati': [
        ('Quattroporte IV', 'AM337', '1', '2.0 V6 Biturbo 287', 403, 'NEDC', 4),
        ('Quattroporte IV', 'AM337', '1', '3.2 V8 Biturbo 336', 418, 'NEDC', 3),
    ],
    'Mazda Speed': [
        ('Mazda3 MPS', 'BK', '1', 'MPS 2.3 Turbo 260', 231, 'NEDC', 111),
        ('Mazda6 MPS', 'GG', '1', 'MPS 2.3 Turbo AWD 260', 245, 'NEDC', 49),
    ],
    'Mercedes-Benz': [
        ('Classe C', 'W203', '2', 'C 160 Kompressor 122', 191, 'NEDC', 35),
        ('CLA', 'C117', '1', 'CLA 220 184', 154, 'NEDC', 4),
        ('Classe E', 'W210', '1', 'E 200 136', 228, 'NEDC', 59),
        ('Classe E', 'W210', '1', 'E 240 170', 245, 'NEDC', 135),
        ('Classe E', 'W210', '1', 'E 220 D 95', 188, 'NEDC', 12),
        ('Classe E', 'W210', '1', 'E 290 Turbodiesel 129', 191, 'NEDC', 11),
        ('Classe E', 'W210', '1', 'E 300 Turbodiesel 177', 219, 'NEDC', 76),
        ('Classe E', 'W210', '1', 'E 220 CDI 125', 184, 'NEDC', 12),
        ('Classe S', 'W140', '2', 'S 300 Turbodiesel 177', 273, 'NEDC', 4),
        ('SL', 'R129', '2', 'SL 320 231', 297, 'NEDC', 8),
        ('SL', 'R129', '2', 'SL 500 320', 340, 'NEDC', 4),
        ('SLK', 'R170', '1', 'SLK 200 Kompressor 192', 218, 'NEDC', 4),
        ('Classe M', 'W163', '1', 'ML 230 150', 305, 'NEDC', 23),
        ('Classe G', 'W463', '1', 'G 300 Turbodiesel 177', 330, 'NEDC', 8),
    ],
    'Mitsubishi': [
        ('Colt', 'CJ', '1', '1.6 GDI 90', 174, 'NEDC', 28),
    ],
    'Mitsubishi Evo': [
        ('Lancer Evolution', 'VIII', '1', '2.0 Turbo 265', 258, 'NEDC', 25),
        ('Lancer Evolution', 'IX', '1', '2.0 Turbo 280', 251, 'NEDC', 16),
    ],
    'Morgan': [
        ('Plus 8', 'Plus 8 (2012)', '1', '4.8 V8 367', 256, 'NEDC', 4),
        ('Plus 4', 'Plus 4 (2005)', '1', '2.0 Duratec 154', 164, 'NEDC', 19),
    ],
    'Morgan Aero': [
        ('Aero 8', 'Series I', '1', '4.4 V8 286', 295, 'NEDC', 7),
    ],
    'Nissan': [
        ('Micra', 'K12', '1', '1.0 65', 141, 'NEDC', 500),
        ('Almera', 'N15', '1', '1.4 87', 176, 'NEDC', 159),
        ('Almera', 'N15', '1', '1.6 100', 183, 'NEDC', 75),
    ],
    'Opel': [
        ('Astra', 'Astra F', '1', '1.4 60', 185, 'NEDC', 4),
        ('Astra', 'Astra F', '1', '1.6 75', 176, 'NEDC', 188),
        ('Astra', 'Astra F', '1', '1.6 16V 101', 190, 'NEDC', 21),
    ],
    'Opel OPC': [
        ('Astra OPC', 'Astra G OPC', '1', '2.0 16V 160', 222, 'NEDC', 79),
        ('Astra OPC', 'Astra G OPC', '1', '2.0 Turbo 200', 214, 'NEDC', 41),
        ('Astra OPC', 'Astra H OPC', '1', '2.0 Turbo 240', 221, 'NEDC', 137),
        ('Corsa OPC', 'Corsa D OPC', '1', '1.6 Turbo 192', 172, 'NEDC', 101),
        ('Corsa OPC', 'Corsa D OPC', '1', 'Nürburgring 1.6 Turbo 210', 178, 'NEDC', 73),
        ('Vectra OPC', 'Vectra C OPC', '1', '2.8 V6 Turbo 280', 250, 'NEDC', 12),
        ('Insignia OPC', 'Insignia A OPC', '1', '2.8 V6 Turbo 325', 259, 'NEDC', 73),
        ('Zafira OPC', 'Zafira A OPC', '1', '2.0 Turbo 192', 243, 'NEDC', 165),
        ('Zafira OPC', 'Zafira A OPC', '1', '2.0 Turbo 200', 225, 'NEDC', 61),
    ],
    'Peugeot': [
        ('205', '205', '1', '1.4 75', 148, 'NEDC', 297),
        ('205', '205', '1', '1.8 D 60', 148, 'NEDC', 9),
        ('Partner', 'B9', '2', '1.6 HDi 75', 133, 'NEDC', 71),
        ('Expert', 'K0', '1', '2.0 BlueHDi 120', 139, 'NEDC', 166),
        ('806', 'U6', '1', '2.0 123', 252, 'NEDC', 8),
        ('806', 'U6', '1', '2.0 Turbo 147', 271, 'NEDC', 5),
        ('Bipper', 'AA', '1', '1.3 HDi 80', 115, 'NEDC', 108),
    ],
    'Porsche': [
        ('Cayenne', '9PA', '1', 'Cayenne Turbo S 521', 378, 'NEDC', 18),
        ('Cayenne', '9PA', '2', 'Cayenne Turbo S 550', 358, 'NEDC', 14),
        ('911', '992', '1', 'Carrera T 385', 236, 'WLTP', 18),
    ],
    'Range Rover': [
        ('Range Rover', 'P38A', '1', '2.5 DSE 136', 304, 'NEDC', 38),
        ('Range Rover', 'L322', '2', '4.2 V8 SC 396', 376, 'NEDC', 243),
        ('Range Rover Sport', 'L320', '1', '4.2 V8 SC 390', 374, 'NEDC', 301),
    ],
    'Renault': [
        ('Clio', 'B/C/S', '1', 'RS 2.0 172', 189, 'NEDC', 147),
        ('Clio', 'B/C/S', '2', 'RS 2.0 172', 194, 'NEDC', 117),
        ('Mégane Scénic', 'JA', '1', '1.4 75', 192, 'NEDC', 8),
        ('Mégane Scénic', 'JA', '1', '1.6 90', 193, 'NEDC', 98),
        ('Mégane Scénic', 'JA', '1', '2.0 115', 210, 'NEDC', 5),
        ('Mégane', 'BA', '1', '2.0 16v 150', 218, 'NEDC', 10),
        ('Kangoo', 'KFB', '1', '1.5 Blue dCi 75', 134, 'WLTP', 52),
        ('Master', 'X62', '1', '2.3 dCi 100', 221, 'NEDC', 14),
        ('Master', 'X62', '2', '2.3 dCi 135', 180, 'NEDC', 44),
    ],
    'Renault RS': [
        ('Clio RS', 'Clio II', '1', '2.0 172', 189, 'NEDC', 147),
        ('Clio RS', 'Clio II', '2', '2.0 182', 194, 'NEDC', 50),
        ('Clio V6', 'Clio II', '1', 'V6 3.0 230', 267, 'NEDC', 40),
        ('Clio V6', 'Clio II', '2', 'V6 3.0 255', 285, 'NEDC', 19),
        ('Clio RS', 'Clio III', '1', '2.0 197', 199, 'NEDC', 170),
        ('Clio RS', 'Clio III', '2', '2.0 203', 190, 'NEDC', 64),
        ('Twingo RS', 'Twingo II', '2', '1.6 133', 150, 'NEDC', 42),
        ('Mégane RS', 'Mégane III', '2', '2.0 T 265', 174, 'NEDC', 28),
    ],
    'Rover': [
        ('75', 'R40', '1', '4.6 V8 260', 319, 'NEDC', 13),
    ],
    'SEAT': [
        ('Ibiza', '6K', '1', '1.6 75', 173, 'NEDC', 49),
        ('Ibiza', '6K', '1', 'GTi 2.0 16V 150', 202, 'NEDC', 26),
        ('Ibiza', '6K', '1', 'Cupra 2.0 16V 150', 202, 'NEDC', 26),
        ('Ibiza', '6J', '2', 'Cupra 1.4 TSI 180', 139, 'NEDC', 38),
        ('Ibiza', '6J', '2', 'Cupra 1.8 TSI 192', 145, 'NEDC', 112),
        ('Ibiza', '6J', '2', '1.4 TDI 90', 93, 'NEDC', 68),
        ('Cordoba', '6L', '1', '2.0 115', 187, 'NEDC', 11),
        ('Toledo', '1L', '1', '1.6 75', 182, 'NEDC', 7),
        ('Leon', '1M', '1', 'Cupra R 1.8 20VT 210', 211, 'NEDC', 22),
        ('Leon', '1M', '1', 'Cupra R 1.8 20VT 225', 211, 'NEDC', 17),
        ('Leon', '5F', '1', 'Cupra 2.0 TSI 290', 154, 'NEDC', 68),
    ],
    'Saab': [
        ('9000', '9000', '1', '2.3 Turbo 170', 227, 'NEDC', 3),
        ('9000', '9000', '1', '2.3 Turbo 200', 277, 'NEDC', 3),
        ('9000', '9000', '1', 'Aero 2.3 Turbo 225', 236, 'NEDC', 4),
        ('900', '900 NG', '1', '2.0 133', 236, 'NEDC', 36),
        ('900', '900 NG', '1', '2.3 150', 231, 'NEDC', 11),
        ('900', '900 NG', '1', '2.0 Turbo 185', 245, 'NEDC', 11),
        ('9-3', '9-3 I', '1', 'Viggen 2.3 Turbo 230', 229, 'NEDC', 44),
    ],
    'SsangYong': [
        ('Rexton', 'Y200', '1', '2.3 150', 272, 'NEDC', 52),
        ('Actyon', 'C100', '1', '2.3 150', 259, 'NEDC', 21),
    ],
    'Subaru': [
        ('Legacy', 'BE', '1', '3.0 H6 209', 248, 'NEDC', 48),
    ],
    'Subaru STI': [
        ('Impreza WRX STI', 'GDB', '1', '2.0 Turbo 265', 265, 'NEDC', 47),
        ('Impreza WRX STI', 'GRB', '1', '2.5 Turbo 300', 243, 'NEDC', 119),
    ],
    'Suzuki': [
        ('Swift', 'AA/AB', '1', '1.3 85', 132, 'NEDC', 235),
        ('Baleno', 'EG', '1', 'GTi 1.8 120', 179, 'NEDC', 12),
    ],
    'Toyota': [
        ('Yaris Cross', 'XP210', '1', '1.5 VVT-iE 125', 131, 'WLTP', 7),
        ('Corolla', 'E150', '1', '2.0 D-4D 126', 148, 'NEDC', 3),
        ('Avensis', 'T250', '1', '1.6 VVT-i 110', 172, 'NEDC', 114),
        ('Land Cruiser', 'J150', '1', '4.0 V6 282', 256, 'NEDC', 18),
    ],
    'Vauxhall': [
        ('Astra', 'Astra Mk3 (F)', '1', '1.4 60', 185, 'NEDC', 4),
        ('Astra', 'Astra Mk3 (F)', '1', '1.6 75', 176, 'NEDC', 188),
        ('Astra', 'Astra Mk3 (F)', '1', '1.6 16V 101', 190, 'NEDC', 21),
        ('Astra', 'Astra Mk7 (K)', '2', '1.4 Turbo 145', 132, 'WLTP', 67),
        ('Zafira GSi', 'Zafira A GSi', '1', '2.0 Turbo 192', 243, 'NEDC', 165),
        ('Zafira GSi', 'Zafira A GSi', '1', '2.0 Turbo 200', 225, 'NEDC', 61),
    ],
    'Volkswagen': [
        ('Polo', 'AW', '1', 'GTI 2.0 TSI 207', 161, 'WLTP', 9),
        ('Golf', 'Mk3', '2', '1.8 90', 192, 'NEDC', 115),
        ('Touran', '1T', '3', '1.4 TSI 150', 127, 'NEDC', 9),
        ('Transporter', 'T6', '2', '2.0 TDI 90', 183, 'WLTP', 15),
        ('Polo', '6N', '1', 'GTI 1.6 120', 172, 'NEDC', 4),
        ('Bora', '1J2', '1', '1.9 SDI 68', 140, 'NEDC', 7),
        ('New Beetle', '9C', '1', 'RSi 3.2 225', 286, 'NEDC', 6),
    ],
}
