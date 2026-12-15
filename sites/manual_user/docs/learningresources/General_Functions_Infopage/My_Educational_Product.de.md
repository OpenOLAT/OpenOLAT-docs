# Infoseite: Mein Bildungsprodukt {: #my_educational_product}

Haben Sie eine Durchführung gebucht, steht rechts auf ihrer Infoseite der Kasten "Mein Bildungsprodukt". Darin stornieren Sie Ihre Buchung mit der Schaltfläche "Buchung stornieren", wenn das Angebot es erlaubt. Ohne diese Schaltfläche fehlt der Kasten ganz. Bei einer Durchführung vom Typ Einzelkurs steht die Schaltfläche im Kasten "Mein Kurs", siehe [Einzelkurs stornieren](#cancel_booking_single_course). Welcher Kasten zu welcher Buchung gehört, zeigt [Los geht's, Mein Kurs und Mein Bildungsprodukt](index.de.md#get_started_my_course).


## Infoseite einer Durchführung [:octicons-tag-16:{ title="ab Release 20.0 (OO-8286)" }](https://track.frentix.com/issue/OO-8286){:target="_blank"} {: #implementation}

Wer eine Durchführung im Katalog bucht, sieht vorher ihre Infoseite, mit Fakten, Abschnitten, Terminen und "Los geht's". Auch diese Infoseite laden Sie [als PDF herunter](Download_PDF.de.md). Wie eine Infoseite aufgebaut ist, beschreibt [Informationen der Infoseite](index.de.md#content).

![Infoseite einer Durchführung mit Kennzeichen und Elementtyp, Aktionen, Fakten, Beschreibung, Dozent:innen, Los geht's mit Preis und Terminen](../assets/general_functions_infopage_example_v3_de.png){ class="shadow lightbox" title="Infoseite einer Durchführung im Katalog · 2026.12.09" }

Auf der Infoseite einer Durchführung gilt, von oben nach unten:

- **Im Kopf** steht neben dem Kennzeichen der Elementtyp der Durchführung.
- **Rechts** steht für Teilnehmende, die stornieren können, der Kasten "Mein Bildungsprodukt" mit [Buchung stornieren](#cancel_booking).
- **In den Fakten** nennt "Teilnehmer:innen" die Zahl der Plätze.
- **In den Abschnitten** zeigt "Gliederung" die Elemente der Durchführung mit der Zahl ihrer Termine.
- **Lizenz, Bewertung und Kommentare** gibt es auf dieser Infoseite nicht.

Wer die Durchführung verwaltet, stellt die Angaben in ihren Einstellungen ein, in den Unter-Tabs "Metadaten", "Infos" und "Durchführung":<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab "Einstellungen"`

Mehr dazu unter [Durchführungen: Einstellungen](../../area_modules/Course_Planner_Implementations/Settings/index.de.md#tab_settings).


## Buchung stornieren [:octicons-tag-16:{ title="ab Release 20.0 (OO-8397)" }](https://track.frentix.com/issue/OO-8397){:target="_blank"} {: #cancel_booking}

Können Sie an einer gebuchten Durchführung doch nicht teilnehmen, stornieren Sie die Buchung selbst, wenn das Angebot es erlaubt. Das gilt für Buchungen über ein Angebot einer Durchführung im Course Planner. Einen Kurs, den Sie über ein Angebot des Kurses selbst gebucht haben, verlassen Sie stattdessen mit [Kurs verlassen](My_Course.de.md#leave_course).

Die folgenden Abschnitte beschreiben den Normalfall. Für eine Durchführung vom Typ Einzelkurs gelten einige Abweichungen, sie stehen gesammelt unter [Einzelkurs stornieren](#cancel_booking_single_course).

### Infoseite der Durchführung öffnen {: #cancel_booking_open}

Sie stornieren auf der Infoseite der Durchführung, die Sie über den Katalog erreichen:<br>
`Katalog > "Ihre Durchführung" > Mehr erfahren > Kasten "Mein Bildungsprodukt" > Buchung stornieren` [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9977)" }](https://track.frentix.com/issue/OO-9977){:target="_blank"}

![Als Teilnehmer:in finden Sie die Schaltfläche "Buchung stornieren" im eigenen Kasten "Mein Bildungsprodukt" unter "Los geht's"](../assets/general_functions_infopage_my_product_v2_de.png){ class="shadow lightbox" title="Infoseite einer Durchführung als Teilnehmer:in · 2026.12.09" }

Der Katalog zeigt die Durchführung, solange ihr Angebot gilt. Ist das Angebot abgelaufen, öffnen Sie die Infoseite unter `Kurse > Bildungsprodukte` über "Mehr erfahren". Haben Sie auf der Infoseite "Bookmark setzen" geklickt, steht die Durchführung unter `Kurse` zusätzlich als eigener Bereich mit ihrem Titel vor "Bildungsprodukte".

Haben Systemadministrator:innen in der System-Administration unter `Administration > Module > Lernressource` den Bereich "In Vorbereitung" unter "Kurse" eingeschaltet, erreichen Sie dieselbe Infoseite auch unter `Kurse > In Vorbereitung > Mehr erfahren`. Dort steht eine Durchführung nur, solange sie noch nicht läuft. Die Einstellung beschreibt das Administrationshandbuch unter [Modul Lernressource](../../../manual_admin/administration/Modules_Learning_Resource.de.md).

!!! info "Wichtig"

    Haben Sie eine Durchführung gebucht und fehlt die Schaltfläche auf der Infoseite eines ihrer Kurse, öffnen Sie die Infoseite der Durchführung: im Katalog, unter `Kurse > Bildungsprodukte` oder, wenn Sie ein Bookmark gesetzt haben, im Bereich mit ihrem Titel unter `Kurse`, jeweils über "Mehr erfahren". Die [Buchungsaufträge](../../personal_menu/Bookings.de.md) zeigen die Schaltfläche nicht.

### Im Dialog stornieren {: #cancel_booking_dialog}

Ein Klick auf die Schaltfläche öffnet einen Dialog mit demselben Titel. Ob eine Stornogebühr anfällt, legt das Angebot fest, über das Sie gebucht haben. Fällt eine an, heissen Schaltfläche und Dialog "Buchung kostenpflichtig stornieren", sonst "Buchung stornieren". Oben im Dialog warnt ein Text: Mit der Stornierung verlieren Sie Ihre Mitgliedschaft und den Zugriff auf das Bildungsprodukt. Fällt eine Stornogebühr an, nennt der Text auch ihren Betrag. Darunter zeigt das Feld "Bildungsprodukt" den Titel der Durchführung. Eintragen müssen Sie dort nichts. Kreuzen Sie unter "Bestätigung" das Kontrollkästchen an, das ebenfalls "Buchung stornieren" heisst. Mit Gebühr lautet es "Für … stornieren", und an der Stelle der Punkte steht der Betrag. Klicken Sie dann auf "Stornieren", mit und ohne Gebühr. Ohne Häkchen im Kontrollkästchen meldet der Dialog "Bestätigen Sie bitte.", und die Buchung bleibt bestehen. Mit "Abbrechen" behalten Sie die Buchung ebenfalls. [:octicons-tag-16:{ title="ab Release 21.1.2 (OO-9955)" }](https://track.frentix.com/issue/OO-9955){:target="_blank"}

Die Stornierung gilt sofort. Danach erhalten Sie eine E-Mail, deren Betreff Typ und Titel der Durchführung nennt und mit "Bestätigung Ihrer Stornierung" endet. Fällt eine Gebühr an, nennt die E-Mail sie in der Zeile "Stornogebühr".

### Wenn die Schaltfläche fehlt {: #cancel_booking_missing}

Die Schaltfläche erscheint nur, wenn das Angebot die Stornierung erlaubt und Ihre Buchung die Bedingungen unten erfüllt. Ohne Schaltfläche fehlt der Kasten "Mein Bildungsprodukt" ganz. Die Einstellungen des Angebots sehen Sie als Teilnehmer:in nicht. Fehlt die Schaltfläche, hat das einen dieser Gründe:

- **Das Angebot erlaubt keine Stornierung:** Das Angebot, über das Sie gebucht haben, lässt Teilnehmende nicht selbst stornieren. Bei Zahlung mit "PayPal Checkout" ist das immer so.
- **Der Beginn ist erreicht:** Bei "Rechnung" und bei Angeboten, die nur bis zum Beginndatum stornierbar sind, stornieren Sie bis zum Tag vor dem Beginn der Durchführung. Ab dem Beginndatum fehlt die Schaltfläche. Hat die Durchführung kein Beginndatum, fehlt sie bei diesen Angeboten ganz. Erlaubt das Angebot das Stornieren jederzeit, stornieren Sie auch nach dem Beginn.
- **Sie wurden ohne Buchungsauftrag eingetragen:** Die Schaltfläche braucht einen Buchungsauftrag im Status "Erledigt", "Offen" oder "Bezahlt", siehe [Angebotsarten: Status der Buchungsaufträge](../Offer_Types.de.md#order_status). Ihn haben Sie, wenn Sie im Katalog gebucht haben oder wenn die Verwaltung der Durchführung Sie mit einem Angebot eingetragen hat. Ob ein Buchungsauftrag besteht, sehen Sie unter [Buchungsaufträge](../../personal_menu/Bookings.de.md).
- **Sie haben eine andere Rolle:** Die Schaltfläche sehen nur Teilnehmer:innen der Durchführung und Personen, deren Mitgliedschaft nach der Buchung noch auf Bestätigung wartet.

In diesen Fällen wenden Sie sich an Ihre Betreuer:innen oder an die Person, die Sie eingetragen hat. Wer die Mitglieder der Durchführung verwaltet, storniert Ihre Buchung unabhängig von der Einstellung des Angebots, siehe [Angebotskonzepte: Stornieren durch die Verwaltung](../../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_cancellation_management). Besteht kein Buchungsauftrag, trägt diese Person Sie aus der Durchführung aus.

Welche Einstellungen das Angebot dafür hat und bis wann welche Angebotsart stornierbar ist, beschreibt [Angebotskonzepte: Stornierung](../../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md#offer_cancellation).

### Einzelkurs stornieren {: #cancel_booking_single_course}

Eine Durchführung vom Typ Einzelkurs besteht aus genau einem Kurs. Sie stornieren sie wie oben beschrieben, mit diesen Unterschieden:

- **Kasten:** Er heisst "Mein Kurs" statt "Mein Bildungsprodukt".
- **Infoseite:** Ist das Angebot abgelaufen, finden Sie den Kurs unter `Kurse > Aktiv`. Im geöffneten Kurs führt auch der Link "Infoseite" der Toolbar auf die Infoseite. Ein Bookmark legt unter `Kurse` keinen eigenen Bereich an.
- **Dialog:** Der Warntext spricht vom Kurs statt vom Bildungsprodukt, und das Feld darunter heisst "Kurs".
- **Fehlende Schaltfläche:** Der Kasten "Mein Kurs" bleibt, nur ohne Schaltfläche.

![Bei einer Durchführung vom Typ Einzelkurs finden Sie die Schaltfläche "Buchung stornieren" im Kasten "Mein Kurs" unter "Los geht's"](../assets/general_functions_infopage_single_course_v1_de.png){ class="shadow lightbox" title="Infoseite einer Durchführung vom Typ Einzelkurs als Teilnehmer:in · 2026.12.09" }

Steht im Kasten "Mein Kurs" die Schaltfläche "Kurs verlassen" statt "Buchung stornieren", sind Sie direkt Mitglied des Kurses, nicht über die Durchführung. Dann gilt [Kurs verlassen](My_Course.de.md#leave_course).


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Allgemeine Funktionen: Infoseite >](index.de.md)<br>
[Infoseite: Als PDF herunterladen >](Download_PDF.de.md)<br>
[Durchführungen: Einstellungen >](../../area_modules/Course_Planner_Implementations/Settings/index.de.md)<br>
[Infoseite: Mein Kurs >](My_Course.de.md)<br>
[Modul Lernressource >](../../../manual_admin/administration/Modules_Learning_Resource.de.md)<br>
[Persönliche Werkzeuge: Buchungsaufträge >](../../personal_menu/Bookings.de.md)<br>
[Angebotsarten >](../Offer_Types.de.md)<br>
[Stornierung >](../../basic_concepts/Offer_Concepts/Offer_Cancellation.de.md)

**Weiterführend**<br>
[Course Planner: Durchführungen >](../../area_modules/Course_Planner_Implementations/index.de.md)<br>
[Infoseite: Los geht's >](Get_Started.de.md)

[Zum Seitenanfang ^](#my_educational_product)
