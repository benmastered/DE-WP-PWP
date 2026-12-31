# Betriebsanleitung Propan-Wärmepumpe PWP 10 Luft-Wasser

![diethelm engineering](_static/images/diethelm-engineering.png)

Maschine: PWP R290 APB42 [10]. Stand der Unterlage: 30.12.2026, Entwurf.

**Ausgefüllte Anleitungen:** [Propan-Wärmepumpe R290, 10 kW (Entwurf)](<index.PWP_R290_APB42_[10].md>)

> **ENTWURF:** Die Anlage ist geplant und noch nicht gebaut. Diese Anleitung gilt erst, wenn die Kältefachperson und die Elektrofachperson sie nach der Inbetriebnahme freigegeben haben. Stellen mit [OFFEN: …] müssen vorher ergänzt werden.

## Das Wichtigste in Kürze

> **GEFAHR:** Die Anlage enthält brennbares Propan (R290 (Propan), Sicherheitsklasse A3, brennbar). Propan ist rund 1.5 mal so schwer wie Luft und sammelt sich am Boden und in Vertiefungen. Es kann sich an einem Funken oder einer Flamme entzünden.

### Verhalten bei Gasalarm, Gasgeruch oder Zischen

1. Abstand halten und andere Personen fernhalten.
2. In der Nähe keine Schalter, Stecker oder Flammen benutzen, nicht rauchen, kein Fahrzeug starten.
3. Den Strom nur abschalten, wenn die Schaltstelle ausserhalb des Schutzbereichs liegt und gefahrlos erreichbar ist.
4. Aus sicherer Entfernung die Feuerwehr rufen: **118**.
5. Fenster und Türen zur Anlage hin geschlossen halten.
6. Die Anlage erst wieder einschalten, wenn die Kältefachperson sie freigegeben hat.

Kältemittel-Propan riecht oft nicht. Das Fehlen von Geruch bedeutet deshalb nicht, dass kein Gas austritt.

### Verhalten bei Brand

1. Feuerwehr rufen: **118**. Auf das Propan in der Anlage hinweisen.
2. Abstand halten. Der Kältekreis kann bei starker Erwärmung bersten.
3. Brennendes Gas nicht löschen, solange es ausströmt. Es kann sich sonst wieder explosionsartig entzünden.

### Not-Halt

Der Not-Halt S0 sitzt am Schaltkasten A2, ausserhalb des Schutzbereichs. Er stoppt den Verdichter und schaltet die Ausseneinheit und die Ladepumpe ab. Nach einem Not-Halt startet die Anlage erst, wenn die Ursache behoben, S0 entriegelt und die Rückstellung S1 gedrückt ist.

> **ACHTUNG:** Der Not-Halt macht die Anlage nicht spannungsfrei. Regler und Verbraucher im Haus bleiben unter Spannung.

### Kontakte

<table class="docutils">
<thead>
	<tr>
		<th>Aufgabe</th>
		<th>Kontakt</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Feuerwehr</td>
		<td>118</td>
	</tr>
	<tr>
		<td>Kältefachperson</td>
		<td>[OFFEN: Name und Telefon eintragen]</td>
	</tr>
	<tr>
		<td>Elektrofachperson</td>
		<td>[OFFEN: Name und Telefon eintragen]</td>
	</tr>
	<tr>
		<td>Heizungsfachperson</td>
		<td>[OFFEN: Name und Telefon eintragen]</td>
	</tr>
</tbody>
</table>

## Zu dieser Anleitung

Diese Anleitung richtet sich an die Betreiberin oder den Betreiber der Anlage. Sie beschreibt Bedienung, Kontrolle und einfache Pflege. Montage, Arbeiten am Kältekreis und Arbeiten an der Elektrik sind Sache der Fachpersonen. Dafür gelten die Montageanleitung und das Elektroschema WP_Eigenbau_Elektroschema V1.

Bewahren Sie die Anleitung bei der Anlage auf und geben Sie sie bei einem Besitzerwechsel weiter.

<table class="docutils">
<thead>
	<tr>
		<th>Zeichen</th>
		<th>Bedeutung</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>GEFAHR</td>
		<td>Tod oder schwere Verletzung drohen, wenn der Hinweis nicht beachtet wird</td>
	</tr>
	<tr>
		<td>ACHTUNG</td>
		<td>Verletzung oder Schaden an der Anlage ist möglich</td>
	</tr>
	<tr>
		<td>HINWEIS</td>
		<td>Hilfreiche Information für den Betrieb</td>
	</tr>
	<tr>
		<td>[OFFEN: …]</td>
		<td>Wert oder Entscheid fehlt noch</td>
	</tr>
</tbody>
</table>

### Bestimmungsgemässe Verwendung

Die Anlage erwärmt Heizwasser für Raumheizung und Warmwasser. Sie steht im Freien, auf Betonsockel. Jede andere Verwendung ist nicht vorgesehen, zum Beispiel das Aufstellen in einem Raum, der Betrieb mit einem anderen Kältemittel oder der Betrieb ohne Verkleidung und Schutzgitter.

