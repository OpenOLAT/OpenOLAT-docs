# Allgemeine Funktionen: Infoseite {: #general_functions_info}

## Wozu dient die Infoseite? [:octicons-tag-16:{ title="ab Release 10.0 (OO-984)" }](https://track.frentix.com/issue/OO-984){:target="_blank"} {: #purpose}

Wer überlegt, ob ein Kurs der richtige ist, findet auf der Infoseite alles, was vor dem Buchen oder Öffnen zählt: Beschreibung, Termine, Lernziele, Dozent:innen und den Preis. Jede Lernressource hat eine Infoseite, ebenso jede Durchführung im Course Planner. Einen Teil der Angaben erzeugt OpenOlat selbst, den Rest tragen Besitzer:innen der Lernressource in den Einstellungen ein. Nach der Veröffentlichung sehen Interessierte die Infoseite, auch ohne Buchung und bevor sie die Lernressource betreten. Das lohnt sich besonders, wenn Sie die Zielgruppe vorab informieren möchten, etwa bei einem kostenpflichtigen Kurs.

Sie rufen die Infoseite im Kurs über den Link "Infoseite" in der Toolbar auf, in der Kursübersicht und im Katalog über "Mehr erfahren". Die Aufrufwege finden Sie unter [Wo findet man die Infoseite?](#access).

![Infoseite eines Kurses mit Aktionen, Fakten, Abschnitten, Los geht's mit Buchen, Terminen, Lizenz, Bewertung und Kommentar](assets/general_functions_infopage_course_example_v2_de.png){ class="shadow lightbox" title="Infoseite eines Kurses im Katalog · 2026.12.09" }

[Zum Seitenanfang ^](#general_functions_info)

---


## Informationen der Infoseite [:octicons-tag-16:{ title="ab Release 21.1 (OO-8728)" }](https://track.frentix.com/issue/OO-8728){:target="_blank"} {: #content}

Die Infoseite trennt zwei Fragen in zwei Spalten. Links steht, worum es geht: Kopf, Fakten, Abschnitte, Lizenz und Bewertung. Rechts steht, was Sie betrifft und was Sie als Nächstes tun können: Titelbild, "Los geht's", "Mein Kurs" und Termine.

Die Tabelle zeigt, woraus die Infoseite besteht, von oben nach unten. Die Spalte "Im Bild" sagt, ob das Element im Bild oben zu sehen ist. Die Pfade beziehen sich auf die Einstellungen der Lernressource: `Kurs > Administration > Einstellungen`. "nur Kurs" heisst, dass andere Lernressourcen diese Einstellung nicht haben. Ein Element erscheint nur, wenn es einen Inhalt hat.

| Element | Im Bild | Als Autor:in einstellen unter | Nur mit Administration |
|---|---|---|---|
| **Kopf** | | | |
| Kennzeichen | ja | Tab "Metadaten" | nein |
| Typ | ja | automatisch | nein |
| Titel | ja | Tab "Metadaten" | nein |
| Bookmark setzen | ja | automatisch | nein |
| [Teilen](../basic_concepts/Navigation.de.md#share): teilt den Link auf die Infoseite, aus dem Katalog und bei einer Durchführung den Link auf das Angebot [:octicons-tag-16:{ title="ab Release 21.1 (OO-9693)" }](https://track.frentix.com/issue/OO-9693){:target="_blank"} | ja | automatisch | nein |
| Als PDF herunterladen | ja | automatisch | PDF Generator |
| Teaser | ja | Tab "Info" | nein |
| Durchführungsformat | ja | nur Kurs: Tab "Metadaten" | nein |
| Fachbereiche | ja | Tab "Metadaten" | Taxonomie |
| **Rechte Spalte** | | | |
| Titelbild oder Teaser-Film | ja | Tab "Info" | nein |
| [Los geht's](#get_started) mit Buchen oder Öffnen [:octicons-tag-16:{ title="ab Release 20.2 (OO-9042)" }](https://track.frentix.com/issue/OO-9042){:target="_blank"} | ja | automatisch, Angebote unter Tab "Freigabe" | nein |
| Mein Bildungsprodukt mit [Buchung stornieren](#cancel_booking) | nein | nur Durchführung: automatisch für Teilnehmende, wenn das Angebot die Stornierung erlaubt | nein |
| [Mein Kurs](#my_course): Fortschritt, Status, Punkte, Note, Gruppen und [Kurs verlassen](#leave_course), bei einer Durchführung vom Typ Einzelkurs "Buchung stornieren" | nein | automatisch für Mitglieder; Fortschritt, Status, Punkte und Note nur Kurs | nein |
| Termine | ja | nur Kurs: Tab "Info", "Auf Infoseite anzeigen" | Termine / Absenzen |
| **Fakten** | | | |
| Durchführungszeitraum | ja | nur Kurs: Tab "Durchführung" | nein |
| Termine | ja | nur Kurs: Tab "Info", "Auf Infoseite anzeigen" | Termine / Absenzen |
| Ort | ja | nur Kurs: Tab "Durchführung", Feld "Durchführungsort" | nein |
| Autor:innen / Durchführung mit | ja | Tab "Info" | nein |
| Hauptsprache | ja | Tab "Info" | nein |
| Zeitaufwand | ja | Tab "Info" | nein |
| Kreditpunkte | nein | nur Kurs: Tab "Info", "Auf Infoseite anzeigen" | Kreditpunkte |
| Zertifikat | ja | nur Kurs: Tab "Info", "Auf Infoseite anzeigen" | nein |
| Teilnehmer:innen | nein | nur Durchführung | nein |
| **Abschnitte** | | | |
| Beschreibung | ja | Tab "Info" | nein |
| Gliederung | nein | nur Durchführung | nein |
| Lernen Sie Ihre Dozent:innen kennen | ja | nur Kurs: Tab "Info", "Auf Infoseite anzeigen" | nein |
| Lernziele | ja | nur Kurs: Tab "Info", Abschnitt "Erweiterte Informationen" | nein |
| Voraussetzungen | ja | nur Kurs: Tab "Info", Abschnitt "Erweiterte Informationen" | nein |
| Bescheinigung | ja | nur Kurs: Tab "Info", Abschnitt "Erweiterte Informationen" | nein |
| Kategorien | nein | Tab "Katalog" | Katalog V1 |
| **Unten** | | | |
| Lizenz | ja | Tab "Metadaten" | Lizenzen |
| Bewertung | ja | automatisch | Bewertung |
| Kommentare | ja | automatisch | Kommentar |

Einige Elemente erscheinen erst, wenn Systemadministrator:innen das zugehörige Modul in der System-Administration eingeschaltet haben. Die Schaltfläche "Als PDF herunterladen" braucht den [PDF Generator](../../manual_admin/administration/External_Tools_-_Administration/index.de.md#pdf_generator). Bewertung und Kommentare schalten Systemadministrator:innen im [Modul Lernressource](../../manual_admin/administration/Modules_Learning_Resource.de.md) ein, Lizenzen unter [Lizenzen](../../manual_admin/administration/Licenses.de.md), Fachbereiche im [Modul Taxonomie](../../manual_admin/administration/Modules_Taxonomy.de.md). Termine setzen das [Modul Termine / Absenzen](../../manual_admin/administration/Modules_Events_and_Absences.de.md) voraus. Kreditpunkte richten Systemadministrator:innen in der [e-Assessment Administration](../../manual_admin/administration/e-Assessment_Credit_Points.de.md) ein.

Technische Angaben wie die ID, den externen Link und die Verantwortlichen zeigt die Infoseite nicht. Sie stehen im Fenster "Über diesen Kurs", siehe [Über diesen Kurs: Fenster öffnen](../learningresources/Technical_Information_on_Resources_and_Usage.de.md#open).

!!! note "Hinweis"

    Finden Sie als Teilnehmer:in kaum Informationen auf der Infoseite, haben die Besitzer:innen der Lernressource die Seite noch nicht weiter eingerichtet. Sprechen Sie Ihre Betreuer:innen darauf an.

Auf dem Smartphone oder in einem Browserfenster, das schmaler als 992 Pixel ist, stehen alle Kästen in einer Spalte untereinander. Die Reihenfolge ist fest: Titelbild, Kopf, "Los geht's", "Mein Kurs", Fakten, Abschnitte, Termine, Lizenz und Bewertung. Ab 768 Pixel Breite steht das Titelbild neben dem Titel, wie im folgenden Bild.

![Infoseite in schmalem Fenster in einer Spalte: Titel mit Titelbild daneben, darunter untereinander Los geht's und Fakten](assets/general_functions_infopage_narrow_v2_de.png){ class="shadow lightbox" title="Infoseite in schmalem Fenster · 2026.12.09" }

[Zum Seitenanfang ^](#general_functions_info)

---


## Los geht's und Mein Kurs {: #get_started_my_course}

In der rechten Spalte der Infoseite sehen Sie, was Sie als Nächstes tun können und wie weit Sie im Kurs sind. Der Kasten "Los geht's" führt Sie in den Kurs oder zur Buchung, der Kasten "Mein Kurs" zeigt Ihren eigenen Stand. Beide Kästen füllt OpenOlat selbst, je nach Ihrer Rolle und den Einstellungen des Kurses. Öffnen Sie die Infoseite im Kurs, sind Sie schon dort: Rechts steht dann nur "Mein Kurs", wie im folgenden Bild.

![Rechts auf der Infoseite eines Lernpfadkurses sehen Teilnehmende im Kasten "Mein Kurs" Fortschritt, Status, Punkte, Gruppen und "Kurs verlassen"](assets/general_functions_infopage_my_course_v2_de.png){ class="shadow lightbox" title="Infoseite eines Lernpfadkurses als Teilnehmer:in · 2026.12.09" }

Auf der Infoseite treten Sie auch wieder aus. In der rechten Spalte steht einer von zwei Kästen, unten darin die Schaltfläche zum Austreten:

| Kasten | Schaltfläche unten im Kasten | Fehlt die Schaltfläche |
|---|---|---|
| "Mein Kurs" | "Kurs verlassen", bei anderen Lernressourcen etwa "Wiki verlassen", siehe [Kurs verlassen](#leave_course). Haben Sie eine Durchführung gebucht, die wie ein einzelner Kurs angeboten wird, steht hier "Buchung stornieren" oder "Buchung kostenpflichtig stornieren", siehe [Buchung stornieren](#cancel_booking). | Haben Sie den Kurs als Teil einer Durchführung gebucht, öffnen Sie deren Infoseite: im Katalog oder unter `Kurse > Bildungsprodukte` über "Mehr erfahren". Was Sie gebucht haben, sehen Sie in Ihren [Buchungsaufträgen](../personal_menu/Bookings.de.md). Die übrigen Gründe nennt [Kurs verlassen](#leave_course); fragen Sie im Zweifel Ihre Betreuer:innen. |
| "Mein Bildungsprodukt" | "Buchung stornieren" oder "Buchung kostenpflichtig stornieren", siehe [Buchung stornieren](#cancel_booking). | Den Kasten gibt es nur, wenn Sie stornieren können. Fehlt er, fragen Sie Ihre Betreuer:innen. |

Eine Durchführung ist der konkrete Durchgang eines Bildungsangebots, mit Zeitraum, Ort, Mitgliedern und einem oder mehreren Kursen. Eine Durchführung vom Typ Einzelkurs besteht aus genau einem Kurs und wird wie ein einzelner Kurs angeboten. Unter `Kurse` heisst der Bereich mit Ihren Durchführungen "Bildungsprodukte". Ob "Kurs verlassen" erscheint, legen die Besitzer:innen des Kurses fest. Ob "Buchung stornieren" erscheint, legen bei einer Durchführung die Kursplaner:innen, Produktbesitzer:innen und Elementbesitzer:innen im Angebot fest; diese Rollen beschreibt [Rollen und Rechte im Course Planner](../area_modules/Course_Planner/index.de.md#roles_rights). Den Bereich "Bildungsprodukte" unter `Kurse` gibt es nur, wenn Systemadministrator:innen ihn eingeschaltet haben, siehe [Produkte in "Kurse"](../../manual_admin/administration/Modules_Course_Planner.de.md#product_in_my_courses).

### Los geht's {: #get_started}

Der Kasten "Los geht's" zeigt die Aktion, die zu Ihrer Lage passt:

- **Ohne Mitgliedschaft:** die Angebote des Kurses und die Schaltfläche "Buchen". Wie die Buchung abläuft, beschreibt [Katalog 2.0 - Angebote](../area_modules/catalog2.0_angebote.de.md#offer_booking).
- **Als Mitglied:** die Schaltfläche "Kurs öffnen". Ist der Kurs noch nicht zugänglich, steht darüber ein Hinweis, etwa "Der Inhalt ist noch nicht verfügbar" oder "Buchung ausstehend", und die Schaltfläche ist ausgegraut.
- **Mit administrativer Rolle:** Sind Sie nicht Mitglied, aber Administrator:in, Lernressourcenverwalter:in, Principal oder Kursplaner:in, öffnen Sie den Kurs mit "Mit administrativer Rolle öffnen".
- **Ohne Anmeldung:** Wer die Infoseite über einen Link öffnet, ohne in OpenOlat angemeldet zu sein, sieht "Im Katalog ansehen", wenn der Kurs im Katalog buchbar ist, sonst "Zum Login".

Hat der Kurs den Status "Beendet" und haben Teilnehmende in diesem Status keinen Zugriff mehr, meldet der Kasten "Kurs beendet".

Eine Buchung stornieren Sie im Kasten darunter, je nach Durchführung "Mein Bildungsprodukt" oder, bei einer Durchführung vom Typ Einzelkurs, "Mein Kurs", siehe [Buchung stornieren](#cancel_booking).

### Buchung stornieren [:octicons-tag-16:{ title="ab Release 20.0 (OO-8397)" }](https://track.frentix.com/issue/OO-8397){:target="_blank"} {: #cancel_booking}

Können Sie an einer gebuchten Durchführung doch nicht teilnehmen, stornieren Sie die Buchung selbst, wenn das Angebot es erlaubt. Das gilt für Buchungen über ein Angebot einer Durchführung im Course Planner. Einen Kurs, den Sie über ein Angebot des Kurses selbst gebucht haben, verlassen Sie stattdessen mit [Kurs verlassen](#leave_course).

Die folgenden Abschnitte beschreiben den Normalfall. Für eine Durchführung vom Typ Einzelkurs gelten einige Abweichungen, sie stehen gesammelt unter [Einzelkurs stornieren](#cancel_booking_single_course).

### Infoseite der Durchführung öffnen {: #cancel_booking_open}

Sie stornieren auf der Infoseite der Durchführung, die Sie über den Katalog erreichen:<br>
`Katalog > "Ihre Durchführung" > Mehr erfahren > Kasten "Mein Bildungsprodukt" > Buchung stornieren` [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9977)" }](https://track.frentix.com/issue/OO-9977){:target="_blank"}

Der Katalog zeigt die Durchführung, solange ihr Angebot gilt. Ist das Angebot abgelaufen, öffnen Sie die Infoseite unter `Kurse > Bildungsprodukte` über "Mehr erfahren". Haben Sie auf der Infoseite "Bookmark setzen" geklickt, steht die Durchführung unter `Kurse` zusätzlich als eigener Bereich mit ihrem Titel vor "Bildungsprodukte".

Haben Systemadministrator:innen in der System-Administration unter `Administration > Module > Lernressource` den Bereich "In Vorbereitung" unter "Kurse" eingeschaltet, erreichen Sie dieselbe Infoseite auch unter `Kurse > In Vorbereitung > Mehr erfahren`. Dort steht eine Durchführung nur, solange sie noch nicht läuft. Die Einstellung beschreibt das Administrationshandbuch unter [Modul Lernressource](../../manual_admin/administration/Modules_Learning_Resource.de.md).

!!! info "Wichtig"

    Haben Sie eine Durchführung gebucht und fehlt die Schaltfläche auf der Infoseite eines ihrer Kurse, öffnen Sie die Infoseite der Durchführung: im Katalog, unter `Kurse > Bildungsprodukte` oder, wenn Sie ein Bookmark gesetzt haben, im Bereich mit ihrem Titel unter `Kurse`, jeweils über "Mehr erfahren". Die [Buchungsaufträge](../personal_menu/Bookings.de.md) zeigen die Schaltfläche nicht.

### Im Dialog stornieren {: #cancel_booking_dialog}

![Als Teilnehmer:in finden Sie die Schaltfläche "Buchung stornieren" im eigenen Kasten "Mein Bildungsprodukt" unter "Los geht's"](assets/general_functions_infopage_my_product_v2_de.png){ class="shadow lightbox" title="Infoseite einer Durchführung als Teilnehmer:in · 2026.12.09" }

Ein Klick auf die Schaltfläche öffnet einen Dialog mit demselben Titel. Ob eine Stornogebühr anfällt, legt das Angebot fest, über das Sie gebucht haben. Fällt eine an, heissen Schaltfläche und Dialog "Buchung kostenpflichtig stornieren", sonst "Buchung stornieren". Oben im Dialog warnt ein Text: Mit der Stornierung verlieren Sie Ihre Mitgliedschaft und den Zugriff auf das Bildungsprodukt. Fällt eine Stornogebühr an, nennt der Text auch ihren Betrag. Darunter zeigt das Feld "Bildungsprodukt" den Titel der Durchführung. Eintragen müssen Sie dort nichts. Kreuzen Sie unter "Bestätigung" das Kontrollkästchen an, das ebenfalls "Buchung stornieren" heisst. Mit Gebühr lautet es "Für … stornieren", und an der Stelle der Punkte steht der Betrag. Klicken Sie dann auf "Stornieren", mit und ohne Gebühr. Ohne Häkchen im Kontrollkästchen meldet der Dialog "Bestätigen Sie bitte.", und die Buchung bleibt bestehen. Mit "Abbrechen" behalten Sie die Buchung ebenfalls. [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955){:target="_blank"}

Die Stornierung gilt sofort. Danach erhalten Sie eine E-Mail, deren Betreff Typ und Titel der Durchführung nennt und mit "Bestätigung Ihrer Stornierung" endet. Fällt eine Gebühr an, nennt die E-Mail sie in der Zeile "Stornogebühr".

### Wenn die Schaltfläche fehlt {: #cancel_booking_missing}

Die Schaltfläche erscheint nur, wenn das Angebot die Stornierung erlaubt und Ihre Buchung die Bedingungen unten erfüllt. Ohne Schaltfläche fehlt der Kasten "Mein Bildungsprodukt" ganz. Die Einstellungen des Angebots sehen Sie als Teilnehmer:in nicht. Fehlt die Schaltfläche, hat das einen dieser Gründe:

- **Das Angebot erlaubt keine Stornierung:** Das Angebot, über das Sie gebucht haben, lässt Teilnehmende nicht selbst stornieren. Bei Zahlung mit "PayPal Checkout" ist das immer so.
- **Der Beginn ist erreicht:** Bei "Rechnung" und bei Angeboten, die nur bis zum Beginndatum stornierbar sind, stornieren Sie bis zum Tag vor dem Beginn der Durchführung. Ab dem Beginndatum fehlt die Schaltfläche. Hat die Durchführung kein Beginndatum, fehlt sie bei diesen Angeboten ganz. Erlaubt das Angebot das Stornieren jederzeit, stornieren Sie auch nach dem Beginn.
- **Sie wurden ohne Buchungsauftrag eingetragen:** Die Schaltfläche braucht einen Buchungsauftrag im Status "Erledigt", "Offen" oder "Bezahlt", siehe [Angebotsarten: Status der Buchungsaufträge](Offer_Types.de.md#order_status). Ihn haben Sie, wenn Sie im Katalog gebucht haben oder wenn die Verwaltung der Durchführung Sie mit einem Angebot eingetragen hat. Ob ein Buchungsauftrag besteht, sehen Sie unter [Buchungsaufträge](../personal_menu/Bookings.de.md).
- **Sie haben eine andere Rolle:** Die Schaltfläche sehen nur Teilnehmer:innen der Durchführung und Personen, deren Mitgliedschaft nach der Buchung noch auf Bestätigung wartet.

In diesen Fällen wenden Sie sich an Ihre Betreuer:innen oder an die Person, die Sie eingetragen hat. Wer die Mitglieder der Durchführung verwaltet, storniert Ihre Buchung unabhängig von der Einstellung des Angebots, siehe [Angebotskonzepte: Stornieren durch die Verwaltung](../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_cancellation_management). Besteht kein Buchungsauftrag, trägt diese Person Sie aus der Durchführung aus.

Welche Einstellungen das Angebot dafür hat und bis wann welche Angebotsart stornierbar ist, beschreibt [Angebotskonzepte: Stornierung](../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_cancellation).

### Einzelkurs stornieren {: #cancel_booking_single_course}

![Bei einer Durchführung vom Typ Einzelkurs finden Sie die Schaltfläche "Buchung stornieren" im Kasten "Mein Kurs" unter "Los geht's"](assets/general_functions_infopage_single_course_v1_de.png){ class="shadow lightbox" title="Infoseite einer Durchführung vom Typ Einzelkurs als Teilnehmer:in · 2026.12.09" }

Eine Durchführung vom Typ Einzelkurs besteht aus genau einem Kurs. Sie stornieren sie wie oben beschrieben, mit diesen Unterschieden:

- **Kasten:** Er heisst "Mein Kurs" statt "Mein Bildungsprodukt".
- **Infoseite:** Ist das Angebot abgelaufen, finden Sie den Kurs unter `Kurse > Aktiv`. Im geöffneten Kurs führt auch der Link "Infoseite" der Toolbar auf die Infoseite. Ein Bookmark legt unter `Kurse` keinen eigenen Bereich an.
- **Dialog:** Der Warntext spricht vom Kurs statt vom Bildungsprodukt, und das Feld darunter heisst "Kurs".
- **Fehlende Schaltfläche:** Der Kasten "Mein Kurs" bleibt, nur ohne Schaltfläche.

Steht im Kasten "Mein Kurs" die Schaltfläche "Kurs verlassen" statt "Buchung stornieren", sind Sie Mitglied des Kurses, nicht der Durchführung. Dann gilt [Kurs verlassen](#leave_course).

### Mein Kurs {: #my_course}

Als Mitglied sehen Sie im Kasten "Mein Kurs" Ihren eigenen Stand, ohne den Kurs zu öffnen. Der Kasten zeigt nur die Angaben, die es für Sie gibt:

- **Fortschritt:** Ihr Fortschritt in Prozent. Nur in einem Lernpfadkurs und erst, wenn OpenOlat einen Fortschritt erfasst hat.
- **Status, Punkte und Note:** Ihr Ergebnis im Kurs. Dafür muss unter `Kurs > Administration > Einstellungen > Tab "Bewertung"` der Schalter "Leistungsnachweis den Teilnehmer:innen anzeigen" eingeschaltet sein, siehe [Kurseinstellungen - Tab Bewertung](Course_Settings_Assessment/index.de.md#section_evidence_of_achievements). Der Status erscheint, wenn der Kurs "Bestanden" oder "Nicht bestanden" vergibt, die Punkte, wenn er Punkte vergibt. Die Note setzt zusätzlich voraus, dass Systemadministrator:innen die Noten in der System-Administration eingeschaltet haben: `Administration > e-Assessment > Einstufung/Noten`.
- **Gruppen:** die Gruppen des Kurses, in denen Sie Mitglied sind. Ein Klick auf den Namen öffnet die Gruppe.

Unten im Kasten steht die Schaltfläche "Kurs verlassen", siehe [Kurs verlassen](#leave_course). Sind Sie Teilnehmer:in einer Durchführung vom Typ Einzelkurs, steht dort stattdessen "Buchung stornieren", wenn Sie stornieren können, sonst keine Schaltfläche, siehe [Einzelkurs stornieren](#cancel_booking_single_course).

Bei anderen Lernressourcen als Kursen zeigt der Kasten nur die Gruppen und die Schaltfläche zum Verlassen. Gibt es keine dieser Angaben, fehlt der Kasten "Mein Kurs" ganz.

### Kurs verlassen [:octicons-tag-16:{ title="ab Release 10.2 (OO-1405)" }](https://track.frentix.com/issue/OO-1405){:target="_blank"} {: #leave_course}

Brauchen Sie einen Kurs nicht mehr, tragen Sie sich selbst aus. Sie verlassen den Kurs auf seiner Infoseite:<br>
`Kurse > Aktiv > Mehr erfahren > Kasten "Mein Kurs" > Kurs verlassen`

Im geöffneten Kurs führt der Link "Infoseite" in der Toolbar auf dieselbe Seite. Den gleichen Weg bietet der Eintrag "Kurs verlassen" im Menü "Mein Kurs" der Kurs-Toolbar, siehe [Toolbar: Mein Kurs](Toolbar_My_Course.de.md#leave_course). Bei anderen Lernressourcen trägt die Schaltfläche den Typ im Namen, etwa "Wiki verlassen".

Die Schaltfläche erscheint nur für Teilnehmende und nur, wenn die Besitzer:innen des Kurses das Austreten zulassen. Sie stellen es ein unter:<br>
`Kurs > Administration > Einstellungen > Tab "Freigabe" > Teilnehmer:innen können austreten`

Steht die Einstellung auf "Nie", fehlt die Schaltfläche. Steht sie auf "Nach Kursenddatum oder Status "Beendet"", ist die Schaltfläche ausgegraut, bis das Kursenddatum vorbei ist oder der Kurs den Status "Beendet" hat. Die Optionen beschreibt [Zugangskonfiguration / Freigabe](Access_configuration.de.md#leave_learning_resource). Welche Option ein neuer Kurs mitbringt, geben Systemadministrator:innen in der System-Administration vor: `Administration > Module > Lernressource`, siehe [Modul Lernressource](../../manual_admin/administration/Modules_Learning_Resource.de.md#allow_leaving_courses).

Die Schaltfläche fehlt auch in diesen Fällen:

- Sie sind über eine Durchführung Mitglied des Kurses, etwa weil Sie die Durchführung gebucht haben. Dann stornieren Sie Ihre Buchung auf der Infoseite der Durchführung, siehe [Buchung stornieren](#cancel_booking).
- Eine Gruppe hat Sie eingetragen, die das Austreten nicht erlaubt oder mit mehreren Kursen verknüpft ist.
- Ein Prüfungsmodus läuft.

[Zum Seitenanfang ^](#general_functions_info)

---


## Infoseite drucken oder als PDF herunterladen [:octicons-tag-16:{ title="ab Release 21.1 (OO-9299)" }](https://track.frentix.com/issue/OO-9299){:target="_blank"} {: #print}

Wer einen Kurs erst nach der Zustimmung einer vorgesetzten Person buchen darf, braucht die Kursangaben oft auf Papier. Die Infoseite lässt sich dafür als Flyer ausgeben: einspaltig, ohne Schaltflächen und mit einem QR-Code, der direkt zum Angebot führt.

Klicken Sie im Kopf der Infoseite auf "Als PDF herunterladen". Die Schaltfläche steht neben "Bookmark setzen" und "Teilen". OpenOlat erzeugt eine PDF-Datei mit dem Titel der Lernressource als Dateinamen. Den gleichen Ausdruck erhalten Sie über den Befehl "Drucken" Ihres Browsers, dann ohne Datei.

![Einspaltiger Ausdruck mit Logo, Titel, Titelbild, Preis, Fakten, Abschnitten, Terminen als Tabelle und QR-Code Zum Angebot](assets/general_functions_infopage_print_v1_de.png){ class="shadow lightbox" title="PDF einer Infoseite · 2026.09.29" }

Der Ausdruck enthält:

- oben das Logo der OpenOlat-Instanz, falls das Layout eines hinterlegt hat
- Titel, Teaser und Titelbild
- bei "Los geht's" nur die Angaben zum gewählten Angebot, zum Beispiel den Preis
- Fakten, alle Abschnitte in aufgeklapptem Zustand, Lizenz und Sternebewertung
- die Termine als Tabelle mit Datum, Termin und Zeit
- am Ende den QR-Code mit der Überschrift "Zum Angebot" und der Adresse des Angebots

Der Ausdruck lässt weg, was nur am Bildschirm Sinn ergibt: Bookmark setzen, Teilen und Als PDF herunterladen, die Schaltflächen "Buchen" und "Kurs öffnen", Hinweise und freie Plätze sowie die Kommentare. Sind Sie bereits Mitglied, entfällt "Los geht's" ganz. Der QR-Code zeigt auf dieselbe Adresse wie die Aktion "Teilen". Wo die Infoseite keine Aktion "Teilen" hat, fehlt auch der QR-Code.

!!! note "Hinweis"

    Die Schaltfläche "Als PDF herunterladen" erscheint nur, wenn Systemadministrator:innen in der System-Administration einen PDF-Dienst eingerichtet haben, siehe [Externe Werkzeuge: PDF Generator](../../manual_admin/administration/External_Tools_-_Administration/index.de.md#pdf_generator). Ohne PDF-Dienst drucken Sie die Infoseite über den Browser.

[Zum Seitenanfang ^](#general_functions_info)

---


## Infoseite einer Durchführung [:octicons-tag-16:{ title="ab Release 20.0 (OO-8286)" }](https://track.frentix.com/issue/OO-8286){:target="_blank"} {: #implementation}

Wer eine Durchführung im Katalog bucht, sieht vorher dieselbe Infoseite wie bei einem Kurs, mit Fakten, Abschnitten, Terminen und "Los geht's". Drucken und "Als PDF herunterladen" funktionieren gleich.

![Infoseite einer Durchführung mit Kennzeichen und Elementtyp, Aktionen, Fakten, Beschreibung, Dozent:innen, Los geht's mit Preis und Terminen](assets/general_functions_infopage_example_v3_de.png){ class="shadow lightbox" title="Infoseite einer Durchführung im Katalog · 2026.12.09" }

Einige Elemente unterscheiden sich:

- **Es fehlen** Lizenz, Bewertung und Kommentare.
- **Rechts** steht für Teilnehmende je nach Durchführung der Kasten "Mein Bildungsprodukt" oder, bei einer Durchführung vom Typ Einzelkurs, "Mein Kurs". Darin steht [Buchung stornieren](#cancel_booking), wenn das Angebot es erlaubt; ohne diese Schaltfläche fehlt der Kasten "Mein Bildungsprodukt" ganz.
- **Dazu kommen** der Abschnitt "Gliederung" und der Fakt "Teilnehmer:innen" mit der Zahl der Plätze.
- **Im Kopf** steht neben dem Kennzeichen der Elementtyp der Durchführung.

Sie stellen die Angaben nicht in einem Kurs ein, sondern in den Einstellungen der Durchführung, in den Unter-Tabs "Metadaten", "Infos" und "Durchführung":<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab "Einstellungen"`

Mehr dazu unter [Course Planner: Durchführungen](../area_modules/Course_Planner_Implementations/Settings/index.de.md#tab_settings).

[Zum Seitenanfang ^](#general_functions_info)

---


## Wo findet man die Infoseite? {: #access}

### Aufruf der Infoseite in der Kursübersicht {: #access_course_overview}

In Ihrer Kursübersicht öffnen Sie die Infoseite eines Kurses mit "Mehr erfahren" neben der Schaltfläche "Öffnen":<br>
`Kurse > Mehr erfahren`

Gehört der Kurs zu einer Durchführung, die wie ein einzelner Kurs angeboten wird, öffnet "Mehr erfahren" die Infoseite der Durchführung.

![Link Mehr erfahren neben dem Button Öffnen eines Kurses markiert](assets/general_functions_infopage_access_courses_v1_de.png){ class="shadow lightbox" title="Kursübersicht Kurse im Tab Aktiv" }


[Zum Seitenanfang ^](#general_functions_info)

---


### Aufruf der Infoseite im Katalog {: #access_catalog}

In der Kachelansicht des Katalogs öffnen Sie die Infoseite mit "Mehr erfahren" rechts unten oder mit einem Klick auf das Bild.

![Bild und Link Mehr erfahren rechts unten neben dem Button Öffnen markiert](assets/general_functions_infopage_access_catalog_tile_v1_de.png){ class="shadow lightbox" title="Kachel eines Kurses im Katalog" }

In der Listenansicht klicken Sie den Link "Mehr erfahren" oder den Titel der Lernressource.

![Titel eines Kurses und Link Mehr erfahren in der gleichnamigen Spalte markiert](assets/general_functions_infopage_access_catalog_list_v1_de.png){ class="shadow lightbox" title="Listenansicht des Katalogs" }

[Zum Seitenanfang ^](#general_functions_info)

---


### Aufruf der Infoseite innerhalb eines Kurses {: #access_within_a_course}

Haben Sie einen Kurs geöffnet, wählen Sie den Link "Infoseite" mit dem Info-Symbol in der Toolbar. Dieselbe Seite erreichen Sie auch in jeder anderen geöffneten Lernressource über die Toolbar. Gehört der Kurs zu einer Durchführung, die wie ein einzelner Kurs angeboten wird, öffnet der Link die Infoseite der Durchführung.

![Link Infoseite mit Info-Symbol als erstes Werkzeug markiert, daneben Lernpfad, Termine und Kurssuche](assets/general_functions_infopage_access_toolbar_v2_de.png){ class="shadow lightbox" title="Toolbar eines geöffneten Kurses · 2026.09.29" }

[Zum Seitenanfang ^](#general_functions_info)

---


### Aufruf der Infoseite zu sonstigen Lernressourcen {: #access_other_learning_resources}

Die Infoseite zu sonstigen Lernressourcen rufen Sie gleich auf wie die Infoseite der Kurse. Im Autorenbereich führt kein Link direkt zur Infoseite: Öffnen Sie die Lernressource und wählen Sie dort "Infoseite" in der Toolbar.

Die Angaben zur Verwendung, etwa in welchen Kursen die Lernressource eingebunden ist, stehen nicht auf der Infoseite, sondern im Fenster, das nach dem Typ der Lernressource heisst, zum Beispiel "Über diesen Test", siehe [Information zur Verwendung](../learningresources/Technical_Information_on_Resources_and_Usage.de.md#usage).

[Zum Seitenanfang ^](#general_functions_info)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Navigation >](../basic_concepts/Navigation.de.md)<br>
[Externe Werkzeuge: Übersicht >](../../manual_admin/administration/External_Tools_-_Administration/index.de.md)<br>
[Modul Lernressource >](../../manual_admin/administration/Modules_Learning_Resource.de.md)<br>
[Lizenzen >](../../manual_admin/administration/Licenses.de.md)<br>
[Modul Taxonomie >](../../manual_admin/administration/Modules_Taxonomy.de.md)<br>
[Modul Termine / Absenzen >](../../manual_admin/administration/Modules_Events_and_Absences.de.md)<br>
[e-Assessment Administration: Kreditpunkte >](../../manual_admin/administration/e-Assessment_Credit_Points.de.md)<br>
[Über diesen Kurs: Technische Informationen und Verwendung >](../learningresources/Technical_Information_on_Resources_and_Usage.de.md)<br>
[Course Planner: Übersicht >](../area_modules/Course_Planner/index.de.md)<br>
[Modul Course Planner >](../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Angebotsarten >](Offer_Types.de.md)<br>
[Persönliche Werkzeuge: Buchungsaufträge >](../personal_menu/Bookings.de.md)<br>
[Katalog 2.0 - Angebote >](../area_modules/catalog2.0_angebote.de.md)<br>
[Durchführungen: Einstellungen >](../area_modules/Course_Planner_Implementations/Settings/index.de.md)<br>
[Angebotskonzepte >](../basic_concepts/Offer_Concepts/index.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](Course_Settings_Assessment/index.de.md)<br>
[Toolbar: Mein Kurs >](../learningresources/Toolbar_My_Course.de.md)<br>
[Zugangskonfiguration / Freigabe >](../learningresources/Access_configuration.de.md)

**Weiterführend**<br>
[Kurseinstellungen >](Course_Settings/index.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](Course_Settings_Share/index.de.md)

[Zum Seitenanfang ^](#general_functions_info)
