"""Erzeugt das FBD-Projekt fuer OpenPLC aus einer gemeinsamen Beschreibung:
  editor_v4/  Projektordner fuer OpenPLC Editor 4 (File > Open)
  editor_v3/  Projektordner mit plc.xml (PLCopen TC6) fuer OpenPLC Editor 3
"""
import json, pathlib, shutil
from xml.sax.saxutils import escape, quoteattr
AUS = pathlib.Path(__file__).resolve().parent

# ---------- Ausdruecke: Zeichenkette = Variable/Literal, Tupel = Funktionsblock ----------
def AND(*a): return ("AND",) + a
def OR(*a): return ("OR",) + a
def NOT(a): return ("NOT", a)
def XOR(a, b): return ("XOR", a, b)
STD = {"TON": ([("IN", "BOOL"), ("PT", "TIME")], [("Q", "BOOL"), ("ET", "TIME")])}
class POU:
    def __init__(s, name, art, ein=(), aus=(), lokal=(), netze=(), st=None, doku=""):
        s.name, s.art, s.ein, s.aus, s.lokal, s.netze, s.st, s.doku = name, art, list(ein), list(aus), list(lokal), list(netze), st, doku
        if art == "functionBlock": STD[name] = ([(v[0], v[1]) for v in s.ein], [(v[0], v[1]) for v in s.aus])
def B(*n, **k): return [(x, "BOOL", k.get("init")) for x in n]
# Netz: (Kommentar, Ziel, Ausdruck)  oder  (Kommentar, "Instanz:Typ", {Eingang: Ausdruck}, {Ausgang: Variable})

zweikanal = POU("FB_Zweikanal", "functionBlock", B("S_KanalA", "S_KanalB") + [("T_Diskrepanz", "TIME", None)],
    B("S_Gut", "Fehler"), [("tonDisk", "TON", None)] + B("xAbweichung"), [
    ("Kanaele weichen laenger als T_Diskrepanz voneinander ab", "tonDisk:TON", {"IN": XOR("S_KanalA", "S_KanalB"), "PT": "T_Diskrepanz"}, {"Q": "xAbweichung"}),
    ("Fehler bleibt, bis beide Kanaele gemeinsam offen waren", "Fehler", OR("xAbweichung", AND("Fehler", OR("S_KanalA", "S_KanalB")))),
    ("Gut nur, wenn beide Kanaele geschlossen sind", "S_Gut", AND("S_KanalA", "S_KanalB", NOT("Fehler"))),
], doku="Zweikanaliger Geber mit Diskrepanzueberwachung")

verr = POU("FB_Verriegelung", "functionBlock", B("S_Gut", "Quittiert", "S_Erlaubt", "Vorgabe", "Start", "Sperren"),
    B("S_Frei", "Verriegelt"), B("xWartend", "xAbgelaufen") + [("tonWart", "TON", None)], [
    ("Erster Zyklus: gespeicherten Zustand uebernehmen", "Verriegelt", OR(AND("Start", "Vorgabe"), AND(NOT("Start"), "Verriegelt"))),
    ("Ausloesung merken, auch einen kurzen Impuls", "xWartend", AND(NOT("Sperren"), OR(NOT("S_Gut"), "xWartend"))),
    ("Nach 100 ms dauerhaft verriegeln", "tonWart:TON", {"IN": "xWartend", "PT": "T#100ms"}, {"Q": "xAbgelaufen"}),
    ("Loeschen nur bei behobener Ursache und Quittierung", "Verriegelt",
        OR("xAbgelaufen", AND("Verriegelt", NOT(AND("Quittiert", "S_Erlaubt", "S_Gut", NOT("xWartend")))))),
    ("Merker zuruecksetzen", "xWartend", AND("xWartend", NOT("xAbgelaufen"))),
    ("Freigabe dieser Sicherheitsfunktion", "S_Frei", AND("S_Gut", NOT("Verriegelt"), NOT("xWartend"))),
], doku="Schaltet sofort ab, verriegelt nach 100 ms")

rueck = POU("FB_Rueckfuehrung", "functionBlock", B("S_Ein", "Abgefallen", "Quittiert") + [("T_Ueberwachung", "TIME", None)],
    B("S_Aus", "Fehler"), B("xZeitUm") + [("tonAb", "TON", None)], [
    ("Soll und Ist passen zu lange nicht zusammen", "tonAb:TON", {"IN": NOT(XOR("S_Aus", "Abgefallen")), "PT": "T_Ueberwachung"}, {"Q": "xZeitUm"}),
    ("Fehler halten, bis er behoben und quittiert ist", "Fehler", OR("xZeitUm", AND("Fehler", NOT(AND("Quittiert", "Abgefallen", NOT("S_Aus")))))),
    ("Einschalten nur, wenn das Schuetz vorher abgefallen war", "S_Aus", AND("S_Ein", NOT("Fehler"), OR("S_Aus", "Abgefallen"))),
], doku="Schuetzueberwachung ueber den Spiegelkontakt 21-22")

