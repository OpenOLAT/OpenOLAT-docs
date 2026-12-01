# Qualitätsmanagement: Übersicht {: #Quality_Management}

Rückmeldung zur Qualität von Kursen oder des Unterrichts holen Sie in OpenOlat mit Formularen ein, entweder innerhalb eines Kurses oder kursübergreifend.

Befragungen (Datenerhebungen) mit diesen Formularen organisieren Sie über mehrere Kurse hinweg mit dem Modul "Qualitätsmanagement". Dort legen Sie insbesondere fest, zu welchem Zeitpunkt oder in welchem Zeitfenster die Befragung läuft.

Im selben Modul werten Qualitätsverwalter:innen die ausgefüllten Formulare aus. Das Modul bereitet die Daten in Tabellen und Diagrammen auf.


## Steckbrief

Name | Qualitätsmanagement
---------|----------
Verfügbar seit | Release 13.0 (OO-3304)

## Fall 1: Einzelbefragung (mehrere Kurse nutzen das gleiche Formular)

Für diesen einfachsten Fall wird das Modul "Qualitätsmanagement" nicht benötigt.

Eine Lernressource "Formular" wird in verschiedenen Kursen jeweils in einen Kursbaustein "Umfrage" eingebunden. Wenn in den verschiedenen Kursen das gleiche Formular verwendet wird, ist eine Vergleichbarkeit der Befragungsergebnisse gewährleistet.

Die Teilnehmer:innen der Kurse füllen das Formular in jedem Kurs einmal aus.
Je nach Konfiguration, sind für die Teilnehmer:innen die Resultate des Reports sichtbar oder nicht.

Der Report ist Bestandteil des Kursbausteines und fasst deshalb nur die Antworten der Mitglieder des jeweiligen Kurses zusammen. Die Reports stehen also nur kursweise zur Verfügung.

![Ein Formular in zwei Kursen mit Kursbaustein Umfrage, je Kurs ein eigener Report, Befragungszeitraum gleich Kursdauer](../assets/quality_management_case1_v1_de.png){ class="lightbox" title="Einzelbefragung mit einem Formular in mehreren Kursen" }

## Fall 2: Ad-hoc-Datenerhebung (Mehrfachbefragungen in mehreren Kursen oder kursunabhängig)

Für kursübergreifende Datenerhebungen und -analysen wird das Modul "Qualitätsmanagement" benötigt.

Mit dem Modul "Qualitätsmanagement" können Formular-Lernressourcen aber auch unabhängig von Kursen für Befragungen (Datenerhebungen) benutzt werden. Der Nutzen des Moduls liegt darin, dass bei mehrfachen Erhebungen mit dem gleichen Formular die Ergebnisse verglichen werden können.
Der Kontext der Erhebung wird jeweils gespeichert.

Es wird eine Formular-Lernressource mit einer neuen Datenerhebung (= adhoc-Befragung) verknüpft.
Auf der Ebene dieser Datenerhebung werden dann Teilnehmer:innen, Befragungsgegenstand und Datenerhebungszeitraum definiert. Der Befragungsgegenstand kann dabei variieren zwischen Betreuer:in, Kurs oder Curriculum/Curriculumelement, aber auch Organisation (bzw. einer Einheit davon).

Im Modul "Qualitätsmanagement" steht dann ein kursübergreifender Report zur Verfügung.

![Eine Datenerhebung im Modul Qualitätsmanagement verknüpft ein Formular mit Kursen, Betreuer:innen und Curricula und liefert einen Report für den Befragungszeitraum](../assets/quality_management_case2_v1_de.png){ class="lightbox" title="Ad-hoc-Datenerhebung im Modul Qualitätsmanagement" }

## Fall 3: Automatisierte Datenerhebung (in mehreren Kursen/Curricula oder kursunabhängig)

Im Modul Qualitätsmanagement können Datenerhebungen auch automatisiert nach bestimmten Regeln erstellt werden.
Die Beschreibung und Einrichtung dieser Regeln geschieht in sogenannten **Datenerhebungsgeneratoren**.

