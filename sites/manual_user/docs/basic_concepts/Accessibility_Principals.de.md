# Barrierefreiheit: Grundsätze {: #principals}

Die WCAG (Web Content Accessibility Guidelines) sind ein internationaler Standard für barrierefreie Webinhalte. Sie kennen drei Konformitätsstufen: A als niedrigste, AA und AAA als höchste. Ziel der Entwicklung von OpenOlat ist die Stufe AA der Version WCAG 2.1. Den Text der Richtlinie finden Sie beim W3C: [WCAG 2.1 (W3C)](https://www.w3.org/TR/WCAG21/)

In vielen Ländern nennen oder verlangen Gesetze und Vorgaben für öffentlich-rechtliche Institutionen den Standard WCAG 2.1 AA.

Wie barrierefrei eine Seite ist, die Sie im [Content Editor](Content_Editor/index.de.md) gestalten, hängt auch von Ihren Inhalten ab. Beim Hochladen eines Bildes tragen Sie zum Beispiel im Feld "Alt-Text" eine Beschreibung ein, die Screenreader vorlesen.

## Bedienung mit Tastatur und Screenreader [:octicons-tag-16:{ title="ab Release 21.2 (OO-9603)" }](https://track.frentix.com/issue/OO-9603){:target="_blank"} {: #keyboard_screenreader}

Sie können OpenOlat mit der Tastatur bedienen, und ein Screenreader sagt Ihnen an, was ein Bedienelement ist und in welchem Zustand es steht. Die Tastaturbedienung ist in allen Bereichen und für jede Rolle eingeschaltet. Der Fokus markiert das Element, auf das Ihre nächste Taste wirkt.

### Reihenfolge mit der Tab-Taste {: #tab_order}

Mit der Tab-Taste gelangen Sie von Element zu Element, in der Reihenfolge, in der die Elemente auf dem Bildschirm angeordnet sind. Mit Umschalt+Tab gehen Sie zurück. In der Toolbar eines Kurses kommen zuerst die Werkzeuge links, etwa "Administration" und "Status", dann die Werkzeuge in der Mitte, etwa "Infoseite" und "Kurssuche", und zuletzt die auf der rechten Seite, etwa "Mein Kurs" und "Rolle".

Bei Textfeldern mit einer Werkzeugleiste zum Formatieren, etwa im HTML-Editor einer HTML-Seite, gelangen Sie aus dem Text mit Alt+F10 in die Werkzeugleiste. Auf dem Mac drücken Sie Option+F10, oder fn+Option+F10, wenn die F-Tasten Helligkeit und Lautstärke steuern. Die Werkzeugleiste ordnet ihre Buttons in Gruppen, etwa für die Schrift, für Listen und für das Einfügen von Bildern und Links. Mit der Tab-Taste springen Sie zur nächsten Gruppe, mit Umschalt+Tab zur vorherigen, mit den Pfeiltasten von Button zu Button innerhalb einer Gruppe. Ein Screenreader sagt den Namen jedes Buttons an. Die Eingabetaste löst den Button aus, und mit Escape kehren Sie in den Text zurück.

### Menüs und Dialoge {: #menus_dialogs}

Das 3-Punkte-Menü ("Weitere Aktionen") einer Tabellenzeile erreichen Sie mit der Tab-Taste und öffnen es mit der Eingabetaste oder der Leertaste. Der Fokus springt auf den ersten Menüpunkt, und mit Escape schliessen Sie das Menü wieder. Nach einer Aktion aus dem Menü, etwa einem Export, steht der Fokus wieder auf dem Button, mit dem Sie das Menü geöffnet haben, auch wenn OpenOlat dabei die Tabelle neu lädt.

Ein Dialog setzt den Fokus beim Öffnen in das erste Eingabefeld. Ein anderes Fenster, das sich über der Seite öffnet, etwa mit den Details eines Eintrags, setzt ihn auf das erste Element, das Sie bedienen können. Wenn Sie einen Dialog oder ein solches Fenster schliessen, kehrt der Fokus zum Element zurück, das es geöffnet hat. Meldet ein Dialog beim Speichern einen Fehler, steht der Fokus weiter im Dialog, damit Sie die Eingabe korrigieren. Wechseln Sie in der Toolbar eines Kurses "Status" oder "Rolle", steht der Fokus danach weiter auf diesem Werkzeug.

### Eingabetaste in Formularen {: #enter_key}

Steht der Fokus in einem Eingabefeld, sendet die Eingabetaste das Formular ab. Steht der Fokus auf einem Button in einem Formular, löst die Eingabetaste diesen Button aus, zum Beispiel ein Symbol, das Sie in einem Formular auswählen.

### Was ein Screenreader ansagt {: #screenreader}

- **Krümelnavigation:** Ein Screenreader sagt die Pfadanzeige über dem Inhalt als Navigation "Krümelnavigation" an und die geöffnete Seite als aktuelle Seite.
- **Spaltentitel:** Sortierbare Spaltentitel sind Buttons. Der Spaltentitel, nach dem die Liste gerade sortiert ist, sagt zusätzlich die Richtung an, "Aufsteigend" oder "Absteigend". Wie Sie über die Spaltentitel sortieren, beschreibt [Mit Tabellen arbeiten](Table_Concept.de.md#sorting).
- **Schieberegler:** Ein Schieberegler nennt seine Beschriftung, den Wertebereich und den gewählten Wert. In einem Formular oder einer Umfrage mit Schiebereglern sagt der Screenreader als Beschriftung die Texte links und rechts des Schiebereglers an.
- **Uhrzeit:** Die Felder für Stunde und Minute eines Datums tragen die Beschriftung des Datumsfelds und dazu "Stunde" oder "Minute", bei einem Zeitraum zusätzlich "Beginn" oder "Ende".
- **Deaktivierte Buttons:** Ein deaktivierter Button wird mit seinem Namen und als deaktiviert angesagt.

## Weiterführende Informationen {: #further_information}

[WCAG 2.1 (W3C) >](https://www.w3.org/TR/WCAG21/)<br>
[Content Editor >](Content_Editor/index.de.md)<br>
[Mit Tabellen arbeiten >](Table_Concept.de.md)<br>
[Barrierefreiheit: Farben >](Accessibility_Colors.de.md)

[Zum Seitenanfang ^](#principals)
