# Coaching - Reports {: #reports}

Sie möchten auswerten, welche der Personen, die Sie betreuen, ein Zertifikat erhalten haben, oder ihre Absenzen und Buchungsaufträge überblicken? Im Coaching erzeugen Sie dafür im Bereich "Reports" aus einer Reportvorlage eine Excel-Datei. Die Vorlagen sind nach Kategorien gegliedert, etwa Zertifikate, Absenzen und Buchungsaufträge, und Sie sehen nur die Vorlagen, die Sie ausführen dürfen.

## Wer kann Zertifikats-Reports ausführen? [:octicons-tag-16:{ title="ab Release 20.0 (OO-8371)" }](https://track.frentix.com/issue/OO-8371) {: #access}

Die Reportvorlagen der Kategorie "Zertifikate" stehen folgenden Rollen zur Verfügung:

* Betreuer:innen von Kursen
* Betreuer:innen von Bildungsprodukten
* Linienvorgesetzte
* Ausbildungsverantwortliche

Der Report enthält die Zertifikatsdaten der Personen, für die Sie in dieser Rolle zuständig sind.

!!! note "Sie sehen den Button Reports nicht?"
    Den Button "Reports" im Coaching sehen Besitzer:innen und Betreuer:innen von Kursen und anderen Lernressourcen sowie Klassenlehrer:innen. Linienvorgesetzte, Ausbildungsverantwortliche und Rollen aus einer Personenbeziehung sehen ihn nur mit dem Recht "Absenzen-Report" oder "Buchungsaufträge-Report". Ohne eines dieser Rechte fehlt ihnen der Button und damit auch der Weg zu den Vorlagen der Kategorie "Zertifikate". Alle Buttons im Vergleich zeigt der Abschnitt [Wer sieht welchen Button?](../Coaching/Who_Sees_What.de.md#visibility). [:octicons-tag-16:{ title="ab Release 21.2.0 (OO-9652)" }](https://track.frentix.com/issue/OO-9652){:target="_blank"}<br>
    Wann der Eintrag "Coaching" im Hauptmenü erscheint, beschreibt die Seite [Coaching - Wer sieht was?](../Coaching/Who_Sees_What.de.md#availability). Wie Rollen vergeben werden, zeigt die Seite [Rollen zuweisen](../../basic_concepts/Assign_Roles.de.md).

[Zum Seitenanfang ^](#reports)

---

## So erstellen Sie einen Excel-Report [:octicons-tag-16:{ title="ab Release 20.0 (OO-8368)" }](https://track.frentix.com/issue/OO-8368) {: #create_report}

1. Öffnen Sie im Hauptmenü `Coaching > Reports`. Der Button "Reports" steht auf der Einstiegsseite in der Gruppe "Steuerung".
2. Klicken Sie in der Tabelle "Reportvorlagen" auf den Namen der gewünschten Vorlage oder auf das Symbol "Report generieren" in der Spalte "Ausführen". Der Dialog mit den Parametern öffnet sich.
3. Wählen Sie den Zeitraum, wie im Abschnitt [Parameter wählen](#parameters) beschrieben, und klicken Sie auf "Report ausführen". [:octicons-tag-16:{ title="ab Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}
4. OpenOlat erzeugt den Report als Excel-Datei (.xlsx) im Hintergrund und listet ihn im Abschnitt "Exportverlauf" auf.
5. Klicken Sie beim erzeugten Report auf "Herunterladen".

![Der Button Reports in der Gruppe Steuerung der Einstiegsseite Coaching öffnet die Reportvorlagen](../assets/coaching_reports1_v3_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching · 2026.12.09" }

[Zum Seitenanfang ^](#reports)

---

## Parameter wählen [:octicons-tag-16:{ title="ab Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"} {: #parameters}

Im Dialog mit den Parametern legen Sie fest, welchen Zeitraum der Report umfasst. Die Beschriftung über den drei Karten nennt, worauf sich der Zeitraum bezieht. Vorgewählt sind "Relativ zu heute" und "Letzte 4 Wochen".

| Karte | Zeitraum des Reports |
|-------|----------------------|
| Relativ zu heute | Die letzten Tage, Wochen oder Monate bis heute: "Letzte 7 Tage", "Letzte 4 Wochen", "Letzte 6 Monate", "Letzte 12 Monate" oder "Letzte 24 Monate". |
| Bestimmter Zeitraum | Unter "Zeitraum" wählen Sie "Benutzerdefiniert" mit eigenem Von- und Bis-Datum, "Zeitabschnitt" mit einem der angelegten Zeitabschnitte, etwa einem Semester, oder "Geschäftsjahr" mit "Aktuelles Jahr", "Letztes Jahr" oder "Letzte 2 Jahre". "Aktuelles Jahr" umfasst das ganze laufende Geschäftsjahr, "Letztes Jahr" das Geschäftsjahr davor, "Letzte 2 Jahre" die zwei Geschäftsjahre davor ohne das laufende. Bei Zeitabschnitt und Geschäftsjahr zeigt "Von / Bis" die Daten an, die der Report verwendet. |
| Alle | Keine Einschränkung des Zeitraums. |

Die Auswahl "Zeitabschnitt" erscheint nur, wenn das [Modul Zeitabschnitte](../../../manual_admin/administration/Modules_Time_Period.de.md) eingeschaltet ist und mindestens ein Zeitabschnitt angelegt ist.

!!! info "Kontakt"
    Das Geschäftsjahr beginnt am 1. Januar, sofern für Ihre OpenOlat-Instanz kein anderer Beginn eingerichtet ist. Der Beginn ist Teil der Serverkonfiguration und gilt nach einer Änderung erst ab dem nächsten Neustart. Für eine Änderung wenden Sie sich an Ihre Organisation.

Je nach Vorlage gilt der Zeitraum für ein anderes Datum:

| Vorlage | Beschriftung | Der Zeitraum gilt für |
|---------|--------------|-----------------------|
| Buchungsaufträge | Buchungsdatum | das Auftragsdatum der Buchung |
| Absenzen | Absenzendatum | Termine, die im Zeitraum beginnen und enden |
| Zertifikate | Ausstellungsdatum | das Ausstellungsdatum des Zertifikats |

![Ein Klick auf eine Reportvorlage öffnet den Dialog mit den drei Karten für den Zeitraum; der erzeugte Report nennt die Parameter im Titel, unter Info und im Arbeitsblatt Zusatzinformationen](../assets/reports_parameters_v1_de.svg){ class="lightbox" title="Vom Klick zum Report · 2026.12.15" }

### Nur Änderungen seit {: #changed_since}

Bei der Vorlage "Buchungsaufträge" finden Sie unter "Weitere Einschränkungen" das Feld "Nur Änderungen seit". Damit holen Sie etwa für die Rechnungsstellung nur die Buchungen, die seit dem letzten Export dazugekommen sind oder sich geändert haben. Der Report enthält dann nur Buchungen, die an diesem Datum oder danach erstellt, geändert oder storniert wurden. Als Änderung zählt auch eine geänderte Rechnungsadresse oder eine Änderung an den Benutzerdaten der Person; massgebend ist die Spalte "Letzte Änderung", siehe [Coaching - Reports: Buchungsaufträge](../Coaching_Reports_BookingOrders.de.md#columns). Das Datum darf nicht in der Zukunft liegen.

Der Filter gilt zusätzlich zum Zeitraum: Eine Buchung erscheint nur, wenn ihr Auftragsdatum im Zeitraum liegt und sie seit dem Datum geändert wurde. Brauchen Sie alle Änderungen seit einem Datum, gleich wann gebucht wurde, wählen Sie die Karte "Alle".

![Mit Letzte 4 Wochen und Nur Änderungen seit steht nur die im Zeitraum gebuchte und danach geänderte Buchung im Report, eine ältere, kürzlich stornierte Buchung nur mit Alle](../assets/reports_parameters_changed_since_v1_de.svg){ class="lightbox" title="Zeitraum und Nur Änderungen seit · 2026.12.15" }

[Zum Seitenanfang ^](#reports)

---

## Reportvorlagen {: #templates}

In der Tabelle "Reportvorlagen" wählen Sie, welchen Report Sie erzeugen. Sie zeigt für jede Vorlage Name, Kategorie, Beschreibung und Typ sowie die Spalte "Ausführen". Mit dem Filter "Kategorie" grenzen Sie die Liste ein. Alle Vorlagen haben den Typ "Dynamisch": Vor dem Start wählen Sie im Dialog die [Parameter](#parameters), etwa den Zeitraum. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}

![Die Reportvorlagen Buchungsaufträge, Absenzen und Zertifikate vom Typ Dynamisch; ein Klick auf den Namen oder das Symbol in der Spalte Ausführen öffnet den Dialog mit den Parametern](../assets/coaching_reports2_v3_de.png){ class="shadow lightbox" title="Bereich Reports im Coaching · 2026.12.15" }

??? note "Sie suchen einen Report für einen festen Zeitraum?"
    Je Kategorie gibt es eine Vorlage. Den Zeitraum wählen Sie im Dialog mit den Parametern. So erhalten Sie diese Reports:

    | Report | Vorlage | Parameter |
    |-----------------|---------|-----------|
    | Offene Buchungsaufträge - letzte 4 Wochen | Buchungsaufträge | "Relativ zu heute" > "Letzte 4 Wochen" |
    | Offene Buchungsaufträge - letzte 12 Monate | Buchungsaufträge | "Relativ zu heute" > "Letzte 12 Monate" |
    | Absenzen - letzte 4 Wochen | Absenzen | "Relativ zu heute" > "Letzte 4 Wochen" |
    | Absenzen - letzte 12 Monate | Absenzen | "Relativ zu heute" > "Letzte 12 Monate" |
    | Alle Zertifikate | Zertifikate | "Alle" |
    | Ausgestellte Zertifikate - letzte 4 Wochen | Zertifikate | "Relativ zu heute" > "Letzte 4 Wochen" |
    | Ausgestellte Zertifikate - letzte 12 Monate | Zertifikate | "Relativ zu heute" > "Letzte 12 Monate" |

### Vorlagen der Kategorie Zertifikate {: #certificate_templates}

| Name | Beschreibung |
|------|--------------|
| Zertifikate | Liefert Informationen über die ausgestellten Zertifikate. |

Die erzeugte Excel-Datei enthält das Arbeitsblatt "Einzelkurse" und zuletzt das Arbeitsblatt "Zusatzinformationen". Ist das Modul Course Planner aktiv, steht dazwischen das Arbeitsblatt "Produkte". Den Aufbau der Arbeitsblätter zeigt die Seite [Reports: Zertifikate](../../area_modules/Reports_Certficates.de.md).

### Vorlagen der Kategorien Buchungsaufträge und Absenzen {: #booking_absence_templates}

Diese Vorlagen sehen Linienvorgesetzte und Ausbildungsverantwortliche, für deren Organisation das Recht "Buchungsaufträge-Report" oder "Absenzen-Report" gesetzt ist. Systemadministrator:innen setzen diese Rechte je Organisation in der System-Administration unter `Administration > Module > Organisationen`, siehe [Modul Organisationen](../../../manual_admin/administration/Modules_Organisations.de.md#rights_linemanager).

| Name | Beschreibung |
|------|--------------|
| Buchungsaufträge | Liefert Informationen über die Buchungsaufträge. |
| Absenzen | Liefert die Absenzen der Teilnehmenden. |

Der Report zu den Buchungsaufträgen enthält alle Buchungsaufträge, auch stornierte und bezahlte, über Angebote von Durchführungen, Kursen und Gruppen. Er führt die Personen der Organisationen, in denen Sie Linienvorgesetzte:r oder Ausbildungsverantwortliche:r sind. Die Spalten zu Kursfortschritt und Absenzen enthält er immer. Spalten und Arbeitsblätter beschreibt die Seite [Coaching - Reports: Buchungsaufträge](../Coaching_Reports_BookingOrders.de.md). [:octicons-tag-16:{ title="ab Release 21.2 (OO-10118)" }](https://track.frentix.com/issue/OO-10118)

[Zum Seitenanfang ^](#reports)

---

## Exportverlauf {: #generated_reports}

Im Abschnitt "Exportverlauf" finden Sie die Excel-Dateien, die Sie erzeugt haben. Jede Datei steht nach der Erstellung 10 Tage zum Herunterladen bereit, die verbleibenden Tage zeigt OpenOlat bei der Datei an. Mit den Buttons "Info", "Kopieren nach", "Löschen" und "Herunterladen" neben der Datei zeigen Sie Details an, kopieren die Datei, löschen sie oder laden sie herunter. Die Liste enthält nur Reports, die Sie selbst erzeugt haben. Die Buttons "Meine Exporte löschen" und "Alle Exporte löschen" entfernen deshalb beide alle Dateien der Liste auf einmal.

Der Titel jedes Reports nennt den gewählten Zeitraum, etwa "Buchungsaufträge - Letzte 4 Wochen", mit "Nur Änderungen seit" zusätzlich "geändert seit" und das Datum. Ein Klick auf "Info" öffnet die Metadaten des Reports. Dort zeigt die Zeile "Parameter" die gewählten Parameter, bei einem begrenzten Zeitraum mit Von- und Bis-Datum. Das Arbeitsblatt "Zusatzinformationen" der Excel-Datei hält den Zeitraum ebenfalls fest. [:octicons-tag-16:{ title="ab Release 21.2 (OO-10064)" }](https://track.frentix.com/issue/OO-10064){:target="_blank"}

![Der Exportverlauf mit drei Reports, deren Titel den gewählten Zeitraum nennen, etwa Buchungsaufträge - Letzte 4 Wochen, geändert seit 15.12.2026, mit Restlaufzeit und Aktionen](../assets/coaching_reports3_v3_de.png){ class="shadow lightbox" title="Exportverlauf im Bereich Reports · 2026.12.15" }

![Die mit Info geöffneten Metadaten eines Reports mit der Zeile Parameter, die Buchungsdatum, Zeitraum mit Daten und Nur Änderungen seit nennt](../assets/coaching_reports_info_v1_de.png){ class="shadow lightbox" title="Metadaten eines Reports im Exportverlauf · 2026.12.15" }

[Zum Seitenanfang ^](#reports)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Coaching - Wer sieht was? >](../Coaching/Who_Sees_What.de.md)<br>
[Rollen zuweisen >](../../basic_concepts/Assign_Roles.de.md)<br>
[Modul Zeitabschnitte >](../../../manual_admin/administration/Modules_Time_Period.de.md)<br>
[Reports: Buchungsaufträge >](../Reports_BookingOrders.de.md)<br>
[Coaching - Reports: Zertifikate >](../../area_modules/Reports_Certficates.de.md)<br>
[Modul Organisationen >](../../../manual_admin/administration/Modules_Organisations.de.md)<br>
[Coaching - Reports: Buchungsaufträge >](../Coaching_Reports_BookingOrders.de.md)

**Weiterführend**<br>
[Coaching: Personen >](../Coaching_People/index.de.md)<br>
[Coaching: Kurse >](../../../manual_user/area_modules/Coaching_Courses.de.md)<br>
[Coaching: Bildungsprodukte >](../../../manual_user/area_modules/Coaching_Educational_Products.de.md)<br>
[Coaching: Termine / Absenzen >](../../../manual_user/area_modules/Coaching_Events_Absences.de.md)<br>
[Coaching: Bewertungsaufträge >](../../area_modules/Coaching_Assessment_Orders.de.md)<br>
[Coaching: Gruppen >](../../../manual_user/area_modules/Coaching_Groups.de.md)<br>
[Coaching: Auftragsverwaltung >](../../../manual_user/area_modules/Coaching_Order_Management.de.md)<br>
[Bewertungswerkzeug >](../../learningresources/Assessment_tool_overview/index.de.md)

[Zum Seitenanfang ^](#reports)
