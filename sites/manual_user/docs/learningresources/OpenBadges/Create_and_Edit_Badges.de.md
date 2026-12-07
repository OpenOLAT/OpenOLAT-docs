# Badges erstellen und bearbeiten [:octicons-tag-16:{ title="ab Release 18.0 (OO-7003)" }](https://track.frentix.com/issue/OO-7003) {: #create}

Sie möchten in Ihrem Kurs einen Badge anbieten, etwa für den bestandenen Abschlusstest. Dazu erstellen Sie den Badge einmal mit einem Assistenten: Bild, Vergabekriterien, Angaben zum Badge. Danach vergibt OpenOlat den Badge automatisch oder Sie vergeben ihn von Hand.

Einen neuen Badge erstellen nur Kursbesitzer:innen. Bearbeiten und vergeben können auch Administrator:innen und Lernressourcenverwalter:innen, zwei [Organisationsrollen](../../basic_concepts/Roles/index.de.md#org) mit Rechten an allen Kursen ihrer Organisation. Betreuer:innen bearbeiten und vergeben Badges, wenn ihnen die manuelle Vergabe erlaubt ist.

Damit Sie Badges erstellen können, müssen Systemadministrator:innen OpenBadges eingeschaltet haben, und im Kurs muss der Schalter "Badges vergeben" eingeschaltet sein unter: `Kurs > Administration > Einstellungen > Tab "Bewertung" > Abschnitt "Badges"`. Fehlt der Menüpunkt "Badges" in der Kurs-Administration, ist eines von beiden ausgeschaltet. Mehr dazu unter [Voraussetzungen](index.de.md#prerequisites) und [Kurseinstellungen - Tab Bewertung](../Course_Settings_Assessment/index.de.md#section_badges).

[Zum Seitenanfang ^](#create)

---

## Badges für Kursbausteine erstellen {: #create_for_course_elements}

Im Kurseditor haben bewertbare Kursbausteine einen zusätzlichen Tab "Badges". Dort finden Sie den Button "Einen neuen Badge erstellen". Der Tab ist bei diesen [Kursbausteinen](../Course_Elements/index.de.md) vorhanden:

* Test
* SCORM 1.2, wenn der Kursbaustein Punkte oder "Bestanden" ausgibt
* Aufgabe
* Gruppenaufgabe
* Bewertung
* Checkliste
* LTI-Seite
* Portfolioaufgabe
* Videoaufgabe im Modus "Test: Situationen erkennen"
* Struktur, wenn für den Kursbaustein Punkte oder "Bestanden" berechnet werden

Erstellen Sie den Badge in diesem Tab, legt der Assistent im Schritt "Vergabekriterien" schon eine Regel für diesen Kursbaustein an, zum Beispiel "Kursbaustein bestanden". Beim Strukturbaustein legt der Assistent keine Regel an: Wählen Sie unter "Wählen Sie eine neue Regel" eine Regel für die bewertbaren Kursbausteine des Abschnitts. Der Badge erscheint danach im Tab "Badges" dieser Kursbausteine, nicht beim Strukturbaustein. Mehr zu den Arten von Badges unter [Drei Arten von Badges](index.de.md#badge_categories).

[Zum Seitenanfang ^](#create)

---

## Badges für den Kurs erstellen {: #create_for_course}

Einen Badge für den ganzen Kurs erstellen Sie an zwei Orten:

* **Im Kurseditor:** Klicken Sie im Kursmenü auf den obersten Knoten, den Kurstitel. Rechts erscheint ein Tab "Badges" mit dem Button "Einen neuen Badge erstellen".
* **In der Kurs-Administration:** Unter `Kurs > Administration > Badges` sehen Sie alle Badges des Kurses. Mit dem Button "Einen neuen Badge erstellen" erstellen Sie weitere Badges. Soll der Badge einen Kursbaustein betreffen, wählen Sie im Schritt "Vergabekriterien" die Regel "Kursbaustein bestanden" oder "Kursbaustein-Score" und dort den Kursbaustein.

Eine Schritt-für-Schritt-Anleitung finden Sie unter [Wie vergebe ich in meinem Kurs Badges?](../../../manual_how-to/badges/badges.de.md)

Globale Badges erstellen Systemadministrator:innen in der System-Administration, siehe [e-Assessment Administration: OpenBadges](../../../manual_admin/administration/e-Assessment_openBadges.de.md#global_badges).

[Zum Seitenanfang ^](#create)

---

## Der Assistent {: #badge_tool}

Nach dem Klick auf "Einen neuen Badge erstellen" führt Sie ein Assistent Schritt für Schritt durch die Erstellung. Systemadministrator:innen erstellen globale Badges mit demselben Assistenten, die Schritte unterscheiden sich dort leicht.

Sind Sie Besitzer:in eines Kurses, der schon einen Kurs-Badge hat, beginnt der Assistent mit dem Schritt "Ausgangspunkt". Das gilt für diesen und für jeden anderen Ihrer Kurse. Dort wählen Sie "Einen neuen Badge erstellen" oder "Von vorhandenem Badge erstellen". Mit der zweiten Option wählen Sie einen Badge aus Ihren Kursen und übernehmen seine Angaben. Bild und Anpassung übernimmt der Assistent unverändert und überspringt diese beiden Schritte. Die übrigen Angaben passen Sie in den folgenden Schritten an.

1. **Bild**: Wählen Sie eine Vorlage oder laden Sie ein eigenes Bild hoch. OpenOlat unterstützt die Bildformate SVG und PNG. Für ein eigenes Bild wählen Sie "Eigener Badge" und laden die Datei hoch. Mit den Kategorien über den Vorlagen schränken Sie die Auswahl ein.
![Kategorien über den Vorlagen, an erster Stelle Eigener Badge für ein eigenes Bild, gewählt ist die Vorlage Check mark on shield](../assets/openbadges_wizard_image_v1_de.png){ class="shadow lightbox" title="Schritt Bild im Assistenten für Kurs-Badges · 2026.10.22" }

2. **Anpassung**: Ist die Vorlage mit Variablen erstellt, ändern Sie zum Beispiel Hintergrundfarbe und Titel der Vorlage. Dieser Schritt erscheint nur bei anpassbaren Vorlagen.
![Hintergrundfarbe Bronze und Titel Bestanden mit Vorschau, so sehen Sie den fertigen Badge, bevor Sie weitergehen](../assets/openbadges_wizard_customization_v1_de.png){ class="shadow lightbox" title="Schritt Anpassung im Assistenten für Kurs-Badges · 2026.10.22" }

3. **Vergabekriterien**: Geben Sie die Kriterien-Beschreibung an und wählen Sie das Vergabeverfahren: "Automatisch vergeben" anhand der gewählten Kriterien oder "Nur manuell vergeben". Die Kriterien beschreibt [Kurs-Badges vergeben](Award_Course_Badges.de.md#award_criteria). Beim Erstellen einer neuen Version entfällt dieser Schritt, die Vergabekriterien bleiben unverändert.
![Kriterien-Beschreibung, Vergabeverfahren Automatisch vergeben und die Regel Kursbaustein bestanden, so legen Sie fest, wofür der Badge vergeben wird](../assets/openbadges_wizard_award_criteria_v1_de.png){ class="shadow lightbox" title="Schritt Vergabekriterien im Assistenten für Kurs-Badges · 2026.10.22" }

4. **Details**: Pflichtangaben sind Name, Beschreibung und Herausgeber des Badges. Unter "Sprache" wählen Sie die Sprache des Badges. Optional geben Sie eine Herausgeber-URL und eine Herausgeber-E-Mail an. Haben Systemadministrator:innen in der System-Administration unter `Administration > e-Assessment > OpenBadges > Tab "Konfiguration"` LinkedIn-Organisationen hinzugefügt, wählen Sie unter "LinkedIn-Organisation" eine davon. Unter "Verfall" wählen Sie "Nie" oder "Gültig für" mit einer Gültigkeitsdauer, zum Beispiel 12 Monate. Die Version vergibt OpenOlat selbst: Ein neuer Badge beginnt mit der ersten Version, jede neue Version erhöht die Versionsnummer.
![Felder Sprache, Name, Beschreibung, Herausgeber, Herausgeber-URL, Herausgeber-E-Mail, LinkedIn-Organisation und Verfall mit Gültigkeitsdauer 12 Monate, ein Feld für die Version gibt es nicht](../assets/openbadges_wizard_details_v1_de.png){ class="shadow lightbox" title="Schritt Details im Assistenten für Kurs-Badges · 2026.10.22" }

5. **Zusammenfassung**: Zeigt zur Kontrolle Bild, Name, Sprache, Beschreibung, Ablauf des Badges und die Vergabekriterien.
![Badge-Bild, Name, Sprache, Beschreibung, Ablauf des Badges nach 12 Monaten und die Regel, wenn der Kursbaustein bestanden ist, dann wird der Badge vergeben](../assets/openbadges_wizard_summary_v1_de.png){ class="shadow lightbox" title="Schritt Zusammenfassung im Assistenten für Kurs-Badges · 2026.10.22" }

6. **Empfänger**: Zeigt in einer Vorschau, welche Teilnehmer:innen den Badge aufgrund der Kriterien unmittelbar nach "Fertigstellen" erhalten. Bei manueller Vergabe wählen Sie die Empfänger:innen hier aus. Dieser Schritt erscheint nur, wenn der Kurs Teilnehmer:innen hat. Solange der Kurs nicht veröffentlicht ist, zeigt die Vorschau keine Empfänger:innen. Sobald Sie den Kurs veröffentlichen, vergibt OpenOlat einen automatisch vergebenen Badge an alle, die die Kriterien dann erfüllen.
![Empfänger-Vorschau mit der Liste der Teilnehmer:innen, die den Badge nach Fertigstellen sofort erhalten, so sehen Sie vor dem Abschluss, an wen der Badge geht](../assets/openbadges_wizard_recipients_v1_de.png){ class="shadow lightbox" title="Schritt Empfänger im Assistenten für Kurs-Badges · 2026.10.22" }

!!! note "Hinweis"

    Kopieren Sie einen ganzen Kurs, übernimmt die Kopie auch die Badges des Kurses. Mehr dazu unter [Kopieren (eines Kurses)](../Course_Copy.de.md).

[Zum Seitenanfang ^](#create)

---

## Badges bearbeiten {: #edit}

Wie Sie einen Badge ändern, hängt von seinem Status ab. Den Status zeigt die Spalte "Status" in der Liste der Badges:

* **Status "Vorbereitung":** Der Badge ist noch an niemanden vergeben. Mit "Badge bearbeiten" öffnen Sie den Assistenten beim Schritt "Vergabekriterien" und ändern Kriterien und Angaben. Bild und Anpassung ändern Sie dabei nicht.
* **Status "Aktiv":** Der Badge ist mindestens einmal vergeben. Statt zu bearbeiten wählen Sie "Neue Version erstellen und bearbeiten". [:octicons-tag-16:{ title="ab Release 20.1 (OO-8287)" }](https://track.frentix.com/issue/OO-8287) Dabei passen Sie Bild und Beschreibung an. Die Vergabekriterien und die Gültigkeitsdauer bleiben unverändert, und bereits vergebene Badges behalten ihre bisherige Version. Sollen andere Kriterien gelten, erstellen Sie einen neuen Badge, etwa mit "Von vorhandenem Badge erstellen". Die Liste der Badges zeigt die Version in einer eigenen Spalte.

Diese Aktionen finden Sie an zwei Orten:

* **In der Kurs-Administration:** Unter `Kurs > Administration > Badges` klappen Sie mit dem Plus-Symbol am Zeilenanfang die Details eines Badges auf. Dort stehen die Buttons "Badge bearbeiten" oder "Neue Version erstellen und bearbeiten". Kursbesitzer:innen finden dieselben Aktionen auch im Menü mit den drei Punkten am Zeilenende. Ein Klick auf den Namen öffnet die Detailseite des Badges mit den Tabs "Übersicht" und "Empfänger".
* **Im Kursbaustein:** Öffnen Sie im Kurs, nicht im Kurseditor, einen bewertbaren Kursbaustein. Sein Tab "Badges" zeigt die Badges des Kurses, deren Regeln diesen Kursbaustein betreffen, mit denselben Buttons.

Betreuer:innen sehen den Menüpunkt "Badges" in der Kurs-Administration und den Tab "Badges" im Kursbaustein nur, wenn ihnen die manuelle Vergabe erlaubt ist. Sie bearbeiten und vergeben Badges, erstellen aber keine neuen, siehe [Kurs-Badges vergeben](Award_Course_Badges.de.md#award_right).

[Zum Seitenanfang ^](#create)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kurseinstellungen - Tab Bewertung >](../Course_Settings_Assessment/index.de.md)<br>
[Kursbausteine im Überblick >](../Course_Elements/index.de.md)<br>
[Badges >](index.de.md)<br>
[Wie vergebe ich in meinem Kurs Badges? >](../../../manual_how-to/badges/badges.de.md)<br>
[e-Assessment Administration: OpenBadges >](../../../manual_admin/administration/e-Assessment_openBadges.de.md)<br>
[Kurs-Badges vergeben >](Award_Course_Badges.de.md)<br>
[Kopieren (eines Kurses) >](../Course_Copy.de.md)

**Weiterführend**<br>
[Vergebene Badges ansehen >](View_Awarded_Badges.de.md)<br>
[Kurs-Administration: Übersicht >](../Administration/index.de.md)

[Zum Seitenanfang ^](#create)