### Wer darf was

<table class="docutils">
<thead>
	<tr>
		<th>Arbeit</th>
		<th>Betreiber</th>
		<th>Fachperson</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Bedienen, Anzeigen ablesen</td>
		<td>ja</td>
		<td></td>
	</tr>
	<tr>
		<td>Laub und Schnee aussen entfernen</td>
		<td>ja</td>
		<td></td>
	</tr>
	<tr>
		<td>Schmutzfänger im Haus reinigen, Heizungsdruck prüfen</td>
		<td>ja, nach Einweisung</td>
		<td>Heizung</td>
	</tr>
	<tr>
		<td>Gehäuse der Ausseneinheit öffnen</td>
		<td>nein</td>
		<td>Kälte</td>
	</tr>
	<tr>
		<td>Arbeiten am Propankreis, Nachfüllen, Dichtheitsprüfung</td>
		<td>nein</td>
		<td>Kälte, mit Fachbewilligung</td>
	</tr>
	<tr>
		<td>Schaltkasten A2 öffnen, elektrische Arbeiten</td>
		<td>nein</td>
		<td>Elektro</td>
	</tr>
	<tr>
		<td>Sicherheitsgeräte prüfen oder einstellen</td>
		<td>nein</td>
		<td>Kälte und Elektro</td>
	</tr>
</tbody>
</table>

## Sicherheit

### Schutzbereich

Um die Ausseneinheit gilt ein Schutzbereich. Abstand: [OFFEN: Fachperson, Planungsannahme 2 m]. Die Planungsannahme im Bild hat eine Fachperson noch nicht bestätigt.

![Aufstellplan mit Schutzbereich, Masse sind Planungsannahmen](_static/images/PWP-Aufstellplan.png)

Im Schutzbereich sind dauerhaft verboten:

- offene Flammen, Rauchen, Grill und Feuerschale
- Steckdosen, Schalter, Leuchten und andere Geräte, die Funken bilden können
- funkenbildende Werkzeuge und Oberflächen über 300 °C
- Fahrzeuge mit Motor, auch Rasenmäher
- Fenster, Türen, Lichtschächte und Lüftungsöffnungen, die sich ins Haus öffnen
- Bodenabläufe, Schächte und Dachentwässerungen

Der Schutzbereich darf weder ein Nachbargrundstück noch eine öffentliche Verkehrsfläche erreichen. Verändern Sie Gelände, Bepflanzung, Bauten oder elektrische Geräte in der Nähe erst, wenn eine Fachperson die Aufstellung neu beurteilt hat.

### Restgefahren

<table class="docutils">
<thead>
	<tr>
		<th>Gefahr</th>
		<th>Wo</th>
		<th>Schutz</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Brand und Explosion durch Propan</td>
		<td>Ausseneinheit und Schutzbereich</td>
		<td>Schutzbereich einhalten, Gassensor, Gehäuse geschlossen halten</td>
	</tr>
	<tr>
		<td>Elektrischer Schlag</td>
		<td>Schaltkasten A2, Umrichter, Verdichter</td>
		<td>Gehäuse nicht öffnen, zwei Einspeisungen beachten</td>
	</tr>
	<tr>
		<td>Heisse Teile, bis rund 120 °C</td>
		<td>Verdichter und Druckleitung</td>
		<td>Gehäuse nicht öffnen</td>
	</tr>
	<tr>
		<td>Kaltverbrennung durch flüssiges Propan</td>
		<td>Kältekreis</td>
		<td>keine Arbeiten am Kältekreis</td>
	</tr>
	<tr>
		<td>Drehender Ventilator</td>
		<td>Luftteil</td>
		<td>nie ohne Schutzgitter betreiben, nichts hineinstecken</td>
	</tr>
	<tr>
		<td>Hoher Druck</td>
		<td>Kältekreis und Heizwasser</td>
		<td>Sicherheitsgeräte nicht verstellen oder überbrücken</td>
	</tr>
	<tr>
		<td>Glatteis durch Kondenswasser</td>
		<td>Boden vor der Ausseneinheit</td>
		<td>Ablauf frei halten, bei Frost streuen</td>
	</tr>
</tbody>
</table>

> **GEFAHR:** Sicherheitsgeräte dürfen nie überbrückt, verstellt oder ausgebaut werden. Fällt eines aus, bleibt die Anlage bis zur Reparatur ausgeschaltet.

> **GEFAHR:** Der Schaltkasten A2 hat zwei Einspeisungen, Last über F81, 13 A C und Steuerung über F86, 13 A C. Der Umrichter bleibt nach dem Ausschalten noch geladen. Nur die Elektrofachperson darf ihn öffnen.

### Erste Hilfe

- **Gas eingeatmet:** Person an die frische Luft bringen, ohne sich selbst zu gefährden. Bei Beschwerden 144 rufen.
- **Kaltverbrennung:** Mindestens 15 Minuten mit Wasser spülen, steril abdecken und ärztlich behandeln lassen.
- **Stromunfall:** Zuerst den Strom abschalten, dann helfen. 144 rufen.

