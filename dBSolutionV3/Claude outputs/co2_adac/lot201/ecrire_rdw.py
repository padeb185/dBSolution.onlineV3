import sys,re,os; sys.path[:0]=['.','Claude outputs/co2_adac']
from couverture_co2 import MODELES,co2_variante
# marque ; motif modele|generation|phase|variante|debut-fin ; CO2 ; norme (N/W) ; nombre de voitures au registre
T=r'''Renault;^Clio\|B/C/S\|1\|RS 2.0 172;189;N;147
Renault;^Clio\|B/C/S\|2\|RS 2.0 172;194;N;117
Renault;^M.gane Sc.nic\|.*\|1.4 75;192;N;8
Renault;^M.gane Sc.nic\|.*\|1.6 90;193;N;98
Renault;^M.gane Sc.nic\|.*\|2.0 115;210;N;5
Renault;^M.gane\|BA\|1\|2.0 16v 150;218;N;10
Renault;^Kangoo\|KFB.*Blue dCi 75;134;W;52
Renault;^Master\|X62\|1\|2.3 dCi 100;221;N;14
Renault;^Master\|X62\|2\|2.3 dCi 135;180;N;44
Renault RS;^Clio[^|]*\|.*\|2.0 172;189;N;147
Renault RS;^Clio[^|]*\|.*\|2.0 182;194;N;50
Renault RS;^Clio[^|]*\|.*V6 3.0 230;267;N;40
Renault RS;^Clio[^|]*\|.*V6 3.0 255;285;N;19
Renault RS;^Clio[^|]*\|.*\|2.0 197;199;N;170
Renault RS;^Clio[^|]*\|.*\|2.0 203;190;N;64
Renault RS;^Twingo[^|]*\|.*1.6 133\|2012;150;N;42
Renault RS;^M.gane[^|]*\|.*2.0 T 265\|2012;174;N;28
Mercedes-Benz;\|C 160 Kompressor 122;191;N;35
Mercedes-Benz;\|CLA 220 184;154;N;4
Mercedes-Benz;W210\|.*\|E 200 136;228;N;59
Mercedes-Benz;W210\|.*\|E 240 170;245;N;135
Mercedes-Benz;W210\|.*\|E 220 D 95;188;N;12
Mercedes-Benz;W210\|.*\|E 290 Turbodiesel 129;191;N;11
Mercedes-Benz;W210\|.*\|E 300 Turbodiesel 177;219;N;76
Mercedes-Benz;W210\|.*\|E 220 CDI 125;184;N;12
Mercedes-Benz;\|S 300 Turbodiesel 177;273;N;4
Mercedes-Benz;\|SL 320 231\|.*-1998;297;N;8
Mercedes-Benz;\|SL 500 320\|.*-1998;340;N;4
Mercedes-Benz;\|SLK 200 Kompressor 192;218;N;4
Mercedes-Benz;\|ML 230 150;305;N;23
Mercedes-Benz;\|G 300 Turbodiesel 177;330;N;8
Volkswagen;^Polo\|AW\|.*GTI 2.0 TSI 207;161;W;9
Volkswagen;^Golf\|Mk3\|2\|1.8 90;192;N;115
Volkswagen;^Touran\|1T\|3\|1.4 TSI 150;127;N;9
Volkswagen;^Transporter\|T6\|2\|2.0 TDI 90;183;W;15
Volkswagen;^Polo\|.*1.6[^|]* 120\|.*-1999;172;N;4
Volkswagen;^Bora\|.*1.9 SDI 68;140;N;7
Volkswagen;^New Beetle\|.*RSi 3.2 225;286;N;6
Citroën;^Nemo\|.*1.3 HDi 80;115;N;28
Citroën;^Berlingo\|B9\|2\|1.6 BlueHDi 75;112;N;129
Peugeot;^205\|.*1.4[^|]* 75\|;148;N;297
Peugeot;^205\|.*1.8 D 60;148;N;9
Peugeot;^Partner\|B9\|2\|1.6 HDi 75;133;N;71
Peugeot;^Expert\|K0\|1\|2.0 BlueHDi 120;139;N;166
Peugeot;^806\|.*2.0 123;252;N;8
Peugeot;^806\|.*2.0 Turbo 147;271;N;5
Peugeot;^Bipper\|.*1.3 HDi 80;115;N;108
Chevrolet;^Aveo\|.*1.4[^|]* 94;160;N;144
Chevrolet Corvette;^Corvette\|C5\|.*5.7[^|]* 350;306;N;107
Chevrolet Corvette;^Corvette\|C6\|.*6.0[^|]* 405;293;N;36
Toyota;^Yaris Cross\|.*1.5 VVT-iE 125;131;W;7
Toyota;^Corolla\|E150\|.*D-4D 126;148;N;3
Toyota;^Avensis\|T250\|.*1.6 VVT-i 110;172;N;114
Toyota;^Land Cruiser\|J150\|.*4.0 V6 282;256;N;18
Dodge;^Journey\|.*2.7[^|]* 187;246;N;30
Ford;^Escort\|.*1.4[^|]* 75\|.*-2000;203;N;8
Ford;^Escort\|.*1.8[^|]* 115\|.*-2000;190;N;5
Porsche;^Cayenne\|.*Turbo S 521;378;N;18
Porsche;^Cayenne\|.*Turbo S 550;358;N;14
Porsche;^911\|992\|1\|Carrera T 385;236;W;18
SEAT;^Ibiza\|.*1.6[^|]* 75\|.*-1999;173;N;49
SEAT;^Ibiza\|.*2.0[^|]* 150\|.*-1999;202;N;26
SEAT;^Ibiza\|6J\|2\|Cupra 1.4 TSI 180;139;N;38
SEAT;^Ibiza\|6J\|2\|Cupra 1.8 TSI 192;145;N;112
SEAT;^Ibiza\|6J\|2\|1.4 TDI 90;93;N;68
SEAT;^Cordoba\|6L\|.*2.0 115;187;N;11
SEAT;^Toledo\|.*1.6[^|]* 75\|.*-1999;182;N;7
SEAT;^Leon\|1M\|.*Cupra R 1.8 20VT 210;211;N;22
SEAT;^Leon\|1M\|.*Cupra R 1.8 20VT 225;211;N;17
SEAT;^Leon\|5F\|1\|Cupra 2.0 TSI 290;154;N;68
Opel,Vauxhall;^Astra\|[^|]*(F|Mk3)[^|]*\|.*1.4[^|]* 60\|;185;N;4
Opel,Vauxhall;^Astra\|[^|]*(F|Mk3)[^|]*\|.*1.6[^|]* 75\|;176;N;188
Opel,Vauxhall;^Astra\|[^|]*(F|Mk3)[^|]*\|.*1.6[^|]* 101\|;190;N;21
Vauxhall;^Astra\|.*\(K\)\|2\|1.4 Turbo 145;132;W;67
Vauxhall;^Zafira GSi\|.*Turbo 192;243;N;165
Vauxhall;^Zafira GSi\|.*Turbo 200;225;N;61
Opel OPC;^Astra.*2.0 16V 160;222;N;79
Opel OPC;^Astra.*2.0 Turbo 200;214;N;41
Opel OPC;^Astra.*2.0 Turbo 240;221;N;137
Opel OPC;^Corsa.*1.6 Turbo 192;172;N;101
Opel OPC;^Corsa.*1.6 Turbo 210;178;N;73
Opel OPC;^Vectra.*280;250;N;12
Opel OPC;^Insignia.*325;259;N;73
Opel OPC;^Zafira.*2.0 Turbo 192;243;N;165
Opel OPC;^Zafira.*2.0 Turbo 200;225;N;61
BMW;^S.rie 3\|G20\|1\|316d 122;118;W;5
BMW;^S.rie 7\|G11\|2\|740i 333;197;W;3
BMW;^X1\|F48\|1\|sDrive16d 116;104;N;9
BMW;^Z3\|.*1.8 115;184;N;13
BMW;^Z3\|.*1.9[^|]* 140;182;N;5
BMW;^Z3\|.*M Roadster 32[15];268;N;124
BMW M;M Roadster 321|M Coup. 321;268;N;101
BMW M;^M3\|E36.*3.2 321;270;N;6
Hyundai;^Elantra\|AD\|.*1.6 128;153;N;3
Hyundai;^ix20\|.*1.4 CRDi 77;110;N;3
Genesis;^Genesis Coup.*2.0[^|]* 213;220;N;23
Genesis;^Genesis Coup.*3.8[^|]* 303;235;N;36
Saab;^9000\|.*2.3 Turbo 170;227;N;3
Saab;^9000\|.*2.3 Turbo 200;277;N;3
Saab;^9000\|.*Aero 2.3 Turbo 225;236;N;4
Saab;^900\|900 NG\|.*2.0 133;236;N;36
Saab;^900\|900 NG\|.*2.3 150;231;N;11
Saab;^900\|900 NG\|.*2.0 Turbo 185;245;N;11
Saab;Viggen 2.3 Turbo 230;229;N;44
Audi;^A6\|C8\|1\|40 TFSI 204;163;W;6
Audi S;^S3\|8Y\|1\|S3 310;186;W;202
Audi S;^SQ8\|4M\|1\|SQ8 TDI 435;239;W;46
Audi S;^S8\|.*4.2[^|]* 340;360;N;22
Jeep;^Grand Cherokee\|WJ\|.*4.0[^|]* 19\d;350;N;40
Mazda Speed;^(Mazda ?)?3.*260\|;231;N;111
Mazda Speed;^(Mazda ?)?6.*260\|;245;N;49
Nissan;^Micra\|K12\|.*1.0 65;141;N;500
Nissan;^Almera\|N15\|.*1.4[^|]* 87;176;N;159
Nissan;^Almera\|N15\|.*1.6[^|]* 100;183;N;75
Honda;^Accord\|.*2.0[^|]* 131\|.*-1998;220;N;32
Honda;^Accord\|CG\|.*1.6 116;195;N;40
Honda;^Prelude\|BB5\|.*200;234;N;5
Honda Type R;^Integra.*190;208;N;59
Honda Type R;^Civic.*200;212;N;212
Honda S2000;^S2000.*240;235;N;199
Chrysler;^Stratus\|.*2.5[^|]* 165;273;N;37
Mitsubishi Evo;VIII\|1\|2.0 Turbo 265;258;N;25
Mitsubishi Evo;IX\|1\|2.0 Turbo 280;251;N;16
Mitsubishi;^Colt\|CJ\|.*1.6[^|]* 90;174;N;28
Ferrari;^456.*442;495;N;4
Ferrari;^F355\|.* 380;470;N;42
Fiat;^Dobl.\|K9\|.*1.2 PureTech 110;149;W;14
SsangYong;^Rexton\|.*2.3[^|]* 150;272;N;52
SsangYong;^Actyon\|.*2.3[^|]* 150;259;N;21
Subaru;^Legacy\|.*3.0[^|]* 209;248;N;48
Subaru STI;\|2.0 Turbo 265;265;N;47
Subaru STI;\|2.5 Turbo 300\|2008;243;N;119
Suzuki;^Swift\|.*1.3[^|]* 85\|;132;N;235
Suzuki;^Baleno\|.*1.8[^|]* 120;179;N;12
Bentley;Supersports W12 630;388;N;11
Lotus;^340R;225;N;3
Lotus Exige;VHPD 177;225;N;4
Lotus Exige;S 240 1.8;216;N;6
Rover;^75\|.*4.6 V8 260;319;N;13
Alpina;B10 V8 4.6 340;320;N;5
Maserati;^Quattroporte.*2.0[^|]* 287;403;N;4
Maserati;^Quattroporte.*3.2[^|]* 336;418;N;3
Daewoo;^Nubira\|.*1.6[^|]* 106;206;N;3
Jaguar R;XJR 4.0 V8 SC 370;305;N;49
Jaguar R;XJR 4.2 V8 SC 400;289;N;50
Jaguar R;XKR 4.0 V8 SC 370;299;N;24
Jaguar R;XKR 4.2 V8 SC 400;304;N;84
Jaguar R;S-Type R 4.2 V8 SC 400;314;N;3
Morgan Aero;4.4 V8 286;295;N;7
Morgan;\|4.8 V8 367\|2012;256;N;4
Morgan;\|2.0 Duratec 154;164;N;19
MG;ZT 1.8 Turbo 160;194;N;5
MG;ZT 2.5 V6 190;235;N;25
Range Rover;P38A\|1\|2.5 DSE 136;304;N;38
Range Rover;L322\|2\|4.2 V8 SC 396;376;N;243
Range Rover;L320\|1\|4.2 V8 SC 390;374;N;301
Land Rover;^Defender\|.*182;372;N;23
Land Rover;^Freelander\|.*2.0[^|]* 98;208;N;11
DS Automobiles;^DS ?3\|.*208;125;N;25'''
res={}; non=[]
for l in T.split('\n'):
    q=l.split(';'); bs=q[0]; v,n,k=q[-3:]; p=';'.join(q[1:-3])
    for b in bs.split(','):
        t=[]
        for d in MODELES[b]:
            if not d.get('variante'): continue
            s='|'.join(str(d.get(x)) for x in('modele','generation','phase','variante'))+f"|{d.get('annee_debut')}-{d.get('annee_fin')}"
            if not re.search(p,s): continue
            c=co2_variante(b,d)
            if c is not None and c[1]!='EPA': continue
            if (d.get('annee_fin') or 2026)<1998: continue
            t.append(s); res.setdefault(b,[]).append((d['modele'],str(d.get('generation')),str(d.get('phase')),d['variante'],int(v),{'N':'NEDC','W':'WLTP'}[n],int(k)))
        if len(t)!=1: non.append((b,p,t))
print('\n'.join(map(str,non))); print(sum(map(len,res.values())))
[print(b,*x[:6],x[6]) for b in res for x in res[b]] if '-v' in sys.argv else 0
if '--ecrire' in sys.argv:
    L=['"""\nTaux de CO2 relevés dans le registre public néerlandais des immatriculations (RDW, opendata.rdw.nl).\n'
    'Source : jeux « Gekentekende voertuigen » (m9d7-ebf2) et « brandstof » (8ys7-d773), CO2 d\'homologation par voiture ;\n'
    'rapprochement par marque, modèle, cylindrée, puissance, carburant et années. Aucune plaque n\'est conservée.\n\n'
    '"Marque": [(modele, generation, phase, variante, co2 g/km, "WLTP" ou "NEDC", nombre de voitures à cette valeur), ...]\n"""\n\nCO2_RDW = {\n']
    for b in sorted(res): L.append(f'    {b!r}: [\n'); L+=[f'        {x!r},\n' for x in res[b]]; L.append('    ],\n')
    open('voiture/voiture_modele/data/co2_rdw.py','w',encoding='utf-8').write(''.join(L)+'}\n')
