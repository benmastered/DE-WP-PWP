(* SafetyWP.st - Sicherheitsprogramm Propan-Waermepumpe, SF1..SF7, zwei Stufen
   IEC 61131-3 Strukturierter Text, nur Standardbaustein TON.

   ZIEL: zertifizierte Sicherheitssteuerung mit sicheren E/A, NICHT der Raspberry Pi.
   Vor dem Einsatz dort:
     - S_-Signale als SAFEBOOL deklarieren und auf sichere E/A legen
     - FB_Zweikanal durch SF_Equivalent und FB_Rueckfuehrung durch SF_EDM ersetzen
       (PLCopen Safety, zertifizierte Bibliothek des Herstellers)
     - pruefen, ob die Steuerung RETAIN fuer sichere Variablen zulaesst. Wenn nicht,
       die Zeile "xSpeicherGueltig := TRUE" entfernen: dann startet sie nach jedem
       Stromausfall voll verriegelt.
   TRUE = gut / freigegeben. Drahtbruch und Spannungsausfall ergeben FALSE. *)

FUNCTION_BLOCK FB_Zweikanal
  (* Beide Kanaele muessen schliessen. Weichen sie laenger als T_Diskrepanz ab:
     Fehler, bis beide Kanaele einmal gemeinsam offen waren. *)
  VAR_INPUT
    S_KanalA : BOOL;
    S_KanalB : BOOL;
    T_Diskrepanz : TIME;
  END_VAR
  VAR_OUTPUT
    S_Gut : BOOL;
    Fehler : BOOL;
  END_VAR
  VAR
    tonDisk : TON;
  END_VAR
  tonDisk(IN := S_KanalA XOR S_KanalB, PT := T_Diskrepanz);
  IF tonDisk.Q THEN
    Fehler := TRUE;
  ELSIF NOT S_KanalA AND NOT S_KanalB THEN
    Fehler := FALSE;
  END_IF;
  S_Gut := S_KanalA AND S_KanalB AND NOT Fehler;
END_FUNCTION_BLOCK

