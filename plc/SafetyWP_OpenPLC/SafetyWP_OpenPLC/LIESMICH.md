# FBD-Projekt für OpenPLC

**Nur für die Simulation.** OpenPLC ist keine zertifizierte Sicherheitssteuerung. Die echte Anlage braucht die Sicherheits-SPS.

| OpenPLC Editor | Öffnen |
| --- | --- |
| Version 4 | Projektordner `editor_v4` öffnen, Ziel «OpenPLC Simulator» |
| Version 3 | Projektordner `editor_v3` öffnen (enthält `plc.xml`) |

In Version 4 nicht «Import PLCopen XML» verwenden. Laut Quelltext von 4.4.2 gehen dabei bei FBD die Anschlüsse der Bausteine verloren.

Nach dem Start läuft im Programm `main` ein automatischer Test, rund 70 s. Er löst SF1 bis SF7, einen 24-V-Ausfall, einen einzelnen defekten Kanal und ein klebendes Schütz aus. Am Ende muss `Fertig = TRUE`, `AllesBestanden = TRUE` und `AnzahlFehler = 0` stehen.

Die Zeiten sind für die Simulation verkürzt: Aufwärmen 3 s statt 60 s, Durchfluss 2 s statt 10 s.

`FB_AutoTest` und `FB_Zustand` (Testablauf und Anzeige) sind in ST geschrieben, alle anderen Bausteine in FBD.
