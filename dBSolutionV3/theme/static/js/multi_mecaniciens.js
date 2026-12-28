/*
 * Mode multi-mécaniciens : bloc ajouté automatiquement sous le temps de main-d'œuvre de chaque formulaire
 * d'intervention (champs temps_heures + temps_minutes) ou de la fiche main-d'œuvre (temps_minutes seul).
 * Envoie multi_mec-actif et multi_mec-N-{utilisateur,heures,minutes,role} ; le temps total est recalculé.
 * Traitement côté serveur : maindoeuvre/multi.py.
 */
(function () {
    "use strict";
    const CFG = window.MULTI_MEC;
    if (!CFG || !CFG.url) return;

    function init() {
        const minutes = document.querySelector('form input[name="temps_minutes"]');
        if (!minutes || minutes.dataset.multiMec) return;
        const form = minutes.form;
        if (!form || (form.method || "").toLowerCase() !== "post") return;
        const heures = form.querySelector('input[name="temps_heures"]');
        // Formulaires d'intervention (heures + minutes) ou fiche main-d'œuvre (minutes) uniquement
        if (!heures && window.location.pathname.indexOf("/maindoeuvre/") === -1) return;
        minutes.dataset.multiMec = "1";
        const T = CFG.textes;

        // Emplacement : après le bloc du champ minutes (ou du champ heures s'il le suit)
        const ancre = (minutes.closest("div") || minutes);
        const parentGrille = ancre.parentElement && getComputedStyle(ancre.parentElement).display === "grid" ? ancre.parentElement : null;
        const bloc = document.createElement("div");
        bloc.className = "multi-mec border border-blue-200 bg-blue-50 rounded p-3 my-3";
        if (parentGrille) bloc.style.gridColumn = "1 / -1";
        bloc.innerHTML =
            '<label class="inline-flex items-center gap-2 font-semibold">' +
            '<input type="checkbox" class="h-5 w-5 multi-mec-actif"> <span></span></label>' +
            '<input type="hidden" name="multi_mec-actif" value="0">' +
            '<div class="multi-mec-corps mt-3" style="display:none">' +
            '<p class="text-sm text-gray-600 mb-2 multi-mec-aide"></p>' +
            '<div class="overflow-x-auto"><table class="min-w-full text-sm"><thead><tr class="text-left">' +
            '<th class="py-1 pr-2 th-mec"></th><th class="py-1 pr-2 th-role"></th><th class="py-1 pr-2 th-h"></th><th class="py-1 pr-2 th-m"></th><th></th>' +
            '</tr></thead><tbody></tbody></table></div>' +
            '<div class="flex flex-wrap items-center gap-3 mt-2">' +
            '<button type="button" class="multi-mec-ajouter bg-white border border-blue-400 text-blue-800 px-3 py-1 rounded font-semibold"></button>' +
            '<span class="multi-mec-total font-semibold"></span></div></div>';
        if (parentGrille) parentGrille.appendChild(bloc);
        else ancre.parentElement.insertBefore(bloc, ancre.nextSibling);

        const caseActif = bloc.querySelector(".multi-mec-actif");
        const champActif = bloc.querySelector('input[name="multi_mec-actif"]');
        const corps = bloc.querySelector(".multi-mec-corps");
        const tbody = bloc.querySelector("tbody");
        bloc.querySelector("label span").textContent = T.titre;
        bloc.querySelector(".multi-mec-aide").textContent = T.aide;
        bloc.querySelector(".th-mec").textContent = T.mecanicien;
        bloc.querySelector(".th-role").textContent = T.role;
        bloc.querySelector(".th-h").textContent = T.heures;
        bloc.querySelector(".th-m").textContent = T.minutes;
        bloc.querySelector(".multi-mec-ajouter").textContent = "+ " + T.ajouter;

        let donnees = {mecaniciens: [], roles: [], moi: ""};
        let charge = false;          // liste des mécaniciens reçue
        let activationEnAttente = false;
        const C = "border rounded px-2 py-1 bg-white";

        function renumeroter() {
            Array.from(tbody.rows).forEach((tr, i) => {
                tr.querySelector("select.sel-mec").name = "multi_mec-" + i + "-utilisateur";
                tr.querySelector("select.sel-role").name = "multi_mec-" + i + "-role";
                tr.querySelector("input.in-h").name = "multi_mec-" + i + "-heures";
                tr.querySelector("input.in-m").name = "multi_mec-" + i + "-minutes";
            });
        }

        // Total = mécanicien principal (celui qui effectue la maintenance) + tous les auxiliaires
        function minutesLigne(tr) {
            return (parseInt(tr.querySelector("input.in-h").value, 10) || 0) * 60 + (parseInt(tr.querySelector("input.in-m").value, 10) || 0);
        }
        function total() {
            let t = 0;
            Array.from(tbody.rows).forEach(tr => { t += minutesLigne(tr); });
            return t;
        }
        // Ligne avec du temps mais sans mécanicien : signalée (le serveur l'ignorerait)
        function signalerLignesIncompletes() {
            Array.from(tbody.rows).forEach(tr => {
                const sel = tr.querySelector("select.sel-mec");
                const manque = !sel.value && minutesLigne(tr) > 0;
                sel.classList.toggle("border-red-600", manque);
                sel.classList.toggle("bg-red-50", manque);
            });
        }

        function majTotal() {
            if (!caseActif.checked) return;
            signalerLignesIncompletes();
            const t = total();
            bloc.querySelector(".multi-mec-total").textContent = T.total + " : " + Math.floor(t / 60) + "h" + String(t % 60).padStart(2, "0");
            if (heures) { heures.value = Math.floor(t / 60); minutes.value = t % 60; }
            else { minutes.value = t; }
            [heures, minutes].forEach(el => el && el.dispatchEvent(new Event("input", {bubbles: true})));
        }

        function ligne(valeurs) {
            const v = valeurs || {};
            const tr = document.createElement("tr");
            const optionsMec = ['<option value="">—</option>'].concat(donnees.mecaniciens.map(m =>
                '<option value="' + m.id + '">' + m.nom.replace(/</g, "&lt;") + (m.role ? " (" + m.role.replace(/</g, "&lt;") + ")" : "") + "</option>")).join("");
            const optionsRole = donnees.roles.map(r => '<option value="' + r.code + '">' + r.libelle.replace(/</g, "&lt;") + "</option>").join("");
            tr.innerHTML =
                '<td class="py-1 pr-2"><select class="sel-mec ' + C + '">' + optionsMec + "</select></td>" +
                '<td class="py-1 pr-2"><select class="sel-role ' + C + '">' + optionsRole + "</select></td>" +
                '<td class="py-1 pr-2"><input type="number" min="0" class="in-h w-20 ' + C + '"></td>' +
                '<td class="py-1 pr-2"><input type="number" min="0" max="59" class="in-m w-20 ' + C + '"></td>' +
                '<td class="py-1"><button type="button" class="suppr text-red-700 font-bold px-2" title="' + T.retirer + '">✕</button></td>';
            tr.querySelector("select.sel-mec").value = v.utilisateur || "";
            tr.querySelector("select.sel-role").value = v.role || "aide";
            const m = v.minutes || 0;
            tr.querySelector("input.in-h").value = m ? Math.floor(m / 60) : "";
            tr.querySelector("input.in-m").value = m ? m % 60 : "";
            tr.querySelectorAll("select, input").forEach(el => el.addEventListener("input", majTotal));
            tr.querySelectorAll("select").forEach(el => el.addEventListener("change", majTotal));
            tr.querySelector(".suppr").addEventListener("click", () => { tr.remove(); renumeroter(); majTotal(); });
            tbody.appendChild(tr);
            renumeroter();
        }

        function activer(on, initial) {
            if (on && !charge) {
                // Liste des mécaniciens pas encore reçue : activation dès qu'elle arrive
                activationEnAttente = true;
                caseActif.checked = true;
                return;
            }
            caseActif.checked = on;
            champActif.value = on ? "1" : "0";
            corps.style.display = on ? "" : "none";
            [heures, minutes].forEach(el => { if (el) { el.readOnly = on; el.classList.toggle("bg-gray-100", on); } });
            if (on && !tbody.rows.length && !initial) {
                // Première ligne : le mécanicien principal avec le temps déjà saisi, puis une ligne vide
                const deja = (heures ? (parseInt(heures.value, 10) || 0) * 60 : 0) + (parseInt(minutes.value, 10) || 0);
                ligne({utilisateur: donnees.moi, role: "principal", minutes: deja});
                ligne({role: "aide"});
            }
            if (on) majTotal();
        }

        caseActif.addEventListener("change", () => activer(caseActif.checked));
        bloc.querySelector(".multi-mec-ajouter").addEventListener("click", () => { ligne({role: "aide"}); });

        fetch(CFG.url + "?chemin=" + encodeURIComponent(window.location.pathname), {credentials: "same-origin"})
            .then(r => r.ok ? r.json() : Promise.reject(r.status))
            .then(json => {
                donnees = json;
                charge = true;
                if (json.intervenants && json.intervenants.length) {
                    json.intervenants.forEach(i => ligne(i));
                    // Ancienne fiche enregistrée sans le mécanicien principal : il est rajouté (temps à saisir)
                    if (!json.intervenants.some(i => i.role === "principal")) {
                        ligne({utilisateur: json.moi, role: "principal", minutes: 0});
                        tbody.insertBefore(tbody.lastElementChild, tbody.firstElementChild);
                        renumeroter();
                    }
                    activer(true, true);
                } else if (activationEnAttente) {
                    activer(true);
                }
            })
            .catch(() => { bloc.style.display = "none"; });
    }

    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
    else init();
})();