## Beschreibung der Anlage

Die Anlage entzieht der Aussenluft Wärme und gibt sie an das Heizwasser ab. Der Propankreis bleibt vollständig in der Ausseneinheit im Freien.

![Ausseneinheit von aussen, 3D-Modell](_static/images/PWP-aussen.png)

### Funktion

1. Der Ventilator saugt Aussenluft durch den Verdampfer. Das kalte Propan nimmt dort Wärme auf und verdampft.
2. Der Verdichter bringt das Gas auf hohen Druck. Dabei wird es heiss.
3. Im Verflüssiger gibt das Propan die Wärme an das Heizwasser ab und wird wieder flüssig.
4. Das Expansionsventil senkt den Druck, und der Kreislauf beginnt von vorn.

Zum Abtauen kehrt das 4-Wege-Ventil den Kreislauf kurz um.

![Fliessschema im Heizbetrieb, Nummern wie in der Stückliste](_static/images/PWP-Fliessschema.png)

> **HINWEIS:** Das Fliessschema zeigt Niederdruck und Durchfluss in der Sicherheitskette ohne Software. Im Elektroschema V1 liegen beide auf Eingängen des Reglers. [OFFEN: Kälte- und Elektrofachperson müssen festlegen, welche Lösung gebaut wird]

### Hauptteile

![Blick ins geöffnete Gerät, Nummern wie in der Stückliste](_static/images/PWP-innen.png)

<table class="docutils">
<thead>
	<tr>
		<th>Pos.</th>
		<th>Bauteil</th>
		<th>Ausführung</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>1</td>
		<td>Verdichter</td>
		<td>Mitsubishi/Siam APB42FAAMT</td>
	</tr>
	<tr>
		<td>2</td>
		<td>Umrichter</td>
		<td>Carel (Vorschlag) PSD1018400</td>
	</tr>
	<tr>
		<td>3</td>
		<td>4-Wege-Ventil</td>
		<td>4-Wege-Ventil für R290, z. B. Sanhua SHF</td>
	</tr>
	<tr>
		<td>4</td>
		<td>Verflüssiger</td>
		<td>Wolf 2982175, Plattenwärmetauscher mit 40 Platten</td>
	</tr>
	<tr>
		<td>5</td>
		<td>Filtertrockner</td>
		<td>Wolf 2075645</td>
	</tr>
	<tr>
		<td>6</td>
		<td>Schauglas</td>
		<td>Danfoss SGP 12SI</td>
	</tr>
	<tr>
		<td>7</td>
		<td>Expansionsventil</td>
		<td>elektronisch, z. B. Carel E2V-Z, Regler z. B. Carel EVD evolution</td>
	</tr>
	<tr>
		<td>8</td>
		<td>Verdampfer</td>
		<td>Lamellenregister, Sonderanfertigung, rund 40 m2 Lamellenfläche</td>
	</tr>
	<tr>
		<td>9</td>
		<td>Ventilator</td>
		<td>Wolf 213870899, EC-Ventilator</td>
	</tr>
	<tr>
		<td>10</td>
		<td>Flüssigkeitsabscheider</td>
		<td>saugseitig, Anschluss 22 mm</td>
	</tr>
	<tr>
		<td>16</td>
		<td>Gassensor</td>
		<td>Danfoss DST G290</td>
	</tr>
	<tr>
		<td>26</td>
		<td>Pufferspeicher</td>
		<td>ThermoFlux PBM 200, 3 bar</td>
	</tr>
	<tr>
		<td>28</td>
		<td>Regler A1</td>
		<td>[OFFEN: Regler A1 wählen]</td>
	</tr>
</tbody>
</table>

### Sicherheitsgeräte

<table class="docutils">
<thead>
	<tr>
		<th>Gerät</th>
		<th>Löst aus bei</th>
		<th>Wirkung</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Gassensor B10</td>
		<td>15 % der unteren Explosionsgrenze</td>
		<td>Verdichter gesperrt, 400 V und 230 V der Ausseneinheit und Ladepumpe aus. Rückstellung mit S1.</td>
	</tr>
	<tr>
		<td>Hochdruckbegrenzer F20</td>
		<td>[OFFEN: Kältefachperson, unter 31.5 bar Überdruck]</td>
		<td>wie Gassensor. Zusätzlich Handrückstellung am Gerät durch die Fachperson.</td>
	</tr>
	<tr>
		<td>Not-Halt S0</td>
		<td>Betätigung</td>
		<td>wie Gassensor</td>
	</tr>
	<tr>
		<td>Niederdruckschalter F21</td>
		<td>[OFFEN: Kältefachperson, Verdichtergrenze 0.7 bar Überdruck]</td>
		<td>Regler stoppt den Verdichter</td>
	</tr>
	<tr>
		<td>Durchflusswächter B12</td>
		<td>zu wenig Heizwasser</td>
		<td>Regler stoppt den Verdichter</td>
	</tr>
	<tr>
		<td>Sicherheitsventil Heizwasser</td>
		<td>2.5 bar</td>
		<td>bläst Heizwasser im Freien ab</td>
	</tr>
	<tr>
		<td>Sicherheitsventil Kältekreis</td>
		<td>[OFFEN: Kältefachperson, falls die Druckberechnung es verlangt]</td>
		<td>bläst Propan ins Freie ab</td>
	</tr>
	<tr>
		<td>Frostschutzventile</td>
		<td>[OFFEN: Typ wählen]</td>
		<td>entleeren die Leitung im Freien bei Frostgefahr</td>
	</tr>