zustand = POU("FB_Zustand", "functionBlock", B("Stufe2", "Fehler", "Stufe1", "Init", "Anlaufsperre", "Frei"), [("Zustand", "INT", None)],
    st="""IF Stufe2 THEN
  Zustand := 7;
ELSIF Fehler THEN
  Zustand := 8;
ELSIF Stufe1 THEN
  Zustand := 6;
ELSIF Init THEN
  Zustand := 0;
ELSIF Anlaufsperre THEN
  Zustand := 1;
ELSIF NOT Frei THEN
  Zustand := 3;
ELSE
  Zustand := 4;
END_IF;""", doku="Nur Anzeige: 0 Init, 1 Anlaufsperre, 3 Warte Durchfluss, 4 Frei, 6 Stufe 1, 7 Stufe 2, 8 Fehler")

SF = [(1, "HD", "Hochdruck 25 bar"), (2, "ND", "Niederdruck 0,7 bar"), (3, "Gas", "Gasalarm 15 % UEG"), (4, "Fluss", "Durchfluss 1200 l/h"),
      (5, "Wasser", "Wasserdruck 0,5 bis 2,2 bar"), (6, "NotHalt", "Not-Halt"), (7, "Frost", "Frostschutz 5 Grad C")]
R = [1, 2, 3, 5, 6, 7]
netze = [
    ("Erster Zyklus", "xStart", NOT("xGestartet")),
    ("Anlaufsperre nach Netzwiederkehr", "xAnlaufsperre", OR(AND("xStart", "AnlaufQuittieren"), AND(NOT("xStart"), "xAnlaufsperre"))),
    ("Ab jetzt laeuft das Programm", "xGestartet", OR("xGestartet", "xStart")),
    ("Gassensor aufwaermen", "tonWarm:TON", {"IN": "xGestartet", "PT": "T_Aufwaermen"}, {"Q": "xWarm"}),
    ("24 V der Geber fehlt", "x24Weg", NOT("S_24V_Geber")),
    ("Quittierung wirkt beim Loslassen", "xQuitt", AND("xTasteAlt", NOT("Quittieren"), "xTasteGueltig", "xWarm", "S_24V_Geber")),
    ("Taste mindestens 0,1 s", "tonTasteMin:TON", {"IN": "Quittieren", "PT": "T#100ms"}, {"Q": "xTasteLang"}),
    ("Taste hoechstens 3 s", "tonTasteMax:TON", {"IN": "Quittieren", "PT": "T#3s"}, {"Q": "xTasteKlemmt"}),
    ("Tastendauer gueltig", "xTasteGueltig", AND("xTasteLang", NOT("xTasteKlemmt"))),
    ("Tastenzustand merken", "xTasteAlt", OR("Quittieren", "Quittieren")),
]
for i, n, t in SF:
    netze.append((f"SF{i} {t}: Geber zweikanalig einlesen", f"zk{i}:FB_Zweikanal",
        {"S_KanalA": f"S_{n}_A", "S_KanalB": f"S_{n}_B", "T_Diskrepanz": "T_Disk"}, {"S_Gut": f"xGut{i}", "Fehler": f"xDisk{i}"}))
netze += [("Diskrepanzfehler in einem Geberkreis", "xDiskFehler", OR(*[f"xDisk{i}" for i in range(1, 8)])),
          ("Gassensor in der Aufwaermzeit nicht verriegeln", "xSperreGas", OR("x24Weg", NOT("xWarm")))]
for i, n, t in SF:
    if i == 4: continue
    netze.append((f"SF{i} {t}: verriegeln" + (", nur mit Schluessel loeschbar" if i in (3, 5) else ""), f"v{i}:FB_Verriegelung",
        {"S_Gut": f"xGut{i}", "Quittiert": "xQuitt", "S_Erlaubt": "S_Schluessel" if i in (3, 5) else "TRUE",
         "Vorgabe": OR(f"rVerr{i}", NOT("xSpeicherGueltig")), "Start": "xStart", "Sperren": "xSperreGas" if i == 3 else "x24Weg"},
        {"S_Frei": f"xFrei{i}", "Verriegelt": f"rVerr{i}"}))
