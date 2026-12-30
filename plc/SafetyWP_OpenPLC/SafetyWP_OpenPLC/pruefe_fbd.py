"""Liest die erzeugten Dateien neu ein, fuehrt die Diagramme in Python aus und
vergleicht sie im Gleichlauf mit SafetyWP.st. Ersetzt nicht den Lauf in OpenPLC."""
import json, pathlib, random, re, sys, xml.etree.ElementTree as ET
HIER = pathlib.Path(__file__).resolve().parent
NOW = [0]
class TON:
    def __init__(s): s.Q = False; s.t0 = None
    def __call__(s, IN, PT):
        if not IN: s.t0 = None; s.Q = False
        else:
            if s.t0 is None: s.t0 = NOW[0]
            s.Q = NOW[0] - s.t0 >= PT
def wert(x):
    if m := re.fullmatch(r"T#(\d+)(ms|s)", x): return int(m[1]) * (1 if m[2] == "ms" else 1000)
    return {"TRUE": True, "FALSE": False}.get(x, int(x) if re.fullmatch(r"\d+", x) else None)
def ausdruck(x):
    x = re.sub(r"T#(\d+)(ms|s)", lambda m: str(wert(m[0])), x)
    k = {"AND": "and", "OR": "or", "NOT": "not", "XOR": "!=", "=": "==", "<>": "!=", "/": "//", "MOD": "%", "TRUE": "True", "FALSE": "False"}
    return " ".join(k.get(t) or ("s." + t if re.match(r"[A-Za-z_]", t) else t) for t in re.findall(r"\d+|[A-Za-z_][\w.]*|:=|<>|[()=,;+\-/<>]", x))
def argumente(a):
    r, d, c = [], 0, ""
    for ch in a:
        d += (ch == "(") - (ch == ")")
        if ch == "," and d == 0: r.append(c); c = ""
        else: c += ch
    return r + [c]
def st_code(body):
    body = re.sub(r"\(\*.*?\*\)", " ", body, flags=re.S); L, ind = [], 0
    for st in (" ".join(q.split()) for q in re.sub(r"\b(THEN|ELSE)\b", r"\1;", body).split(";")):
        p = "    " * ind
        if not st: continue
        if m := re.fullmatch(r"IF (.*) THEN", st): L.append(p + f"if {ausdruck(m[1])}:"); ind += 1
        elif m := re.fullmatch(r"ELSIF (.*) THEN", st): L.append("    " * (ind-1) + f"elif {ausdruck(m[1])}:")
        elif st == "ELSE": L.append("    " * (ind-1) + "else:")
        elif st == "END_IF": ind -= 1
        elif m := re.fullmatch(r"([\w.]+) := (.*)", st): L.append(p + f"s.{m[1]} = {ausdruck(m[2])}")
        elif m := re.fullmatch(r"(\w+)\((.*)\)", st):
            L.append(p + f"s.{m[1]}(" + ", ".join(a.split(":=")[0].strip() + "=" + ausdruck(a.split(":=")[1]) for a in argumente(m[2])) + ")")
        else: raise SystemExit("ST nicht lesbar: " + st)
    return compile("\n".join(L), "st", "exec")
def klasse(typen, name, dekl, knoten, st):
    """knoten: Liste (Reihenfolge, Art, Name/Typ, Instanz, {Pin: (Art, Wert/Knoten, Pin)}, Id)"""
    if st: code = st_code(st)
    else: knoten = sorted(knoten); assert len({k[0] for k in knoten}) == len(knoten)
    class F:
        RET = [n for n, *_, r in dekl if r]
        def __init__(s):
            for n, t, i, _ in dekl: setattr(s, n, wert(i) if i else ({"BOOL": False, "INT": 0, "TIME": 0}[t] if t in ("BOOL", "INT", "TIME") else typen[t]()))
        def __call__(s, **k):
            for a, b in k.items(): assert hasattr(s, a), (name, a); setattr(s, a, b)
            if st: exec(code, {"s": s}); return
            out = {}
            def hol(q):
                if q[0] == "var": v = wert(q[1]); return getattr(s, q[1]) if v is None else v
                return out[q[1], q[2]]                      # KeyError = Quelle noch nicht berechnet
            for _, art, n, inst, e, i in knoten:
                w = {p: hol(q) for p, q in e.items()}
                if art == "aus": assert hasattr(s, n), n; setattr(s, n, w["input-variable"])
                elif inst:
                    f = getattr(s, inst); f(**w)
                    class P(dict):
                        def __missing__(d, key, f=f): return getattr(f, key[1])
                    for a in ("Q",) if isinstance(f, TON) else [x for x, *_ in typen[n].DEKL]: out[i, a] = getattr(f, a)
                else: out[i, "OUT"] = {"AND": all, "OR": any, "XOR": lambda v: sum(v) % 2 == 1, "NOT": lambda v: not v[0]}[n](list(w.values()))
    F.DEKL = dekl; return F