</tbody>
</table>

## Bedienung

### Bedienelemente

<table class="docutils">
<thead>
	<tr>
		<th>Element</th>
		<th>Ort</th>
		<th>Aufgabe</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Q0 Hauptschalter</td>
		<td>Schaltkasten A2</td>
		<td>trennt Last und Steuerung, abschliessbar</td>
	</tr>
	<tr>
		<td>S0 Not-Halt</td>
		<td>Schaltkasten A2</td>
		<td>stoppt die Wärmepumpe sofort</td>
	</tr>
	<tr>
		<td>S1 Rückstellung</td>
		<td>Schaltkasten A2</td>
		<td>gibt die Anlage nach einer Auslösung wieder frei</td>
	</tr>
	<tr>
		<td>Regler A1</td>
		<td>[OFFEN: Ort festlegen]</td>
		<td>Betriebsart, Heizkurve, Warmwasser, Meldungen</td>
	</tr>
	<tr>
		<td>S81 Anlageschalter</td>
		<td>Hauptverteilung</td>
		<td>schaltet die Gruppen der Wärmepumpe und der Notheizung ab</td>
	</tr>
</tbody>
</table>

Menüs und Tasten des Reglers können erst beschrieben werden, wenn er gewählt ist: [OFFEN: Regler A1 wählen].

### Einschalten

1. Ausseneinheit ansehen: Luftein- und Luftaustritt frei, Gehäuse geschlossen, kein Gasalarm.
2. Heizungsdruck ablesen. Sollwert: [OFFEN: Heizungsfachperson, unter 2.5 bar].
3. Anlageschalter S81 und Hauptschalter Q0 einschalten.
4. Falls die Ölsumpfheizung eingebaut ist, die Wartezeit einhalten. [OFFEN: Vorgabe des Verdichterherstellers]
5. Rückstellung S1 drücken.
6. Am Regler die Betriebsart wählen.

Der Verdichter startet verzögert. Zulässige Starts: höchstens 10 pro Stunde. Pause zwischen zwei Starts: mehr als 3 Minuten, bis Hoch- und Niederdruck ausgeglichen sind.

### Ausschalten

**Für kurze Zeit:** Am Regler die Heizung ausschalten. Die Frostschutzfunktion muss aktiv bleiben. [OFFEN: Funktion des gewählten Reglers prüfen]

**Für längere Zeit:** Am Regler ausschalten, warten bis der Verdichter steht, dann Q0 ausschalten.

> **ACHTUNG:** Bei ausgeschaltetem Strom steht die Ladepumpe. Bei Frost kann das Heizwasser in der Ausseneinheit und in den Leitungen gefrieren und den Verflüssiger beschädigen. Dann könnte Propan ins Heizwasser gelangen. Ist die Anlage bei Frostgefahr stromlos, die Leitungen im Freien durch die Heizungsfachperson entleeren lassen.

### Betriebsarten

<table class="docutils">
<thead>
	<tr>
		<th>Betriebsart</th>
		<th>Was passiert</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Heizen</td>
		<td>Regler führt die Vorlauftemperatur nach der Heizkurve</td>
	</tr>
	<tr>
		<td>Warmwasser</td>
		<td>Umschaltventil leitet das Heizwasser zum Warmwasserspeicher</td>
	</tr>
	<tr>
		<td>Abtauen</td>
		<td>Kreislauf kehrt um, Dampf und Schmelzwasser am Gerät sind normal</td>
	</tr>
	<tr>
		<td>EVU-Sperre</td>
		<td>Das Elektrizitätswerk sperrt die Wärmepumpe zeitweise. Der Regler fährt sie geregelt herunter.</td>
	</tr>
	<tr>
		<td>PV-Überschuss</td>
		<td>Der Regler kann Puffer oder Warmwasser höher laden, wenn die PV-Anlage genug liefert</td>
	</tr>
	<tr>
		<td>Notheizung</td>
		<td>Heizstab EB1 mit 6 kW heizt den Pufferspeicher</td>
	</tr>
</tbody>
</table>

### Einstellwerte

