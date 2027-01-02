"""Culasse : déphasage d'arbre à cames et levée variable (système, diagnostic, pièces, joints)."""
import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('culasse', '0004_pays_defaut_tenant'),
    ]

    operations = [
        migrations.AddField(
            model_name='culasse',
            name='dephasage_systeme',
            field=models.CharField(blank=True, choices=[('AUCUN', 'Aucun système variable'), ('Honda / Acura', [('HONDA_VTEC', 'VTEC'), ('HONDA_IVTEC', 'i-VTEC (VTEC + VTC)'), ('HONDA_TURBO', 'VTEC Turbo / double VTC')]), ('BMW / Mini', [('BMW_VANOS', 'VANOS simple'), ('BMW_DOUBLE_VANOS', 'Double VANOS à pistons'), ('BMW_VANOS_HP', 'Double VANOS haute pression (BMW M)'), ('BMW_VANOS_PALETTES', 'VANOS à palettes'), ('BMW_VALVETRONIC', 'Valvetronic')]), ('Porsche', [('PORSCHE_VARIOCAM', 'VarioCam'), ('PORSCHE_VARIOCAM_PLUS', 'VarioCam Plus')]), ('Volkswagen / Audi / Seat / Škoda', [('VAG_TENDEUR', 'Calage par tendeur de chaîne'), ('VAG_PALETTES', 'Variateur à palettes'), ('VAG_VALVELIFT', 'Audi valvelift (AVS)')]), ('Mercedes-Benz / Smart', [('MERCEDES_MAGNET', "Calage d'admission à électro-aimant"), ('MERCEDES_PALETTES', 'Variateurs à palettes'), ('MERCEDES_CAMTRONIC', 'CAMTRONIC')]), ('Toyota / Lexus', [('TOYOTA_VVTI', 'VVT-i'), ('TOYOTA_DUAL', 'Double VVT-i / VVT-iW'), ('TOYOTA_VVTIE', 'VVT-iE'), ('TOYOTA_VVTLI', 'VVTL-i'), ('TOYOTA_VALVEMATIC', 'Valvematic')]), ('Nissan / Infiniti', [('NISSAN_CVTCS', 'NVCS / CVTCS'), ('NISSAN_VVL', 'Neo VVL'), ('NISSAN_VVEL', 'VVEL')]), ('Mitsubishi', [('MITSUBISHI_MIVEC', 'MIVEC')]), ('Mazda', [('MAZDA_SVT', 'S-VT')]), ('Subaru', [('SUBARU_AVCS', 'AVCS / double AVCS'), ('SUBARU_AVLS', 'i-AVLS')]), ('Suzuki', [('SUZUKI_VVT', 'VVT')]), ('Hyundai / Kia / Genesis', [('HYUNDAI_CVVT', 'CVVT / D-CVVT'), ('HYUNDAI_CVVD', 'CVVD')]), ('Ford', [('FORD_VCT', 'VCT / Ti-VCT')]), ('Opel / Vauxhall / Chevrolet / GM', [('OPEL_VVT', 'VVT / DCVCP'), ('GM_V8_VVT', 'VVT à arbre central')]), ('Fiat / Alfa Romeo / Lancia', [('FIAT_VARIATEUR', 'Variateur de phase'), ('FIAT_MULTIAIR', 'MultiAir / TwinAir')]), ('Renault / Dacia', [('RENAULT_DEPHASEUR', "Déphaseur d'admission"), ('RENAULT_VVT', 'VVT à palettes')]), ('Peugeot / Citroën / DS / Mini', [('PSA_VTI', 'VTi (VVT + Valvetronic)'), ('PSA_VVT', 'VVT (THP, PureTech, EW10A)')]), ('Volvo', [('VOLVO_CVVT', 'CVVT / VVT')]), ('Jaguar / Land Rover', [('JLR_VVT', 'VVT / VCT'), ('JLR_CVVL', 'CVVL électrohydraulique')]), ('MG / Rover', [('ROVER_VVC', 'VVC')]), ('Chrysler / Dodge / Jeep / Ram', [('CHRYSLER_VVT', 'VVT')]), ('Ferrari / Maserati / Lamborghini', [('FERRARI_VARIATEUR', 'Variateurs hydrauliques')]), ('Autres marques', [('AUTRE', 'Autre système (à préciser en remarque)')])], default='', max_length=30, verbose_name='Système de déphasage / levée variable'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_symptomes',
            field=models.JSONField(blank=True, default=list, verbose_name='Symptômes'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_codes_defaut',
            field=models.CharField(blank=True, default='', help_text='Exemple : P0011, P0016', max_length=200, verbose_name='Codes défaut'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_huile',
            field=models.CharField(choices=[('NON_CONTROLE', 'Non contrôlée'), ('OK', 'Niveau et qualité corrects'), ('BAS', 'Niveau trop bas'), ('SALE', 'Sale ou trop ancienne'), ('VISCOSITE', 'Viscosité ou norme incorrecte')], default='NON_CONTROLE', max_length=20, verbose_name="Contrôle de l'huile"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_resistance_electrovanne',
            field=models.DecimalField(blank=True, decimal_places=1, max_digits=8, null=True, validators=[django.core.validators.MinValueValidator(0)], verbose_name="Résistance de l'électrovanne (Ω)"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_grille',
            field=models.CharField(choices=[('NON_CONTROLE', 'Non contrôlée'), ('PROPRE', 'Propre'), ('ENCRASSEE', 'Encrassée'), ('DECHIREE', 'Déchirée ou absente')], default='NON_CONTROLE', max_length=20, verbose_name="Grille de l'électrovanne"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_test_actif',
            field=models.CharField(choices=[('NON_FAIT', 'Non fait'), ('OK', "L'angle suit la commande"), ('LENT', "L'angle suit avec retard"), ('AUCUN', 'Aucune réaction'), ('BLOQUE', 'Ne revient pas à la position de repos')], default='NON_FAIT', max_length=20, verbose_name='Test de commande à la valise'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_angle_admission_consigne',
            field=models.DecimalField(blank=True, decimal_places=1, max_digits=5, null=True, verbose_name='Admission : angle de consigne (°)'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_angle_admission_mesure',
            field=models.DecimalField(blank=True, decimal_places=1, max_digits=5, null=True, verbose_name='Admission : angle mesuré (°)'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_angle_echappement_consigne',
            field=models.DecimalField(blank=True, decimal_places=1, max_digits=5, null=True, verbose_name='Échappement : angle de consigne (°)'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_angle_echappement_mesure',
            field=models.DecimalField(blank=True, decimal_places=1, max_digits=5, null=True, verbose_name='Échappement : angle mesuré (°)'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_pression_huile',
            field=models.DecimalField(blank=True, decimal_places=1, max_digits=4, null=True, validators=[django.core.validators.MinValueValidator(0)], verbose_name="Pression d'huile à chaud (bar)"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='diag_calage',
            field=models.CharField(choices=[('NON_CONTROLE', 'Non contrôlé'), ('OK', 'Conforme'), ('DECALE', 'Décalé')], default='NON_CONTROLE', max_length=20, verbose_name='Calage de la distribution'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='dephaseur_admission',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name="Déphaseur d'arbre à cames d'admission"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='dephaseur_admission_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='dephaseur_admission_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='dephaseur_admission_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='dephaseur_echappement',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name="Déphaseur d'arbre à cames d'échappement"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='dephaseur_echappement_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='dephaseur_echappement_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='dephaseur_echappement_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='electrovanne_dephaseur_admission',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name="Électrovanne de déphaseur d'admission"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='electrovanne_dephaseur_admission_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='electrovanne_dephaseur_admission_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='electrovanne_dephaseur_admission_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='electrovanne_dephaseur_echappement',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name="Électrovanne de déphaseur d'échappement"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='electrovanne_dephaseur_echappement_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='electrovanne_dephaseur_echappement_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='electrovanne_dephaseur_echappement_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='vis_dephaseur',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name='Vis de déphaseur / valve centrale'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='vis_dephaseur_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='vis_dephaseur_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='vis_dephaseur_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='mecanisme_levee',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name='Mécanisme de levée variable (culbuteurs, poussoirs, leviers)'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='mecanisme_levee_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='mecanisme_levee_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='mecanisme_levee_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='commande_levee',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name='Commande de levée variable (électrovanne, pressostat, moteur)'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='commande_levee_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='commande_levee_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='commande_levee_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='capteurs_arbre_cames',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name="Capteurs d'arbre à cames"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='capteurs_arbre_cames_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='capteurs_arbre_cames_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='capteurs_arbre_cames_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joints_dephaseur',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name='Joints internes du déphaseur (kit VANOS…)'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joints_dephaseur_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joints_dephaseur_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joints_dephaseur_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_electrovanne_dephaseur',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name="Joint / grille d'électrovanne de déphaseur"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_electrovanne_dephaseur_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_electrovanne_dephaseur_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_electrovanne_dephaseur_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_couvre_culasse',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name='Joint de couvre-culasse'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_couvre_culasse_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_couvre_culasse_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_couvre_culasse_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_spi_arbre_cames',
            field=models.CharField(choices=[('NON_PRESENT', 'Non présent'), ('OK', 'OK'), ('NOT_OK', 'A Remplacer'), ('REMPLACE', 'Remplacé')], default='NON_PRESENT', max_length=25, verbose_name="Joint spi d'arbre à cames"),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_spi_arbre_cames_fabricant',
            field=models.CharField(choices=[('CHOISIR', 'Choisir'), ('CONSTRUCTEUR', 'Constructeur OEM'), ('AISIN', 'Aisin'), ('ALCO', 'ALCO Filters'), ('ASHIKA', 'Ashika'), ('ATE', 'ATE'), ('AUDI', 'Audi'), ('BALDWIN', 'Baldwin'), ('BEHR', 'Behr'), ('BERU', 'Beru'), ('BLUE_PRINT', 'Blue Print'), ('BMW', 'BMW'), ('BOSCH', 'Bosch'), ('BREMBO', 'Brembo'), ('CHAMPION', 'Champion'), ('CITROEN', 'Citroën'), ('COMLINE', 'Comline'), ('CONTINENTAL', 'Continental'), ('DAYCO', 'Dayco'), ('DELPHI', 'Delphi'), ('DENCKERMANN', 'Denckermann'), ('DENSO', 'Denso'), ('DONALDSON', 'Donaldson'), ('EXIDE', 'Exide'), ('FAG', 'FAG'), ('FEBI_BILSTEIN', 'Febi Bilstein'), ('FERODO', 'Ferodo'), ('FILTRON', 'Filtron'), ('FLEETGUARD', 'Fleetguard'), ('FORD', 'Ford'), ('FRAM', 'Fram'), ('GATES', 'Gates'), ('HELLA', 'Hella'), ('HENGST', 'Hengst'), ('HERTH_BUSS', 'Herth+Buss'), ('HONDA', 'Honda'), ('HYUNDAI', 'Hyundai'), ('JAPANPARTS', 'Japanparts'), ('JC_PREMIUM', 'JC Premium'), ('JURID', 'Jurid'), ('KIA', 'Kia'), ('KNECHT', 'Knecht'), ('KOYO', 'Koyo'), ('LEMFORDER', 'Lemförder'), ('LUK', 'LuK'), ('MAHLE', 'Mahle'), ('MANN_FILTER', 'MANN-Filter'), ('MAXGEAR', 'Maxgear'), ('MERCEDES', 'Mercedes-Benz'), ('MEYLE', 'Meyle'), ('MOOG', 'Moog'), ('NGK', 'NGK'), ('NIPPARTS', 'Nipparts'), ('NISSAN', 'Nissan'), ('NRF', 'NRF'), ('NSK', 'NSK'), ('NTN', 'NTN'), ('OPEL', 'Opel'), ('OPEN_PARTS', 'Open Parts'), ('OSRAM', 'Osram'), ('PAGID', 'Pagid'), ('PEUGEOT', 'Peugeot'), ('PHILIPS', 'Philips'), ('PIERBURG', 'Pierburg'), ('PORSCHE', 'Porsche'), ('PURFLUX', 'Purflux'), ('REMSA', 'Remsa'), ('RENAULT', 'Renault'), ('RIDEX', 'RIDEX'), ('SACHS', 'Sachs'), ('SIDEM', 'Sidem'), ('SKF', 'SKF'), ('SNR', 'SNR'), ('SOFIMA', 'Sofima'), ('SWAG', 'SWAG'), ('TEXTAR', 'Textar'), ('TIMKEN', 'Timken'), ('TOPRAN', 'Topran'), ('TOYOTA', 'Toyota'), ('TRW', 'TRW'), ('UFI', 'UFI'), ('VAICO', 'Vaico'), ('VALEO', 'Valeo'), ('VARTA', 'Varta'), ('VDO', 'VDO'), ('VOLKSWAGEN', 'Volkswagen'), ('WALKER', 'Walker'), ('WIX', 'WIX Filters'), ('YUASA', 'Yuasa'), ('AUTRE', 'Autre')], default='CHOISIR', max_length=30, verbose_name='Fabricant'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_spi_arbre_cames_quantite',
            field=models.IntegerField(default=0, verbose_name='Quantité'),
        ),
        migrations.AddField(
            model_name='culasse',
            name='joint_spi_arbre_cames_prix',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name="Prix d'achat HTVA"),
        ),
    ]