netze += [
    ("Speicher ab jetzt gueltig", "xSpeicherGueltig", OR("xSpeicherGueltig", "xGestartet")),
    ("Quittierung hebt die Anlaufsperre auf", "xAnlaufsperre", AND("xAnlaufsperre", NOT("xQuitt"))),
    ("STUFE 2: ganzes Geraet, SF3 und SF6", "xStufe2", AND("S_24V_Geber", "xWarm", NOT("xAnlaufsperre"), "xFrei3", "xFrei6")),
    ("SF4 Durchfluss muss stabil anstehen", "tonFluss:TON", {"IN": "xGut4", "PT": "T_Fluss"}, {"Q": "xFlussStabil"}),
    ("STUFE 1: Verdichter, SF1 SF2 SF4 SF5 SF7", "xStufe1", AND("xStufe2", "xFrei1", "xFrei2", "xFrei5", "xFrei7", "xGut4", "xFlussStabil")),
    ("Geraeteschuetz K11 mit Rueckfuehrung", "edmK11:FB_Rueckfuehrung", {"S_Ein": AND("xStufe2", "PiFreigabeGeraet"), "Abgefallen": "K11_Abgefallen", "Quittiert": "xQuitt", "T_Ueberwachung": "T_Schuetz"},
        {"S_Aus": "S_K11_ein", "Fehler": "xFehlerK11"}),
    ("Netzschuetz Q1 mit Rueckfuehrung", "edmQ1:FB_Rueckfuehrung", {"S_Ein": AND("xStufe1", "PiFreigabeVerdichter", "S_K11_ein"), "Abgefallen": "Q1_Abgefallen", "Quittiert": "xQuitt", "T_Ueberwachung": "T_Schuetz"},
        {"S_Aus": "S_Q1_ein", "Fehler": "xFehlerQ1"}),
    ("STO am Umrichter U1", "S_STO_frei", AND("S_Q1_ein", "S_K11_ein")),
    ("Ladepumpe, bei SF5 aus", "S_Pumpe_frei", AND("S_K11_ein", "xFrei5")),
    ("Sammelfehler", "Fehler", OR("xFehlerQ1", "xFehlerK11", "xDiskFehler")),
    ("Anzeige", "anz:FB_Zustand", {"Stufe2": OR("rVerr3", "rVerr6"), "Fehler": "Fehler", "Stufe1": OR("rVerr1", "rVerr2", "rVerr5", "rVerr7"),
        "Init": OR(NOT("xWarm"), "x24Weg"), "Anlaufsperre": "xAnlaufsperre", "Frei": "xStufe1"}, {"Zustand": "Zustand"}),
]
safety = POU("FB_SafetyWP", "functionBlock",
    B(*[f"S_{n}_{k}" for _, n, _ in SF for k in "AB"], "S_24V_Geber", "Quittieren", "S_Schluessel", "Q1_Abgefallen", "K11_Abgefallen", "PiFreigabeVerdichter", "PiFreigabeGeraet")
    + [("AnlaufQuittieren", "BOOL", "TRUE"), ("T_Aufwaermen", "TIME", "T#60s"), ("T_Fluss", "TIME", "T#10s"), ("T_Disk", "TIME", "T#500ms"), ("T_Schuetz", "TIME", "T#500ms")],
    B("S_STO_frei", "S_Q1_ein", "S_K11_ein", "S_Pumpe_frei", "Fehler") + [("Zustand", "INT", None)],
    [(f"zk{i}", "FB_Zweikanal", None) for i in range(1, 8)] + [(f"v{i}", "FB_Verriegelung", None) for i in R]
    + [("edmQ1", "FB_Rueckfuehrung", None), ("edmK11", "FB_Rueckfuehrung", None), ("anz", "FB_Zustand", None)]
    + [(t, "TON", None) for t in ("tonWarm", "tonFluss", "tonTasteMin", "tonTasteMax")]
    + B(*[f"rVerr{i}" for i in R], init="TRUE")
    + B("xSpeicherGueltig", "xGestartet", "xStart", "xAnlaufsperre", "xWarm", "x24Weg", "xQuitt", "xTasteAlt", "xTasteLang", "xTasteKlemmt", "xTasteGueltig",
        *[f"xGut{i}" for i in range(1, 8)], *[f"xDisk{i}" for i in range(1, 8)], "xDiskFehler", "xSperreGas", *[f"xFrei{i}" for i in R],
        "xStufe1", "xStufe2", "xFlussStabil", "xFehlerQ1", "xFehlerK11"), netze, doku="Sicherheitslogik SF1 bis SF7 in zwei Stufen, NUR SIMULATION")