Der kursübergreifende Report baut dann auf mehreren Datenerhebungen auf.

![Ein Generator erzeugt periodisch Datenerhebungen mit je einem Report, die Analyse fasst alle Reports eines Formulars zusammen](../assets/quality_management_case3_v1_de.png){ class="lightbox" title="Automatisierte Datenerhebung mit einem Generator" }

## Das Modul "Qualitätsmanagement"

Zu Ad-hoc-Datenerhebung (Fall 2) und regelmässiger Datenerhebung (Fall 3) wird das **Modul "Qualitätsmanagement"** verwendet. Es ermöglicht die Ergebnisse aus verschiedenen Kursen und Umfragen zusammen auszuwerten. Dazu fasst es die Antworten auf die Formulare aus allen beteiligten Kursen zusammen.

Das Modul kann automatisch Aufforderungen mit dem Link zu einer Befragung verschicken.

Die Resultate können für definierbare Empfänger:innen freigeschaltet werden, im Tab ["Berechtigungen Report"](../Quality_Management_Data_Collections.de.md#tab_permission_report) einer Datenerhebung.

Qualitätsverwalter:innen öffnen das Modul über den Eintrag "Qualitätsmanagement" in der Hauptnavigation. Wer diesen Eintrag sieht, legen Systemadministrator:innen bei der [Aktivierung des Bereichs](../../../manual_admin/administration/Modules_Quality_Management.de.md#site_activation) fest.

![Eintrag Qualitätsmanagement im Menü Mehr der Hauptnavigation markiert, darunter die Startseite des Qualitätsmanagements mit ihren sieben Abschnitten von Meine Umfragen bis Analyse](../assets/quality_management_access_v1_de.png){ class="shadow lightbox" title="Startseite des Qualitätsmanagements" }

## Die Rolle "Qualitätsverwalter:in" {: #role_quality_manager}

Die Ergebnisse betreffen mehrere Kurse oder einen Gegenstand ausserhalb eines Kurses, etwa eine Organisation. Kursbesitzer:innen und Betreuer:innen werten sie deshalb nicht aus, denn ihre Rechte gelten nur für ihren eigenen Kurs. Die Planung der Erhebungen und die kursübergreifende Auswertung übernimmt eine eigene Rolle, die Qualitätsverwalter:in. Qualitätsverwalter:innen legen Datenerhebungen und Datenerhebungsgeneratoren an, werten Reports und Analysen aus und erstellen Massnahmen (To-dos). In vielen Organisationen heisst diese Aufgabe Qualitätsmanager:in, in OpenOlat heisst die Rolle Qualitätsverwalter:in. Unter diesem Wort finden Sie die Rolle auch in der Benutzerverwaltung, etwa in der [Kontosuche](../../../manual_admin/usermanagement/Search_Users.de.md#organizational-roles). Administrator:innen haben im Qualitätsmanagement dieselben Rechte.

Welche Rollen es gibt und wie Sie eine Rolle auf eine Organisation begrenzen, beschreibt die Seite [Rollen und Rechte](../../basic_concepts/Roles/index.de.md#org).

## Bestandteile des Qualitätsmanagements

Das Modul "Qualitätsmanagement" in OpenOlat baut im Wesentlichen auf sechs Infrastrukturen auf:

1. Lernressourcen "Formular"
2. Datenerhebungen
3. Datenerhebungsgenerator(en)
4. Analyse
5. Verbesserungsvorschläge
6. To-dos (Massnahmen)

## Aktivierung des Moduls

Das Modul "Qualitätsmanagement" schalten Systemadministrator:innen in der System-Administration ein:<br>
`Administration > Module > Qualitätsmanagement`

## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Formulare - Übersicht >](../../learningresources/Form/index.de.md)<br>
[Kursbaustein "Umfrage" >](../../learningresources/Course_Element_Survey.de.md)

[Zum Seitenanfang ^](#Quality_Management)
