# Kurseinstellungen - Tab Freigabe {: #tab_share}

!!! info "Abschnitte im Tab Freigabe"

    * **[Verwendung](#section_usage)**: woher die Mitglieder des Kurses kommen.
    * **[Freigabe](#section_share)**: wer den Kurs nutzt und verwaltet, mit Zugang für Teilnehmer:innen, Direktlink, Austritt, administrativer Freigabe, Rechten für Autor:innen und externen **OER-Katalogen**.
    * **[Angebot](#section_offer)**: wie Teilnehmende den Kurs buchen und wie er im **Katalog 2.0** erscheint.
    * **[LTI 1.3 Zugangskonfiguration](#section_LTI)**: wie ein **anderes LMS** den Kurs aufruft.
    * **[Freigabeübersicht](#section_share_overview)**: wer auf den Kurs zugreift, nach **Rolle** gezählt.

    Welche Abschnitte ein Kurs zeigt, hängt von seinem Verwendungszweck ab, siehe [Welche Abschnitte erscheinen?](#sections_by_usage)

Im Tab Freigabe legen Sie fest, wer Ihren Kurs nutzt und wer ihn verwaltet: woher die Mitglieder kommen, ob Teilnehmende den Kurs selbst buchen und welche Organisationen administrativ darauf zugreifen. Sie öffnen den Tab unter `Kurs > Administration > Einstellungen > Tab "Freigabe"`. Das Menü "Einstellungen" steht Besitzer:innen des Kurses, Lernressourcenverwalter:innen und Administrator:innen zur Verfügung, ausserdem Personen mit dem Recht "Kurseditor".

![Über das Werkzeug-Menü Administration und den Eintrag Einstellungen erreichen Sie die Einstellungs-Tabs, darunter den Tab Freigabe](../assets/course_settings_share_entry_v2_de.png){ class="shadow lightbox" title="Menü Administration eines Kurses · 2026.11.12" }

---

## Welche Abschnitte erscheinen? {: #sections_by_usage}

Der Tab Freigabe sieht nicht bei jedem Kurs gleich aus. Ausschlaggebend ist der Verwendungszweck im [Abschnitt Verwendung](#section_usage). Ein eigenständiger Kurs regelt Zugang, Buchung und Austritt selbst und zeigt darum alle Abschnitte. Bei einem Kurs im Course Planner übernimmt der Course Planner diese Aufgaben, und die entsprechenden Einstellungen entfallen im Kurs. Ein Template hat keine Teilnehmenden, deshalb entfällt dort alles, was den Zugang von Teilnehmenden betrifft.

| Abschnitt oder Einstellung | Eigenständig | Verwendung im Course Planner | Template |
|---|---|---|---|
| Verwendung | ja | ja | ja |
| Freigabe: Zugang für Teilnehmer:innen | ja | nein | nein |
| Freigabe: Direktlink | ja | nein | ja |
| Freigabe: Teilnehmer:innen können austreten | ja | nein | nein |
| Freigabe: Administrative Freigabe | ja | ja | ja |
| Freigabe: Autor:innen können | ja | nein | ja, ohne "in Gruppen einbinden" |
| Freigabe: Externe OER-Kataloge und Suchmaschinen | ja | nein | nein |
| Angebot | ja | nein | nein |
| LTI 1.3 Zugangskonfiguration | ja | nein | nein |
| Freigabeübersicht | ja | ja | ja |

Bei einem Kurs im Course Planner bleibt im Abschnitt Freigabe deshalb nur die Administrative Freigabe stehen. Mitgliedschaft, Buchung und Stornierung regeln Sie in der Durchführung des Course Planner. Auch die Freigabeübersicht fällt kürzer aus: Sie zählt bei den Mitgliedern nur die Besitzer:innen, weil der Kurs selbst keine Betreuer:innen und Teilnehmer:innen verwaltet.

![Bei Verwendung im Course Planner bleibt im Abschnitt Freigabe nur die Administrative Freigabe, und die Freigabeübersicht zählt bei den Mitgliedern allein die Besitzer:innen](../assets/course_settings_share_cpl_v4_de.png){ class="shadow lightbox" title="Tab Freigabe eines Kurses im Course Planner · 2026.12.22" }

!!! info "Wichtig"

    Vier Abschnitte und Einstellungen hängen zusätzlich an Modulen, die Systemadministrator:innen einschalten:

    - Den Abschnitt Externe OER-Kataloge und Suchmaschinen zeigt OpenOlat, sobald im Modul "SEO / OAI-PMH-Metadaten" die OAI-PMH-Schnittstelle eingeschaltet ist.
    - Die Administrative Freigabe erscheint, sobald das Modul Organisationen aktiviert ist.
    - Den Verwendungszweck "Verwendung im Course Planner" bietet OpenOlat an, sobald das Modul Course Planner aktiviert ist.
    - Den Abschnitt LTI 1.3 Zugangskonfiguration zeigt OpenOlat, sobald das Modul "LTI 1.3" eingeschaltet ist. Administrator:innen sehen den Abschnitt dann immer. Kursbesitzer:innen sehen ihn, wenn die System-Administration bei "Besitzer:in mit Autorenrecht kann Deployment hinzufügen" die Option "Für alle Kurse aktivieren" gewählt hat: `Administration > Externe Werkzeuge > LTI > Tab "Konfiguration"`. Steht dort "Muss pro Kurs aktiviert werden", schalten Administrator:innen oder Lernressourcenverwalter:innen im Kurs die Option "'LTI 1.3'-Freigabe für Kursbesitzer:innen mit Autorenrecht aktivieren" ein: `Kurs > Administration > Einstellungen > Tab "Optionen"`.

Die Beschreibungen der folgenden Abschnitte gehen vom Verwendungszweck "Eigenständig" aus.

[Zum Seitenanfang ^](#tab_share)

---

## Abschnitt Verwendung [:octicons-tag-16:{ title="ab Release 18.2.0 (OO-7277)" }](https://track.frentix.com/issue/OO-7277) [:octicons-tag-16:{ title="ab Release 21.1.0 (OO-9805)" }](https://track.frentix.com/issue/OO-9805){:target="_blank"} {: #section_usage}

Der Verwendungszweck legt fest, woher die Mitglieder einer Lernressource kommen: aus ihrer eigenen Mitgliederverwaltung, vom Course Planner oder von der Stelle, an der sie eingebunden ist. Neue Kurse sind eigenständig, solange das Modul Course Planner nicht aktiviert ist.

![Verwendungszweck Eigenständig mit dem Link Ändern](../assets/course_settings_share_usage1_v1_de.png){ class="shadow lightbox" title="Abschnitt Verwendung im Tab Freigabe" }

**Eigenständig**<br>
Eigenständige Lernressourcen besitzen eine eigene Mitgliederverwaltung. Zum Hinzufügen neuer Mitglieder öffnen Sie also `Kurs > Administration > Mitgliederverwaltung`.<br>
Teilnehmende erhalten Zugang über "Privat", indem zum Beispiel Kursbesitzer:innen sie als Mitglied eintragen, oder über "Buchbare und offene Angebote", etwa mit einem Zugangscode oder über ein Angebot im Katalog.

**Verwendung im Course Planner**<br>
Wird der Kurs in ein Produkt des Course Planner eingebunden, vergibt und verwaltet der Course Planner die Mitgliedschaften. Angeboten wird der Kurs dann über eine Durchführung des Produkts: den konkreten Durchgang mit Zeitraum, Mitgliedern und einem oder mehreren Kursen. Der Kurs benötigt dann keine zweite, eigenständige Mitgliederverwaltung.

**Template**<br>
Auch diese Kurse verwaltet der Course Planner, sie haben keine eigenständige Mitgliederverwaltung. Anders als bei "Verwendung im Course Planner" ist der Kurs eine Vorlage: Aus diesem Template erstellt OpenOlat den Kurs einer Durchführung erst zu einem bestimmten Zeitpunkt (Instanziierung).

**Einbindung**<br>
Diesen Verwendungszweck gibt es nur bei Lernressourcen, die keine Kurse sind, zum Beispiel bei einem Test oder einem Formular. Die Lernressource ist wiederverwendbar und hat keine eigenständige Mitgliederverwaltung: Sie wird an anderer Stelle eingebunden, etwa in einen Kursbaustein, und die Mitglieder kommen von dort. Mehr dazu finden Sie unter [Verwendungszweck einer Lernressource vorsehen](../General_Functions_Concept.de.md#usage).

Durch Klick auf "Ändern" öffnet sich der Dialog "Verwendungszweck ändern". Er zeigt oben unter "Aktueller Verwendungszweck" den aktuellen Verwendungszweck und darunter unter "Verwendungszweck ändern in" die Verwendungszwecke, zu denen Sie wechseln können. Der aktuelle Verwendungszweck steht deshalb nicht in der Auswahl. Das Hilfesymbol neben "Verwendungszweck ändern in" zeigt beim Darüberfahren einen Hilfetext und öffnet beim Klick diesen Abschnitt des Handbuchs.

Ausser bei "Eigenständig" verwaltet ein Kurs seine Mitglieder nicht selbst. Deshalb sperrt OpenOlat einen Wechsel, sobald der Kurs eine Voraussetzung nicht erfüllt. Ein gesperrter Verwendungszweck steht im Dialog, ist aber nicht anwählbar. Die Gründe nennt der Dialog über der Auswahl unter dem Satz "Aufgrund der folgenden Voraussetzungen sind bestimmte Optionen nicht verfügbar:":

- **Keine Mitglieder mit Ausnahme der Besitzer:innen:** Der Kurs hat Betreuer:innen oder Teilnehmer:innen. Sperrt den Wechsel zu "Verwendung im Course Planner" und zu "Template".
- **Keine Gruppen, die auch in anderen Kursen eingebunden sind:** Eine Gruppe des Kurses ist zugleich in einem anderen Kurs eingebunden. Sperrt den Wechsel zu "Verwendung im Course Planner" und zu "Template".
- **"Zugang für Teilnehmer:innen" muss auf "Privat" gesetzt sein:** Im Abschnitt Freigabe ist "Buchbare und offene Angebote" gewählt. Sperrt den Wechsel zu "Verwendung im Course Planner" und zu "Template".
- **Keine Verwendung durch Course Planner:** Der Kurs oder das Template ist einer Durchführung zugeordnet. Sperrt jeden Wechsel ausser dem von "Eigenständig" zu "Verwendung im Course Planner". Ein eigenständiger Kurs, der einer Durchführung zugeordnet ist, stammt aus einer älteren Einrichtung.

![Über der Auswahl nennt der Dialog, warum ein Wechsel gesperrt ist, hier wegen Betreuer:innen und Teilnehmer:innen im Kurs; beide Verwendungszwecke sind deshalb nicht anwählbar](../assets/course_settings_share_usage2_v3_de.png){ class="shadow lightbox" title="Dialog Verwendungszweck ändern bei einem Kurs mit Mitgliedern · 2026.10.09" }

Hat ein Kurs bereits Mitglieder, ist eine Kopie der einfachste Weg in den Course Planner: Sie entsteht ohne Betreuer:innen und Teilnehmer:innen und lässt sich umstellen. Die Schritte finden Sie hier:<br>
[Wenn sich der Verwendungszweck nicht ändern lässt >](../../../manual_how-to/course_planner_courses/course_planner_courses.de.md#embedding_locked)

!!! tip "Tipp"

    Achten Sie beim Erstellen neuer Kurse darauf, welcher Verwendungszweck voreingestellt ist. Systemadministrator:innen stellen den Verwendungszweck für neue Kurse in der System-Administration ein, im Feld "Verwendungszweck für neue Kurse" unter:<br>
    `Administration > Module > Course Planner > Tab "Einstellungen"`

[Zum Seitenanfang ^](#tab_share)

---


## Abschnitt Freigabe {: #section_share}

![Eigenständiger Kurs: Zugang Buchbare und offene Angebote, Direktlink mit Schaltflächen zum Kopieren und für den QR-Code, Austritt Jederzeit, Administrative Freigabe, Rechte für Autor:innen](../assets/course_settings_share_share_v5_de.png){ class="shadow lightbox" title="Abschnitt Freigabe im Tab Freigabe · 2026.11.09" }

#### Zugang für Teilnehmer:innen {: #section_share_access}

Bei "Privat" fügen Kursbesitzer:innen oder Personen mit dem Recht zur Mitgliederverwaltung die Teilnehmenden hinzu, unter `Kurs > Administration > Mitgliederverwaltung`. Das entspricht einer persönlichen Einladung in den Kurs.<br>
Bei "Buchbare und offene Angebote" buchen die Teilnehmenden den Kurs selbst, je nach Angebot mit einem Zugangscode. Auch eine Buchung über ein Angebot im Katalog setzt diese Option voraus.

#### Direktlink {: #section_share_direct_link}

Mit dem Direktlink öffnen Personen den Kurs direkt, ohne ihn zu suchen. Ist die Person nicht in OpenOlat registriert oder nicht eingeloggt, erscheint zuerst der Login-Bildschirm. Ist sie noch nicht Mitglied des Kurses, zeigt der Direktlink die Infoseite des Kurses mit den buchbaren Angeboten, bei einem Angebot "Frei verfügbar" mit dem Button "Buchen".<br>
Mit "In Zwischenablage kopieren" übernehmen Sie den Direktlink in eine E-Mail oder auf eine Webseite. Mit "QR-Code anzeigen" zeigen Sie ihn als QR-Code, etwa auf einem Aushang, und mit "PNG herunterladen" speichern Sie den QR-Code als Bild. Mehr dazu steht unter [Links kopieren und als QR-Code weitergeben](../../basic_concepts/Navigation.de.md#url_field). [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9982)" }](https://track.frentix.com/issue/OO-9982){:target="_blank"}

#### Teilnehmer:innen können austreten [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9272)" }](https://track.frentix.com/issue/OO-9272) {: #section_share_leave}

**Jederzeit**: Möchten Teilnehmende ihre Mitgliedschaft im Kurs selbst beenden, können sie das jederzeit tun.<br>
**Nach Kursenddatum oder Status "Beendet"**: Teilnehmende können erst austreten, wenn der Durchführungszeitraum abgelaufen ist oder der Kurs den Status "Beendet" hat. Ist im [Tab "Durchführung"](../Course_Settings_Execution.de.md#execution_period) kein Durchführungszeitraum festgelegt, können sie erst mit dem Status "Beendet" austreten.<br>
**Nie**: Teilnehmer:innen können nicht selbst austreten. Diese Option passt zu einem Kurs, dessen Besuch Pflicht ist.

!!! info "Wichtig"

    Diese Einstellung gibt es nur bei Kursen mit dem Verwendungszweck "Eigenständig". Verwaltet stattdessen der Course Planner den Kurs (Verwendungszweck "Verwendung im Course Planner"), erscheint sie im Tab Freigabe nicht, und den Teilnehmenden steht die Funktion "Kurs verlassen" nicht zur Verfügung. Haben Teilnehmende eine Durchführung im Katalog gebucht, stornieren sie die ganze Buchung mit allen Kursen selbst, mit der Schaltfläche "Buchung stornieren" auf der Infoseite der Durchführung: `Katalog > "Ihr Angebot" > Mehr erfahren`. Sie steht je nach Durchführung im Kasten "Mein Bildungsprodukt" oder, bei einer Durchführung vom Typ Einzelkurs (eine Durchführung mit genau einem Kurs), im Kasten "Mein Kurs", siehe [Buchung stornieren](../General_Functions_Infopage/My_Educational_Product.de.md#cancel_booking). Fällt eine Stornogebühr an, heisst die Schaltfläche "Buchung kostenpflichtig stornieren", und der Bestätigungsdialog nennt den Betrag. Die Schaltfläche erscheint nur, wenn das Angebot die Stornierung erlaubt; ob nur bis zum Tag vor dem Beginn der Durchführung oder jederzeit, hängt von der Angebotsart und ihrer Einstellung ab, siehe [Stornierung](../../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_cancellation). Erscheint die Schaltfläche nicht, stornieren Kursplaner:innen, Administrator:innen und Produktbesitzer:innen die Buchung, siehe [Buchung einer anderen Person stornieren](../../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_cancellation_management). [:octicons-tag-16:{ title="ab Release 20.0 (OO-8397)" }](https://track.frentix.com/issue/OO-8397)

#### Administrative Freigabe {: #section_share_admin_access}

Mit der Administrativen Freigabe ordnen Sie den Kurs einer oder mehreren Organisationen zu. Davon hängt ab, wer ausser den Mitgliedern (Besitzer:innen, Betreuer:innen und Teilnehmer:innen) auf den Kurs zugreift: Personen, die in diesen Organisationen eine der folgenden Rollen haben. Weil es diese Rollen pro Organisation gibt, etwa Lernressourcenverwalter:in einer Abteilung, bestimmen Sie hier, welche Organisationen administrativen Zugriff auf Ihren Kurs erhalten. Je Rolle gilt:<br>
**Administrator:innen und Lernressourcenverwalter:innen** haben Vollzugriff und finden den Kurs im Autorenbereich.<br>
**Principals** lesen Inhalt und Bewertungsdaten und finden den Kurs ebenfalls im Autorenbereich.<br>
**Kursplaner:innen** lesen den Inhalt und verwenden den Kurs im Course Planner.<br>
**Autor:innen** dieser Organisationen sehen den Kurs ab dem Status "Review", wenn Sie ihnen unter "Autor:innen können" mindestens ein Recht geben.<br>
Zur Auswahl stehen die Organisationen, in denen Sie die Rolle Autor:in, Lernressourcenverwalter:in oder Administrator:in haben. Das Feld "Administrative Freigabe" ist ein Pflichtfeld und erscheint nur, wenn das Modul Organisationen aktiviert ist. Die Rollen beschreibt die Seite [Rollen und Rechte](../../basic_concepts/Roles/index.de.md#org).<br>
Wie viele Personen administrativ zugreifen können, sehen Sie in der [Freigabeübersicht >](#section_share_overview)

#### Autor:innen können {: #section_share_authors}

Erlauben Sie hier, was andere Autor:innen mit Ihrem Kurs tun dürfen: "in Gruppen einbinden", "kopieren" und "Inhalt exportieren". Bei anderen Lernressourcen als Kursen heisst die erste Option "einbinden". Unter den Optionen zeigt OpenOlat, wie viele Autor:innen die Organisationen der Administrativen Freigabe haben und welches Recht sie mit Ihrer Auswahl erhalten. Ohne Häkchen steht dort zum Beispiel "29 Autor:innen (Recht: kein Zugriff)", mit "kopieren" "29 Autor:innen (Recht: Inhalt lesen, kopieren)".

#### Externe OER-Kataloge und Suchmaschinen {: #section_share_oer}

Damit externe OER-Kataloge und Suchmaschinen Ihren Kurs finden, setzen Sie das Häkchen "Indexieren von Metadaten zulassen": `Kurs > Administration > Einstellungen > Tab "Freigabe"`. OpenOlat gibt die Metadaten des Kurses dann über OAI-PMH an Portale und Kataloge ausserhalb von OpenOlat weiter. (OER = Open Educational Resources)<br>
Voraussetzung ist die OAI-PMH-Schnittstelle, die Systemadministrator:innen in der System-Administration im Modul "SEO / OAI-PMH-Metadaten" einschalten. OpenOlat gibt den Kurs erst weiter, wenn er den Status "Veröffentlicht" hat. Verlangen Systemadministrator:innen bestimmte Lizenzen, muss der Kurs zudem eine davon tragen. Ist der Kurs nicht veröffentlicht oder fehlt die verlangte Lizenz, nennt ein Warnhinweis unter dem Häkchen den Grund.<br>
Mehr über OER finden Sie hier:<br>
How-To: [Kurse zur Indexierung freigeben >](../../../manual_how-to/oai_pmh/oai_pmh.de.md#wie-sehe-ich-im-autorenbereich-welche-kurselernressourcen-zur-indexierung-freigegeben-sind)<br>
Admin-Handbuch: [Modul SEO / OAI-PMH-Metadaten >](../../../manual_admin/administration/Modules_OAI.de.md)

[Zum Seitenanfang ^](#tab_share)

---

## Abschnitt Angebot [:octicons-tag-16:{ title="ab Release 17.0.0 (OO-6141)" }](https://track.frentix.com/issue/OO-6141) {: #section_offer}

Im Katalog 2.0 erscheint ein Kurs über seine Angebote. Damit übernimmt dieser Abschnitt die Aufgabe, die im Katalog 1.0 der [Tab "Katalog"](../Course_Settings_Catalog.de.md) hat: Dort tragen Sie den Kurs in Kategorien des Katalogs ein. Soll derselbe Kurs zu verschiedenen Bedingungen buchbar sein, erstellen Sie mehrere Angebote, zum Beispiel kostenlos für eine bestimmte Zielgruppe und kostenpflichtig für andere.

Angebote erstellen Sie, sobald weiter oben im selben Tab im [Abschnitt Freigabe](#section_share_access) bei "Zugang für Teilnehmer:innen" die Option "Buchbare und offene Angebote" gewählt und gespeichert ist. Wechseln Sie dort von "Privat" zu dieser Option und klicken auf "Speichern", öffnet OpenOlat gleich den Dialog "Angebot hinzufügen". Solange "Privat" gewählt ist, zeigt der Abschnitt nur die Überschrift "Angebot", den inaktiven Button "Angebot hinzufügen" und den Hinweis, dass der Zugang auf "privat" gestellt ist.

![Solange der Zugang für Teilnehmer:innen auf Privat steht, ist der Button Angebot hinzufügen inaktiv, und der Abschnitt nennt den Grund](../assets/course_settings_share_offer_v2_de.png){ class="shadow lightbox" title="Abschnitt Angebot im Tab Freigabe · 2026.10.09" }

Mit "Buchbare und offene Angebote" zeigt der Abschnitt zuerst die Übersicht und darunter die Angebote des Kurses, zu denen Sie weitere hinzufügen.

**Übersicht**<br>
Die Übersicht zeigt die Konfiguration je Katalog. Die Zeile "Interner Katalog" gilt für angemeldete Personen in OpenOlat. Die Zeile "Externer Katalog" gilt für den Web-Katalog, den man ohne Anmeldung erreicht; sie erscheint nur, wenn der Web-Katalog eingeschaltet ist. Je Katalog steht "Buchbar", sobald mindestens ein dort veröffentlichtes Angebot buchbar ist, sonst "Nicht verfügbar".

In der Zeile "Angebot in Fachbereichen" der Übersicht stehen die Fachbereiche aus dem Tab "Metadaten", nach denen der Katalog die Angebote gruppiert und filtert; der Link "Metadaten öffnen" führt dorthin. In der Zeile "Zugang" öffnet der Link "Links" die Adressen des Kurses im internen und externen Katalog.

Arbeitet Ihre OpenOlat-Instanz noch mit dem älteren Katalog 1.0, nennt die Übersicht statt der Fachbereiche unter "Katalog" die Kategorien, in denen der Kurs eingetragen ist. Ist gar kein Katalog eingeschaltet, fehlt die Übersicht. Wie Teilnehmende den Kurs dann buchen, beschreibt [Infoseite: Los geht's](../General_Functions_Infopage/Get_Started.de.md#get_started). Ist die Sortierung nach Priorität eingeschaltet, folgt unter der Übersicht der Abschnitt "Einstellungen" mit der [Katalog-Priorität bei Sortierung](../../area_modules/catalog2.0_sort_offers.de.md#sorting_microsites_define_priority): Die Priorität bestimmt, wie weit vorne das Angebot im Katalog erscheint. Den Web-Katalog (Schalter "Web-Katalog") und die Sortierung nach Priorität schalten Systemadministrator:innen in der System-Administration ein: `Administration > Module > Katalog > Tab "Einstellungen"`.

**Angebote hinzufügen, editieren und löschen**<br>
Ein neues Angebot erstellen Sie mit dem Button "Angebot hinzufügen". Er öffnet den Dialog "Angebot hinzufügen", in dem Sie die Angebotsart wählen, etwa "Frei verfügbar" oder "Zugangscode". Über den Pfeil neben dem Button wählen Sie die Angebotsart direkt aus einer Liste, ohne diesen Dialog. In beiden Fällen öffnet sich danach der Dialog der gewählten Angebotsart, in dem Sie das Angebot konfigurieren. Hat der Kurs noch kein Angebot, steht unter dem Button "Noch kein Angebot erstellt", und darunter stehen die Angebotsarten zusätzlich als eigene Buttons bereit. Ein Klick darauf öffnet gleich den Dialog dieser Angebotsart.

Unter dem Button steht jedes Angebot in einem eigenen Kasten. Sein Titel nennt die Angebotsart und, falls im Dialog vergeben, die "Interne Bezeichnung". Der Kasten nennt unter "Veröffentlicht in" den Katalog, unter "Freigegeben für" die Organisationen und unter "Verfügbar wenn", in welchem Status des Kurses und, falls festgelegt, in welchem Zeitraum das Angebot gilt. Rechts oben im Kasten steht der Status des Angebots selbst, nicht der des Kurses, zum Beispiel "Buchbar", "Geplant" oder "Beendet". Mit den Buttons "Angebot editieren" und "Angebot löschen" unten im Kasten ändern oder entfernen Sie das Angebot.

![Übersicht mit Externer Katalog Nicht verfügbar und Interner Katalog Buchbar, darunter der Button Angebot hinzufügen über dem Angebot Frei verfügbar](../assets/course_settings_share_offer_bookable_v1_de.png){ class="shadow lightbox" title="Abschnitt Angebot eines buchbaren Kurses im Tab Freigabe · 2026.11.12" }

Ist "Buchbare und offene Angebote" gespeichert, erreichen Sie den Button "Angebot hinzufügen" so:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe" > Abschnitt "Angebot" > Button "Angebot hinzufügen"`

Eine Buchung über ein Angebot des Kurses beenden Teilnehmende, indem sie den Kurs verlassen. Ob und wann sie das dürfen, legen Sie weiter oben unter [Teilnehmer:innen können austreten](#section_share_leave) fest. Stornieren lässt sich eine Buchung nur bei einem Angebot einer Durchführung im Course Planner, siehe [Stornierung](../../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_cancellation).

Mehr über Angebote und den Katalog finden Sie hier:<br>
[Katalog >](../../area_modules/catalog2.0/index.de.md)<br>
[Angebotskonzepte: Die Angebotsarten >](../../basic_concepts/Offer_Concepts/Offer_Create.de.md#offer_types)<br>
[Angebote erstellen >](../../area_modules/catalog2.0_angebote.de.md)<br>
[Anbieten von Durchführungen im Katalog >](../../area_modules/Course_Planner_Implementations/Catalog.de.md#tab_catalog)

[Zum Seitenanfang ^](#tab_share)

---

## Abschnitt LTI 1.3 Zugangskonfiguration [:octicons-tag-16:{ title="ab Release 18.2.3 (OO-7664)" }](https://track.frentix.com/issue/OO-7664) {: #section_LTI}

Soll ein anderes LMS Ihren OpenOlat-Kurs aufrufen, geben Sie ihn über LTI 1.3 frei. Dafür richten Sie in diesem Abschnitt ein sogenanntes Deployment ein. Es legt die Sicherheitsvorkehrungen und Berechtigungen für den Zugriff von aussen fest.

Mehr über die Freigabe eines Kurses via LTI finden Sie hier:<br>
[LTI-Zugang zu einem Kurs konfigurieren >](../LTI_Share_courses.de.md)

[Zum Seitenanfang ^](#tab_share)

---


## Freigabeübersicht {: #section_share_overview}

Haben Sie die Freigabe eingestellt, prüfen Sie am Ende des Tabs "Freigabe", wer auf den Kurs zugreift und wo er verwendet wird. Die Freigabeübersicht zeigt das in bis zu vier Blöcken.

![Unter Produktdurchführungen stehen das Element und die Durchführung, die den Kurs verwenden, je mit Kennzeichen; dazu Mitglieder, Gruppe und das Recht jeder administrativen Rolle](../assets/course_settings_share_overview_v3_de.png){ class="shadow lightbox" title="Freigabeübersicht im Tab Freigabe · 2026.12.22" }

Im Block "Mitglieder" finden Sie die Anzahl der Kursmitglieder, bei einem eigenständigen Kurs aufgegliedert nach Besitzer:innen, Betreuer:innen und Teilnehmer:innen. Bei den anderen Verwendungszwecken zählt der Block die Besitzer:innen. Mit "Mitgliederverwaltung öffnen" wechseln Sie direkt in die Mitgliederverwaltung des Kurses.

Der Block "Administrative Freigabe" zählt je Rolle die Personen. In Klammern steht das Recht, das die Rolle auf den Kurs gibt, etwa "Vollzugriff" für Lernressourcenverwalter:innen und Administrator:innen.

Ist der Kurs Gruppen zugeordnet, zeigt der Block "Gruppen" diese Gruppen.

Im Block "Produktdurchführungen" sehen Sie, wo der Course Planner den Kurs verwendet: in welchen Durchführungen und in welchen Elementen. Elemente sind die Teile einer Durchführung, etwa ein Semester oder ein Modul. Hinter jedem Titel steht in kleiner Schrift das Kennzeichen: das Kürzel, das die Durchführung oder das Element im Course Planner trägt.

Der Block erscheint, sobald mindestens eine Durchführung oder ein Element den Kurs verwendet. Ist Ihr Kurs ein Template, also die Vorlage für die Kurse einzelner Durchführungen, finden Sie den Block in den Kursen, die OpenOlat aus dem Template erstellt hat.

Umgekehrt sehen Sie im Course Planner, welche Kurse eine Durchführung verwendet, siehe [Durchführungen: Kursinhalt](../../area_modules/Course_Planner_Implementations/Content.de.md):<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab "Kursinhalt"`<br>
Die Kurse eines Elements stehen im Tab "Kursinhalt" dieses Elements. Zum Element gelangen Sie in der Durchführung mit dem Button "Gehe zu…" rechts oben. Welche Rollen den Course Planner öffnen, steht unter [Wer kann den Course Planner nutzen?](../../area_modules/Course_Planner/index.de.md#users)

[Zum Seitenanfang ^](#tab_share)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Funktionskonzept Kurse und Lernressourcen >](../General_Functions_Concept.de.md)<br>
[Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen? >](../../../manual_how-to/course_planner_courses/course_planner_courses.de.md)<br>
[Navigation >](../../basic_concepts/Navigation.de.md)<br>
[Kurseinstellungen - Tab Durchführung >](../Course_Settings_Execution.de.md)<br>
[Infoseite: Mein Bildungsprodukt >](../General_Functions_Infopage/My_Educational_Product.de.md)<br>
[Angebotskonzepte >](../../basic_concepts/Offer_Concepts/index.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../../basic_concepts/Roles/index.de.md)<br>
[Wie kann ich meine Kurse durch Suchmaschinen finden lassen? >](../../../manual_how-to/oai_pmh/oai_pmh.de.md)<br>
[Modul SEO / OAI-PMH-Metadaten >](../../../manual_admin/administration/Modules_OAI.de.md)<br>
[Kurseinstellungen - Tab Katalog >](../Course_Settings_Catalog.de.md)<br>
[Infoseite: Los geht's >](../General_Functions_Infopage/Get_Started.de.md)<br>
[Katalog 2.0 - Sortierung/Reihenfolge >](../../area_modules/catalog2.0_sort_offers.de.md)<br>
[Katalog 2.0: Übersicht >](../../area_modules/catalog2.0/index.de.md)<br>
[Katalog 2.0 - Angebote >](../../area_modules/catalog2.0_angebote.de.md)<br>
[Course Planner: Durchführungen >](../../area_modules/Course_Planner_Implementations/index.de.md)<br>
[Kurseinstellungen - Tab Freigabe: LTI-Zugang zu einem Kurs konfigurieren >](../LTI_Share_courses.de.md)<br>
[Durchführungen: Kursinhalt >](../../area_modules/Course_Planner_Implementations/Content.de.md)<br>
[Course Planner: Übersicht >](../../area_modules/Course_Planner/index.de.md)

**Weiterführend**<br>
[Zugangskonfiguration / Freigabe >](../Access_configuration.de.md)<br>
[Kurseinstellungen >](../Course_Settings/index.de.md)<br>
[Kopieren (eines Kurses) >](../Course_Copy.de.md)

[Zum Seitenanfang ^](#tab_share)