autotest = POU("FB_AutoTest", "functionBlock", B("STO", "Q1", "K11", "Pumpe"),
    B(*[f"Gut{i}" for i in range(1, 8)], "KanalB1", "V24", "Taste", "Schluessel", "Q1Klebt", "Fertig", "AllesBestanden") + [("Schritt", "INT", None), ("AnzahlFehler", "INT", None)],
    [("tonSchritt", "TON", None), ("tDauer", "TIME", None)] + B("SollSTO", "SollK11", "SollPumpe", "xWeiter") + [("Nr", "INT", None), ("Phase", "INT", None)],
    st="""(* Faehrt alle Sicherheitsfunktionen durch und vergleicht mit dem Soll.
   Schritt 0..1 Erststart, je Funktion 4 Schritte (2..29), dann Sonderfaelle 30..36 *)
IF NOT Fertig THEN
  Gut1 := TRUE; Gut2 := TRUE; Gut3 := TRUE; Gut4 := TRUE;
  Gut5 := TRUE; Gut6 := TRUE; Gut7 := TRUE;
  KanalB1 := TRUE; V24 := TRUE; Taste := FALSE; Schluessel := FALSE; Q1Klebt := FALSE;
  SollSTO := FALSE; SollK11 := FALSE; SollPumpe := FALSE;
  tDauer := T#3s;
  IF Schritt = 0 THEN
    tDauer := T#4s;                        (* alles verriegelt *)
  ELSIF Schritt = 1 THEN
    Taste := TRUE; Schluessel := TRUE; tDauer := T#500ms;
  ELSIF Schritt < 30 THEN
    Nr := (Schritt - 2) / 4 + 1;           (* Funktion 1..7 *)
    Phase := (Schritt - 2) MOD 4;          (* 0 Normal, 1 Ausloesung, 2 behoben, 3 Quittierung *)
    Schluessel := (Phase = 0) OR (Phase = 3);  (* beim Loslassen der Taste noch gesteckt *)
    IF Phase = 1 THEN
      IF Nr = 1 THEN
        Gut1 := FALSE;
      ELSIF Nr = 2 THEN
        Gut2 := FALSE;
      ELSIF Nr = 3 THEN
        Gut3 := FALSE;
      ELSIF Nr = 4 THEN
        Gut4 := FALSE;
      ELSIF Nr = 5 THEN
        Gut5 := FALSE;
      ELSIF Nr = 6 THEN
        Gut6 := FALSE;
      ELSE
        Gut7 := FALSE;
      END_IF;
      tDauer := T#300ms;
    ELSIF Phase = 3 THEN
      Taste := TRUE; tDauer := T#500ms;
    END_IF;
    SollSTO := (Phase = 0) OR ((Nr = 4) AND (Phase > 1));
    SollK11 := SollSTO OR ((Nr <> 3) AND (Nr <> 6));
    SollPumpe := SollSTO OR (SollK11 AND (Nr <> 5));
  ELSIF Schritt = 30 THEN
    SollSTO := TRUE; SollK11 := TRUE; SollPumpe := TRUE;
  ELSIF Schritt = 31 THEN
    V24 := FALSE; tDauer := T#1s;          (* 24 V weg: alles aus *)
  ELSIF Schritt = 32 THEN
    SollSTO := TRUE; SollK11 := TRUE; SollPumpe := TRUE;   (* kommt von selbst wieder *)
  ELSIF Schritt = 33 THEN
    KanalB1 := FALSE; tDauer := T#1s;      (* nur ein Kanal von SF1 oeffnet *)
    SollK11 := TRUE; SollPumpe := TRUE;
  ELSIF Schritt = 34 THEN
    Gut1 := FALSE; KanalB1 := FALSE; tDauer := T#300ms;    (* beide Kanaele offen *)
    SollK11 := TRUE; SollPumpe := TRUE;
  ELSIF Schritt = 35 THEN
    Taste := TRUE; tDauer := T#500ms;
    SollK11 := TRUE; SollPumpe := TRUE;
  ELSIF Schritt = 36 THEN
    SollSTO := TRUE; SollK11 := TRUE; SollPumpe := TRUE;
  ELSIF Schritt = 37 THEN
    Q1Klebt := TRUE; Gut4 := FALSE; tDauer := T#1s;        (* Schuetz Q1 klebt *)
    SollK11 := TRUE; SollPumpe := TRUE;
  ELSIF Schritt = 38 THEN
    Q1Klebt := TRUE;                       (* Durchfluss wieder da, trotzdem gesperrt *)
    SollK11 := TRUE; SollPumpe := TRUE;
  END_IF;
  tonSchritt(IN := NOT xWeiter, PT := tDauer);
  xWeiter := FALSE;
  IF tonSchritt.Q THEN
    IF (STO <> SollSTO) OR (Q1 <> SollSTO) OR (K11 <> SollK11) OR (Pumpe <> SollPumpe) THEN
      AnzahlFehler := AnzahlFehler + 1;
    END_IF;
    xWeiter := TRUE;
    Schritt := Schritt + 1;
    IF Schritt = 39 THEN
      Fertig := TRUE;
      AllesBestanden := (AnzahlFehler = 0);
    END_IF;
  END_IF;
END_IF;""", doku="Automatischer Test fuer die Simulation")

