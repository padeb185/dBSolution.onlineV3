# -*- coding: utf-8 -*-
import sys
import polib

# msgid : (en, nl, de, es, it, el)
T = {
 "Blanc": ("White", "Wit", "Weiß", "Blanco", "Bianco", "Λευκό"),
 "Blanc nacré": ("Pearl white", "Parelmoerwit", "Perlweiß", "Blanco perlado", "Bianco perlato", "Περλέ λευκό"),
 "Crème / ivoire": ("Cream / ivory", "Crème / ivoor", "Creme / Elfenbein", "Crema / marfil", "Crema / avorio", "Κρεμ / ελεφαντόδοντο"),
 "Beige": ("Beige", "Beige", "Beige", "Beige", "Beige", "Μπεζ"),
 "Argent": ("Silver", "Zilver", "Silber", "Plata", "Argento", "Ασημί"),
 "Gris clair": ("Light grey", "Lichtgrijs", "Hellgrau", "Gris claro", "Grigio chiaro", "Ανοιχτό γκρι"),
 "Gris": ("Grey", "Grijs", "Grau", "Gris", "Grigio", "Γκρι"),
 "Gris anthracite": ("Anthracite grey", "Antracietgrijs", "Anthrazitgrau", "Gris antracita", "Grigio antracite", "Γκρι ανθρακί"),
 "Noir": ("Black", "Zwart", "Schwarz", "Negro", "Nero", "Μαύρο"),
 "Bleu clair": ("Light blue", "Lichtblauw", "Hellblau", "Azul claro", "Azzurro", "Γαλάζιο"),
 "Bleu": ("Blue", "Blauw", "Blau", "Azul", "Blu", "Μπλε"),
 "Bleu foncé": ("Dark blue", "Donkerblauw", "Dunkelblau", "Azul oscuro", "Blu scuro", "Σκούρο μπλε"),
 "Turquoise": ("Turquoise", "Turkoois", "Türkis", "Turquesa", "Turchese", "Τιρκουάζ"),
 "Vert clair": ("Light green", "Lichtgroen", "Hellgrün", "Verde claro", "Verde chiaro", "Ανοιχτό πράσινο"),
 "Vert": ("Green", "Groen", "Grün", "Verde", "Verde", "Πράσινο"),
 "Vert olive": ("Olive green", "Olijfgroen", "Olivgrün", "Verde oliva", "Verde oliva", "Λαδί"),
 "Vert bouteille": ("Bottle green", "Flessengroen", "Flaschengrün", "Verde botella", "Verde bottiglia", "Σκούρο πράσινο μπουκαλιού"),
 "Jaune": ("Yellow", "Geel", "Gelb", "Amarillo", "Giallo", "Κίτρινο"),
 "Orange": ("Orange", "Oranje", "Orange", "Naranja", "Arancione", "Πορτοκαλί"),
 "Rouge": ("Red", "Rood", "Rot", "Rojo", "Rosso", "Κόκκινο"),
 "Rouge foncé / bordeaux": ("Dark red / burgundy", "Donkerrood / bordeaux", "Dunkelrot / Bordeaux", "Rojo oscuro / burdeos", "Rosso scuro / bordeaux", "Σκούρο κόκκινο / μπορντό"),
 "Rose": ("Pink", "Roze", "Rosa", "Rosa", "Rosa", "Ροζ"),
 "Violet": ("Purple", "Paars", "Violett", "Violeta", "Viola", "Μωβ"),
 "Marron / brun": ("Brown", "Bruin", "Braun", "Marrón", "Marrone", "Καφέ"),
 "Bronze / cuivre": ("Bronze / copper", "Brons / koper", "Bronze / Kupfer", "Bronce / cobre", "Bronzo / rame", "Μπρονζέ / χάλκινο"),
 "Or": ("Gold", "Goud", "Gold", "Oro", "Oro", "Χρυσό"),
 "Autre / bicolore": ("Other / two-tone", "Andere / tweekleurig", "Andere / zweifarbig", "Otro / bicolor", "Altro / bicolore", "Άλλο / δίχρωμο"),
 "Unie (opaque)": ("Solid", "Uni (dekkend)", "Uni (deckend)", "Lisa (opaca)", "Pastello (coprente)", "Μονόχρωμο (αδιαφανές)"),
 "Métallisée": ("Metallic", "Metaalkleur", "Metallic", "Metalizada", "Metallizzata", "Μεταλλικό"),
 "Nacrée": ("Pearlescent", "Parelmoer", "Perleffekt", "Perlada", "Perlata", "Περλέ"),
 "Tricouche (métallisée ou nacrée)": ("Tri-coat (metallic or pearl)", "Drielaags (metaal of parelmoer)", "Dreischicht (Metallic oder Perleffekt)", "Tricapa (metalizada o perlada)", "Tristrato (metallizzata o perlata)", "Τριών στρώσεων (μεταλλικό ή περλέ)"),
 "Quadricouche": ("Four-coat", "Vierlaags", "Vierschicht", "Cuatricapa", "Quadristrato", "Τεσσάρων στρώσεων"),
 "Mate": ("Matte", "Mat", "Matt", "Mate", "Opaca", "Ματ"),
 "Spéciale": ("Special", "Speciaal", "Spezial", "Especial", "Speciale", "Ειδικό"),
 "Teinte": ("Shade", "Tint", "Farbton", "Tono", "Tinta", "Απόχρωση"),
 "Couleur (nom officiel)": ("Colour (official name)", "Kleur (officiële naam)", "Farbe (offizieller Name)", "Color (nombre oficial)", "Colore (nome ufficiale)", "Χρώμα (επίσημη ονομασία)"),
 "Code couleur constructeur": ("Manufacturer paint code", "Kleurcode fabrikant", "Farbcode des Herstellers", "Código de color del fabricante", "Codice colore del costruttore", "Κωδικός χρώματος κατασκευαστή"),
 "Sur l'étiquette constructeur (montant de porte, compartiment moteur ou carnet d'entretien).": ("On the manufacturer label (door pillar, engine bay or service book).", "Op het etiket van de fabrikant (deurstijl, motorruimte of onderhoudsboekje).", "Auf dem Herstelleretikett (Türsäule, Motorraum oder Serviceheft).", "En la etiqueta del fabricante (pilar de puerta, vano motor o libro de mantenimiento).", "Sull'etichetta del costruttore (montante porta, vano motore o libretto di manutenzione).", "Στην ετικέτα του κατασκευαστή (κολόνα πόρτας, χώρος κινητήρα ή βιβλίο σέρβις)."),
 "Couleurs de carrosserie d'origine": ("Original body colours", "Originele carrosseriekleuren", "Originale Karosseriefarben", "Colores de carrocería de origen", "Colori originali della carrozzeria", "Εργοστασιακά χρώματα αμαξώματος"),
 "sur %(total)s : code peinture, nom officiel du constructeur, teinte et finition.": ("out of %(total)s: paint code, manufacturer's official name, shade and finish.", "van %(total)s: lakcode, officiële naam van de fabrikant, tint en afwerking.", "von %(total)s: Lackcode, offizieller Herstellername, Farbton und Ausführung.", "de %(total)s: código de pintura, nombre oficial del fabricante, tono y acabado.", "su %(total)s: codice vernice, nome ufficiale del costruttore, tinta e finitura.", "από %(total)s: κωδικός βαφής, επίσημη ονομασία κατασκευαστή, απόχρωση και φινίρισμα."),
 "Tous les modèles": ("All models", "Alle modellen", "Alle Modelle", "Todos los modelos", "Tutti i modelli", "Όλα τα μοντέλα"),
 "Toutes les teintes": ("All shades", "Alle tinten", "Alle Farbtöne", "Todos los tonos", "Tutte le tinte", "Όλες οι αποχρώσεις"),
 "Code ou nom": ("Code or name", "Code of naam", "Code oder Name", "Código o nombre", "Codice o nome", "Κωδικός ή όνομα"),
 "Ex. PMNG, Stealth Gray": ("E.g. PMNG, Stealth Gray", "Bv. PMNG, Stealth Gray", "Z. B. PMNG, Stealth Gray", "Ej. PMNG, Stealth Gray", "Es. PMNG, Stealth Gray", "Π.χ. PMNG, Stealth Gray"),
 "Modèles": ("Models", "Modellen", "Modelle", "Modelos", "Modelli", "Μοντέλα"),
 "Code": ("Code", "Code", "Code", "Código", "Codice", "Κωδικός"),
 "Nom officiel": ("Official name", "Officiële naam", "Offizieller Name", "Nombre oficial", "Nome ufficiale", "Επίσημη ονομασία"),
 "Finition": ("Finish", "Afwerking", "Ausführung", "Acabado", "Finitura", "Φινίρισμα"),
 "Années": ("Years", "Jaren", "Jahre", "Años", "Anni", "Έτη"),
 "Aussi": ("Also", "Ook", "Auch", "También", "Anche", "Επίσης"),
 "Document": ("Document", "Document", "Dokument", "Documento", "Documento", "Έγγραφο"),
 "Aucune couleur ne correspond aux filtres.": ("No colour matches the filters.", "Geen kleur komt overeen met de filters.", "Keine Farbe entspricht den Filtern.", "Ningún color corresponde a los filtros.", "Nessun colore corrisponde ai filtri.", "Κανένα χρώμα δεν ταιριάζει στα φίλτρα."),
 "La teinte est un classement CarsCosts établi d'après le nom officiel ; l'aperçu de couleur est indicatif. Le code peinture figure en général sur l'étiquette constructeur (montant de porte, compartiment moteur ou carnet d'entretien).": ("The shade is a CarsCosts classification based on the official name; the colour preview is only indicative. The paint code is usually on the manufacturer label (door pillar, engine bay or service book).", "De tint is een CarsCosts-indeling op basis van de officiële naam; het kleurvoorbeeld is indicatief. De lakcode staat meestal op het etiket van de fabrikant (deurstijl, motorruimte of onderhoudsboekje).", "Der Farbton ist eine CarsCosts-Einteilung nach dem offiziellen Namen; die Farbvorschau ist unverbindlich. Der Lackcode steht meist auf dem Herstelleretikett (Türsäule, Motorraum oder Serviceheft).", "El tono es una clasificación de CarsCosts según el nombre oficial; la muestra de color es orientativa. El código de pintura suele figurar en la etiqueta del fabricante (pilar de puerta, vano motor o libro de mantenimiento).", "La tinta è una classificazione CarsCosts basata sul nome ufficiale; l'anteprima del colore è indicativa. Il codice vernice si trova di solito sull'etichetta del costruttore (montante porta, vano motore o libretto di manutenzione).", "Η απόχρωση είναι ταξινόμηση της CarsCosts με βάση την επίσημη ονομασία· η προεπισκόπηση χρώματος είναι ενδεικτική. Ο κωδικός βαφής βρίσκεται συνήθως στην ετικέτα του κατασκευαστή (κολόνα πόρτας, χώρος κινητήρα ή βιβλίο σέρβις)."),
 "Couleurs d'origine du modèle": ("Model's original colours", "Originele kleuren van het model", "Originalfarben des Modells", "Colores de origen del modelo", "Colori originali del modello", "Εργοστασιακά χρώματα του μοντέλου"),
 "Toutes les couleurs d'origine": ("All original colours", "Alle originele kleuren", "Alle Originalfarben", "Todos los colores de origen", "Tutti i colori originali", "Όλα τα εργοστασιακά χρώματα"),
 "Choisissez d’abord la marque, le modèle et la version.": ("First choose the make, model and version.", "Kies eerst het merk, het model en de versie.", "Wählen Sie zuerst Marke, Modell und Version.", "Elija primero la marca, el modelo y la versión.", "Scegli prima marca, modello e versione.", "Επιλέξτε πρώτα μάρκα, μοντέλο και έκδοση."),
 "Aucune couleur d’origine dans le référentiel pour ce modèle.": ("No original colour in the reference data for this model.", "Geen originele kleur in de referentiegegevens voor dit model.", "Keine Originalfarbe im Referenzbestand für dieses Modell.", "Ningún color de origen en la referencia para este modelo.", "Nessun colore originale nel riferimento per questo modello.", "Κανένα εργοστασιακό χρώμα στα δεδομένα αναφοράς για αυτό το μοντέλο."),
 "Impossible de charger les couleurs d’origine.": ("Unable to load the original colours.", "De originele kleuren konden niet worden geladen.", "Die Originalfarben konnten nicht geladen werden.", "No se pudieron cargar los colores de origen.", "Impossibile caricare i colori originali.", "Αδυναμία φόρτωσης των εργοστασιακών χρωμάτων."),
 "Couleur reprise : vérifiez le code sur l’étiquette du véhicule.": ("Colour filled in: check the code on the vehicle label.", "Kleur ingevuld: controleer de code op het etiket van het voertuig.", "Farbe übernommen: Code auf dem Fahrzeugetikett prüfen.", "Color aplicado: compruebe el código en la etiqueta del vehículo.", "Colore inserito: verifica il codice sull'etichetta del veicolo.", "Το χρώμα συμπληρώθηκε: ελέγξτε τον κωδικό στην ετικέτα του οχήματος."),
 "Cliquez sur une couleur pour remplir la teinte, le nom officiel et le code.": ("Click a colour to fill in the shade, official name and code.", "Klik op een kleur om tint, officiële naam en code in te vullen.", "Klicken Sie auf eine Farbe, um Farbton, offiziellen Namen und Code einzutragen.", "Haga clic en un color para rellenar el tono, el nombre oficial y el código.", "Fai clic su un colore per compilare tinta, nome ufficiale e codice.", "Κάντε κλικ σε ένα χρώμα για να συμπληρωθούν απόχρωση, επίσημη ονομασία και κωδικός."),
}
LANGS = ("en", "nl", "de", "es", "it", "el")
PLURIELS = [
    ("%(n)s couleur affichée", "%(n)s couleurs affichées", {
        "en": ("%(n)s colour shown", "%(n)s colours shown"), "nl": ("%(n)s kleur weergegeven", "%(n)s kleuren weergegeven"),
        "de": ("%(n)s Farbe angezeigt", "%(n)s Farben angezeigt"), "es": ("%(n)s color mostrado", "%(n)s colores mostrados"),
        "it": ("%(n)s colore visualizzato", "%(n)s colori visualizzati"),
        "el": ("%(n)s χρώμα εμφανίζεται", "%(n)s χρώματα εμφανίζονται")}),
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
        bloc.append(f"\n#: voiture/voiture_exemplaire/couleurs/__init__.py\n{drapeau}msgid {q(msgid)}\nmsgstr {q(msgstr)}\n")
    for sing, plur, trads in PLURIELS:
        if sing in existants:
            continue
        a, b = (sing, plur) if lang == "fr" else trads[lang]
        bloc.append(f"\n#: voiture/voiture_exemplaire/templates\n#, python-format\nmsgid {q(sing)}\n"
                    f"msgid_plural {q(plur)}\nmsgstr[0] {q(a)}\nmsgstr[1] {q(b)}\n" + (f"msgstr[2] {q(b)}\n" if lang == "es" else ""))
    if bloc:
        with open(chemin, "a", encoding="utf-8") as f:
            f.write("".join(bloc))
    polib.pofile(chemin).save_as_mofile(f"/tmp/verif_{lang}.mo")
    print(lang, len(bloc), "ajoutées")
