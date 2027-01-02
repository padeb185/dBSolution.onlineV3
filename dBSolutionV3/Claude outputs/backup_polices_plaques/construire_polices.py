"""Construit theme/static/plaques/*.woff2 et core/polices_plaques_traces.json à partir de sources/.
Lancer depuis le dossier du projet : python "Claude outputs/backup_polices_plaques/construire_polices.py" (fonttools, brotli)."""
import json, os
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
ICI = os.path.dirname(os.path.abspath(__file__))
# nom : (source, hauteur des capitales voulue en em)
POLICES = {"fe": ("GL-Nummernschild-Mtl.ttf", .86), "fe-eng": ("GL-Nummernschild-Eng.ttf", .86), "din": ("uDIN1451Mittelschrift.ttf", .84),
           "nordique": ("source-sans-3-latin-600-normal.woff2", .82), "nl": ("cabin-latin-700-normal.woff2", .78),
           "uk": ("saira-semi-condensed-latin-700-normal.woff2", .82), "amerique": ("barlow-semi-condensed-latin-600-normal.woff2", .80)}
CAR = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 -.·•/ÄÖÜÅÆØŠŽČĆĐ"
def contours(f, n):
    p = DecomposingRecordingPen(f.getGlyphSet()); f.getGlyphSet()[n].draw(p)
    l, c = [], []
    for op in p.value:
        c.append(op)
        if op[0] in ("closePath", "endPath"): l.append(c); c = []
    return l
def bornes(f, cs):
    b = BoundsPen(None)
    for c in cs:
        for o, a in c: getattr(b, o)(*a)
    return b.bounds
def accentue(f, car, base, donneur, db):
    """Č = C + caron de Š ; Ć = C + accent aigu de É (absents de la police d'origine)."""
    c = f.getBestCmap()
    if ord(car) in c or any(ord(x) not in c for x in (base, donneur, db)): return
    nd = bornes(f, contours(f, c[ord(db)]))[3]
    acc = [k for k in contours(f, c[ord(donneur)]) if bornes(f, [k])[1] > nd * .98]
    if not acc: return
    cb, ab = bornes(f, contours(f, c[ord(base)])), bornes(f, acc)
    pen = TTGlyphPen(None); t = TransformPen(pen, (1, 0, 0, 1, (cb[0]+cb[2]-ab[0]-ab[2])/2, 0))
    for k in contours(f, c[ord(base)]):
        for o, a in k: getattr(pen, o)(*a)
    for k in acc:
        for o, a in k: getattr(t, o)(*a)
    n = "uni%04X" % ord(car); f.setGlyphOrder(f.getGlyphOrder() + [n]); f["glyf"][n] = pen.glyph()
    f["hmtx"][n] = f["hmtx"][c[ord(base)]]
    for t in f["cmap"].tables:
        if t.isUnicode(): t.cmap[ord(car)] = n
traces = {}
for nom, (src, cap) in POLICES.items():
    f = TTFont(os.path.join(ICI, "sources", src))
    if nom == "din":
        accentue(f, "Č", "C", "Š", "S"); accentue(f, "Ć", "C", "É", "E")
        c = f.getBestCmap()
        if 0xD0 in c and 0x110 not in c:
            for t in f["cmap"].tables:
                if t.isUnicode(): t.cmap[0x110] = c[0xD0]
    o = subset.Options(); o.hinting = False; o.layout_features = ["kern"] if not nom.startswith("fe") else []; o.name_IDs = [0, 1, 2, 3, 4, 6, 13, 14]; o.notdef_outline = True
    s = subset.Subsetter(o); s.populate(text=CAR); s.subset(f)
    h = bornes(f, contours(f, f.getBestCmap()[ord("H")]))[3]
    u = round(h / cap); f["head"].unitsPerEm = u
    a, d = round(u*(1+cap)/2), round(u*(1-cap)/2)
    f["hhea"].ascent, f["hhea"].descent, f["hhea"].lineGap = a, -d, 0
    os2 = f["OS/2"]; os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap, os2.usWinAscent, os2.usWinDescent = a, -d, 0, a, d
    for r in f["name"].names:
        if r.nameID in (1, 3, 4): r.string = "Plaque " + nom
        if r.nameID == 6: r.string = "Plaque-" + nom
    # Trait d'union : approches réduites, comme l'intervalle court des vraies plaques
    t = f.getBestCmap().get(ord("-"))
    if t:
        x0, _, x1, _ = bornes(f, contours(f, t)); m = round(u*.05); g0 = f["glyf"][t]
        if x0 > m:
            pen = TTGlyphPen(None); f.getGlyphSet()[t].draw(TransformPen(pen, (1, 0, 0, 1, m - x0, 0))); f["glyf"][t] = pen.glyph()
            f["hmtx"][t] = (round(x1 - x0 + 2*m), m)
    f.flavor = "woff2"; f.save(f"theme/static/plaques/plaque-{nom}.woff2")
    gs, c, g = f.getGlyphSet(), f.getBestCmap(), {}
    for car in CAR:
        if ord(car) in c:
            p = SVGPathPen(gs, ntos=lambda v: str(round(v))); gs[c[ord(car)]].draw(p); g[car] = [f["hmtx"][c[ord(car)]][0], p.getCommands()]
    traces[nom] = {"em": u, "cap": h, "glyphes": g}
    moy = lambda t: sum(g[x][0] for x in t)/len(t)/u
    print(nom, os.path.getsize(f"theme/static/plaques/plaque-{nom}.woff2"), "em", u, "lettre %.3f chiffre %.3f tiret %.3f espace %.3f" % (moy(CAR[:26]), moy(CAR[26:36]), moy("-"), moy(" ")), "manquants", [x for x in CAR if x not in g])
json.dump(traces, open("core/polices_plaques_traces.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
