/*
 * Lecture d'un ticket carburant / recharge ou d'une photo de la pompe / borne → remplit le formulaire.
 * Bloc : <div class="lecture-ticket" data-url data-type="fuel|recharge" data-champs='{"quantite":"id_litres",…}'>
 * Moteur : API Claude côté serveur si elle est configurée, sinon Tesseract.js dans le navigateur.
 */
(function () {
    "use strict";
    var TESSERACT = "https://cdn.jsdelivr.net/npm/tesseract.js@5/dist/tesseract.min.js";
    // Une seule langue (deux fois moins à télécharger et lecture plus rapide) ; grec + anglais pour les lettres latines
    var LANGUES = {fr: "fra", nl: "nld", de: "deu", it: "ita", es: "spa", el: "ell+eng", en: "eng"};
    var travailleur = null;   // moteur Tesseract gardé en mémoire : la 2e photo est lue sans rechargement

    function chargerTesseract() {
        return new Promise(function (ok, ko) {
            if (window.Tesseract) { return ok(window.Tesseract); }
            var s = document.createElement("script");
            s.src = TESSERACT; s.onload = function () { ok(window.Tesseract); }; s.onerror = ko;
            document.head.appendChild(s);
        });
    }

    // Moteur de lecture préparé une seule fois (téléchargement mis en cache par le navigateur)
    function preparerTravailleur(langue, progression) {
        if (!travailleur) {
            travailleur = chargerTesseract().then(function (Tesseract) {
                return Tesseract.createWorker(LANGUES[langue] || "eng", 1, {
                    logger: function (m) { if (progression.actif) { progression.actif(m); } }
                });
            });
            travailleur.catch(function () { travailleur = null; });
        }
        return travailleur;
    }

    // Photo réduite (1600 px max, JPEG) : envoi rapide et sous la limite de l'API ;
    // niveaux de gris pour la lecture dans le navigateur (plus rapide et plus net)
    function reduire(fichier, gris) {
        return new Promise(function (ok) {
            var img = new Image();
            img.onload = function () {
                var r = Math.min(1, 1600 / Math.max(img.width, img.height));
                var c = document.createElement("canvas");
                c.width = Math.round(img.width * r); c.height = Math.round(img.height * r);
                var ctx = c.getContext("2d");
                if (gris) { ctx.filter = "grayscale(1) contrast(1.4)"; }
                ctx.drawImage(img, 0, 0, c.width, c.height);
                c.toBlob(function (b) { ok(b || fichier); }, "image/jpeg", 0.88);
                URL.revokeObjectURL(img.src);
            };
            img.onerror = function () { ok(fichier); };
            img.src = URL.createObjectURL(fichier);
        });
    }

    function csrf(bloc) {
        var f = bloc.closest("form"), i = f && f.querySelector("[name=csrfmiddlewaretoken]");
        return i ? i.value : "";
    }

    function remplir(id, valeur) {
        var el = id && document.getElementById(id);
        if (!el || valeur === null || valeur === undefined || valeur === "") { return false; }
        if (el.tagName === "SELECT" && !Array.prototype.some.call(el.options, function (o) { return o.value === String(valeur); })) {
            return false;
        }
        if (el.type === "datetime-local" && /^\d{4}-\d{2}-\d{2}$/.test(valeur)) {
            valeur = valeur + "T" + ((el.value || "").split("T")[1] || "12:00");
        }
        el.value = valeur;
        el.dispatchEvent(new Event("input", {bubbles: true}));
        el.dispatchEvent(new Event("change", {bubbles: true}));
        el.style.boxShadow = "0 0 0 3px #86efac";
        setTimeout(function () { el.style.boxShadow = ""; }, 4000);
        return true;
    }

    function init(bloc) {
        var input = bloc.querySelector("input[type=file]"), etat = bloc.querySelector(".lecture-etat");
        var champs = JSON.parse(bloc.dataset.champs || "{}"), T = JSON.parse(bloc.dataset.textes || "{}");
        var langue = (document.documentElement.lang || "fr").slice(0, 2);
        var nf = function (v, d) { return Number(v).toLocaleString(langue, {minimumFractionDigits: d, maximumFractionDigits: d}); };
        function message(txt, couleur) { etat.textContent = txt; etat.style.color = couleur || "#374151"; }
        var progression = {actif: null};
        var infoServeur = null;
        function info() {
            if (!infoServeur) {
                infoServeur = fetch(bloc.dataset.url, {credentials: "same-origin"}).then(function (r) { return r.json(); });
                infoServeur.catch(function () { infoServeur = null; });
            }
            return infoServeur;
        }
        // Dès que l'utilisateur touche le bouton photo : le moteur se télécharge pendant qu'il prend la photo
        bloc.querySelector("label").addEventListener("pointerdown", function () {
            info().then(function (i) { if (!i.claude) { preparerTravailleur(langue, progression); } }).catch(function () {});
        }, {once: true});

        function envoyer(donnees) {
            donnees.append("type", bloc.dataset.type);
            return fetch(bloc.dataset.url, {method: "POST", body: donnees, credentials: "same-origin",
                                            headers: {"X-CSRFToken": csrf(bloc)}})
                .then(function (r) { return r.json(); });
        }

        function appliquer(res) {
            if (!res.ok) { message(res.erreur || T.rien, "#b91c1c"); return; }
            var lus = [];
            if (remplir(champs.quantite, res.quantite)) { lus.push(nf(res.quantite, 2) + (bloc.dataset.type === "recharge" ? " kWh" : " L")); }
            if (remplir(champs.prix_total, res.prix_total)) { lus.push(nf(res.prix_total, 2) + " €"); }
            if (res.prix_unitaire) { lus.push(nf(res.prix_unitaire, 3) + (bloc.dataset.type === "recharge" ? " €/kWh" : " €/L")); }
            if (remplir(champs.date, res.date)) { lus.push(res.date.split("-").reverse().join("/")); }
            if (remplir(champs.carburant, res.carburant)) {
                var s = document.getElementById(champs.carburant); lus.push(s.options[s.selectedIndex].text);
            }
            if (remplir(champs.station, res.station)) { lus.push(res.station); }
            message((lus.length ? T.lu + " " + lus.join(" · ") + ". " : "") + T.verifier, lus.length ? "#15803d" : "#b91c1c");
        }

        input.addEventListener("change", function () {
            var fichier = input.files && input.files[0];
            if (!fichier) { return; }
            message(T.lecture);
            info()
                .then(function (info) {
                    if (info.claude) {
                        return reduire(fichier).then(function (img) {
                            var d = new FormData(); d.append("image", img, "ticket.jpg");
                            return envoyer(d);
                        });
                    }
                    message(T.lecture_locale);
                    progression.actif = function (m) {
                        var p = Math.round((m.progress || 0) * 100);
                        if (m.status === "recognizing text") { message((T.lecture_texte || T.lecture).replace("{p}", p)); }
                        else if (/load|download/i.test(m.status || "") && p > 0 && p < 100) {
                            message((T.telechargement || T.lecture_locale).replace("{p}", p));
                        }
                    };
                    return Promise.all([preparerTravailleur(langue, progression), reduire(fichier, true)])
                        .then(function (res) { return res[0].recognize(res[1]); })
                        .then(function (r) {
                        var d = new FormData(); d.append("texte", (r && r.data && r.data.text) || "");
                        return envoyer(d);
                        });
                })
                .then(appliquer)
                .catch(function () { message(T.erreur, "#b91c1c"); })
                .finally(function () { input.value = ""; });
        });
    }

    function demarrer() { document.querySelectorAll(".lecture-ticket").forEach(init); }
    if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", demarrer); } else { demarrer(); }
})();
