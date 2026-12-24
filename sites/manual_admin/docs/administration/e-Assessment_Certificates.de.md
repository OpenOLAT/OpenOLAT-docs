# e-Assessment Administration: Zertifikate {: #certificates}

Systemadministrator:innen legen hier fest, wer externe Zertifikate hochladen darf, welche Zertifikatsvorlagen zur Auswahl stehen und wie fehlerhafte Zertifikate repariert werden. Sie finden die Einstellungen in der System-Administration unter:<br>
`Administration > e-Assessment > Zertifikate`

Über der Ansicht stehen drei Schaltflächen nebeneinander, die Segmente "Zertifikate Konfiguration", "Zertifikate Vorlage" und "Wartung". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter.

## Zertifikate Konfiguration {: #tab_config}

Zertifikate, die Personen ausserhalb von OpenOlat erworben haben, lassen sich hochladen. Im Segment "Zertifikate Konfiguration" bestimmen Sie, ob Benutzer:innen und Benutzerverwalter:innen solche externen Zertifikate hochladen dürfen. Sollen Linienvorgesetzte oder Betreuer:innen externe Zertifikate für andere Personen hochladen, brauchen sie das Recht "Externe Zertifikate hochladen". Linienvorgesetzten erteilen Sie es bei der Organisation, siehe [Modul Organisationen](Modules_Organisations.de.md#rights_linemanager). Betreuer:innen erteilen Sie es unter `Administration > Module > Rolle Person zu Person`.

Im selben Segment richten Sie ein, dass OpenOlat beim Ausstellen eines Zertifikats eine Kopie an Linienvorgesetzte oder an eine andere E-Mail-Adresse verschickt, zum Beispiel an die Personalabteilung. Betreuer:innen erhalten eine Kopie über das Recht "Kopie Zertifikate per E-Mail", ebenfalls unter "Rolle Person zu Person".


[Zum Seitenanfang ^](#certificates)

---

## Zertifikate Vorlage {: #tab_templates}

Im Segment "Zertifikate Vorlage" bestimmen Sie, welche Zertifikatsvorlagen Kursbesitzer:innen für ihren Kurs zur Auswahl haben. Diese wählen die Vorlage unter `Kurs > Administration > Einstellungen > Tab "Bewertung"` im Abschnitt "Zertifikat".

Die gleiche Auswahl der Zertifikatsvorlagen steht auch in Zertifikatsprogrammen zur Verfügung.

Die mitgelieferte Standardvorlage ist HTML-basiert. HTML-Vorlagen sind die empfohlene Variante. PDF-Formulare funktionieren weiterhin. Setzen Sie sie nur ein, wenn der [PDF-Dienst](External_Tools_PDF_Generator.de.md) Gotenberg nicht installiert ist. [:octicons-tag-16:{ title="ab Release 21.0 (OO-9585)" }](https://track.frentix.com/issue/OO-9585)

Mit "Vorlage hochladen" fügen Sie eigene Vorlagen hinzu: HTML-Vorlagen als ZIP-Datei mit der Datei "index.html" im Hauptverzeichnis, PDF-Formulare als PDF-Datei. Die Liste enthält nur diese Vorlagen. Die Standardvorlage gehört zur Installation und steht bei der Vorlagenwahl als Eintrag "Default" bereit.


[Zum Seitenanfang ^](#certificates)

---


## Wartung [:octicons-tag-16:{ title="ab Release 20.3.7 (OO-9659)" }](https://track.frentix.com/issue/OO-9659) {: #tab_maintenance}

!!! info "frentix-Kund:innen"
    Takt und Anzahl der Versuche, mit denen OpenOlat die PDF-Dateien erzeugt, sind Teil der Serverkonfiguration. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Änderung.

Meldet eine Person, dass sich ihr Zertifikat nicht herunterladen lässt oder als leere PDF-Datei angekommen ist, finden Systemadministrator:innen im Segment "Wartung" alle betroffenen Zertifikate und erzeugen die PDF-Dateien neu.

OpenOlat stellt ein Zertifikat sofort aus und erzeugt die PDF-Datei danach im Hintergrund. Bis sie vorliegt, trägt das Zertifikat den Status "Hängig". Antwortet der PDF-Dienst nicht, wechselt das Zertifikat auf "Fehler", und OpenOlat wiederholt die Erzeugung automatisch. Erst wenn alle Versuche gescheitert sind, bleibt es endgültig im Status "Fehler" und braucht das Segment "Wartung". Die Person erhält die Benachrichtigung nach dem ersten Versuch, auch wenn die PDF-Datei noch fehlt. Gelingt ein späterer Versuch, folgt eine zweite E-Mail mit dem Zertifikat. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9128)" }](https://track.frentix.com/issue/OO-9128)

In der Standardkonfiguration des Servers prüft OpenOlat alle fünf Minuten, ob PDF-Dateien zu erzeugen sind, und wiederholt eine gescheiterte Erzeugung nach einer Stunde, höchstens zehnmal. Scheitern drei Zertifikate hintereinander, bricht OpenOlat den Durchgang ab und setzt beim nächsten Termin neu an. Ändern lassen sich diese Werte nur in der Serverkonfiguration, eine Änderung gilt ab dem nächsten Neustart.

Die Neuerstellung ersetzt nur die PDF-Datei. Seriennummer, Ausstellungsdatum und Gültigkeitsdauer bleiben unverändert. Auch bei einer Rezertifizierung bleibt das neu erzeugte Zertifikat das aktuelle Zertifikat der Person.

Bevor Sie Zertifikate neu erzeugen, stellen Sie sicher, dass der [PDF-Dienst](External_Tools_PDF_Generator.de.md) erreichbar ist. Sonst schlägt auch die Neuerstellung fehl.

![Resultat mit einem fehlerhaften Zertifikat hervorgehoben, darunter Checkbox und Button zum Neuerzeugen](assets/e-assessment_certificates_tab_maintenance_v1_de.png){ class="shadow lightbox" title="Segment Wartung auf der Seite Zertifikate" }

### Fehlerhafte Zertifikate suchen {: #search_broken_certificates}

1. Grenzen Sie im Feld "Suchbereich" den Zeitraum ein, in dem der PDF-Dienst ausgefallen ist. Lassen Sie beide Datumsfelder leer, prüft OpenOlat alle Zertifikate.
2. Klicken Sie "Suchen". Das "Resultat" meldet "Keine fehlerhaften Zertifikate im gewählten Bereich gefunden" oder die Anzahl der gefundenen Zertifikate.

Die Suche findet Zertifikate, deren PDF-Datei fehlt oder leer ist, sowie alle Zertifikate im Status "Fehler". Hat eine Person aus demselben Kurs oder Zertifikatsprogramm mehrere Zertifikate, prüft OpenOlat nur das aktuelle.

### PDF-Dateien neu erzeugen {: #regenerate_certificates}

Findet die Suche fehlerhafte Zertifikate, erscheinen die Checkbox "E-Mail erneut an Empfänger senden" und die Schaltfläche "Zertifikate neu erzeugen".

1. Entscheiden Sie, ob die Personen erneut benachrichtigt werden. Ohne Häkchen ersetzt OpenOlat nur die PDF-Datei, und niemand erhält eine E-Mail. Mit Häkchen verschickt OpenOlat die Benachrichtigung mit dem Zertifikat erneut an die Person. Bei Zertifikaten aus Einzelkursen verschickt OpenOlat zusätzlich die Kopien, die im Segment "Zertifikate Konfiguration" eingerichtet sind. Bei Zertifikaten aus Zertifikatsprogrammen erhält nur die Person die E-Mail.
2. Klicken Sie "Zertifikate neu erzeugen". Der Dialog nennt die Anzahl der Zertifikate und, falls gewählt, der E-Mails. Bestätigen Sie mit "Neu erzeugen" oder "Neu erzeugen und senden".
3. OpenOlat erzeugt die PDF-Dateien im Hintergrund. Wiederholen Sie die Suche, um das Resultat zu prüfen: Erfolgreich neu erzeugte Zertifikate erscheinen nicht mehr im Resultat.

[Zum Seitenanfang ^](#certificates)

---


## Weiterführende Informationen {: #further_information}

[Modul Organisationen >](Modules_Organisations.de.md)<br>
[Externe Werkzeuge: PDF Generator >](External_Tools_PDF_Generator.de.md)<br>
[Persönliche Erfolge/Leistungen: Zertifikate >](../../manual_user/personal_menu/Certificates.de.md)<br>
[Kurseinstellungen - Tab Bewertung: Zertifikate und Rezertifizierung >](../../manual_user/learningresources/Course_Settings_Assessment_Certificate.de.md)<br>
[Course Planner: Zertifikatsprogramme >](../../manual_user/area_modules/Course_Planner_Certification_Programs.de.md)<br>
[Coaching - Reports: Zertifikate >](../../manual_user/area_modules/Reports_Certficates.de.md)

[Zum Seitenanfang ^](#certificates)