def lade_xml(pfad):
    ns = "{http://www.plcopen.org/xml/tc6_0201}"; xh = "{http://www.w3.org/1999/xhtml}p"; T = {"TON": TON}
    pous = {p.get("name"): p for p in ET.parse(pfad).iter(ns + "pou")}
    for n, p in pous.items():
        dekl = []
        for g in p.find(ns + "interface"):
            for v in g:
                t = v.find(ns + "type")[0]; iv = v.find(f"{ns}initialValue/{ns}simpleValue")
                dekl.append((v.get("name"), t.get("name") or t.tag[len(ns):], iv.get("value") if iv is not None else None, g.get("retain") == "true"))
        st = p.find(f"{ns}body/{ns}ST"); k = []
        if st is None:
            fbd = p.find(f"{ns}body/{ns}FBD"); ein = {e.get("localId"): e.find(ns + "expression").text for e in fbd.findall(ns + "inVariable")}
            ids = [e.get("localId") for e in fbd]; assert len(ids) == len(set(ids))
            def q(c): c = c.find(f"{ns}connectionPointIn/{ns}connection"); r = c.get("refLocalId"); return ("var", ein[r]) if r in ein else ("block", r, c.get("formalParameter"))
            for e in fbd.findall(ns + "outVariable"): k.append((int(e.get("executionOrderId")), "aus", e.find(ns + "expression").text, "", {"input-variable": q(e)}, e.get("localId")))
            for e in fbd.findall(ns + "block"): k.append((int(e.get("executionOrderId")), "block", e.get("typeName"), e.get("instanceName") or "", {v.get("formalParameter"): q(v) for v in e.find(ns + "inputVariables")}, e.get("localId")))
        T[n] = klasse(T, n, dekl, k, st.find(xh).text if st is not None else None)
    return T
def lade_v4(ordner):
    T = {"TON": TON}
    for f in sorted(ordner.rglob("pous/**/*.*")):
        s = f.read_text(encoding="utf-8"); n = f.stem; dekl = []; ende = 0
        for m in re.finditer(r"^  (VAR\w*)( RETAIN)?\n(.*?)^  END_VAR\n", s, re.S | re.M):
            ende = m.end()
            for a, t, i in re.findall(r"(\w+) : (\w+)(?: := ([^;]+))?;", m[3]): dekl.append((a, t, i or None, bool(m[2])))
        body = s[ende:s.rindex("END_")]; k = []; st = body if f.suffix == ".st" else None
        if not st:
            r = json.loads(body)["rung"]; N = {x["id"]: x for x in r["nodes"]}; assert len(N) == len(r["nodes"]); E = {}
            for e in r["edges"]:
                a = N[e["source"]]; assert e["sourceHandle"] in [h["id"] for h in a["data"]["outputHandles"]]; assert e["targetHandle"] in [h["id"] for h in N[e["target"]]["data"]["inputHandles"]]
                E.setdefault(e["target"], {})[e["targetHandle"]] = ("var", a["data"]["variable"]["name"]) if a["type"] == "input-variable" else ("block", a["id"], e["sourceHandle"])
            for x in r["nodes"]:
                d = x["data"]
                if x["type"] == "output-variable": k.append((d["executionOrder"], "aus", d["variable"]["name"], "", E[x["id"]], x["id"]))
                if x["type"] == "block":
                    v = d["variant"]; pins = [p["name"] for p in v["variables"] if p["class"] == "input"]; assert set(pins) == set(E[x["id"]])
                    k.append((d["executionOrder"], "block", v["name"], d["variable"]["name"], E[x["id"]], x["id"]))
        T[n] = klasse(T, n, dekl, k, st)
    return T
