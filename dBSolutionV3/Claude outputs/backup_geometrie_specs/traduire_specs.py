# -*- coding: utf-8 -*-
import sys, polib
T = {
 "Valeurs constructeur et tolérances": ("Manufacturer values and tolerances","Fabriekswaarden en toleranties","Herstellerwerte und Toleranzen","Valores del fabricante y tolerancias","Valori del costruttore e tolleranze","Τιμές κατασκευαστή και ανοχές"),
 "Valeurs enregistrées": ("Saved values","Opgeslagen waarden","Gespeicherte Werte","Valores guardados","Valori registrati","Αποθηκευμένες τιμές"),
 "Récupérer les valeurs constructeur": ("Get manufacturer values","Fabriekswaarden ophalen","Herstellerwerte abrufen","Obtener los valores del fabricante","Recupera i valori del costruttore","Ανάκτηση τιμών κατασκευαστή"),
 "Valeurs constructeur": ("Manufacturer values","Fabriekswaarden","Herstellerwerte","Valores del fabricante","Valori del costruttore","Τιμές κατασκευαστή"),
 "Retirer les valeurs constructeur": ("Remove manufacturer values","Fabriekswaarden verwijderen","Herstellerwerte entfernen","Quitar los valores del fabricante","Rimuovi i valori del costruttore","Αφαίρεση τιμών κατασκευαστή"),
 "Angles en degrés ; pincement par roue, positif = roue pincée, négatif = ouverture. Valeurs issues des manuels constructeurs publics : vérifiez la révision en vigueur.": (
   "Angles in degrees; toe per wheel, positive = toe-in, negative = toe-out. Values taken from public manufacturer manuals: check the current revision.",
   "Hoeken in graden; toespoor per wiel, positief = toe-in, negatief = toe-out. Waarden uit openbare handleidingen van de fabrikant: controleer de geldende revisie.",
   "Winkel in Grad; Spur je Rad, positiv = Vorspur, negativ = Nachspur. Werte aus öffentlichen Herstellerhandbüchern: geltende Revision prüfen.",
   "Ángulos en grados; convergencia por rueda, positivo = convergencia, negativo = divergencia. Valores de los manuales públicos del fabricante: compruebe la revisión vigente.",
   "Angoli in gradi; convergenza per ruota, positivo = convergente, negativo = divergente. Valori tratti dai manuali pubblici del costruttore: verificare la revisione in vigore.",
   "Γωνίες σε μοίρες· σύγκλιση ανά τροχό, θετική = σύγκλιση, αρνητική = απόκλιση. Τιμές από δημόσια εγχειρίδια κατασκευαστή: ελέγξτε την ισχύουσα αναθεώρηση."),
 "Recherche des valeurs constructeur…": ("Looking up manufacturer values…","Fabriekswaarden opzoeken…","Herstellerwerte werden gesucht…","Buscando los valores del fabricante…","Ricerca dei valori del costruttore…","Αναζήτηση τιμών κατασκευαστή…"),
 "Impossible de récupérer les valeurs constructeur.": ("Unable to get manufacturer values.","Fabriekswaarden konden niet worden opgehaald.","Herstellerwerte konnten nicht abgerufen werden.","No se pudieron obtener los valores del fabricante.","Impossibile recuperare i valori del costruttore.","Αδυναμία ανάκτησης τιμών κατασκευαστή."),
 "Angle": ("Angle","Hoek","Winkel","Ángulo","Angolo","Γωνία"),
 "Min.": ("Min.","Min.","Min.","Mín.","Min.","Ελάχ."),
 "Nominal": ("Nominal","Nominaal","Nennwert","Nominal","Nominale","Ονομαστική"),
 "Max.": ("Max.","Max.","Max.","Máx.","Max.","Μέγ."),
 "Écart G/D max.": ("Max. L/R difference","Max. verschil L/R","Max. Differenz L/R","Diferencia I/D máx.","Differenza S/D max.","Μέγ. διαφορά Α/Δ"),
 "Source": ("Source","Bron","Quelle","Fuente","Fonte","Πηγή"),
 "À vérifier": ("To be checked","Te controleren","Zu prüfen","Por verificar","Da verificare","Προς επαλήθευση"),
 "hors tolérance": ("out of tolerance","buiten tolerantie","außerhalb der Toleranz","fuera de tolerancia","fuori tolleranza","εκτός ανοχής"),
 "dans la tolérance": ("within tolerance","binnen tolerantie","innerhalb der Toleranz","dentro de tolerancia","entro la tolleranza","εντός ανοχής"),
 "Constructeur": ("Manufacturer","Fabrikant","Hersteller","Fabricante","Costruttore","Κατασκευαστής"),
 "Les valeurs constructeur seront retirées à l’enregistrement.": ("Manufacturer values will be removed when saving.","De fabriekswaarden worden bij het opslaan verwijderd.","Die Herstellerwerte werden beim Speichern entfernt.","Los valores del fabricante se quitarán al guardar.","I valori del costruttore saranno rimossi al salvataggio.","Οι τιμές κατασκευαστή θα αφαιρεθούν κατά την αποθήκευση."),
 "Ces valeurs seront enregistrées avec la géométrie.": ("These values will be saved with the alignment.","Deze waarden worden met de uitlijning opgeslagen.","Diese Werte werden mit der Achsvermessung gespeichert.","Estos valores se guardarán con la alineación.","Questi valori saranno registrati con l'assetto.","Αυτές οι τιμές θα αποθηκευτούν με τη γεωμετρία."),
 "Carrossage avant": ("Front camber","Wielvlucht voor","Sturz vorne","Caída delantera","Campanatura anteriore","Κάμπερ εμπρός"),
 "Carrossage arrière": ("Rear camber","Wielvlucht achter","Sturz hinten","Caída trasera","Campanatura posteriore","Κάμπερ πίσω"),
 "Chasse": ("Caster","Naloop","Nachlauf","Avance","Incidenza","Κάστερ"),
 "Pincement avant (par roue)": ("Front toe (per wheel)","Toespoor voor (per wiel)","Spur vorne (je Rad)","Convergencia delantera (por rueda)","Convergenza anteriore (per ruota)","Σύγκλιση εμπρός (ανά τροχό)"),
 "Pincement arrière (par roue)": ("Rear toe (per wheel)","Toespoor achter (per wiel)","Spur hinten (je Rad)","Convergencia trasera (por rueda)","Convergenza posteriore (per ruota)","Σύγκλιση πίσω (ανά τροχό)"),
 "Angle de poussée": ("Thrust angle","Stuwhoek","Fahrachswinkel","Ángulo de empuje","Angolo di spinta","Γωνία ώθησης"),
 "Angle de pivot": ("Steering axis inclination","Fuseehoek","Spreizung","Ángulo de salida","Inclinazione del montante","Κλίση άξονα διεύθυνσης"),
 "Écart de carrossage avant G/D": ("Front camber difference L/R","Verschil wielvlucht voor L/R","Sturzdifferenz vorne L/R","Diferencia de caída delantera I/D","Differenza di campanatura anteriore S/D","Διαφορά κάμπερ εμπρός Α/Δ"),
 "Écart de carrossage arrière G/D": ("Rear camber difference L/R","Verschil wielvlucht achter L/R","Sturzdifferenz hinten L/R","Diferencia de caída trasera I/D","Differenza di campanatura posteriore S/D","Διαφορά κάμπερ πίσω Α/Δ"),
 "Écart de chasse G/D": ("Caster difference L/R","Verschil naloop L/R","Nachlaufdifferenz L/R","Diferencia de avance I/D","Differenza di incidenza S/D","Διαφορά κάστερ Α/Δ"),
 "Écart de pincement avant G/D": ("Front toe difference L/R","Verschil toespoor voor L/R","Spurdifferenz vorne L/R","Diferencia de convergencia delantera I/D","Differenza di convergenza anteriore S/D","Διαφορά σύγκλισης εμπρός Α/Δ"),
 "Écart de pincement arrière G/D": ("Rear toe difference L/R","Verschil toespoor achter L/R","Spurdifferenz hinten L/R","Diferencia de convergencia trasera I/D","Differenza di convergenza posteriore S/D","Διαφορά σύγκλισης πίσω Α/Δ"),
 "Mesures et valeurs constructeur": ("Measurements and manufacturer values","Metingen en fabriekswaarden","Messwerte und Herstellerwerte","Mediciones y valores del fabricante","Misure e valori del costruttore","Μετρήσεις και τιμές κατασκευαστή"),
 "Côté": ("Side","Zijde","Seite","Lado","Lato","Πλευρά"),
 "Mesure": ("Measurement","Meting","Messwert","Medición","Misura","Μέτρηση"),
 "Résultat": ("Result","Resultaat","Ergebnis","Resultado","Risultato","Αποτέλεσμα"),
 "Gauche": ("Left","Links","Links","Izquierda","Sinistra","Αριστερά"),
 "Droite": ("Right","Rechts","Rechts","Derecha","Destra","Δεξιά"),
 "OK": ("OK","OK","OK","OK","OK","OK"),
 "Hors tolérance": ("Out of tolerance","Buiten tolerantie","Außerhalb der Toleranz","Fuera de tolerancia","Fuori tolleranza","Εκτός ανοχής"),
 "Aucune valeur constructeur publiée n'est disponible pour ce véhicule dans le référentiel (seules les données des manuels constructeurs publics sont intégrées).": (
   "No published manufacturer values are available for this vehicle in the reference data (only data from public manufacturer manuals is included).",
   "Er zijn geen gepubliceerde fabriekswaarden voor dit voertuig in de referentiegegevens (alleen gegevens uit openbare handleidingen van fabrikanten zijn opgenomen).",
   "Für dieses Fahrzeug sind keine veröffentlichten Herstellerwerte im Referenzbestand verfügbar (nur Daten aus öffentlichen Herstellerhandbüchern sind enthalten).",
   "No hay valores del fabricante publicados para este vehículo en la referencia (solo se incluyen datos de manuales públicos de fabricantes).",
   "Nessun valore del costruttore pubblicato è disponibile per questo veicolo nel riferimento (sono inclusi solo i dati dei manuali pubblici dei costruttori).",
   "Δεν υπάρχουν δημοσιευμένες τιμές κατασκευαστή για αυτό το όχημα στα δεδομένα αναφοράς (περιλαμβάνονται μόνο δεδομένα από δημόσια εγχειρίδια κατασκευαστών)."),
}
LANGS = ("en","nl","de","es","it","el")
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
        bloc.append(f"\n#: maintenance/autres_interventions/geometrie/specs/__init__.py\nmsgid {q(msgid)}\nmsgstr {q(msgstr)}\n")
    if bloc:
        with open(chemin, "a", encoding="utf-8") as f:
            f.write("".join(bloc))
    po = polib.pofile(chemin)
    po.save_as_mofile(f"/tmp/verif_{lang}.mo")
    print(lang, len(bloc), "ajoutées")