<table class="docutils">
<thead>
	<tr>
		<th>Einstellung</th>
		<th>Wert</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Vorlauf bei Auslegung</td>
		<td>50 °C</td>
	</tr>
	<tr>
		<td>Rücklauf bei Auslegung</td>
		<td>45 °C</td>
	</tr>
	<tr>
		<td>Heizkurve</td>
		<td>[OFFEN: nach Wahl des Reglers einstellen]</td>
	</tr>
	<tr>
		<td>Warmwasser</td>
		<td>[OFFEN: bei der Inbetriebnahme festlegen]</td>
	</tr>
	<tr>
		<td>Abtauung</td>
		<td>[OFFEN: Beginn und Ende bei der Inbetriebnahme einstellen]</td>
	</tr>
</tbody>
</table>

> **HINWEIS:** Je tiefer die Vorlauftemperatur, desto weniger Strom braucht die Anlage. Stellen Sie die Heizkurve nur so hoch ein, wie es für warme Räume nötig ist.

### Nach einem Stromausfall

[OFFEN: nach Stromausfall von Hand oder automatisch, Schema V1 sieht nur Handrückstellung mit S1 vor]

1. Ausseneinheit ansehen. Bei Verdacht auf Gasaustritt nicht einschalten, sondern wie bei Gasalarm vorgehen.
2. Kontrollieren, ob die Frostschutzventile Wasser abgelassen haben. In diesem Fall zuerst die Heizungsfachperson rufen.
3. Rückstellung S1 einmal drücken.
4. Startet die Anlage nicht, die Störungstabelle benutzen.

## Störungen

### Vorgehen

1. Meldung am Regler, Uhrzeit und Aussentemperatur notieren.
2. In der Tabelle nachsehen. Nur die Schritte in der Spalte «Selbst tun» ausführen.
3. Die Rückstellung S1 höchstens einmal drücken. Löst die Anlage wieder aus, ausgeschaltet lassen und die Fachperson rufen.

> **GEFAHR:** Nach einem Gasalarm S1 nicht drücken, bevor die Kältefachperson die Anlage freigegeben hat.

### Störungstabelle

<table class="docutils">
<thead>
	<tr>
		<th>Anzeichen</th>
		<th>Mögliche Ursache</th>
		<th>Selbst tun</th>
		<th>Fachperson</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Gasalarm</td>
		<td>Propan tritt aus, Sensor gestört</td>
		<td>Abstand halten, 118 rufen, siehe Kapitel «Das Wichtigste in Kürze»</td>
		<td>Kälte</td>
	</tr>
	<tr>
		<td>Hochdruck ausgelöst</td>
		<td>zu wenig Durchfluss, Schmutzfänger verstopft, Luft im Heizkreis</td>
		<td>Heizungsdruck und Schmutzfänger prüfen</td>
		<td>Kälte, muss F20 von Hand zurückstellen</td>
	</tr>
	<tr>
		<td>Niederdruck ausgelöst</td>
		<td>Verdampfer vereist oder verschmutzt, Ventilator steht, zu wenig Propan</td>
		<td>Luftwege von aussen frei machen</td>
		<td>Kälte</td>
	</tr>
	<tr>
		<td>Durchfluss fehlt</td>
		<td>Pumpe steht, Druck zu tief, Schmutzfänger verstopft, Ventil zu</td>
		<td>Druck, Schmutzfänger und offene Ventile prüfen</td>
		<td>Heizung</td>
	</tr>
	<tr>
		<td>Keine Anzeige am Regler</td>
		<td>Strom fehlt, Sicherung ausgelöst</td>
		<td>Sicherungen in der Hauptverteilung ansehen, einmal einschalten</td>
		<td>Elektro, falls sie wieder auslöst</td>
	</tr>
	<tr>
		<td>Anlage startet nicht, keine Meldung</td>
		<td>EVU-Sperre, Mindestpause, Rückstellung S1 fehlt</td>
		<td>warten, danach S1 einmal drücken</td>
		<td>Elektro</td>
	</tr>
	<tr>
		<td>Umrichter meldet Störung</td>
		<td>Überlast, Phase fehlt, Motor oder Leitung defekt</td>
		<td>Meldung notieren</td>
		<td>Elektro</td>
	</tr>
	<tr>
		<td>Räume werden nicht warm</td>
		<td>Heizkurve zu tief, Luft im Heizkreis, sehr kalte Aussenluft</td>
		<td>Heizkurve leicht erhöhen, im Haus entlüften</td>
		<td>Heizung</td>
	</tr>
	<tr>
		<td>Starkes Eis am Verdampfer</td>
		<td>Abtauung oder Ablaufheizung gestört</td>
		<td>ausschalten, Eis nicht abschlagen</td>
		<td>Kälte</td>
	</tr>
	<tr>
		<td>Wasserlache am Gerät</td>
		<td>Kondenswasser normal, Ablauf verstopft oder gefroren, Sicherheitsventil offen</td>
		<td>Ablauf von aussen prüfen, Heizungsdruck ablesen</td>
		<td>Heizung</td>
	</tr>
	<tr>
		<td>Laute oder neue Geräusche</td>
		<td>Ventilator streift, Dämpfer lose, Verdichter defekt</td>
		<td>ausschalten</td>
		<td>Kälte</td>
	</tr>
