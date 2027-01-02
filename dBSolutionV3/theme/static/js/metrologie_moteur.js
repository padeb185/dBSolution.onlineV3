/* Métrologie moteur : calculs en direct (ovalisation, conicité, jeux, cylindrée), contrôle des tolérances,
   ajout / retrait de lignes (cylindres, manetons, tourillons). Nombre de manetons et de tourillons selon
   l'architecture (en ligne, en V, à plat, en W). Moteur rotatif (Wankel) : lignes « rotor » (stator, flasques,
   rotor, segments d'apex / latéraux / de coin) au lieu des cylindres, arbre excentrique = portées de rotor (manetons)
   + 2 paliers principaux (tourillons), cylindrée 3·√3 · e · b · (R + a) × rotors. Cotes en mm au centième. */
(function () {
    "use strict";

    const form = document.getElementById("metrologie-form");
    if (!form) return;

    const PI = Math.PI;
    const REPERES = ["haut_a", "haut_b", "milieu_a", "milieu_b", "bas_a", "bas_b"];   // chemises et pistons

    function num(el) {
        if (!el) return null;
        const v = String(el.value || "").trim().replace(",", ".");
        if (v === "") return null;
        const n = Number(v);
        return Number.isFinite(n) ? n : null;
    }
    const champ = (name) => form.querySelector(`[name="${name}"]`);
    const val = (name) => num(champ(name));
    const tol = (cle) => val("tol_" + cle);
    const fmt = (n) => (n === null ? "—" : n.toFixed(2).replace(".", ","));
    const ecart = (...v) => { const x = v.filter((a) => a !== null); return x.length >= 2 ? Math.max(...x) - Math.min(...x) : null; };
    const maxi = (...v) => { const x = v.filter((a) => a !== null); return x.length ? Math.max(...x) : null; };
    const mini = (...v) => { const x = v.filter((a) => a !== null); return x.length ? Math.min(...x) : null; };
    const arrondi = (n) => Math.round(n * 100) / 100;

    /* statut : null (non contrôlé), true (OK), false (hors tolérance) */
    function statut(valeurs, tmin, tmax) {
        const v = valeurs.filter((a) => a !== null);
        if (!v.length || (tmin === null && tmax === null)) return null;
        return v.every((x) => (tmin === null || arrondi(x) >= tmin) && (tmax === null || arrondi(x) <= tmax));
    }

    function afficher(ligne, cle, texte, ok) {
        const cell = ligne.querySelector(`[data-calc="${cle}"]`);
        if (!cell) return;
        cell.textContent = texte;
        cell.classList.remove("ok", "hors");
        if (ok === true) cell.classList.add("ok");
        if (ok === false) cell.classList.add("hors");
        return ok === false ? 1 : 0;
    }

    function lignesDe(prefix) {
        return form.querySelectorAll(`tr[data-prefix="${prefix}"]`);
    }

    function calculerCylindre(prefix) {
        const g = (n) => val(`${prefix}-${n}`);
        let hors = 0;
        const rows = lignesDe(prefix);
        const R = (cle, texte, ok) => { rows.forEach((r) => { hors += afficher(r, cle, texte, ok) || 0; }); };

        // Chemise
        const ch = ["chemise_haut_a", "chemise_haut_b", "chemise_milieu_a", "chemise_milieu_b", "chemise_bas_a", "chemise_bas_b"].map(g);
        const [ha, hb, ma, mb, ba, bb] = ch;
        const oval = maxi(ecart(ha, hb), ecart(ma, mb), ecart(ba, bb));
        const coni = maxi(ecart(ha, ma, ba), ecart(hb, mb, bb));
        R("chemise_ovalisation", fmt(oval), statut([oval], null, tol("chemise_ovalisation_max")));
        R("chemise_conicite", fmt(coni), statut([coni], null, tol("chemise_conicite_max")));
        // diamètres de chemise hors tolérance : bordure rouge sur la cellule
        const dmin = tol("chemise_diametre_min"), dmax = tol("chemise_diametre_max");
        ["chemise_haut_a", "chemise_haut_b", "chemise_milieu_a", "chemise_milieu_b", "chemise_bas_a", "chemise_bas_b"].forEach((n, i) => {
            const el = champ(`${prefix}-${n}`);
            const s = statut([ch[i]], dmin, dmax);
            if (el) el.classList.toggle("hors", s === false);
            if (s === false) hors += 1;
        });

        // Piston : mêmes repères que la chemise (3 hauteurs × 2 axes), ovalisation et conicité sans tolérance
        const pi = REPERES.map((r) => g("piston_" + r));
        R("piston_ovalisation", fmt(maxi(ecart(pi[0], pi[1]), ecart(pi[2], pi[3]), ecart(pi[4], pi[5]))), null);
        R("piston_conicite", fmt(maxi(ecart(pi[0], pi[2], pi[4]), ecart(pi[1], pi[3], pi[5]))), null);
        // Jeu au même repère : indicatif, seul un jeu négatif est signalé
        REPERES.forEach((r, i) => {
            const j = ch[i] !== null && pi[i] !== null ? arrondi(ch[i] - pi[i]) : null;
            R("jeu_" + r, fmt(j), j !== null && j < 0 ? false : null);
        });
        // Jeu de jupe : chemise mini / maxi − bas du piston, axe B (comparé à la tolérance)
        const jupe = pi[5];
        const cmin = mini(...ch), cmax = maxi(...ch);
        if (jupe !== null && cmin !== null) {
            const j1 = cmin - jupe, j2 = cmax - jupe;
            R("jeu_piston", j1 === j2 ? fmt(j1) : `${fmt(j1)} – ${fmt(j2)}`, statut([j1, j2], tol("jeu_piston_min"), tol("jeu_piston_max")));
        } else R("jeu_piston", "—", null);

        // Segments
        [["segment_feu", "segment_feu_jeu"], ["segment_etancheite", "segment_etancheite_jeu"], ["segment_racleur", "segment_racleur_jeu"]].forEach(([cle, n]) => {
            const v = g(n);
            const s = statut([v], tol(cle + "_min"), tol(cle + "_max"));
            R(cle, v === null ? "—" : (s === null ? "" : (s ? "OK" : "✕")), s);
        });

        // Pied de bielle
        const pa = g("pied_bielle_a"), pb = g("pied_bielle_b"), axe = g("axe_piston_diametre");
        const po = ecart(pa, pb);
        R("pied_bielle_ovalisation", fmt(po), statut([po], null, tol("pied_bielle_ovalisation_max")));
        const pmin = mini(pa, pb), pmax = maxi(pa, pb);
        if (axe !== null && pmin !== null) {
            const j1 = pmin - axe, j2 = pmax - axe;
            R("jeu_pied_bielle", j1 === j2 ? fmt(j1) : `${fmt(j1)} – ${fmt(j2)}`, statut([j1, j2], tol("jeu_pied_bielle_min"), tol("jeu_pied_bielle_max")));
        } else R("jeu_pied_bielle", "—", null);

        // numéro recopié dans les autres tableaux
        const numero = champ(`${prefix}-numero`);
        rows.forEach((r) => { const c = r.querySelector(".numero-cyl"); if (c && numero) c.textContent = numero.value; });

        // ligne marquée supprimée
        const del = champ(`${prefix}-DELETE`);
        rows.forEach((r) => r.classList.toggle("opacity-40", !!(del && del.checked)));
        return del && del.checked ? 0 : hors;
    }

    /* Maneton ou tourillon : diamètre, ovalisation, conicité, jeu coussinets (alésage coussinets montés − diamètre) */
    function calculerPalier(prefix) {
        const g = (n) => val(`${prefix}-${n}`);
        const rows = lignesDe(prefix);
        const k = rows.length ? rows[0].dataset.tol : "tourillon";
        let hors = 0;
        const R = (cle, texte, ok) => { rows.forEach((r) => { hors += afficher(r, cle, texte, ok) || 0; }); };
        const t = ["section_1_a", "section_1_b", "section_2_a", "section_2_b"].map(g);
        const tmin = mini(...t), tmax = maxi(...t);
        R("palier_diametre", tmin === null ? "—" : `${fmt(tmin)} – ${fmt(tmax)}`,
            statut([tmin, tmax], tol(k + "_diametre_min"), tol(k + "_diametre_max")));
        const o = maxi(ecart(t[0], t[1]), ecart(t[2], t[3]));
        const c = maxi(ecart(t[0], t[2]), ecart(t[1], t[3]));
        R("palier_ovalisation", fmt(o), statut([o], null, tol(k + "_ovalisation_max")));
        R("palier_conicite", fmt(c), statut([c], null, tol(k + "_conicite_max")));
        const ca = g("coussinet_a"), cb = g("coussinet_b");
        const cmin = mini(ca, cb), cmax = maxi(ca, cb);
        if (cmin !== null && tmin !== null) {
            const j1 = cmin - tmax, j2 = cmax - tmin;
            R("palier_jeu", Math.abs(j1 - j2) < 0.005 ? fmt(j1) : `${fmt(j1)} – ${fmt(j2)}`,
                statut([j1, j2], tol("jeu_" + k + "_min"), tol("jeu_" + k + "_max")));
        } else R("palier_jeu", "—", null);
        const del = champ(`${prefix}-DELETE`);
        rows.forEach((r) => r.classList.toggle("opacity-40", !!(del && del.checked)));
        return del && del.checked ? 0 : hors;
    }

    /* Moteur rotatif (Wankel) : stator, flasques, rotor et segments */
    function calculerRotor(prefix) {
        const g = (n) => val(`${prefix}-${n}`);
        let hors = 0;
        const rows = lignesDe(prefix);
        const R = (cle, texte, ok) => { rows.forEach((r) => { hors += afficher(r, cle, texte, ok) || 0; }); };
        const larg = ["stator_largeur_1", "stator_largeur_2", "stator_largeur_3", "stator_largeur_4"].map(g);
        const lmin = mini(...larg), lmax = maxi(...larg);
        R("stator_largeur", lmin === null ? "—" : `${fmt(lmin)} – ${fmt(lmax)}`,
            statut([lmin, lmax], tol("stator_largeur_min"), tol("stator_largeur_max")));
        const e = ecart(...larg);
        R("stator_ecart", fmt(e), statut([e], null, tol("stator_largeur_ecart_max")));
        // valeurs saisies directement contrôlées : bordure rouge
        [["trochoide_usure", null, "trochoide_usure_max"], ["flasque_avant_usure", null, "flasque_usure_max"],
         ["flasque_arriere_usure", null, "flasque_usure_max"], ["flasque_planeite", null, "flasque_planeite_max"],
         ["apex_gorge_jeu", null, "jeu_apex_gorge_max"], ["apex_longueur_jeu", null, "jeu_apex_longueur_max"],
         ["segment_lateral_gorge_jeu", null, "jeu_segment_lateral_gorge_max"],
         ["segment_lateral_coin_jeu", null, "jeu_segment_lateral_coin_max"],
         ["segment_coin_jeu", null, "jeu_segment_coin_max"],
         ["apex_1_hauteur", "apex_hauteur_min", null], ["apex_2_hauteur", "apex_hauteur_min", null],
         ["apex_3_hauteur", "apex_hauteur_min", null]].forEach(([n, tmin, tmax]) => {
            const el = champ(`${prefix}-${n}`);
            const st = statut([g(n)], tmin ? tol(tmin) : null, tmax ? tol(tmax) : null);
            if (el) el.classList.toggle("hors", st === false);
            if (st === false) hors += 1;
        });
        const rl = g("rotor_largeur");
        const jl = rl !== null && lmin !== null ? lmin - rl : null;
        R("jeu_lateral", fmt(jl), statut([jl], tol("jeu_lateral_rotor_min"), tol("jeu_lateral_rotor_max")));
        const ah = mini(g("apex_1_hauteur"), g("apex_2_hauteur"), g("apex_3_hauteur"));
        R("apex_hauteur", fmt(ah), statut([ah], tol("apex_hauteur_min"), null));
        const numero = champ(`${prefix}-numero`);
        rows.forEach((r) => { const c = r.querySelector(".numero-cyl"); if (c && numero) c.textContent = numero.value; });
        const del = champ(`${prefix}-DELETE`);
        rows.forEach((r) => r.classList.toggle("opacity-40", !!(del && del.checked)));
        return del && del.checked ? 0 : hors;
    }

    /* Cylindrée de la trochoïde : 3·√3 · e · b · (R + a) × rotors, b = moyenne des largeurs de stator mesurées */
    function cylindreeWankel() {
        const r = val("wankel_rayon_generateur"), e = val("wankel_excentricite"), a = val("wankel_equidistante") || 0;
        const larg = [];
        prefixes("ligne-rot").forEach((p) => {
            const d = champ(`${p}-DELETE`);
            if (d && d.checked) return;
            ["stator_largeur_1", "stator_largeur_2", "stator_largeur_3", "stator_largeur_4"]
                .forEach((n) => { const x = val(`${p}-${n}`); if (x !== null) larg.push(x); });
        });
        const b = larg.length ? larg.reduce((x, y) => x + y, 0) / larg.length : val("wankel_largeur");
        const n = nbCyl();
        const res = document.getElementById("res-wankel");
        if (!res) return;
        if (r && e && b && n) {
            const v = 3 * Math.sqrt(3) * e * b * (r + a) * n / 1000;
            res.textContent = `${v.toFixed(1).replace(".", ",")} cm³ (${n} × ${(v / n).toFixed(1).replace(".", ",")} cm³, b = ${fmt(b)})`;
        } else res.textContent = "—";
    }

    function prefixes(classe) {
        return Array.from(form.querySelectorAll(`tr.${classe}`)).map((r) => r.dataset.prefix);
    }

    /* ---------------- Cylindrée ---------------- */
    function nbCyl() { return val("nombre_cylindres") || 0; }

    function moyenneChemises() {
        const v = [];
        prefixes("ligne-cyl").forEach((p) => {
            ["chemise_haut_a", "chemise_haut_b", "chemise_milieu_a", "chemise_milieu_b", "chemise_bas_a", "chemise_bas_b"]
                .forEach((n) => { const x = val(`${p}-${n}`); if (x !== null) v.push(x); });
        });
        return v.length ? v.reduce((a, b) => a + b, 0) / v.length : null;
    }

    function calcul(type) {
        const n = nbCyl();
        const d = val("alesage_mesure"), c = val("course_mesuree"), v = val("cylindree_cm3");
        const k = PI / 4 * n / 1000;
        if (type === "alesage_moyen") {
            const m = moyenneChemises();
            if (m !== null) champ("alesage_mesure").value = m.toFixed(2);
        } else if (!n) {
            return;
        } else if (type === "cylindree" && d && c) {
            champ("cylindree_cm3").value = (k * d * d * c).toFixed(1);
        } else if (type === "course" && v && d) {
            champ("course_mesuree").value = (v / (k * d * d)).toFixed(2);
        } else if (type === "alesage" && v && c) {
            champ("alesage_mesure").value = Math.sqrt(v / (k * c)).toFixed(2);
        }
        tout();
    }

    function resumeCylindree() {
        const n = nbCyl(), d = val("alesage_mesure"), c = val("course_mesuree"), v = val("cylindree_cm3");
        const vc = val("cylindree_constructeur_cm3");
        document.getElementById("res-cyl-unitaire").textContent = v && n ? (v / n).toFixed(1).replace(".", ",") + " cm³" : "—";
        if (d && c) {
            const r = c / d;
            const type = r < 0.98 ? "super-carré" : (r > 1.02 ? "longue course" : "carré");
            document.getElementById("res-rapport").textContent = r.toFixed(2).replace(".", ",") + " (" + type + ")";
        } else document.getElementById("res-rapport").textContent = "—";
        document.getElementById("res-ecart").textContent = v && vc ? ((v - vc) / vc * 100).toFixed(2).replace(".", ",") + " %" : "—";
    }

    /* ---------------- Chambres de combustion : écart et taux de compression ---------------- */
    function cylindreeUnitaire() {
        const n = nbCyl(), v = val("cylindree_cm3"), vc = val("cylindree_constructeur_cm3");
        if (!n) return null;
        return v ? v / n : (vc ? vc / n : null);
    }
    function taux(volumeChambre) {
        const vu = cylindreeUnitaire();
        if (volumeChambre === null || !vu) return null;
        const vm = volumeChambre + (val("volume_complementaire_cm3") || 0);
        return vm > 0 ? (vu + vm) / vm : null;
    }
    const fmtTaux = (t) => (t === null ? "—" : t.toFixed(2).replace(".", ",") + " : 1");

    function chambres() {
        const actifs = prefixes("ligne-cyl").filter((p) => { const d = champ(`${p}-DELETE`); return !(d && d.checked); });
        const volumes = actifs.map((p) => val(`${p}-chambre_combustion_cm3`)).filter((x) => x !== null);
        const moyenne = volumes.length ? volumes.reduce((a, b) => a + b, 0) / volumes.length : null;
        prefixes("ligne-cyl").forEach((p) => {
            const v = val(`${p}-chambre_combustion_cm3`);
            lignesDe(p).forEach((r) => {
                afficher(r, "chambre_ecart", v === null || moyenne === null ? "—" : (v - moyenne >= 0 ? "+" : "") + fmt(v - moyenne), null);
                afficher(r, "taux_compression", fmtTaux(taux(v)), null);
            });
        });
        const e = ecart(...volumes);
        document.getElementById("res-chambre-moyenne").textContent = moyenne === null ? "—" : fmt(moyenne) + " cm³";
        document.getElementById("res-chambre-ecart").textContent = e === null ? "—" : fmt(e) + " cm³";
        document.getElementById("res-taux-moyen").textContent = fmtTaux(taux(moyenne));
        const tn = taux(val("volume_chambre_nominal_cm3")), tc = val("taux_compression_constructeur");
        document.getElementById("res-taux-nominal").textContent =
            fmtTaux(tn) + (tn !== null && tc ? ` (${t_constructeur} ${tc.toFixed(2).replace(".", ",")})` : "");
    }
    const t_constructeur = (document.getElementById("res-taux-nominal") || {}).dataset?.libelle || "constructeur";

    function tout() {
        let hors = 0;
        prefixes("ligne-cyl").forEach((p) => { hors += calculerCylindre(p); });
        prefixes("ligne-man").forEach((p) => { hors += calculerPalier(p); });
        prefixes("ligne-tour").forEach((p) => { hors += calculerPalier(p); });
        prefixes("ligne-rot").forEach((p) => { hors += calculerRotor(p); });
        const h = document.getElementById("res-hors");
        h.textContent = hors;
        h.className = "font-bold " + (hors ? "text-red-700" : "text-green-700");
        resumeCylindree();
        chambres();
        cylindreeWankel();
    }

    /* ---------------- Lignes ---------------- */
    function ajouter(prefix, gabarits, numero) {
        const total = form.querySelector(`#id_${prefix}-TOTAL_FORMS`);
        const index = Number(total.value);
        gabarits.forEach(([tpl, table]) => {
            const html = document.getElementById(tpl).innerHTML.replace(/__prefix__/g, String(index));
            document.querySelector(`#${table} tbody`).insertAdjacentHTML("beforeend", html);
        });
        total.value = index + 1;
        const n = champ(`${prefix}-${index}-numero`);
        if (n) n.value = numero;
    }

    const GABARITS_CYL = [["tpl-cyl-chemise", "table-chemise"], ["tpl-cyl-piston", "table-piston"], ["tpl-cyl-jeux", "table-jeux"],
        ["tpl-cyl-segments", "table-segments"],
        ["tpl-cyl-bielle", "table-bielle"], ["tpl-cyl-chambre", "table-chambre"]];
    const GABARITS_MAN = [["tpl-man", "table-maneton"]];
    const GABARITS_TOUR = [["tpl-tour", "table-tourillon"]];
    const GABARITS_ROT = [["tpl-rot-stator", "table-stator"], ["tpl-rot-rotor", "table-rotor"]];

    /* ---------------- Architecture : nombre de manetons / tourillons (même règle que models.nombre_paliers) ---------------- */
    const architecture = () => (champ("architecture") || {}).value || "EN_LIGNE";
    const rotatif = () => architecture() === "ROTATIF";
    const bielleParManeton = () => ["V", "W"].includes(architecture()) ? 2 : 1;
    /* Rotatif : sections pistons masquées, sections Wankel affichées (et inversement) */
    function afficherSelonArchitecture() {
        const r = rotatif();
        document.querySelectorAll(".bloc-piston").forEach((el) => el.classList.toggle("cache-archi", r));
        document.querySelectorAll(".bloc-wankel").forEach((el) => el.classList.toggle("cache-archi", !r));
    }
    function paliers() {
        const n = nbCyl();
        if (!n) return [0, 0];
        if (rotatif()) return [n, 2];   // une portée par rotor, 2 paliers principaux
        const m = bielleParManeton() === 2 ? Math.ceil(n / 2) : n;
        return [m, m + 1];
    }
    function cylindresDuManeton(numero) {
        const n = nbCyl();
        if (bielleParManeton() === 2 && n >= 2) {
            const autre = numero + Math.ceil(n / 2);
            return autre <= n ? `${numero} / ${autre}` : String(numero);
        }
        return String(numero);
    }
    /* Nouvelles lignes de maneton : cylindres proposés (les lignes enregistrées ne sont pas modifiées) */
    function proposerCylindres() {
        prefixes("ligne-man").forEach((p) => {
            const id = champ(`${p}-id`), num = val(`${p}-numero`), cyl = champ(`${p}-cylindres`);
            if (cyl && num && !(id && id.value)) cyl.value = cylindresDuManeton(num);
        });
    }

    function prochainNumero(classe) {
        let m = 0;
        prefixes(classe).forEach((p) => { const x = val(`${p}-numero`); if (x) m = Math.max(m, x); });
        return m + 1;
    }

    function ajusterLignes(classe, prefix, gabarits, cible) {
        let presentes = prefixes(classe);
        // retire les lignes nouvelles et vides en trop
        for (let i = presentes.length - 1; i >= 0 && presentes.length > cible; i--) {
            const p = presentes[i];
            if (!champ(`${p}-id`) || champ(`${p}-id`).value) continue;
            const rempli = Array.from(form.querySelectorAll(`tr[data-prefix="${p}"] input.cote`)).some((e) => e.value !== "");
            if (!rempli) { lignesDe(p).forEach((r) => r.remove()); presentes.splice(i, 1); }
        }
        while (presentes.length < cible) {
            ajouter(prefix, gabarits, prochainNumero(classe));
            presentes = prefixes(classe);
        }
    }

    function ajusterLignesMoteur() {
        const n = nbCyl();
        if (!n) return;
        const [mDefaut, tDefaut] = paliers();
        const nbMan = val("nombre_manetons") || mDefaut, nbTour = val("nombre_tourillons") || tDefaut;
        ajusterLignes("ligne-cyl", "cyl", GABARITS_CYL, rotatif() ? 0 : n);   // une ligne (chemise, piston, segments, bielle) par cylindre
        ajusterLignes("ligne-rot", "rot", GABARITS_ROT, rotatif() ? n : 0);   // rotatif : une ligne (stator, rotor, segments) par rotor
        ajusterLignes("ligne-man", "man", GABARITS_MAN, nbMan);       // en ligne / à plat : n ; en V / en W : n / 2
        ajusterLignes("ligne-tour", "tour", GABARITS_TOUR, nbTour);   // en ligne / à plat : n + 1 ; en V / en W : n / 2 + 1
        proposerCylindres();
        tout();
    }
    /* Architecture ou nombre de cylindres modifié : nombres de manetons / tourillons recalculés, puis lignes ajustées */
    function architectureModifiee() {
        afficherSelonArchitecture();
        const [m, t] = paliers();
        if (m && champ("nombre_manetons")) champ("nombre_manetons").value = m;
        if (t && champ("nombre_tourillons")) champ("nombre_tourillons").value = t;
        ajusterLignesMoteur();
    }
    document.getElementById("generer-lignes").addEventListener("click", ajusterLignesMoteur);
    ["architecture", "nombre_cylindres"].forEach((n) => { const c = champ(n); if (c) c.addEventListener("change", architectureModifiee); });
    ["nombre_manetons", "nombre_tourillons"].forEach((n) => { const c = champ(n); if (c) c.addEventListener("change", ajusterLignesMoteur); });
    document.getElementById("ajouter-maneton").addEventListener("click", () => {
        const num = prochainNumero("ligne-man");
        ajouter("man", GABARITS_MAN, num);
        const p = prefixes("ligne-man").pop(), cyl = champ(`${p}-cylindres`);
        if (cyl) cyl.value = cylindresDuManeton(num);
        tout();
    });
    document.getElementById("ajouter-cylindre").addEventListener("click", () => { ajouter("cyl", GABARITS_CYL, prochainNumero("ligne-cyl")); tout(); });
    document.getElementById("ajouter-tourillon").addEventListener("click", () => { ajouter("tour", GABARITS_TOUR, prochainNumero("ligne-tour")); tout(); });
    const btnRotor = document.getElementById("ajouter-rotor");
    if (btnRotor) btnRotor.addEventListener("click", () => { ajouter("rot", GABARITS_ROT, prochainNumero("ligne-rot")); tout(); });

    form.addEventListener("click", (e) => {
        const b = e.target.closest(".retirer-ligne");
        if (!b) return;
        const p = b.closest("tr").dataset.prefix;
        lignesDe(p).forEach((r) => r.remove());
        tout();
    });
    form.querySelectorAll(".calc-btn").forEach((b) => b.addEventListener("click", () => calcul(b.dataset.calcule)));
    form.addEventListener("input", tout);
    form.addEventListener("change", tout);

    /* ---------------- Kilométrage (variation > 2 000 km à confirmer) ---------------- */
    const kmAvant = champ("kilometres_chassis"), kmInter = champ("kilometrage_metrologie"), kmVar = champ("kilometrage_variation");
    const popup = document.getElementById("kilometrage-popup");
    let variationConfirmee = false;
    function variation() {
        const a = num(kmAvant), b = num(kmInter);
        if (kmVar) kmVar.value = a !== null && b !== null ? b - a : "";
        variationConfirmee = false;
    }
    if (kmAvant && kmInter && kmVar && popup) {
        kmInter.addEventListener("input", variation);
        form.addEventListener("submit", (e) => {
            const v = Number(kmVar.value);
            if (v > 2000 && !variationConfirmee) {
                e.preventDefault();
                document.getElementById("popup-variation").textContent = v.toLocaleString();
                popup.classList.add("popup-visible");
            }
        });
        document.getElementById("popup-annuler").addEventListener("click", () => { popup.classList.remove("popup-visible"); kmInter.focus(); });
        document.getElementById("popup-confirmer").addEventListener("click", () => {
            variationConfirmee = true; popup.classList.remove("popup-visible"); form.requestSubmit();
        });
        variation();
    }

    afficherSelonArchitecture();
    tout();
})();