ein = {}
for i, n, _ in SF: ein[f"S_{n}_A"] = f"Gut{i}"; ein[f"S_{n}_B"] = f"Gut{i}"
ein["S_HD_B"] = AND("Gut1", "KanalB1")
ein.update({"S_24V_Geber": "V24", "Quittieren": "Taste", "S_Schluessel": "Schluessel", "Q1_Abgefallen": "Q1_Abgefallen", "K11_Abgefallen": "K11_Abgefallen",
    "PiFreigabeVerdichter": "PiVerdichter", "PiFreigabeGeraet": "PiGeraet", "AnlaufQuittieren": "TRUE", "T_Aufwaermen": "T#3s", "T_Fluss": "T#2s", "T_Disk": "T#500ms", "T_Schuetz": "T#500ms"})
testaus = {**{f"Gut{i}": f"Gut{i}" for i in range(1, 8)}, "KanalB1": "KanalB1", "V24": "V24", "Taste": "Taste", "Schluessel": "Schluessel", "Q1Klebt": "Q1Klebt",
           "Fertig": "Fertig", "AllesBestanden": "AllesBestanden", "Schritt": "Schritt", "AnzahlFehler": "AnzahlFehler"}
main = POU("main", "program", lokal=[("test", "FB_AutoTest", None), ("safety", "FB_SafetyWP", None)]
    + B("STO", "Q1", "K11", "Pumpe", "Fehler", *[f"Gut{i}" for i in range(1, 8)], "KanalB1", "V24", "Taste", "Schluessel", "Q1Klebt", "Fertig", "AllesBestanden", "Q1_Abgefallen", "K11_Abgefallen")
    + B("PiVerdichter", "PiGeraet", init="TRUE") + [("Schritt", "INT", None), ("AnzahlFehler", "INT", None), ("Zustand", "INT", None)],
    netze=[("Automatischer Test: spielt Geber und Taste", "test:FB_AutoTest", {"STO": "STO", "Q1": "Q1", "K11": "K11", "Pumpe": "Pumpe"}, testaus),
           ("Modell Schuetz Q1, kann kleben", "Q1_Abgefallen", AND(NOT("Q1"), NOT("Q1Klebt"))),
           ("Modell Schuetz K11", "K11_Abgefallen", NOT("K11")),
           ("Sicherheitslogik, Zeiten fuer die Simulation verkuerzt", "safety:FB_SafetyWP", ein,
            {"S_STO_frei": "STO", "S_Q1_ein": "Q1", "S_K11_ein": "K11", "S_Pumpe_frei": "Pumpe", "Fehler": "Fehler", "Zustand": "Zustand"})],
    doku="Simulation: Sicherheitslogik mit Schuetzmodell und automatischem Test")
POUS = [zweikanal, verr, rueck, zustand, safety, autotest, main]