</tbody>
</table>

### Betrieb bei gestörter Wärmepumpe

Die Notheizung im Haus wird über die Gruppe F82 gespeist und kann weiter heizen, auch wenn die Sicherheitskette die Ausseneinheit abgeschaltet hat. Der Regler muss dazu laufen. Der Stromverbrauch ist dabei deutlich höher als mit der Wärmepumpe.

## Pflege und Wartung

### Durch den Betreiber

<table class="docutils">
<thead>
	<tr>
		<th>Wann</th>
		<th>Arbeit</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Wöchentlich im Winter</td>
		<td>Schnee, Laub und Eiszapfen aussen entfernen, Luftwege frei halten</td>
	</tr>
	<tr>
		<td>Monatlich im Winter</td>
		<td>Kondensatablauf und Lüftungsschlitze von aussen prüfen</td>
	</tr>
	<tr>
		<td>Monatlich</td>
		<td>Heizungsdruck ablesen und notieren, auf ungewohnte Geräusche achten</td>
	</tr>
	<tr>
		<td>Jährlich</td>
		<td>Schmutzfänger im Haus reinigen, nach Einweisung</td>
	</tr>
	<tr>
		<td>Jährlich</td>
		<td>Schutzbereich abgehen: keine neuen Zündquellen, Öffnungen oder Bauten</td>
	</tr>
</tbody>
</table>

Zum Reinigen aussen genügt ein feuchtes Tuch. Keinen Hochdruckreiniger und keine brennbaren Reinigungsmittel verwenden. Vor jeder Reinigung am Schaltkasten A2 den Hauptschalter Q0 ausschalten und abschliessen.

### Durch Fachpersonen

<table class="docutils">
<thead>
	<tr>
		<th>Wann</th>
		<th>Arbeit</th>
		<th>Wer</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Jährlich</td>
		<td>Dichtheit des Kältekreises prüfen</td>
		<td>Kälte</td>
	</tr>
	<tr>
		<td>jährlich durch die Fachperson, Herstellervorgabe prüfen</td>
		<td>Gassensor B10 mit Prüfgas auslösen</td>
		<td>Kälte</td>
	</tr>
	<tr>
		<td>Jährlich</td>
		<td>Hochdruckbegrenzer, Niederdruckschalter und Durchflusswächter prüfen</td>
		<td>Kälte</td>
	</tr>
	<tr>
		<td>Jährlich</td>
		<td>Not-Halt und Sicherheitskette prüfen: jeder Auslöser muss STO, Q1 und K11 abschalten</td>
		<td>Elektro</td>
	</tr>
	<tr>
		<td>Jährlich</td>
		<td>Verdampfer reinigen, Kondensatwanne und Ablaufheizung prüfen</td>
		<td>Kälte</td>
	</tr>
	<tr>
		<td>Jährlich</td>
		<td>Betriebswerte messen und mit der Inbetriebnahme vergleichen</td>
		<td>Kälte</td>
	</tr>
	<tr>
		<td>Jährlich</td>
		<td>Sicherheitsventil Heizwasser, Ausdehnungsgefäss und Wasserqualität prüfen</td>
		<td>Heizung</td>
	</tr>
</tbody>
</table>

> **GEFAHR:** Vor Arbeiten am geöffneten Gerät muss die Fachperson prüfen, dass kein Propan in der Luft ist. Alle Geräte und Werkzeuge müssen für R290 geeignet sein.

### Vorschriften in der Schweiz

- Anlagen mit mehr als 3 kg Kältemittel sind dem BAFU zu melden, und es ist ein Wartungsheft zu führen. Das gilt auch für Propan.
- Ab 1.5 kg Propan gilt zusätzlich die EKAS-Richtlinie 6517 «Flüssiggas».
- Füllmenge dieser Anlage: [OFFEN: Kältefachperson, Ziel unter 1.5 kg]. Auch darunter wird empfohlen, alle Prüfungen im Protokoll am Ende dieser Anleitung festzuhalten.

## Technische Daten

### Gesamtanlage

<table class="docutils">
<thead>
	<tr>
		<th>Angabe</th>
		<th>Wert</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Typ</td>
		<td>PWP 10 Luft-Wasser</td>
	</tr>
	<tr>
		<td>Hersteller</td>
		<td>Eigenbau</td>
	</tr>
	<tr>
		<td>Baujahr</td>
		<td>[OFFEN: nach dem Bau eintragen]</td>
	</tr>
	<tr>
		<td>Seriennummer</td>
		<td>[OFFEN: nach dem Bau eintragen]</td>
	</tr>
	<tr>
		<td>Bauart</td>
		<td>Luft-Wasser, Monoblock im Freien, Scrollverdichter mit Umrichter, Heizung und Warmwasser</td>
	</tr>
	<tr>
		<td>Betriebsart</td>
		<td>Heizen, Warmwasser und Abtauen</td>
	</tr>
	<tr>
		<td>Heizleistung</td>
		<td>10 kW</td>
	</tr>
	<tr>
		<td>Auslegungstemperatur aussen</td>
		<td>[OFFEN: kälteste Auslegungstemperatur festlegen]</td>
	</tr>
	<tr>
		<td>Einsatzgrenzen</td>
		<td>[OFFEN: durch Kältefachperson festlegen]</td>
	</tr>
	<tr>
		<td>Schallleistungspegel</td>
		<td>[OFFEN: messen, Lärmschutznachweis]</td>
	</tr>
	<tr>
		<td>Breite x Tiefe x Höhe ohne Sockel</td>
		<td>1300 mm x 600 mm x 1000 mm</td>
	</tr>
	<tr>
		<td>Gewicht</td>
		<td>ca. 240 kg</td>
	</tr>
