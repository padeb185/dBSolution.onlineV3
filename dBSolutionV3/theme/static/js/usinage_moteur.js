/* Usinage moteur : totaux des opérations par zone, cylindrées, ajout / retrait de lignes, kilométrage. */
(function () {
    "use strict";
    const form = document.getElementById("usinage-form");
    if (!form) return;

    const champ = (n) => form.querySelector(`[name="${n}"]`);
    function num(el) {
        if (!el) return null;
        const v = String(el.value || "").trim().replace(",", ".");
        if (v === "") return null;
        const n = Number(v);
        return Number.isFinite(n) ? n : null;
    }
    const val = (n) => num(champ(n));
    const supprime = (p) => { const d = champ(`${p}-DELETE`); return !!(d && d.checked); };
    const fmtEuro = (n) => n.toFixed(2).replace(".", ",") + " €";

    /* ---------- Totaux ---------- */
    function majTotaux() {
        let total = 0;
        form.querySelectorAll("table.table-operations").forEach((table) => {
            let sous = 0;
            table.querySelectorAll("tr.ligne-operation").forEach((row) => {
                const p = row.dataset.prefix;
                const op = (champ(`${p}-operation`) || {}).value;
                const t = (val(`${p}-quantite`) || 0) * (val(`${p}-prix`) || 0);
                const compte = op && !supprime(p);
                row.querySelector(".total-ligne").textContent = compte ? fmtEuro(t) : "—";
                if (compte) sous += t;
                const st = (champ(`${p}-statut`) || {}).value;
                row.classList.toggle("bg-yellow-50", st === "A_FAIRE");
                row.classList.toggle("opacity-40", supprime(p));
            });
            table.querySelector(".sous-total").textContent = fmtEuro(sous);
            total += sous;
        });
        document.getElementById("total-operations").textContent = fmtEuro(total);
    }

    /* ---------- Cylindrées ---------- */
    function cyl(d, c, n) { return d && c && n ? Math.PI / 4 * d * d * c * n / 1000 : null; }
    function majCylindrees() {
        const n = val("nombre_cylindres"), c = val("course_mm");
        const d0 = val("alesage_origine_mm"), d1 = val("alesage_final_mm");
        const lib = document.getElementById("libelles-cylindree").dataset;
        const v0 = cyl(d0, c, n), v1 = cyl(d1, c, n);
        const parts = [];
        if (v0) parts.push(`${lib.origine} : ${v0.toFixed(1).replace(".", ",")} cm³`);
        if (v1 && d1 !== d0) parts.push(`${lib.finale} : ${v1.toFixed(1).replace(".", ",")} cm³` + (v0 ? ` (+${(v1 - v0).toFixed(1).replace(".", ",")})` : ""));
        document.getElementById("cylindrees").textContent = parts.join(" – ");
    }

    function tout() { majTotaux(); majCylindrees(); }

    /* ---------- Ajout / retrait de lignes ---------- */
    form.querySelectorAll(".ajouter-operation").forEach((b) => b.addEventListener("click", () => {
        const prefix = b.dataset.prefix;
        const total = form.querySelector(`#id_${prefix}-TOTAL_FORMS`);
        const i = Number(total.value);
        const html = document.getElementById(`tpl-${prefix}`).innerHTML.replace(/__prefix__/g, String(i));
        document.querySelector(`#table-${prefix} tbody`).insertAdjacentHTML("beforeend", html);
        total.value = i + 1;
        tout();
    }));
    form.addEventListener("click", (e) => {
        const b = e.target.closest(".retirer-ligne");
        if (!b) return;
        b.closest("tr").remove();
        tout();
    });
    form.addEventListener("input", tout);
    form.addEventListener("change", tout);

    /* ---------- Kilométrage ---------- */
    const kmAvant = champ("kilometres_chassis"), kmInter = champ("kilometrage_usinage"), kmVar = champ("kilometrage_variation");
    const popup = document.getElementById("kilometrage-popup");
    let confirme = false;
    function variation() {
        const a = num(kmAvant), b = num(kmInter);
        if (kmVar) kmVar.value = a !== null && b !== null ? b - a : "";
        confirme = false;
    }
    if (kmAvant && kmInter && kmVar && popup) {
        kmInter.addEventListener("input", variation);
        form.addEventListener("submit", (e) => {
            const v = Number(kmVar.value);
            if (v > 2000 && !confirme) {
                e.preventDefault();
                document.getElementById("popup-variation").textContent = v.toLocaleString();
                popup.classList.add("popup-visible");
            }
        });
        document.getElementById("popup-annuler").addEventListener("click", () => { popup.classList.remove("popup-visible"); kmInter.focus(); });
        document.getElementById("popup-confirmer").addEventListener("click", () => { confirme = true; popup.classList.remove("popup-visible"); form.requestSubmit(); });
        variation();
    }

    tout();
})();