# ---------- Anordnung ----------
G = 16
def rast(x): return -(-x // G) * G
class Bild:
    def __init__(s): s.k, s.v, s.id, s.ord = [], [], 0, 0
    def neu(s, **d): s.id += 1; d["id"] = s.id; s.k.append(d); return d
    def leaf(s, art, name, x, y, order=0):
        w = max(80, rast(len(name) * 7 + 24))
        return s.neu(art=art, name=name, x=x if art == "aus" else x - w, y=y, w=w, h=32, order=order,
                     pins_e=[("input-variable", 16)] if art == "aus" else [], pins_a=[("output-variable", 16)] if art == "ein" else [])
def groesse(typ, e, a):
    mb = max(len(p) for p in e) * 8 + max(len(p) for p in a) * 8 + 40
    return max(rast(mb), rast(len(typ) * 10 + 24), 96), 72 + 48 * (max(len(e), len(a)) - 1)
def hoehe(x):
    if isinstance(x, str): return 48
    return max(sum(map(hoehe, x[1:])), 72 + 48 * (len(x) - 2) + 24)
def setze(b, x, xr, y):
    """zeichnet Ausdruck x rechtsbuendig an xr ab y, liefert (Knoten, Pin)"""
    if isinstance(x, str):
        return b.leaf("ein", x, xr, y), "output-variable"
    e = ["IN"] if x[0] == "NOT" else [f"IN{i}" for i in range(1, len(x))]
    w, h = groesse(x[0], e, ["OUT"])
    H = hoehe(x); kinder = []; yy = y + max(0, (H - sum(map(hoehe, x[1:]))) // 2 // G * G)
    for k in x[1:]:
        kinder.append(setze(b, k, xr - w - 64, yy)); yy += hoehe(k)
    b.ord += 1
    yb = max(y, kinder[0][0]["y"] - 32) if len(kinder) == 1 and isinstance(x[1], str) else y + (H - h - 0) // 2 // G * G
    n = b.neu(art="block", typ=x[0], inst=None, x=xr - w, y=yb, w=w, h=h, order=b.ord,
              pins_e=[(p, 48 + 48 * i) for i, p in enumerate(e)], pins_a=[("OUT", 48)])
    for p, (kn, kp) in zip(e, kinder): b.v.append((kn["id"], kp, n["id"], p))
    return n, "OUT"
def zeichne(pou):
    b = Bild(); y = 32; XR = 1200
    for net in pou.netze:
        b.neu(art="kommentar", name=net[0], x=32, y=y, w=560, h=48, order=0, pins_e=[], pins_a=[]); y += 64
        if len(net) == 3:
            n, p = setze(b, net[2], XR, y); b.ord += 1
            py = n["y"] + dict(n["pins_a"])[p]
            z = b.leaf("aus", net[1], XR + 80, py - 16, b.ord); b.v.append((n["id"], p, z["id"], "input-variable"))
            y += hoehe(net[2]) + 32
        else:
            inst, typ = net[1].split(":"); E, A = STD[typ]; e = [q for q, _ in E]; a = [q for q, _ in A]
            assert set(net[2]) == set(e), (inst, set(net[2]) ^ set(e)); assert set(net[3]) <= set(a)
            w, h = groesse(typ, e, a); yk = y; ks = {}
            einfach = all(isinstance(net[2][q], str) for q in e)
            for i, q in enumerate(e):          # einfache Eingaenge auf Pinhoehe, Verknuepfungen weiter links
                if isinstance(net[2][q], str): ks[q] = setze(b, net[2][q], XR - w - 64, y + 48 + 48 * i - 16)
            for i, q in enumerate(e):
                if not isinstance(net[2][q], str):
                    ks[q] = setze(b, net[2][q], XR - w - 304, max(yk, y + 48 * i)); yk = max(yk, y + 48 * i) + hoehe(net[2][q])
            b.ord += 1
            n = b.neu(art="block", typ=typ, inst=inst, x=XR - w, y=y, w=w, h=h, order=b.ord,
                      pins_e=[(q, 48 + 48 * i) for i, q in enumerate(e)], pins_a=[(q, 48 + 48 * i) for i, q in enumerate(a)])
            for q in e: b.v.append((ks[q][0]["id"], ks[q][1], n["id"], q))
            for i, q in enumerate(a):
                if q in net[3]:
                    b.ord += 1; z = b.leaf("aus", net[3][q], XR + 80, y + 48 + 48 * i - 16, b.ord); b.v.append((n["id"], q, z["id"], "input-variable"))
            y = max(y + h, yk) + 48
    return b

# ---------- PLCopen XML (Editor 3) ----------
def typxml(t): return f"<{t}/>" if t in ("BOOL", "INT", "TIME") else f'<derived name="{t}"/>'
def varsxml(tag, vs, extra=""):
    if not vs: return ""
    return f"<{tag}{extra}>" + "".join(f'<variable name="{n}"><type>{typxml(t)}</type>' + (f'<initialValue><simpleValue value="{i}"/></initialValue>' if i else "") + "</variable>" for n, t, i in vs) + f"</{tag}>"
def text(s): return f"<xhtml:p><![CDATA[{s}]]></xhtml:p>"
def fbdxml(b):
    k = {n["id"]: n for n in b.k}; o = []
    def pos(n): return f'<position x="{n["x"]}" y="{n["y"]}"/>'
    def ein(n, p, ry):
        for q, qp, z, zp in b.v:
            if z == n["id"] and zp == p:
                s = k[q]; sx, sy = s["x"] + s["w"], s["y"] + dict(s["pins_a"])[qp]; zx, zy = n["x"], n["y"] + ry; m = (sx + zx) // 2
                pts = [(zx, zy), (sx, sy)] if zy == sy else [(zx, zy), (m, zy), (m, sy), (sx, sy)]
                fp = "" if s["art"] == "ein" else f' formalParameter="{qp}"'
                return f'<connectionPointIn><relPosition x="0" y="{ry}"/><connection refLocalId="{q}"{fp}>' + "".join(f'<position x="{a}" y="{c}"/>' for a, c in pts) + "</connection></connectionPointIn>"
        raise ValueError((n, p))
    for n in b.k:
        kopf = f'localId="{n["id"]}" height="{n["h"]}" width="{n["w"]}"'
        if n["art"] == "kommentar": o.append(f'<comment {kopf}>{pos(n)}<content>{text(n["name"])}</content></comment>')
        elif n["art"] == "ein": o.append(f'<inVariable {kopf} negated="false">{pos(n)}<connectionPointOut><relPosition x="{n["w"]}" y="16"/></connectionPointOut><expression>{escape(n["name"])}</expression></inVariable>')
        elif n["art"] == "aus": o.append(f'<outVariable {kopf} executionOrderId="{n["order"]}" negated="false">{pos(n)}{ein(n, "input-variable", 16)}<expression>{escape(n["name"])}</expression></outVariable>')
        else:
            inst = f' instanceName="{n["inst"]}"' if n["inst"] else ""
            o.append(f'<block {kopf} typeName="{n["typ"]}"{inst} executionOrderId="{n["order"]}">{pos(n)}<inputVariables>'
                + "".join(f'<variable formalParameter="{p}">{ein(n, p, ry)}</variable>' for p, ry in n["pins_e"]) + "</inputVariables><inOutVariables/><outputVariables>"
                + "".join(f'<variable formalParameter="{p}"><connectionPointOut><relPosition x="{n["w"]}" y="{ry}"/></connectionPointOut></variable>' for p, ry in n["pins_a"]) + "</outputVariables></block>")
    return "<FBD>" + "".join(o) + "</FBD>"
def xml():
    p = "".join(f'<pou name="{q.name}" pouType="{q.art}"><interface>' + varsxml("inputVars", q.ein) + varsxml("outputVars", q.aus)
        + varsxml("localVars", [v for v in q.lokal if v[0].startswith("rVerr") or v[0] == "xSpeicherGueltig"], ' retain="true"')
        + varsxml("localVars", [v for v in q.lokal if not (v[0].startswith("rVerr") or v[0] == "xSpeicherGueltig")])
        + f"</interface><body>{'<ST>' + text(q.st) + '</ST>' if q.st else fbdxml(BILD[q.name])}</body><documentation>{text(q.doku)}</documentation></pou>" for q in POUS)
    skal = "".join(f'<{t}><scaling x="16" y="16"/></{t}>' for t in ("fbd", "ld", "sfc"))
    return ('<?xml version="1.0" encoding="utf-8"?>\n<project xmlns="http://www.plcopen.org/xml/tc6_0201" xmlns:ns1="http://www.plcopen.org/xml/tc6_0201" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:xsd="http://www.w3.org/2001/XMLSchema">'
        '<fileHeader companyName="Eigenbau" productName="SafetyWP" productVersion="1" creationDateTime="2026-12-30T00:00:00"/>'
        f'<contentHeader name="SafetyWP_Simulation" modificationDateTime="2026-12-30T00:00:00"><coordinateInfo>{skal}</coordinateInfo></contentHeader>'
        f'<types><dataTypes/><pous>{p}</pous></types><instances><configurations><configuration name="Config0"><resource name="Res0">'
        '<task name="task0" priority="0" interval="T#20ms"><pouInstance name="instance0" typeName="main"/></task></resource></configuration></configurations></instances></project>\n')

# ---------- Projektordner (Editor 4) ----------
def deklar(q):
    def grp(kopf, vs): return f"  {kopf}\n" + "".join(f"    {n} : {t}{' := ' + i if i else ''};\n" for n, t, i in vs) + "  END_VAR\n" if vs else ""
    ret = [v for v in q.lokal if v[0].startswith("rVerr") or v[0] == "xSpeicherGueltig"]
    return grp("VAR_INPUT", q.ein) + grp("VAR_OUTPUT", q.aus) + grp("VAR RETAIN", ret) + grp("VAR", [v for v in q.lokal if v not in ret])
def handle(n, p, ry, links):
    rx = 0 if links else n["w"]
    return {"glbPosition": {"x": n["x"] + rx, "y": n["y"] + ry}, "relPosition": {"x": rx, "y": ry}, "id": p, "position": "left" if links else "right",
            "type": "target" if links else "source", "style": {"top": ry, "left" if links else "right": 0}}
VTYP = {"kommentar": "comment", "ein": "input-variable", "aus": "output-variable", "block": "block"}
def nid(n): return f'{VTYP[n["art"]].upper()}_{n["id"]}'
def fbdjson(q, b):
    dekl = {n: t for n, t, _ in q.ein + q.aus + q.lokal}; kn, ed = [], []
    def vt(t): return {"definition": "base-type", "value": t} if t in ("BOOL", "INT", "TIME") else {"definition": "derived", "value": t}
    for n in b.k:
        L = [handle(n, p, r, True) for p, r in n["pins_e"]]; Rr = [handle(n, p, r, False) for p, r in n["pins_a"]]
        d = {"numericId": str(n["id"]), "draggable": True, "selectable": True, "deletable": True}
        if n["art"] == "kommentar": d["content"] = n["name"]
        else:
            d.update(handles=L + Rr, inputHandles=L, outputHandles=Rr, executionOrder=n["order"])
            if L: d["inputConnector"] = L[0]
            if Rr: d["outputConnector"] = Rr[0]
        if n["art"] in ("ein", "aus"):
            d.update(variable={"name": n["name"]} | ({"type": vt(dekl[n["name"]])} if n["name"] in dekl else {}), variant=VTYP[n["art"]], negated=False)
        if n["art"] == "block":
            if n["inst"]:
                E, A = STD[n["typ"]]; vs = [{"name": p, "class": c, "type": vt(t)} for c, l in (("input", E), ("output", A)) for p, t in l]
            else:
                g = {"definition": "generic-type", "value": "ANY_BIT"}
                vs = [{"name": "OUT", "class": "output", "type": g}] + [{"name": p, "class": "input", "type": g} for p, _ in n["pins_e"]]
            d.update(variant={"name": n["typ"], "type": "function-block" if n["inst"] else "function", "variables": vs, "documentation": "",
                              "extensible": n["typ"] in ("AND", "OR", "XOR")},
                     variable={"name": n["inst"], "type": vt(n["typ"]), "class": "local", "location": "", "documentation": "", "debug": False} if n["inst"] else {"name": ""}, executionControl=False)
        kn.append({"id": nid(n), "type": VTYP[n["art"]], "position": {"x": n["x"], "y": n["y"]}, "data": d, "width": n["w"], "height": n["h"],
                   "measured": {"width": n["w"], "height": n["h"]}, "draggable": True, "selectable": True, "selected": False})
    k = {n["id"]: nid(n) for n in b.k}
    for a, ap, z, zp in b.v:
        ed.append({"id": f"xy-edge__{k[a]}{ap}-{k[z]}{zp}", "source": k[a], "sourceHandle": ap, "target": k[z], "targetHandle": zp, "type": "smoothstep"})
    return {"name": q.name, "rung": {"comment": "", "nodes": kn, "edges": ed, "selectedNodes": []}}

BILD = {q.name: zeichne(q) for q in POUS if not q.st}
if __name__ == "__main__":
    for d in ("editor_v3", "editor_v4"): shutil.rmtree(AUS / d, ignore_errors=True)
    (AUS / "editor_v3").mkdir(); (AUS / "editor_v3/plc.xml").write_text(xml(), encoding="utf-8")
    v4 = AUS / "editor_v4"
    for q in POUS:
        o = v4 / "pous" / ("programs" if q.art == "program" else "function-blocks"); o.mkdir(parents=True, exist_ok=True)
        kw = "PROGRAM" if q.art == "program" else "FUNCTION_BLOCK"
        koerper = q.st if q.st else json.dumps(fbdjson(q, BILD[q.name]), indent=2)
        (o / f"{q.name}.{'st' if q.st else 'fbd'}").write_text(f"{kw} {q.name}\n{deklar(q)}\n{koerper}\nEND_{kw}", encoding="utf-8")
    (v4 / "devices").mkdir()
    (v4 / "project.json").write_text(json.dumps({"meta": {"name": "SafetyWP_Simulation", "type": "plc-project"}, "data": {"dataTypes": [], "pous": [], "configuration": {"resource": {
        "tasks": [{"name": "task0", "triggering": "Cyclic", "interval": "T#20ms", "priority": 1}], "instances": [{"name": "instance0", "task": "task0", "program": "main"}], "globalVariables": []}},
        "libraries": [], "debugVariables": {"global": [], "pous": {}}}}, indent=2))
    (v4 / "devices/configuration.json").write_text(json.dumps({"deviceBoard": "OpenPLC Simulator", "communicationPort": "", "runtimeIpAddress": "", "selectedPlatformOptions": {}}, indent=2))
    (v4 / "devices/pin-mapping.json").write_text("{}")
    print({n: len(b.k) for n, b in BILD.items()})