</tbody>
</table>

### Leistung und Stromverbrauch

Gerechnete Werte bei 10 kW Heizleistung und 50 °C Vorlauf, ohne Abtauen. Sie sind nach der Inbetriebnahme durch Messwerte zu ersetzen.

<table class="docutils">
<thead>
	<tr>
		<th>Aussenluft</th>
		<th>Aufnahme Verdichter</th>
		<th>COP ganze Anlage</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>ca. +10 °C</td>
		<td>2.9 kW</td>
		<td>3.2</td>
	</tr>
	<tr>
		<td>ca. +1 °C</td>
		<td>3.9 kW</td>
		<td>2.4</td>
	</tr>
	<tr>
		<td>ca. -7 °C</td>
		<td>4.3 kW</td>
		<td>2.1</td>
	</tr>
</tbody>
</table>

Unter etwa -7 °C Aussenluft reicht die Verdichterdrehzahl nach dieser Rechnung nicht mehr für 10 kW. Die Notheizung muss dann mithelfen.

### Kältekreis

<table class="docutils">
<thead>
	<tr>
		<th>Angabe</th>
		<th>Wert</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Kältemittel</td>
		<td>R290 (Propan)</td>
	</tr>
	<tr>
		<td>Füllmenge</td>
		<td>[OFFEN: Kältefachperson, Ziel unter 1.5 kg]</td>
	</tr>
	<tr>
		<td>Explosionsbereich in Luft</td>
		<td>1.7 bis 10.8 Vol.-%</td>
	</tr>
	<tr>
		<td>Zündtemperatur</td>
		<td>470 °C</td>
	</tr>
	<tr>
		<td>Siedepunkt bei Normaldruck</td>
		<td>-42.1 °C</td>
	</tr>
	<tr>
		<td>Verdichter</td>
		<td>Scrollverdichter mit BLDC-Motor, 42 cm3</td>
	</tr>
	<tr>
		<td>Drehzahl</td>
		<td>15 bis 120 U/s</td>
	</tr>
	<tr>
		<td>Motor-Nennleistung</td>
		<td>2.5 kW</td>
	</tr>
	<tr>
		<td>Motorfreigabe</td>
		<td>[OFFEN: Hersteller muss rund 4.3 kW Aufnahme bei 120 U/s freigeben]</td>
	</tr>
	<tr>
		<td>Öl</td>
		<td>PZ46M, 0.9 l</td>
	</tr>
	<tr>
		<td>Hochdruck höchstens</td>
		<td>31.5 bar Überdruck</td>
	</tr>
	<tr>
		<td>Niederdruck mindestens</td>
		<td>0.7 bar Überdruck</td>
	</tr>
	<tr>
		<td>Druckgastemperatur höchstens</td>
		<td>115 °C, je nach Drehzahl und Betriebspunkt 120 °C</td>
	</tr>
	<tr>
		<td>Prüfdruck</td>
		<td>[OFFEN: Kältefachperson]</td>
	</tr>
	<tr>
		<td>Leistungsnachweis Verflüssiger</td>
		<td>[OFFEN: für 10 kW nachrechnen lassen, Druckstufe anfragen]</td>
	</tr>
	<tr>
		<td>Kälteleistung Verdampfer</td>
		<td>ca. 7 kW</td>
	</tr>
	<tr>
		<td>Luftmenge</td>
		<td>ca. 3500 m3/h</td>
	</tr>
</tbody>
</table>

### Heizwasser

<table class="docutils">
<thead>
	<tr>
		<th>Angabe</th>
		<th>Wert</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Vorlauf / Rücklauf</td>
		<td>50 °C / 45 °C</td>
	</tr>
	<tr>
		<td>Durchfluss</td>
		<td>1700 l/h</td>
	</tr>
	<tr>
		<td>Betriebsdruck</td>
		<td>[OFFEN: Heizungsfachperson, unter 2.5 bar]</td>
	</tr>
	<tr>
		<td>Sicherheitsventil</td>
		<td>2.5 bar</td>
	</tr>
	<tr>
		<td>Wasserqualität</td>
		<td>[OFFEN: Vorgabe des Verflüssigerherstellers einholen]</td>
	</tr>
	<tr>
		<td>Pufferspeicher</td>
		<td>200 l</td>
	</tr>
</tbody>
</table>