def lade_st(pfad):
    src = re.sub(r"\(\*.*?\*\)", " ", pfad.read_text(), flags=re.S).replace("16#0000", "0"); T = {"TON": TON}
    src = re.sub(r"IF [^;]*? THEN\s*Meldung := [^;]*;\s*END_IF;", "", src)
    for n, b in re.findall(r"FUNCTION_BLOCK (\w+)(.*?)END_FUNCTION_BLOCK", src, re.S):
        dekl = []
        for art, d in re.findall(r"VAR(_INPUT|_OUTPUT| CONSTANT| RETAIN|)\b(.*?)END_VAR", b, re.S):
            for a, t, i in re.findall(r"([\w,\s]+?):\s*(\w+)\s*(?::=\s*([^;]+))?;", d): dekl += [(x.strip(), "INT" if t == "WORD" else t, i.strip() if i else None, "RETAIN" in art) for x in a.split(",")]
        T[n] = klasse(T, n, dekl, [], re.sub(r"VAR(_INPUT|_OUTPUT| CONSTANT| RETAIN|)\b.*?END_VAR", "", b, flags=re.S))
    return T
def autotest(T):
    m = T["main"](); t0 = NOW[0]; log = []; alt = None
    while not m.Fertig and NOW[0] - t0 < 200000:
        NOW[0] += 20; m()
        if m.Schritt != alt: log.append((alt, m.AnzahlFehler)); alt = m.Schritt
    return m.AllesBestanden, m.Schritt, m.AnzahlFehler, (NOW[0] - t0) / 1000, log
def gleichlauf(T, S, zyklen, saat):
    random.seed(saat); a, b = T["FB_SafetyWP"](), S["FB_SafetyWP"](); N = ["HD", "ND", "Gas", "Fluss", "Wasser", "NotHalt", "Frost"]
    e = {f"S_{n}_{k}": True for n in N for k in "AB"} | dict(S_24V_Geber=True, Quittieren=False, S_Schluessel=True, PiFreigabeVerdichter=True, PiFreigabeGeraet=True)
    klebt = 0; frei = 0; auto = saat % 2 == 0; b.cAnlaufQuittieren = not auto
    b.cT_Aufwaermen, b.cT_Fluss = 1000, 400   # verkuerzt, damit viele Freigaben vorkommen
    for z in range(zyklen):
        NOW[0] += 20
        if random.random() < .008: e[f"S_{random.choice(N)}_{random.choice('AB')}"] = False
        if random.random() < .06:
            for x in e:
                if x.endswith(("_A", "_B")): e[x] = True
        if random.random() < .08: e["Quittieren"] = not e["Quittieren"]
        if random.random() < .01: e["S_Schluessel"] = random.random() < .7
        e["S_24V_Geber"] = random.random() > .002; e["PiFreigabeVerdichter"] = random.random() > .002; e["PiFreigabeGeraet"] = random.random() > .002
        if random.random() < .001: klebt = 60
        klebt = max(0, klebt - 1)
        r = dict(Q1_Abgefallen=not b.S_Q1_ein and not klebt, K11_Abgefallen=not b.S_K11_ein)
        a(**e, **r, AnlaufQuittieren=not auto, T_Aufwaermen=1000, T_Fluss=400); b(**e, **r)
        for x in ("S_STO_frei", "S_Q1_ein", "S_K11_ein", "S_Pumpe_frei", "Zustand", "Fehler", *a.RET):
            assert getattr(a, x) == getattr(b, x), (z, x, getattr(a, x), getattr(b, x))
        frei += b.S_STO_frei
    return frei
if __name__ == "__main__":
    S = lade_st(HIER.parent / "sps/SafetyWP.st"); schlecht = 0
    wahl = sys.argv[1:] or ["3", "4"]
    for n, T in [x for x in (("Editor 3, plc.xml", lade_xml(HIER / "editor_v3/plc.xml")), ("Editor 4, Projektordner", lade_v4(HIER / "editor_v4"))) if x[0][7] in wahl]:
        ok, schritt, f, t, log = autotest(T); schlecht += not ok
        frei = sum(gleichlauf(T, S, 5000, s) for s in range(4))
        print(f"{n}: Autotest {'bestanden' if ok else 'NICHT bestanden'} ({schritt} Schritte, {f} Fehler, {t:.0f} s Simulationszeit); Gleichlauf mit SafetyWP.st: 20000 Zyklen gleich, {frei} mit Freigabe")
        schlecht += frei < 500
        if not ok: print(log)
    sys.exit(schlecht)
