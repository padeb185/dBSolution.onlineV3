# -*- coding: utf-8 -*-
import sys
import polib

# msgid : (en, nl, de, es, it, el)
T = {
 "Réglages d'origine (géométrie)": ("Factory settings (alignment)", "Fabrieksinstellingen (uitlijning)", "Werkseinstellungen (Achsvermessung)", "Reglajes de origen (alineación)", "Regolazioni di fabbrica (assetto)", "Εργοστασιακές ρυθμίσεις (γεωμετρία)"),
 "sur %(total)s : véhicules du référentiel pour lesquels des valeurs constructeur et des tolérances sont disponibles.": ("out of %(total)s: reference vehicles for which manufacturer values and tolerances are available.", "van %(total)s: referentievoertuigen waarvoor fabriekswaarden en toleranties beschikbaar zijn.", "von %(total)s: Referenzfahrzeuge, für die Herstellerwerte und Toleranzen verfügbar sind.", "de %(total)s: vehículos de referencia con valores del fabricante y tolerancias disponibles.", "su %(total)s: veicoli di riferimento per cui sono disponibili valori del costruttore e tolleranze.", "από %(total)s: οχήματα αναφοράς με διαθέσιμες τιμές κατασκευαστή και ανοχές."),
 "Toutes les marques": ("All makes", "Alle merken", "Alle Marken", "Todas las marcas", "Tutte le marche", "Όλες οι μάρκες"),
 "Recherche": ("Search", "Zoeken", "Suche", "Búsqueda", "Ricerca", "Αναζήτηση"),
 "Modèle, génération, version…": ("Model, generation, version…", "Model, generatie, versie…", "Modell, Generation, Version…", "Modelo, generación, versión…", "Modello, generazione, versione…", "Μοντέλο, γενιά, έκδοση…"),
 "Uniquement les modèles présents dans l'atelier": ("Only models present in the workshop", "Alleen modellen in de werkplaats", "Nur Modelle in der Werkstatt", "Solo los modelos presentes en el taller", "Solo i modelli presenti in officina", "Μόνο μοντέλα που υπάρχουν στο συνεργείο"),
 "Filtrer": ("Filter", "Filteren", "Filtern", "Filtrar", "Filtra", "Φιλτράρισμα"),
 "Génération": ("Generation", "Generatie", "Generation", "Generación", "Generazione", "Γενιά"),
 "Fiche": ("Sheet", "Fiche", "Datenblatt", "Ficha", "Scheda", "Καρτέλα"),
 "Versions couvertes": ("Versions covered", "Gedekte versies", "Abgedeckte Versionen", "Versiones cubiertas", "Versioni coperte", "Καλυπτόμενες εκδόσεις"),
 "Véhicules de l'atelier": ("Workshop vehicles", "Voertuigen van de werkplaats", "Fahrzeuge der Werkstatt", "Vehículos del taller", "Veicoli dell'officina", "Οχήματα του συνεργείου"),
 "phase": ("phase", "fase", "Phase", "fase", "fase", "φάση"),
 "Aucune version dans le référentiel": ("No version in the reference data", "Geen versie in de referentiegegevens", "Keine Version im Referenzbestand", "Ninguna versión en la referencia", "Nessuna versione nel riferimento", "Καμία έκδοση στα δεδομένα αναφοράς"),
 "Constructeur": ("Manufacturer", "Fabrikant", "Hersteller", "Fabricante", "Costruttore", "Κατασκευαστής"),
 "Voir": ("View", "Bekijken", "Ansehen", "Ver", "Vedi", "Προβολή"),
 "Aucune fiche ne correspond aux filtres.": ("No sheet matches the filters.", "Geen fiche komt overeen met de filters.", "Kein Datenblatt entspricht den Filtern.", "Ninguna ficha corresponde a los filtros.", "Nessuna scheda corrisponde ai filtri.", "Καμία καρτέλα δεν ταιριάζει στα φίλτρα."),
 "« Constructeur » : valeurs reprises d'un document publié par le constructeur. « À vérifier » : valeurs incomplètes ou reprises d'une source secondaire, à contrôler sur la documentation du constructeur.": ("“Manufacturer”: values taken from a document published by the manufacturer. “To be checked”: incomplete values or values from a secondary source, to be checked against the manufacturer's documentation.", "„Fabrikant”: waarden uit een document van de fabrikant. „Te controleren”: onvolledige waarden of waarden uit een secundaire bron, te controleren in de documentatie van de fabrikant.", "„Hersteller“: Werte aus einem vom Hersteller veröffentlichten Dokument. „Zu prüfen“: unvollständige Werte oder Werte aus einer Sekundärquelle, anhand der Herstellerdokumentation zu prüfen.", "«Fabricante»: valores de un documento publicado por el fabricante. «Por verificar»: valores incompletos o de una fuente secundaria, a comprobar en la documentación del fabricante.", "«Costruttore»: valori tratti da un documento pubblicato dal costruttore. «Da verificare»: valori incompleti o da fonte secondaria, da controllare sulla documentazione del costruttore.", "«Κατασκευαστής»: τιμές από έγγραφο του κατασκευαστή. «Προς επαλήθευση»: ελλιπείς τιμές ή τιμές από δευτερογενή πηγή, προς έλεγχο στην τεκμηρίωση του κατασκευαστή."),
 "Réglages d'origine": ("Factory settings", "Fabrieksinstellingen", "Werkseinstellungen", "Reglajes de origen", "Regolazioni di fabbrica", "Εργοστασιακές ρυθμίσεις"),
 "Autres fiches pour cette génération": ("Other sheets for this generation", "Andere fiches voor deze generatie", "Weitere Datenblätter für diese Generation", "Otras fichas para esta generación", "Altre schede per questa generazione", "Άλλες καρτέλες για αυτή τη γενιά"),
 "Géométries": ("Alignments", "Uitlijningen", "Achsvermessungen", "Alineaciones", "Assetti", "Γεωμετρίες"),
 "Nouveau contrôle": ("New check", "Nieuwe controle", "Neue Prüfung", "Nuevo control", "Nuovo controllo", "Νέος έλεγχος"),
 "Aucun véhicule de l'atelier ne correspond à cette fiche.": ("No workshop vehicle matches this sheet.", "Geen voertuig van de werkplaats komt overeen met deze fiche.", "Kein Werkstattfahrzeug entspricht diesem Datenblatt.", "Ningún vehículo del taller corresponde a esta ficha.", "Nessun veicolo dell'officina corrisponde a questa scheda.", "Κανένα όχημα του συνεργείου δεν αντιστοιχεί σε αυτή την καρτέλα."),
 "Retour à la liste des réglages d'origine": ("Back to the factory settings list", "Terug naar de lijst met fabrieksinstellingen", "Zurück zur Liste der Werkseinstellungen", "Volver a la lista de reglajes de origen", "Torna all'elenco delle regolazioni di fabbrica", "Επιστροφή στη λίστα εργοστασιακών ρυθμίσεων"),
 "Liste des véhicules ayant des réglages d'origine": ("Vehicles with factory settings", "Voertuigen met fabrieksinstellingen", "Fahrzeuge mit Werkseinstellungen", "Vehículos con reglajes de origen", "Veicoli con regolazioni di fabbrica", "Οχήματα με εργοστασιακές ρυθμίσεις"),
 "Remarques": ("Remarks", "Opmerkingen", "Bemerkungen", "Observaciones", "Osservazioni", "Παρατηρήσεις"),
}
LANGS = ("en", "nl", "de", "es", "it", "el")
PLURIELS = [
    ("%(n)s fiche affichée", "%(n)s fiches affichées", {
        "en": ("%(n)s sheet shown", "%(n)s sheets shown"), "nl": ("%(n)s fiche weergegeven", "%(n)s fiches weergegeven"),
        "de": ("%(n)s Datenblatt angezeigt", "%(n)s Datenblätter angezeigt"),
        "es": ("%(n)s ficha mostrada", "%(n)s fichas mostradas"), "it": ("%(n)s scheda visualizzata", "%(n)s schede visualizzate"),
        "el": ("%(n)s καρτέλα εμφανίζεται", "%(n)s καρτέλες εμφανίζονται")}),
    ("+ %(n)s autre", "+ %(n)s autres", {
        "en": ("+ %(n)s other", "+ %(n)s others"), "nl": ("+ %(n)s andere", "+ %(n)s andere"),
        "de": ("+ %(n)s weitere", "+ %(n)s weitere"), "es": ("+ %(n)s más", "+ %(n)s más"),
        "it": ("+ %(n)s altra", "+ %(n)s altre"), "el": ("+ %(n)s ακόμη", "+ %(n)s ακόμη")}),
]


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
        bloc.append(f"\n#: maintenance/autres_interventions/geometrie/vues_specs.py\n{drapeau}msgid {q(msgid)}\nmsgstr {q(msgstr)}\n")
    for sing, plur, trads in PLURIELS:
        if sing in existants:
            continue
        a, b = (sing, plur) if lang == "fr" else trads[lang]
        bloc.append(f"\n#: maintenance/autres_interventions/geometrie/templates\n#, python-format\nmsgid {q(sing)}\n"
                    f"msgid_plural {q(plur)}\nmsgstr[0] {q(a)}\nmsgstr[1] {q(b)}\n")
    if bloc:
        with open(chemin, "a", encoding="utf-8") as f:
            f.write("".join(bloc))
    polib.pofile(chemin).save_as_mofile(f"/tmp/verif_{lang}.mo")
    print(lang, len(bloc), "ajoutées")