### Elektrik

<table class="docutils">
<thead>
	<tr>
		<th>Angabe</th>
		<th>Wert</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Netzanschluss</td>
		<td>3/PE 400 V, 50 Hz</td>
	</tr>
	<tr>
		<td>Steuerspannung</td>
		<td>230 V AC und 24 V DC (PELV)</td>
	</tr>
	<tr>
		<td>Netzstrom bei Höchstleistung</td>
		<td>rund 9 bis 10 A je Phase, geschätzt</td>
	</tr>
	<tr>
		<td>Vorsicherung Last</td>
		<td>F81, 13 A C</td>
	</tr>
	<tr>
		<td>Vorsicherung Steuerung</td>
		<td>F86, 13 A C</td>
	</tr>
	<tr>
		<td>Fehlerstromschutz</td>
		<td>[OFFEN: Elektrofachperson, falls verlangt nur Typ B]</td>
	</tr>
	<tr>
		<td>Umrichter Nennstrom</td>
		<td>18 A</td>
	</tr>
	<tr>
		<td>Umrichter im Lieferumfang</td>
		<td>[OFFEN: klären, ob dem Verdichter ein Umrichter beiliegt]</td>
	</tr>
	<tr>
		<td>Motorleitung höchstens</td>
		<td>5 m</td>
	</tr>
	<tr>
		<td>Ansteuerung Ventilator</td>
		<td>[OFFEN: 0-10 V oder PWM klären]</td>
	</tr>
	<tr>
		<td>Schnittstelle Regler</td>
		<td>Modbus RTU über RS485</td>
	</tr>
</tbody>
</table>

## Ausserbetriebnahme und Entsorgung

1. Die Kältefachperson beauftragen. Das Propan darf nur sie absaugen oder gefahrlos ablassen.
2. Die Elektrofachperson trennt beide Einspeisungen und sichert sie gegen Wiedereinschalten.
3. Die Heizungsfachperson entleert die Leitungen im Freien.
4. Verdichteröl getrennt sammeln. Es enthält gelöstes Propan und kann brennbares Gas abgeben.
5. Verdichter, Wärmetauscher und Elektronik zur Rückgabestelle für Elektrogeräte oder zum Fachbetrieb bringen.
6. War die Anlage beim BAFU gemeldet, die Ausserbetriebnahme dort ebenfalls melden.

## Übergabe und Protokoll

### Freigabe vor dem ersten Betrieb

<table class="docutils">
<thead>
	<tr>
		<th>Prüfung</th>
		<th>Datum</th>
		<th>Name und Unterschrift</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Heizwasser gefüllt, entlüftet, Durchfluss gemessen</td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td>Elektrische Messungen bestanden, Protokoll vorhanden</td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td>Jeder Sicherheitsschalter einzeln ausgelöst, Verdichter jedes Mal gesperrt</td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td>Propan eingefüllt, Menge auf dem Typenschild, Dichtheit geprüft</td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td>Drehrichtung des Verdichters geprüft</td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td>Schutzbereich festgelegt und gekennzeichnet</td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td>Warnschild für brennbares Kältemittel angebracht</td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td>Betreiber eingewiesen, Anleitung übergeben</td>
		<td></td>
		<td></td>
	</tr>
</tbody>
</table>

### Wartungsprotokoll

<table class="docutils">
<thead>
	<tr>
		<th>Datum</th>
		<th>Arbeit und Messwerte</th>
		<th>Name und Firma</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td></td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td></td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td></td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td></td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td></td>
		<td></td>
		<td></td>
	</tr>
	<tr>
		<td></td>
		<td></td>
		<td></td>
	</tr>
</tbody>
</table>

## Quellen

- [Datenblatt Verdichter APB42FAAMT](https://www.hawco.co.uk/product/attachment/APB42FAAMT/42CC_R290_3-Phase_Inverter_Scroll_Compressor_SCI_APB42FAAMT_Datasheet_2024.pdf)
- [suissetec-Merkblatt R290 im Freien](https://merkblatt.suissetec.ch/de-CH/HEIZ241/file/HEIZ241.pdf)
- [BAFU: Meldepflicht für Kälteanlagen und Wärmepumpen](https://www.bafu.admin.ch/dam/de/sd-web/S7MwclQmEMsk/faq-meldung-kaelteanlagen-und-waermepumpen.pdf)
- [BAFU: Betrieb und Wartung von Anlagen mit Kältemitteln](https://www.bafu.admin.ch/dam/bafu/de/dokumente/chemikalien/uv-umwelt-vollzug/anlagen-und-geraete-mit-kaeltemitteln-betrieb-und-wartung.pdf.download.pdf/UV-0615-D_Kaelteanlagen-Wartung_2025.pdf)
- [Sicherheitsdatenblatt R290](https://fuhrmeister-gmbh.de/pdf/sds/R290_Sicherheitsdatenblatt_DE.pdf)
- Stückliste, Montageanleitung und Elektroschema V1 der Propan-Wärmepumpe, Dezember 2026
