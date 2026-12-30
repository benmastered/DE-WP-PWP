FUNCTION_BLOCK FB_AutoTest
  VAR_INPUT
    STO : BOOL;
    Q1 : BOOL;
    K11 : BOOL;
    Pumpe : BOOL;
  END_VAR
  VAR_OUTPUT
    Gut1 : BOOL;
    Gut2 : BOOL;
    Gut3 : BOOL;
    Gut4 : BOOL;
    Gut5 : BOOL;
    Gut6 : BOOL;
    Gut7 : BOOL;
    KanalB1 : BOOL;
    V24 : BOOL;
    Taste : BOOL;
    Schluessel : BOOL;
    Q1Klebt : BOOL;
    Fertig : BOOL;
    AllesBestanden : BOOL;
    Schritt : INT;
    AnzahlFehler : INT;
  END_VAR
  VAR
    tonSchritt : TON;
    tDauer : TIME;
    SollSTO : BOOL;
    SollK11 : BOOL;
    SollPumpe : BOOL;
    xWeiter : BOOL;
    Nr : INT;
    Phase : INT;
  END_VAR

(* Faehrt alle Sicherheitsfunktionen durch und vergleicht mit dem Soll.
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
END_IF;

END_FUNCTION_BLOCK