# Coaching - Ausstehende Mitgliedschaften {: #pending_memberships}

Oft entscheiden Linienvorgesetzte, Ausbildungsverantwortliche oder Mentor:innen, ob eine Person an einer Bildungsmassnahme teilnimmt. Bucht die Person eine Durchführung über ein Angebot, das eine Bestätigung verlangt, wartet ihre Mitgliedschaft auf diesen Entscheid. Unter "Ausstehende Mitgliedschaften" sehen Sie alle wartenden Mitgliedschaften der Personen, für die Sie zuständig sind, in einer Liste. Sie akzeptieren oder lehnen jede direkt dort ab, ohne die Personen einzeln zu öffnen.<br>
`Coaching > Ausstehende Mitgliedschaften`

Der Button "Ausstehende Mitgliedschaften" steht auf der Einstiegsseite des Coachings in der Gruppe "Steuerung", zwischen "Bewertungsaufträge" und "Reports". Wann er erscheint, beschreibt der Abschnitt [Voraussetzungen](#pending_memberships_conditions); die Bedingungen aller Buttons zeigt [Wer sieht welchen Button?](Coaching/Who_Sees_What.de.md#visibility).

[Zum Seitenanfang ^](#pending_memberships)

---

## Voraussetzungen {: #pending_memberships_conditions}

Den Button "Ausstehende Mitgliedschaften" sehen Sie als Linienvorgesetzte:r, als Ausbildungsverantwortliche:r oder mit einer Rolle aus einer Personenbeziehung, etwa als Mentor:in. Dafür müssen zwei Bedingungen erfüllt sein:

1. In der System-Administration sind das Modul Course Planner und die Angebotsart "Rechnung" eingeschaltet.
2. Ihre Rolle trägt das Recht "Ausstehende Kursbuchungen". Dieses Recht schaltet den Button "Ausstehende Mitgliedschaften" frei.

Fehlt Ihnen der Button, wenden Sie sich an Ihre Systemadministration. Die folgenden Pfade sind für Systemadministrator:innen bestimmt.

Für Linienvorgesetzte und Ausbildungsverantwortliche setzen Systemadministrator:innen das Recht an der Organisation. Es ist unter "Buchungen anzeigen" eingerückt und lässt sich erst setzen, wenn "Buchungen anzeigen" gesetzt ist:<br>
`Administration > Module > Organisationen > Segment "Organisationsstruktur" > "Organisationseinheit (oberste Ebene)" > Segment "Linienvorgesetzte" bzw. "Ausbildungsverantwortliche" > Option "Ausstehende Kursbuchungen"`<br>
Was jedes Recht bewirkt, beschreibt [Modul Organisationen: Die Rechte im Einzelnen](../../manual_admin/administration/Modules_Organisations.de.md#rights_linemanager).

Für eine Rolle aus einer Personenbeziehung setzen Systemadministrator:innen das Recht an der Rolle selbst:<br>
`Administration > Module > Rolle Person zu Person`<br>
Mehr dazu: [Modul Rolle Person zu Person](../../manual_admin/administration/Modules_Role_User_To_User.de.md).

[Zum Seitenanfang ^](#pending_memberships)

---

## Ausstehende Mitgliedschaften genehmigen [:octicons-tag-16:{ title="ab Release 20.1.5 (OO-8892)" }](https://track.frentix.com/issue/OO-8892){:target="_blank"} {: #linemanager_educationmanager_confirm_membership}

Über eine ausstehende Mitgliedschaft entscheiden Sie auf zwei Wegen: für alle Ihre Personen in einer Liste über den Button "Ausstehende Mitgliedschaften", oder für eine einzelne Person in ihrer Detailansicht.

!!! info "Wie kommt es zu ausstehenden Mitgliedschaften?"

    Im Coaching erscheinen ausstehende Mitgliedschaften in Durchführungen, die über ein Angebot gebucht wurden, bei dem unter "Mitgliedschaft" die Option "Mit Bestätigung" gewählt ist. Gebucht hat entweder die Person selbst im Katalog, Sie mit "Buchen im Namen von" oder jemand im Course Planner, der beim Hinzufügen der Person im Schritt "Buchungsauftrag" ein solches Angebot gewählt hat.

    Fügt jemand die Person im Course Planner mit "Ohne Buchungsauftrag" hinzu und wählt im Schritt "Mitgliedschaft" die Option "Mit Bestätigung", ist die Mitgliedschaft zwar ausstehend. Im Coaching erscheint sie aber weder im Hinweis noch in der Liste, weil kein Buchungsauftrag dazu besteht.

    Mehr dazu: [Bestätigung der Mitgliedschaft im Course Planner >](Course_Planner_Implementations/Members.de.md#confirm_membership)

### Alle Personen: über den Button "Ausstehende Mitgliedschaften" [:octicons-tag-16:{ title="ab Release 20.2 (OO-8894)" }](https://track.frentix.com/issue/OO-8894){:target="_blank"} {: #pending_memberships_list}

Wer über mehrere Personen entscheidet, arbeitet die offenen Mitgliedschaften am schnellsten in einer Liste ab. Klicken Sie auf der Einstiegsseite des Coachings auf den Button "Ausstehende Mitgliedschaften". OpenOlat zeigt je ausstehende Mitgliedschaft eine Zeile mit "Vorname" und "Nachname" der Person, dem "Titel" und dem "Kennzeichen" der Durchführung, "Beginn", "Ende", "Typ" und "Bestätigung bis". Personen, die administrative Benutzerattribute sehen dürfen, sehen zusätzlich die Spalte "Anmeldename". Die Liste ist nach "Bestätigung bis" sortiert, die früheste Frist steht oben.

Welche Personen die Liste zeigt, hängt von Ihrer Rolle ab:

* **Linienvorgesetzte und Ausbildungsverantwortliche** sehen die Personen der Organisationen, in denen sie diese Rolle mit dem Recht "Ausstehende Kursbuchungen" haben.
* **Rollen aus einer Personenbeziehung** sehen die Personen, die ihnen über diese Beziehung zugeordnet sind, wenn die Rolle das Recht trägt.

Das Suchfeld über der Liste findet Einträge nach Titel, Kennzeichen und Name der Person, auch mit einem Teil des Worts. Der Stern `*` steht als Platzhalter für beliebige Zeichen.

[Zum Seitenanfang ^](#pending_memberships)

### Eine Person: über ihre Detailansicht {: #pending_memberships_person}

Betrachten Sie gerade eine einzelne Person, entscheiden Sie direkt bei ihr. Wählen Sie dazu im Coaching die betreffende Person. Hat sie eine ausstehende Mitgliedschaft, zeigt ihre Detailansicht oben einen Hinweis mit der Zahl der ausstehenden Mitgliedschaften und dem Link "Zur Bestätigung gehen". Er öffnet im Tab "Buchungen" die Liste "Ausstehende Mitgliedschaften". Dieselbe Liste erreichen Sie über den Tab "Buchungen" und den Umschalter "Ausstehende Mitgliedschaften", siehe [Detailansicht einer Person: Buchungen](Coaching_People/Person_Detail_View.de.md#tab_bookings).

![Weg zur Entscheidung über eine ausstehende Mitgliedschaft: Link Zur Bestätigung gehen, Tab Buchungen mit Ausstehende Mitgliedschaften und die Buttons Akzeptieren und Ablehnen, alle markiert](assets/coaching_people_line_manager4_v2_de.png){ class="shadow lightbox" title="Tab Buchungen einer Person im Coaching · 2026.10.26" }

[Zum Seitenanfang ^](#pending_memberships)

### Akzeptieren oder ablehnen {: #pending_memberships_decide}

In beiden Listen entscheiden Sie je Zeile auf drei Arten:

* **Symbole in der Zeile**: Die Spalten "Akzeptieren" und "Ablehnen" tragen je ein Daumensymbol. Über die Tabelleneinstellungen blenden Sie diese Spalten aus.
* **Menü "Weitere Aktionen"**: Das Symbol mit den drei Punkten am Zeilenende bietet "Akzeptieren" und "Ablehnen".
* **Details der Mitgliedschaft**: Ein Klick auf das Plus-Symbol am Anfang der Zeile oder auf den Titel klappt die Details auf. Rechts oben in den Details stehen die Buttons "Akzeptieren" und "Ablehnen".

Danach öffnet OpenOlat einen Dialog, der Ihren Entscheid zusammenfasst. Über die Symbole und das Menü heisst er "Mitgliedschaft akzeptieren" bzw. "Mitgliedschaft ablehnen". Im Feld "Administrativer Kommentar" halten Sie bei Bedarf einen Kommentar zum Entscheid fest. Mit einem der folgenden Buttons bestätigen Sie den Entscheid, ob Akzeptieren oder Ablehnen:

* "Übernehmen" speichert den Entscheid und benachrichtigt die Person per E-Mail.
* "Übernehmen ohne Benachrichtigung" ist ein eigener Button und speichert den Entscheid ohne E-Mail.
* "Übernehmen mit individueller Benachrichtigung" steht im Menü neben "Übernehmen". Damit passen Sie den Text der E-Mail vor dem Versand an.

Nach dem Entscheid verschwindet die Zeile aus der Liste, und OpenOlat bestätigt ihn mit der Meldung "Die ausstehende Mitgliedschaft wurde angenommen." bzw. "Die ausstehende Mitgliedschaft wurde abgelehnt."

[Zum Seitenanfang ^](#pending_memberships)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Coaching - Wer sieht was? >](Coaching/Who_Sees_What.de.md)<br>
[Modul Organisationen >](../../manual_admin/administration/Modules_Organisations.de.md)<br>
[Modul Rolle Person zu Person >](../../manual_admin/administration/Modules_Role_User_To_User.de.md)<br>
[Course Planner: Durchführungen >](Course_Planner_Implementations/index.de.md)<br>
[Coaching - Personen: Detailansicht einer Person >](Coaching_People/Person_Detail_View.de.md)

**Weiterführend**<br>
[Coaching: Übersicht >](Coaching/index.de.md)<br>
[Coaching: Linienvorgesetzte und Ausbildungsverantwortliche >](Coaching_People/Line_Managers.de.md)<br>
[Coaching: Auftragsverwaltung >](Coaching_Order_Management.de.md)<br>
[Katalog 2.0 - Angebote >](catalog2.0_angebote.de.md)<br>
[Rollen >](../basic_concepts/Roles/index.de.md)

[Zum Seitenanfang ^](#pending_memberships)
