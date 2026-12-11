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
                var pret = Tesseract.createWorker(LANGUES[langue] || "eng", 1, {
                    logger: function (m) { if (progression.actif) { progression.actif(m); } },
                    errorHandler: function (e) { if (window.console) { console.error("Lecture ticket :", e); } }
                });
                // Moteur bloqué (réseau, navigateur, sécurité) : erreur au bout de 2 minutes au lieu d'attendre sans fin
                // Ticket = une seule colonne de texte : mode « bloc uniforme » (les montants alignés à droite
                // sont lus sur la même ligne que leur libellé : « Volume 10.53 l », « TOTAL € 20.02 »)
                pret = pret.then(function (w) {
                    return w.setParameters({tessedit_pageseg_mode: "6", preserve_interword_spaces: "1"})
                        .then(function () { return w; });
                });
                return Promise.race([pret, new Promise(function (_ok, ko) {
                    setTimeout(function () { ko(new Error("delai")); }, 120000);
                })]);
            });
            travailleur.catch(function () { travailleur = null; });
        }
        return travailleur;
    }

    // Noir et blanc par seuil local (moyenne du voisinage) : ticket plié, pâle ou mal éclairé redevient lisible
    // pour la lecture optique (testé : les lignes « 21,11 l 1,728 EUR/l » passent d'illisibles à exactes)
    function binariser(ctx, w, h) {
        var img = ctx.getImageData(0, 0, w, h), d = img.data, n = w * h, gris = new Uint8Array(n), i, x, y;
        for (i = 0; i < n; i++) { gris[i] = (d[i * 4] * 299 + d[i * 4 + 1] * 587 + d[i * 4 + 2] * 114) / 1000; }
        var W = w + 1, integ = new Uint32Array(W * (h + 1));
        for (y = 1; y <= h; y++) {
            var ligne = 0;
            for (x = 1; x <= w; x++) {
                ligne += gris[(y - 1) * w + (x - 1)];
                integ[y * W + x] = integ[(y - 1) * W + x] + ligne;
            }
        }
        var k = Math.max(5, Math.round(w / 60));
        for (y = 0; y < h; y++) {
            var y0 = Math.max(0, y - k), y1 = Math.min(h, y + k + 1);
            for (x = 0; x < w; x++) {
                var x0 = Math.max(0, x - k), x1 = Math.min(w, x + k + 1);
                var somme = integ[y1 * W + x1] - integ[y0 * W + x1] - integ[y1 * W + x0] + integ[y0 * W + x0];
                var moyenne = somme / ((y1 - y0) * (x1 - x0));
                var v = gris[y * w + x] > moyenne - 12 ? 255 : 0;
                i = (y * w + x) * 4; d[i] = d[i + 1] = d[i + 2] = v; d[i + 3] = 255;
            }
        }
        ctx.putImageData(img, 0, 0);
    }

    // Photo réduite (1600 px max, JPEG) : envoi rapide et sous la limite de l'API ;
    // niveaux de gris pour la lecture dans le navigateur (plus rapide et plus net)
    function reduire(fichier, gris) {
        return new Promise(function (ok) {
            var img = new Image();
            img.onload = function () {
                var r = Math.min(1, (gris ? 2600 : 1600) / Math.max(img.width, img.height));
                var c = document.createElement("canvas");
                c.width = Math.round(img.width * r); c.height = Math.round(img.height * r);
                var ctx = c.getContext("2d");
                ctx.drawImage(img, 0, 0, c.width, c.height);
                if (gris) {
                    try { binariser(ctx, c.width, c.height); } catch (e) { /* navigateur ancien : photo en couleur */ }
                    c.toBlob(function (b) { ok(b || fichier); }, "image/png");
                    URL.revokeObjectURL(img.src);
                    return;
                }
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
            // Station + adresse dans le champ « station » (100 caractères), pays de la station (TVA)
            // (liste des stations : on choisit l'enseigne ; champ texte : enseigne + adresse)
            var station = [res.station, res.adresse].filter(Boolean).join(" – ").slice(0, 100);
            if (remplir(champs.station, station)) { lus.push(station); }
            else if (remplir(champs.station, res.station)) { lus.push(res.station + (res.adresse ? " (" + res.adresse + ")" : "")); }
            else if (res.adresse) { lus.push(res.adresse); }
            if (remplir(champs.pays, res.pays)) {
                var sp = document.getElementById(champs.pays); lus.push(sp.options[sp.selectedIndex].text);
            }
            message((lus.length ? T.lu + " " + lus.join(" · ") + ". " : "") + T.verifier, lus.length ? "#15803d" : "#b91c1c");

            // Ticket avec d'autres articles : AdBlue (lien pour l'enregistrer), boutique / lavage non comptés
            var infos = [];
            if (res.total_ticket && res.prix_total && Math.abs(res.total_ticket - res.prix_total) > 0.05) {
                infos.push(T.total_ticket + " " + nf(res.total_ticket, 2) + " €");
            }
            if (res.autres_montant) { infos.push(T.autres + " " + nf(res.autres_montant, 2) + " €"); }
            if (infos.length || res.adblue) {
                var p = document.createElement("p");
                p.style.cssText = "font-size:13px;margin-top:4px;color:#374151";
                if (res.adblue) {
                    p.appendChild(document.createTextNode(T.adblue + " " + nf(res.adblue.quantite, 2) + " L × "
                        + nf(res.adblue.prix_unitaire, 3) + " € = " + nf(res.adblue.montant, 2) + " €. "));
                    if (bloc.dataset.urlAdblue) {
                        var v = document.getElementById(champs.vehicule), d = document.getElementById(champs.date);
                        var params = new URLSearchParams({ticket: "1", litres: res.adblue.quantite, prix: res.adblue.montant});
                        if (v && v.value) { params.set("exemplaire", v.value); }
                        if (res.pays) { params.set("pays", res.pays); }
                        var jour = res.date || (d && d.value ? d.value.slice(0, 10) : "");
                        if (jour) { params.set("date", jour); }
                        var a = document.createElement("a");
                        a.href = bloc.dataset.urlAdblue + "?" + params.toString();
                        a.target = "_blank"; a.rel = "noopener";
                        a.textContent = T.adblue_lien + " ↗";
                        a.style.cssText = "color:#1d4ed8;text-decoration:underline;font-weight:600";
                        p.appendChild(a);
                        p.appendChild(document.createTextNode(" "));
                    }
                }
                if (infos.length) { p.appendChild(document.createTextNode(infos.join(" · "))); }
                var ancien = bloc.querySelector(".lecture-infos");
                if (ancien) { ancien.remove(); }
                p.className = "lecture-infos";
                etat.after(p);
            }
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
                        var texteLu = (r && r.data && r.data.text) || "";
                        if (window.console) { console.info("Lecture ticket — texte lu :\n" + texteLu); }
                        var d = new FormData(); d.append("texte", texteLu);
                        return envoyer(d);
                        });
                })
                .then(appliquer)
                .catch(function (e) {
                    if (window.console) { console.error("Lecture ticket :", e); }
                    message(T.erreur, "#b91c1c");
                })
                .finally(function () { input.value = ""; });
        });
    }

    function demarrer() { document.querySelectorAll(".lecture-ticket").forEach(init); }
    if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", demarrer); } else { demarrer(); }
})();