FUNCTION_BLOCK FB_Verriegelung
  (* Abgeschaltet wird sofort, dauerhaft verriegelt nach 100 ms. So verriegelt ein
     reiner Ausfall der 24 V nicht alles. Auch ein kurzer Impuls verriegelt. *)
  VAR_INPUT
    S_Gut : BOOL;
    Quittiert : BOOL;       (* ein Zyklus TRUE *)
    S_Erlaubt : BOOL;       (* z. B. Schluesselschalter Kaeltefachperson *)
    Vorgabe : BOOL;         (* TRUE = beim Start verriegelt *)
    Start : BOOL;           (* erster Zyklus *)
    Sperren : BOOL;         (* TRUE = nicht verriegeln: 24 V weg, Geber waermt auf *)
  END_VAR
  VAR_OUTPUT
    S_Frei : BOOL;
    Verriegelt : BOOL;
  END_VAR
  VAR
    xWartend : BOOL;
    tonWart : TON;
  END_VAR
  IF Start THEN
    Verriegelt := Vorgabe;
  END_IF;
  IF Sperren THEN
    xWartend := FALSE;
  ELSIF NOT S_Gut THEN
    xWartend := TRUE;
  END_IF;
  tonWart(IN := xWartend, PT := T#100ms);
  IF tonWart.Q THEN
    Verriegelt := TRUE;
    xWartend := FALSE;
  ELSIF Quittiert AND S_Erlaubt AND S_Gut AND NOT xWartend THEN
    Verriegelt := FALSE;
  END_IF;
  S_Frei := S_Gut AND NOT Verriegelt AND NOT xWartend;
END_FUNCTION_BLOCK

FUNCTION_BLOCK FB_Rueckfuehrung
  (* Schuetz ueber Spiegelkontakt (Oeffner) ueberwachen. S_Aus schaltet nur ein,
     wenn das Schuetz vorher nachweislich abgefallen war. *)
  VAR_INPUT
    S_Ein : BOOL;
    Abgefallen : BOOL;
    Quittiert : BOOL;
    T_Ueberwachung : TIME;
  END_VAR
  VAR_OUTPUT
    S_Aus : BOOL;
    Fehler : BOOL;
  END_VAR
  VAR
    tonAb : TON;
  END_VAR
  (* Soll und Ist widersprechen sich, wenn beide Werte gleich sind *)
  tonAb(IN := (S_Aus = Abgefallen), PT := T_Ueberwachung);
  IF tonAb.Q THEN
    Fehler := TRUE;
  ELSIF Quittiert AND Abgefallen AND NOT S_Aus THEN
    Fehler := FALSE;
  END_IF;
  IF NOT S_Ein OR Fehler THEN
    S_Aus := FALSE;
  ELSIF NOT S_Aus AND Abgefallen THEN
    S_Aus := TRUE;
  END_IF;
END_FUNCTION_BLOCK

FUNCTION_BLOCK FB_SafetyWP
  VAR_INPUT
    S_HD_A, S_HD_B : BOOL;           (* SF1 F20, zwei getrennte Kanaele (PL d) *)
    S_ND_A, S_ND_B : BOOL;           (* SF2 F21 *)
    S_Gas_A, S_Gas_B : BOOL;         (* SF3 B10 *)
    S_Fluss_A, S_Fluss_B : BOOL;     (* SF4 B12 *)
    S_Wasser_A, S_Wasser_B : BOOL;   (* SF5 zwischen 0,5 und 2,2 bar *)
    S_NotHalt_A, S_NotHalt_B : BOOL; (* SF6 S0 *)
    S_Frost_A, S_Frost_B : BOOL;     (* SF7 Wasseraustritt ab 5 Grad C *)
    S_24V_Geber : BOOL;              (* Geberversorgung vorhanden *)
    Quittieren : BOOL;               (* Taster S1 *)
    S_Schluessel : BOOL;             (* Kaeltefachperson *)
    Q1_Abgefallen, K11_Abgefallen : BOOL;
    PiFreigabeVerdichter : BOOL;     (* RevPi, darf nur wegnehmen *)
    PiFreigabeGeraet : BOOL;
  END_VAR
  VAR_OUTPUT
    S_STO_frei : BOOL;               (* beide STO-Kanaele getrennt verdrahten *)
    S_Q1_ein : BOOL;                 (* Netzschuetz 400 V *)
    S_K11_ein : BOOL;                (* Geraeteschuetz 230 V *)
    S_Pumpe_frei : BOOL;             (* GP12 *)
    Zustand : INT;                   (* 0 Init, 1 Anlaufsperre, 3 Warte Durchfluss,
                                        4 Freigegeben, 6 Stufe 1, 7 Stufe 2, 8 Fehler *)
    Fehler : BOOL;
    Meldung : WORD;                  (* Bit 0..6 = SF1..SF7 *)
  END_VAR
  VAR CONSTANT
    cAnlaufQuittieren : BOOL := TRUE;  (* TRUE wie Schema V1, FALSE = Selbstanlauf *)
    cT_Aufwaermen : TIME := T#60s;     (* Annahme, Datenblatt Gassensor pruefen *)
    cT_Fluss : TIME := T#10s;
    cT_Diskrepanz : TIME := T#500ms;
    cT_Schuetz : TIME := T#500ms;
  END_VAR
  VAR RETAIN
    rVerr1, rVerr2, rVerr3, rVerr5, rVerr6, rVerr7 : BOOL := TRUE;
    xSpeicherGueltig : BOOL := FALSE;
  END_VAR
  VAR
    zk1, zk2, zk3, zk4, zk5, zk6, zk7 : FB_Zweikanal;
    v1, v2, v3, v5, v6, v7 : FB_Verriegelung;
    edmQ1, edmK11 : FB_Rueckfuehrung;
    tonWarm, tonFluss, tonTasteMin, tonTasteMax : TON;
    xGestartet : BOOL := FALSE;
    xStart, xQuitt, xTasteAlt, xTasteGueltig, xAnlaufsperre : BOOL;
    xStufe1, xStufe2, xDiskFehler, x24Weg : BOOL;
  END_VAR

  xStart := NOT xGestartet;
  IF xStart THEN
    xGestartet := TRUE;
    xAnlaufsperre := cAnlaufQuittieren;
  END_IF;
  tonWarm(IN := TRUE, PT := cT_Aufwaermen);
  x24Weg := NOT S_24V_Geber;

  (* Quittierung wirkt beim Loslassen nach 0,1 s bis 3 s; klemmender Taster nie *)
  xQuitt := xTasteAlt AND NOT Quittieren AND xTasteGueltig AND tonWarm.Q AND S_24V_Geber;
  tonTasteMin(IN := Quittieren, PT := T#100ms);
  tonTasteMax(IN := Quittieren, PT := T#3s);
  xTasteGueltig := tonTasteMin.Q AND NOT tonTasteMax.Q;
  xTasteAlt := Quittieren;

  (* 1. Geber einlesen *)
  zk1(S_KanalA := S_HD_A,      S_KanalB := S_HD_B,      T_Diskrepanz := cT_Diskrepanz);
  zk2(S_KanalA := S_ND_A,      S_KanalB := S_ND_B,      T_Diskrepanz := cT_Diskrepanz);
  zk3(S_KanalA := S_Gas_A,     S_KanalB := S_Gas_B,     T_Diskrepanz := cT_Diskrepanz);
  zk4(S_KanalA := S_Fluss_A,   S_KanalB := S_Fluss_B,   T_Diskrepanz := cT_Diskrepanz);
  zk5(S_KanalA := S_Wasser_A,  S_KanalB := S_Wasser_B,  T_Diskrepanz := cT_Diskrepanz);
  zk6(S_KanalA := S_NotHalt_A, S_KanalB := S_NotHalt_B, T_Diskrepanz := cT_Diskrepanz);
  zk7(S_KanalA := S_Frost_A,   S_KanalB := S_Frost_B,   T_Diskrepanz := cT_Diskrepanz);
  xDiskFehler := zk1.Fehler OR zk2.Fehler OR zk3.Fehler OR zk4.Fehler
              OR zk5.Fehler OR zk6.Fehler OR zk7.Fehler;

  (* 2. Verriegeln. Ohne gueltigen Speicher startet alles verriegelt. *)
  v1(S_Gut := zk1.S_Gut, Quittiert := xQuitt, S_Erlaubt := TRUE, Start := xStart,
     Vorgabe := rVerr1 OR NOT xSpeicherGueltig, Sperren := x24Weg);
  v2(S_Gut := zk2.S_Gut, Quittiert := xQuitt, S_Erlaubt := TRUE, Start := xStart,
     Vorgabe := rVerr2 OR NOT xSpeicherGueltig, Sperren := x24Weg);
  v3(S_Gut := zk3.S_Gut, Quittiert := xQuitt, S_Erlaubt := S_Schluessel, Start := xStart,
     Vorgabe := rVerr3 OR NOT xSpeicherGueltig, Sperren := x24Weg OR NOT tonWarm.Q);
  v5(S_Gut := zk5.S_Gut, Quittiert := xQuitt, S_Erlaubt := S_Schluessel, Start := xStart,
     Vorgabe := rVerr5 OR NOT xSpeicherGueltig, Sperren := x24Weg);
  v6(S_Gut := zk6.S_Gut, Quittiert := xQuitt, S_Erlaubt := TRUE, Start := xStart,
     Vorgabe := rVerr6 OR NOT xSpeicherGueltig, Sperren := x24Weg);
  v7(S_Gut := zk7.S_Gut, Quittiert := xQuitt, S_Erlaubt := TRUE, Start := xStart,
     Vorgabe := rVerr7 OR NOT xSpeicherGueltig, Sperren := x24Weg);
  rVerr1 := v1.Verriegelt;
  rVerr2 := v2.Verriegelt;
  rVerr3 := v3.Verriegelt;
  rVerr5 := v5.Verriegelt;
  rVerr6 := v6.Verriegelt;
  rVerr7 := v7.Verriegelt;
  xSpeicherGueltig := TRUE;
  IF xQuitt THEN
    xAnlaufsperre := FALSE;
  END_IF;

  (* 3. Stufen bilden. Stufe 2 loest Stufe 1 immer mit aus. *)
  xStufe2 := S_24V_Geber AND tonWarm.Q AND NOT xAnlaufsperre
             AND v3.S_Frei AND v6.S_Frei;
  tonFluss(IN := zk4.S_Gut, PT := cT_Fluss);   (* SF4 stellt sich selbst zurueck *)
  xStufe1 := xStufe2 AND v1.S_Frei AND v2.S_Frei AND v5.S_Frei AND v7.S_Frei
             AND zk4.S_Gut AND tonFluss.Q;

  (* 4. Schuetze mit Rueckfuehrung. Die Freigaben des Pi wirken nur als UND. *)
  edmK11(S_Ein := xStufe2 AND PiFreigabeGeraet, Abgefallen := K11_Abgefallen,
         Quittiert := xQuitt, T_Ueberwachung := cT_Schuetz);
  edmQ1(S_Ein := xStufe1 AND PiFreigabeVerdichter AND edmK11.S_Aus,
        Abgefallen := Q1_Abgefallen, Quittiert := xQuitt, T_Ueberwachung := cT_Schuetz);
  S_K11_ein := edmK11.S_Aus;
  S_Q1_ein := edmQ1.S_Aus;
  S_STO_frei := edmQ1.S_Aus;
  S_Pumpe_frei := edmK11.S_Aus AND v5.S_Frei;

  (* 5. Meldungen, nicht sicherheitsgerichtet *)
  Fehler := edmQ1.Fehler OR edmK11.Fehler OR xDiskFehler;
  Meldung := 16#0000;
  IF v1.Verriegelt THEN
    Meldung := Meldung OR 16#0001;
  END_IF;
  IF v2.Verriegelt THEN
    Meldung := Meldung OR 16#0002;
  END_IF;
  IF v3.Verriegelt THEN
    Meldung := Meldung OR 16#0004;
  END_IF;
  IF NOT zk4.S_Gut THEN
    Meldung := Meldung OR 16#0008;
  END_IF;
  IF v5.Verriegelt THEN
    Meldung := Meldung OR 16#0010;
  END_IF;
  IF v6.Verriegelt THEN
    Meldung := Meldung OR 16#0020;
  END_IF;
  IF v7.Verriegelt THEN
    Meldung := Meldung OR 16#0040;
  END_IF;
  IF v3.Verriegelt OR v6.Verriegelt THEN
    Zustand := 7;
  ELSIF Fehler THEN
    Zustand := 8;
  ELSIF v1.Verriegelt OR v2.Verriegelt OR v5.Verriegelt OR v7.Verriegelt THEN
    Zustand := 6;
  ELSIF NOT tonWarm.Q OR x24Weg THEN
    Zustand := 0;
  ELSIF xAnlaufsperre THEN
    Zustand := 1;
  ELSIF NOT xStufe1 THEN
    Zustand := 3;
  ELSE
    Zustand := 4;
  END_IF;
END_FUNCTION_BLOCK
