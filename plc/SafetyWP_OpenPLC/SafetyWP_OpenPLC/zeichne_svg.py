"""Zeichnet die FBD-Diagramme als SVG/HTML zum Ansehen und Drucken."""
import html, pathlib
from erzeuge_fbd import BILD, POUS
def svg(b):
    k = {n["id"]: n for n in b.k}; W = max(n["x"] + n["w"] for n in b.k) + 40; H = max(n["y"] + n["h"] for n in b.k) + 40; o = []
    for a, ap, z, zp in b.v:
        s, t = k[a], k[z]; x1, y1 = s["x"] + s["w"], s["y"] + dict(s["pins_a"])[ap]; x2, y2 = t["x"], t["y"] + dict(t["pins_e"])[zp]; m = (x1 + x2) / 2
        o.append(f'<path d="M{x1} {y1}H{m}V{y2}H{x2}" class="w"/>')
    for n in b.k:
        x, y, w, h = n["x"], n["y"], n["w"], n["h"]; t = lambda s, a, c, an="middle", kl="": f'<text x="{a}" y="{c}" text-anchor="{an}" class="{kl}">{html.escape(s)}</text>'
        if n["art"] == "kommentar": o.append(t(n["name"], x, y + 30, "start", "k")); continue
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" class="{n["art"]}"/>')
        if n["art"] != "block": o.append(t(n["name"], x + w / 2, y + 21)); continue
        o.append(t(n["typ"], x + w / 2, y + 20, kl="t"))
        if n["inst"]: o.append(t(n["inst"], x + w / 2, y - 5, kl="i"))
        for p, r in n["pins_e"]: o.append(t(p, x + 6, y + r + 4, "start", "p"))
        for p, r in n["pins_a"]: o.append(t(p, x + w - 6, y + r + 4, "end", "p"))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{"".join(o)}</svg>'
stil = "body{font:14px sans-serif;margin:24px;color:#111;background:#fff}svg{display:block}text{font:12px sans-serif;fill:#111}.k{font-weight:600;font-size:15px;fill:#1f4e79}.t{font-weight:600}.i{fill:#555}.p{font-size:11px}.w{fill:none;stroke:#444;stroke-width:1.3}rect{fill:#fff;stroke:#333}rect.block{fill:#eef4fb}rect.ein{fill:#f6f6f6}rect.aus{fill:#e9f6ec}section{break-before:page}"
teile = "".join(f"<section><h2>{q.name}</h2><p>{html.escape(q.doku)}</p>" + (svg(BILD[q.name]) if not q.st else f"<pre>{html.escape(q.st)}</pre>") + "</section>" for q in POUS)
pathlib.Path(__file__).with_name("FBD_Ansicht.html").write_text(f'<!DOCTYPE html><html lang="de"><meta charset="utf-8"><title>FBD Sicherheitslogik Wärmepumpe</title><style>{stil}</style><h1>FBD Sicherheitslogik Wärmepumpe</h1><p>Entwurf, nur Simulation.</p>{teile}</html>', encoding="utf-8")
for n, b in BILD.items():
    r = [x for x in b.k if x["art"] != "kommentar"]
    u = [(a["name"] if "name" in a else a["typ"], c.get("name") or c.get("typ")) for i, a in enumerate(r) for c in r[i+1:] if a["x"] < c["x"] + c["w"] and c["x"] < a["x"] + a["w"] and a["y"] < c["y"] + c["h"] and c["y"] < a["y"] + a["h"]]
    print(n, "Ueberlappungen:", u[:8], len(u), "minx", min(x["x"] for x in r))
