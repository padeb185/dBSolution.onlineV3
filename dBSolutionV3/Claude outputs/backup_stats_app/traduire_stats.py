# -*- coding: utf-8 -*-
import sys
import polib

# msgid : (en, nl, de, es, it, el)
T = {
 "Statistiques de l'app CarsCosts": ("CarsCosts app statistics", "Statistieken van de CarsCosts-app", "Statistiken der CarsCosts-App", "Estadísticas de la app CarsCosts", "Statistiche dell'app CarsCosts", "Στατιστικά της εφαρμογής CarsCosts"),
 "Comptes particuliers – situation au %(date)s": ("Private accounts – as of %(date)s", "Particuliere accounts – stand op %(date)s", "Privatkonten – Stand %(date)s", "Cuentas de particulares – situación a %(date)s", "Account privati – situazione al %(date)s", "Λογαριασμοί ιδιωτών – κατάσταση στις %(date)s"),
 "Période": ("Period", "Periode", "Zeitraum", "Periodo", "Periodo", "Περίοδος"),
 "%(n)s derniers mois": ("Last %(n)s months", "Laatste %(n)s maanden", "Letzte %(n)s Monate", "Últimos %(n)s meses", "Ultimi %(n)s mesi", "Τελευταίοι %(n)s μήνες"),
 "Exporter (CSV)": ("Export (CSV)", "Exporteren (CSV)", "Exportieren (CSV)", "Exportar (CSV)", "Esporta (CSV)", "Εξαγωγή (CSV)"),
 "activés": ("enabled", "geactiveerd", "aktiviert", "activadas", "attivati", "ενεργοποιημένοι"),
 "Nouveaux comptes": ("New accounts", "Nieuwe accounts", "Neue Konten", "Cuentas nuevas", "Nuovi account", "Νέοι λογαριασμοί"),
 "en 7 jours": ("in 7 days", "in 7 dagen", "in 7 Tagen", "en 7 días", "in 7 giorni", "σε 7 ημέρες"),
 "Utilisateurs actifs (24 h / 7 j / 30 j)": ("Active users (24 h / 7 d / 30 d)", "Actieve gebruikers (24 u / 7 d / 30 d)", "Aktive Nutzer (24 h / 7 T / 30 T)", "Usuarios activos (24 h / 7 d / 30 d)", "Utenti attivi (24 h / 7 g / 30 g)", "Ενεργοί χρήστες (24 ώ / 7 η / 30 η)"),
 "Fidélité (actifs 24 h ÷ actifs 30 j)": ("Stickiness (24 h active ÷ 30 d active)", "Betrokkenheid (actief 24 u ÷ actief 30 d)", "Bindung (aktiv 24 h ÷ aktiv 30 T)", "Fidelidad (activos 24 h ÷ activos 30 d)", "Fedeltà (attivi 24 h ÷ attivi 30 g)", "Αφοσίωση (ενεργοί 24 ώ ÷ ενεργοί 30 η)"),
 "Rétention": ("Retention", "Retentie", "Bindungsrate", "Retención", "Retention", "Διατήρηση"),
 "comptes de plus de 30 j": ("accounts older than 30 d", "accounts ouder dan 30 d", "Konten älter als 30 T", "cuentas de más de 30 d", "account con più di 30 g", "λογαριασμοί άνω των 30 η"),
 "comptes de plus de 90 j": ("accounts older than 90 d", "accounts ouder dan 90 d", "Konten älter als 90 T", "cuentas de más de 90 d", "account con più di 90 g", "λογαριασμοί άνω των 90 η"),
 "Comptes payants": ("Paying accounts", "Betalende accounts", "Zahlende Konten", "Cuentas de pago", "Account a pagamento", "Λογαριασμοί επί πληρωμή"),
 "des comptes activés": ("of enabled accounts", "van de geactiveerde accounts", "der aktivierten Konten", "de las cuentas activadas", "degli account attivati", "των ενεργοποιημένων λογαριασμών"),
 "Paiements en délai de grâce": ("Payments in grace period", "Betalingen in respijtperiode", "Zahlungen in Kulanzfrist", "Pagos en período de gracia", "Pagamenti in periodo di tolleranza", "Πληρωμές σε περίοδο χάριτος"),
 "renouvellements coupés": ("renewals turned off", "verlengingen uitgeschakeld", "Verlängerungen deaktiviert", "renovaciones desactivadas", "rinnovi disattivati", "ανανεώσεις απενεργοποιημένες"),
 "par compte équipé": ("per account with vehicles", "per account met voertuigen", "je Konto mit Fahrzeugen", "por cuenta con vehículos", "per account con veicoli", "ανά λογαριασμό με οχήματα"),
 "Un compte est actif sur une période s'il s'est connecté ou a saisi des données (plein, relevé, entretien, intervention, dépense, document). Pour les mois passés, seule la dernière connexion de chaque compte est connue : le nombre d'actifs mensuels repose surtout sur les saisies.": (
   "An account is active in a period if it signed in or entered data (fill-up, reading, service, repair, expense, document). For past months only each account's last sign-in is known, so monthly active counts rely mainly on data entries.",
   "Een account is actief in een periode als het heeft aangemeld of gegevens heeft ingevoerd (tankbeurt, stand, onderhoud, herstelling, uitgave, document). Voor voorbije maanden is alleen de laatste aanmelding bekend: het aantal maandelijks actieve accounts steunt vooral op invoer.",
   "Ein Konto ist in einem Zeitraum aktiv, wenn es sich angemeldet oder Daten erfasst hat (Tankung, Zählerstand, Wartung, Reparatur, Ausgabe, Dokument). Für vergangene Monate ist nur die letzte Anmeldung bekannt: Die monatlich aktiven Konten beruhen vor allem auf Erfassungen.",
   "Una cuenta está activa en un período si inició sesión o introdujo datos (repostaje, lectura, mantenimiento, reparación, gasto, documento). En los meses pasados solo se conoce el último inicio de sesión: las cuentas activas mensuales se basan sobre todo en los datos introducidos.",
   "Un account è attivo in un periodo se ha effettuato l'accesso o inserito dati (rifornimento, lettura, manutenzione, intervento, spesa, documento). Per i mesi passati è noto solo l'ultimo accesso: gli attivi mensili si basano soprattutto sugli inserimenti.",
   "Ένας λογαριασμός είναι ενεργός σε μια περίοδο αν συνδέθηκε ή καταχώρισε δεδομένα (ανεφοδιασμό, ένδειξη, συντήρηση, επισκευή, έξοδο, έγγραφο). Για τους προηγούμενους μήνες είναι γνωστή μόνο η τελευταία σύνδεση: οι μηνιαίοι ενεργοί βασίζονται κυρίως στις καταχωρίσεις."),
 "Inscriptions et comptes cumulés": ("Sign-ups and total accounts", "Inschrijvingen en totaal accounts", "Registrierungen und Konten gesamt", "Registros y cuentas acumuladas", "Iscrizioni e account cumulati", "Εγγραφές και σύνολο λογαριασμών"),
 "Comptes actifs par mois": ("Active accounts per month", "Actieve accounts per maand", "Aktive Konten pro Monat", "Cuentas activas por mes", "Account attivi al mese", "Ενεργοί λογαριασμοί ανά μήνα"),
 "Saisies par mois": ("Entries per month", "Invoer per maand", "Erfassungen pro Monat", "Datos introducidos por mes", "Inserimenti al mese", "Καταχωρίσεις ανά μήνα"),
 "Formules (comptes activés)": ("Plans (enabled accounts)", "Formules (geactiveerde accounts)", "Tarife (aktivierte Konten)", "Planes (cuentas activadas)", "Piani (account attivati)", "Πακέτα (ενεργοποιημένοι λογαριασμοί)"),
 "Appareils (notifications activées)": ("Devices (notifications enabled)", "Toestellen (meldingen ingeschakeld)", "Geräte (Benachrichtigungen aktiviert)", "Dispositivos (notificaciones activadas)", "Dispositivi (notifiche attivate)", "Συσκευές (ενεργές ειδοποιήσεις)"),
 "Aucun appareil enregistré.": ("No device registered.", "Geen toestel geregistreerd.", "Kein Gerät registriert.", "Ningún dispositivo registrado.", "Nessun dispositivo registrato.", "Καμία καταχωρισμένη συσκευή."),
 "Abonnements en cours": ("Current subscriptions", "Lopende abonnementen", "Laufende Abonnements", "Suscripciones en curso", "Abbonamenti in corso", "Τρέχουσες συνδρομές"),
 "Source": ("Source", "Bron", "Quelle", "Fuente", "Fonte", "Πηγή"),
 "Période de facturation": ("Billing period", "Facturatieperiode", "Abrechnungszeitraum", "Período de facturación", "Periodo di fatturazione", "Περίοδος χρέωσης"),
 "Comptes par nombre de véhicules actifs": ("Accounts by number of active vehicles", "Accounts per aantal actieve voertuigen", "Konten nach Anzahl aktiver Fahrzeuge", "Cuentas por número de vehículos activos", "Account per numero di veicoli attivi", "Λογαριασμοί ανά αριθμό ενεργών οχημάτων"),
 "Langues de l'application": ("App languages", "Talen van de app", "Sprachen der App", "Idiomas de la app", "Lingue dell'app", "Γλώσσες της εφαρμογής"),
 "Pays (réglages)": ("Countries (settings)", "Landen (instellingen)", "Länder (Einstellungen)", "Países (ajustes)", "Paesi (impostazioni)", "Χώρες (ρυθμίσεις)"),
 "Marques (véhicules actifs)": ("Makes (active vehicles)", "Merken (actieve voertuigen)", "Marken (aktive Fahrzeuge)", "Marcas (vehículos activos)", "Marche (veicoli attivi)", "Μάρκες (ενεργά οχήματα)"),
 "Énergie et usage (véhicules actifs)": ("Fuel and use (active vehicles)", "Energie en gebruik (actieve voertuigen)", "Antrieb und Nutzung (aktive Fahrzeuge)", "Energía y uso (vehículos activos)", "Alimentazione e uso (veicoli attivi)", "Ενέργεια και χρήση (ενεργά οχήματα)"),
 "Utilisation des fonctions": ("Feature usage", "Gebruik van de functies", "Nutzung der Funktionen", "Uso de las funciones", "Utilizzo delle funzioni", "Χρήση λειτουργιών"),
 "Fonction": ("Feature", "Functie", "Funktion", "Función", "Funzione", "Λειτουργία"),
 "Comptes utilisateurs": ("User accounts", "Gebruikersaccounts", "Nutzerkonten", "Cuentas de usuario", "Account utente", "Λογαριασμοί χρηστών"),
 "des comptes": ("of accounts", "van de accounts", "der Konten", "de las cuentas", "degli account", "των λογαριασμών"),
 "Enregistrements": ("Records", "Records", "Datensätze", "Registros", "Record", "Εγγραφές"),
 "Ajoutés en 30 jours": ("Added in 30 days", "Toegevoegd in 30 dagen", "In 30 Tagen hinzugefügt", "Añadidos en 30 días", "Aggiunti in 30 giorni", "Προστέθηκαν σε 30 ημέρες"),
 "Inscriptions": ("Sign-ups", "Inschrijvingen", "Registrierungen", "Registros", "Iscrizioni", "Εγγραφές"),
 "Comptes cumulés": ("Total accounts", "Totaal accounts", "Konten gesamt", "Cuentas acumuladas", "Account cumulati", "Σύνολο λογαριασμών"),
 "Comptes actifs": ("Active accounts", "Actieve accounts", "Aktive Konten", "Cuentas activas", "Account attivi", "Ενεργοί λογαριασμοί"),
 "Statistiques": ("Statistics", "Statistieken", "Statistiken", "Estadísticas", "Statistiche", "Στατιστικά"),
 "Aucune donnée.": ("No data.", "Geen gegevens.", "Keine Daten.", "Sin datos.", "Nessun dato.", "Δεν υπάρχουν δεδομένα."),
 "Non renseigné": ("Not specified", "Niet ingevuld", "Nicht angegeben", "Sin indicar", "Non indicato", "Δεν συμπληρώθηκε"),
 "Mois": ("Month", "Maand", "Monat", "Mes", "Mese", "Μήνας"),
 "Pleins et recharges": ("Fill-ups and charging", "Tankbeurten en laadbeurten", "Tankungen und Ladevorgänge", "Repostajes y recargas", "Rifornimenti e ricariche", "Ανεφοδιασμοί και φορτίσεις"),
 "Relevés kilométriques": ("Mileage readings", "Kilometerstanden", "Kilometerstände", "Lecturas de kilometraje", "Letture chilometriche", "Ενδείξεις χιλιομέτρων"),
 "Entretiens": ("Services", "Onderhoudsbeurten", "Wartungen", "Mantenimientos", "Manutenzioni", "Συντηρήσεις"),
 "Interventions (factures garage)": ("Repairs (garage invoices)", "Herstellingen (garagefacturen)", "Reparaturen (Werkstattrechnungen)", "Intervenciones (facturas de taller)", "Interventi (fatture officina)", "Επισκευές (τιμολόγια συνεργείου)"),
 "Dépenses": ("Expenses", "Uitgaven", "Ausgaben", "Gastos", "Spese", "Έξοδα"),
 "Documents": ("Documents", "Documenten", "Dokumente", "Documentos", "Documenti", "Έγγραφα"),
 "Rappels": ("Reminders", "Herinneringen", "Erinnerungen", "Recordatorios", "Promemoria", "Υπενθυμίσεις"),
 "Pneus": ("Tyres", "Banden", "Reifen", "Neumáticos", "Pneumatici", "Ελαστικά"),
 "Cartes carburant": ("Fuel cards", "Tankkaarten", "Tankkarten", "Tarjetas de combustible", "Carte carburante", "Κάρτες καυσίμων"),
 "Financements": ("Financing", "Financieringen", "Finanzierungen", "Financiaciones", "Finanziamenti", "Χρηματοδοτήσεις"),
 "Profils fiscaux (déductibilité)": ("Tax profiles (deductibility)", "Fiscale profielen (aftrekbaarheid)", "Steuerprofile (Absetzbarkeit)", "Perfiles fiscales (deducibilidad)", "Profili fiscali (deducibilità)", "Φορολογικά προφίλ (εκπεστέο)"),
 "Ventes de véhicules": ("Vehicle sales", "Voertuigverkopen", "Fahrzeugverkäufe", "Ventas de vehículos", "Vendite di veicoli", "Πωλήσεις οχημάτων"),
 "Locations": ("Rentals", "Verhuringen", "Vermietungen", "Alquileres", "Noleggi", "Μισθώσεις"),
 "VTC / taxi": ("Ride-hailing / taxi", "VTC / taxi", "Fahrdienst / Taxi", "VTC / taxi", "NCC / taxi", "Μεταφορά επιβατών / ταξί"),
}
LANGS = ("en", "nl", "de", "es", "it", "el")


def q(x):
    return '"' + x.replace("\\", "\\\\").replace('"', '\\"') + '"'


racine = sys.argv[1]
for lang in ("fr",) + LANGS:
    chemin = f"{racine}/locale/{lang}/LC_MESSAGES/django.po"
    po = polib.pofile(chemin)
    existants = {e.msgid for e in po if not e.msgctxt}
    bloc = []
    for msgid, trad in T.items():
        if msgid in existants:
            continue
        msgstr = msgid if lang == "fr" else trad[LANGS.index(lang)]
        drapeau = "#, python-format\n" if "%(" in msgid else ""
        bloc.append(f"\n#: particulier/statistiques.py\n{drapeau}msgid {q(msgid)}\nmsgstr {q(msgstr)}\n")
    if bloc:
        with open(chemin, "a", encoding="utf-8") as f:
            f.write("".join(bloc))
    polib.pofile(chemin).save_as_mofile(f"/tmp/verif_{lang}.mo")
    print(lang, len(bloc), "ajoutées")
