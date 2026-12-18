# Gruppenadministration {: #group_administration}

Wer eine Gruppe betreut, richtet sie in der Gruppenadministration ein: welche Werkzeuge die Mitglieder nutzen, wer Mitglied ist, mit welchen Kursen die Gruppe verbunden ist und wie neue Personen hineinkommen. Wenn Sie eine neue Gruppe erstellen, sind Sie automatisch Betreuer:in dieser Gruppe. Betreuer:innen sehen im Menü der Gruppe den Eintrag "Administration", Gruppenverwalter:innen und Administrator:innen sehen ihn in jeder Gruppe:<br>
`Gruppen > Meine Gruppen > "Gruppenname" > Administration`

Auch Kursbesitzer:innen und alle anderen, die in einem Kurs die [Mitgliederverwaltung](../../learningresources/Members_management.de.md#section_groups) öffnen dürfen, verwalten die Gruppen dieses Kurses. Sie öffnen eine Gruppe mit einem Klick auf ihren Namen, und das Menü der Gruppe zeigt ihnen den Eintrag "Administration", auch wenn sie nicht Mitglied der Gruppe sind:<br>
`Kurs > Administration > Mitgliederverwaltung > Gruppen`

![Menüeintrag Administration einer Gruppe geöffnet, daneben die Tabs der Gruppenadministration](../assets/group_administration_v1_de.png){ class="shadow lightbox" title="Administration einer Gruppe" }

In den Tabs der Gruppenadministration können Sie:

  * im Tab "Beschreibung" Name, Beschreibung und vorgesehene Anzahl Teilnehmende ändern,
  * im Tab "Werkzeuge" den Mitgliedern Werkzeuge zur Verfügung stellen, die dann im Menü der Gruppe erscheinen,
  * im Tab "Mitglieder" Mitglieder hinzufügen und festlegen, wer sie sieht,
  * im Tab "Kurse" die Gruppe mit Kursen verbinden,
  * im Tab "Freigabe" festlegen, wie sich Personen selbst eintragen, und die Gruppe per LTI freigeben,
  * im Tab "Gruppen-Lebenszyklus" die Gruppe inaktiv setzen, löschen oder reaktivieren,
  * im Tab "Optionen" als Administrator:in oder Gruppenverwalter:in den Betreuer:innen Einladungen und die LTI-Freigabe erlauben.

Welche Tabs Sie sehen, hängt von Ihrer Rolle und von der Gruppe ab. Die Bedingungen stehen beim jeweiligen Tab.

Wer den Eintrag "Administration" sieht, sieht darunter je nach Gruppe zwei weitere Einträge:

* **Buchungsaufträge**: Trägt sich eine Person über ein Angebot selbst in die Gruppe ein, führt OpenOlat das als Buchungsauftrag. Hier sehen Sie alle Buchungsaufträge der Gruppe, jeden mit seinem [Status](../../learningresources/Offer_Types.de.md#order_status). Der Eintrag erscheint, sobald die Gruppe im [Tab "Freigabe"](#booking) ein Angebot hat.
* **Einladungen**: Hier sehen Sie alle Personen ohne OpenOlat-Konto, die mit "Externe Mitglieder einladen" eine Einladung in die Gruppe erhalten haben, siehe [Tab "Mitglieder"](#member_list). Der Eintrag erscheint, sobald die Gruppe mindestens eine Einladung hat.

Mehrere Gruppen auf einmal bearbeiten oder löschen Sie in der Liste der Gruppen: [Gruppenverwaltung](../../area_modules/Group_Management.de.md)

## Tab Beschreibung

Im Tab "Beschreibung" ändern Sie die Angaben, die Sie beim Erstellen der Gruppe festgelegt haben:

* "Name der Gruppe" und "Beschreibung",
* "Vorgesehene Anzahl Teilnehmende",
* "Warteliste" und "Automatisches Nachrücken".

Zum Kopieren zeigt der Tab ausserdem den "Link zu dieser Gruppe" und den Link zur "Visitenkarte dieser Gruppe".

## Tab Werkzeuge {: #tools}

Im Tab "Werkzeuge" statten Sie die Gruppe mit Werkzeugen für die Zusammenarbeit aus. Ein Klick auf die Checkbox eines Werkzeugs schaltet es ein oder aus. OpenOlat übernimmt die Wahl sofort, und jedes eingeschaltete Werkzeug erscheint mit seinem Symbol im Menü der Gruppe links:<br>
`Gruppen > Meine Gruppen > "Gruppenname" > Administration > Tab "Werkzeuge"`

Folgende Werkzeuge stehen zur Wahl:

Werkzeug | | Beschreibung
---|---|---
:o_icon_o_icon_news: | Information an Mitglieder| Ist "Information an Mitglieder" eingeschaltet, legen Sie weiter unten im Tab fest, ob nur Betreuer:innen oder auch Teilnehmer:innen Mitteilungen erstellen. Eigene Mitteilungen kann jede Person bearbeiten. Als Betreuer:in bearbeiten und löschen Sie alle Mitteilungen.
:o_icon_o_co_icon:| E-Mail| Ist "E-Mail" eingeschaltet, schicken alle Mitglieder über den Eintrag "E-Mail" im Menü der Gruppe Nachrichten an ausgewählte Betreuer:innen, Teilnehmer:innen oder an alle.
:o_icon_o_calendar_icon: | Kalender| Mit einem Kalender tragen Sie gemeinsame Termine der Gruppe ein. Unter "Kalender Schreibberechtigung" legen Sie weiter unten im Tab fest, ob nur Betreuer:innen oder alle Mitglieder Einträge erstellen. Allgemeines zum Kalender beschreibt die Seite [Persönliche Werkzeuge: Kalender](../../personal_menu/Calendar.de.md).
:o_icon_o_bc_icon: | Ordner| Mit einem Ordner tauschen die Mitglieder Dateien aus. Ist der Ordner eingeschaltet, legen Sie weiter unten im Tab unter "Ordner Schreibberechtigung" fest, wer Dateien hochladen und erstellen darf. Je nach Konfiguration durch die Systemadministrator:innen bearbeiten die Mitglieder Office-Dokumente auch gemeinsam.
:o_icon_o_fo_icon:| Forum| Mit dem Forum tauschen sich alle Mitglieder zeitversetzt aus. Als Betreuer:in der Gruppe bearbeiten und löschen Sie Beiträge und verfassen neue.
:o_icon_o_icon_chat: | Chat| Mit dem Chat schreiben die Mitglieder einander in Echtzeit. Im Chatraum zeigt die Liste "Teilnehmende", wer den Chatraum gerade geöffnet hat.
:o_icon_o_wiki_icon: | Wiki| Mit einem Wiki erstellen die Mitglieder gemeinsam Inhalte. Wie die Arbeit mit einem Wiki geht, beschreibt die Seite [Wiki](../../learningresources/Wiki.de.md).
:o_icon_o_ep_icon: | Portfolio| Mit einem [Portfolio](../../area_modules/Portfolio_General_Information.de.md) 2.0 arbeiten die Mitglieder gemeinsam an einem Portfolio. Bewertete Portfolioaufgaben richten Sie im Kurs mit dem [Kursbaustein "Portfolioaufgabe"](../../learningresources/Course_Element_Portfolio_Task.de.md) ein.
:material-monitor: | OpenMeetings| Ist OpenMeetings eingeschaltet, steht der Gruppe ein virtueller Meetingraum zur Verfügung. Er funktioniert ähnlich wie der [Kursbaustein "OpenMeetings"](../../learningresources/Course_Element_OpenMeetings.de.md).
:material-monitor: | Adobe Connect| Mit Adobe Connect steht der Gruppe ein virtueller Meetingraum zur Verfügung. Er funktioniert ähnlich wie der [Kursbaustein "Adobe Connect"](../../learningresources/Course_Element_Adobe_Connect.de.md) [:octicons-tag-16:{ title="ab Release 14.0 (OO-3889)" }](https://track.frentix.com/issue/OO-3889).
:material-monitor: | BigBlueButton| Mit BigBlueButton stehen der Gruppe mehrere BigBlueButton-Räume zur Verfügung. Sie funktionieren ähnlich wie der [Kursbaustein "BigBlueButton"](../../learningresources/bigbluebutton/index.de.md). In der Gruppe stehen die Raumvorlagen zur Wahl, die für Gruppen freigegeben sind. Betreuer:innen der Gruppe und Personen mit der Rolle Autor:in, Lernressourcenverwalter:in oder Administrator:in sehen zusätzlich die Raumvorlagen, die die System-Administration für diese Rollen freigegeben hat.
:material-monitor: | Microsoft Teams| Mit Microsoft Teams stehen der Gruppe mehrere Räume zur Verfügung. Unter "Online-Termine verwalten" legen Sie weiter unten im Tab fest, ob alle Mitglieder oder nur die Betreuer:innen Online-Termine anlegen. Die Räume funktionieren ähnlich wie der [Kursbaustein "Microsoft Teams"](../../learningresources/Course_Element_Microsoft_Teams.de.md).
:material-monitor: | Zoom| Mit Zoom steht der Gruppe ein Zoom-Meeting zur Verfügung. Es funktioniert ähnlich wie der [Kursbaustein "Zoom"](../../learningresources/zoom/index.de.md) [:octicons-tag-16:{ title="ab Release 17.0.0 (OO-6189)" }](https://track.frentix.com/issue/OO-6189).

!!! info "Wichtig"

    Welche Werkzeuge zur Wahl stehen, legt die System-Administration fest. "Information an Mitglieder", "E-Mail", "Ordner" und "Forum" stehen immer zur Wahl. Kalender, Chat, Wiki, Portfolio, OpenMeetings, Adobe Connect, BigBlueButton, Microsoft Teams und Zoom erscheinen, wenn das zugehörige Modul eingeschaltet und, wo das Modul es verlangt, für Gruppen freigegeben ist. Fehlt Ihnen ein Werkzeug, wenden Sie sich an die Systemadministrator:innen Ihrer Organisation.

Jedes Werkzeug lässt sich einmal in eine Gruppe einbinden; BigBlueButton und Microsoft Teams bieten darin mehrere Räume. Brauchen Sie mehrere Ordner, Wikis oder Foren, verwenden Sie statt einer Gruppe einen Kurs.

Wie die Mitglieder die Werkzeuge nutzen, beschreibt die Seite [Gruppenwerkzeuge](../Using_Group_Tools.de.md).

## Tab Mitglieder {: #members}

Im Tab "Mitglieder" bestimmen Sie, wer zur Gruppe gehört und wer die Mitglieder sieht. Der Tab hat drei Bereiche: "Anzeige Mitglieder", "Mitglieder Konfiguration" und "Mitglieder".

### Anzeige Mitglieder {: #display_members}

Ist "Mitglieder sehen Betreuer:innen", "Mitglieder sehen Teilnehmer:innen" oder "Mitglieder sehen Warteliste" eingeschaltet, erscheint im Menü der Gruppe der Eintrag "Mitglieder". Die Mitglieder sehen dort die Listen, die Sie eingeschaltet haben.

Mit "Alle Benutzer:innen sehen Betreuer:innen" und "Alle Benutzer:innen sehen Teilnehmer:innen" zeigen Sie die Liste zusätzlich auf der Visitenkarte der Gruppe, die alle Benutzer:innen sehen.

Hat die Gruppe eine Warteliste (Tab "Beschreibung"), legen Sie mit "Mitglieder sehen Warteliste" und "Alle Benutzer:innen sehen Warteliste" fest, wer die Warteliste sieht.

Mit "Mitglieder dürfen Liste der Mitglieder herunterladen" erlauben Sie den Mitgliedern, die Liste als Excel-Datei herunterzuladen und zu drucken.

### Mitglieder Konfiguration {: #membership_configuration}

Ist "Teilnehmer:innen können Gruppe verlassen" eingeschaltet, tragen sich Teilnehmer:innen selbst aus der Gruppe aus: [Gruppe verlassen](../Leave_a_Group.de.md). Sonst bitten sie eine Betreuer:in der Gruppe, sie zu entfernen.

### Mitglieder {: #member_list}

Der Bereich "Mitglieder" listet alle Mitglieder der Gruppe. Sie filtern die Liste nach Rolle oder Warteliste, suchen gezielt nach Personen und entfernen Mitglieder. Mit dem Symbol "Herunterladen" erhalten Sie die Betreuer:innen und Teilnehmer:innen der Gruppe als Excel-Datei.

Mit "Mitglied hinzufügen" suchen Sie Personen, die ein Konto in OpenOlat haben, und fügen sie der Gruppe hinzu. Welche Wege dabei zur Wahl stehen, hängt von Ihrer Rolle in OpenOlat ab:

* **Massensuche**: Sie fügen mehrere Personen auf einmal über Anmeldename, E-Mail oder Institutionsnummer hinzu. In der Standardkonfiguration sehen Autor:innen die Massensuche, Benutzer:innen ohne weitere Rolle sehen sie nicht.
* **Externe Mitglieder einladen**: Über den Pfeil neben "Mitglied hinzufügen" laden Sie Personen ohne OpenOlat-Konto mit ihrer E-Mail-Adresse ein. Die Aktion steht zur Wahl, wenn die System-Administration Einladungen für Gruppen eingeschaltet hat. Administrator:innen und Gruppenverwalter:innen laden immer ein, Betreuer:innen mit der Rolle Autor:in je nach Konfiguration für alle Gruppen oder nur, wenn es im Tab "Optionen" für diese Gruppe eingeschaltet ist.

<details>
    <summary>Autor:innen Ansicht</summary>
	<img src="../assets/group_administration_external_members_v1_de.png" alt="Option Externe Mitglieder einladen im Tab Mitglieder der Gruppenadministration" />
</details><br>


Beim Hinzufügen legen Sie fest, ob eine Person Betreuer:in oder Teilnehmer:in der Gruppe wird:

  *  **Betreuer:innen** öffnen die Gruppenadministration, ändern alle hier beschriebenen Einstellungen und löschen die Gruppe auch. Ist die Gruppe mit einem Kurs verbunden, öffnen sie im Kurs zusätzlich das Bewertungswerkzeug und die Teststatistiken für ihre Gruppe. Weitere für Betreuer:innen freigegebene Aktionen führen sie ebenfalls aus, beschränkt auf ihre Gruppe.
  *  **Teilnehmer:innen** nutzen die Werkzeuge der Gruppe im Rahmen der Einstellungen, die die Betreuer:innen festgelegt haben.

Personen einzeln hinzufügen lohnt sich, wenn Sie gezielt bestimmte Personen in der Gruppe haben möchten. Sollen sich Personen selbst eintragen, richten Sie im Tab "Freigabe" ein Angebot ein: [Gruppenmitglied werden](../Group_Membership.de.md#by_yourself)


## Tab Kurse {: #courses}

Im Tab "Kurse" verbinden Sie die Gruppe mit Kursen. In Kursen dienen Gruppen zum Beispiel der kontrollierten Einschreibung, der Zusammenarbeit, der Vergabe von Referaten, der Anmeldung zu Exkursionen und der Vergabe von Rechten im Kurs.

Den Tab sehen Sie, wenn die Gruppe mit mindestens einem Kurs verbunden ist oder wenn Sie die Rolle Autor:in, Gruppenverwalter:in oder Administrator:in haben.

Mit "Kurs hinzufügen" öffnen Sie den Dialog "Kurs auswählen". Er zeigt zuerst die Ansicht "Meine Kurse" mit den Kursen, bei denen Sie Besitzer:in sind. Die Ansichten "Alle", "Für mich freigegeben" und "Suchen" zeigen weitere Kurse, siehe [Lernressource auswählen](../../learningresources/General_Configuration_of_Course_Elements.de.md#select_learning_resource). Setzen Sie bei einem oder mehreren Kursen das Häkchen und klicken Sie auf "Auswählen". Mit einem Klick auf das Symbol :octicons-info-16: sehen Sie Angaben zum Kurs, zum Beispiel Autor:in, Sprache oder Beschreibung. [:octicons-tag-16:{ title="ab Release 21.2.0 (OO-7574)" }](https://track.frentix.com/issue/OO-7574){:target="_blank"}

Eine Gruppe lässt sich mit beliebig vielen Kursen verbinden, und ein Kurs mit mehreren Gruppen. Die Verbindung entsteht auf zwei Wegen: von der Gruppe aus im Tab "Kurse" oder vom Kurs aus in der [Mitgliederverwaltung](../../learningresources/Members_management.de.md):<br>
`Kurs > Administration > Mitgliederverwaltung > Gruppen`


## Tab Freigabe {: #booking}

Im Tab "Freigabe" legen Sie fest, wie Personen ohne Ihr Zutun in die Gruppe kommen. Mit einem Angebot tragen sich Interessierte selbst als Teilnehmer:innen ein. Zusätzlich geben Sie die Gruppe hier für ein anderes Lernmanagementsystem frei (siehe unten).

Gruppen mit Angebot eignen sich vor allem, wenn:

* Sie Projekte oder kursunabhängige Schulungen anbieten,
* Sie Personen sammeln, die Sie später einem Kurs zuordnen,
* die Anzahl Teilnehmender begrenzt ist und die Gruppe die Organisation übernimmt, auch mit automatischem Nachrücken.

Mit "Angebot hinzufügen" legen Sie ein Angebot an und wählen die Angebotsart. Für Gruppen stehen diese Angebotsarten zur Wahl:

* :material-key-variant: **Zugangscode**: Nur wer den Code kennt, bucht die Gruppe. Sie legen den Code selbst fest und geben ihn weiter. Die Person gibt ihn vor dem ersten Öffnen der Gruppe ein. Ein Angebot mit Zugangscode begrenzen Sie bei Bedarf auf einen Zeitraum.
* :material-gift: **Frei verfügbar**: Alle Benutzer:innen buchen die Gruppe ohne Code und werden damit Teilnehmer:innen. Auch den freien Zugang begrenzen Sie bei Bedarf auf einen Zeitraum.
* :o_icon_o_ac_paypal_icon: **PayPal Checkout**: Die Buchung kostet einen Betrag, den die Person mit einem PayPal-Konto oder einer Kreditkarte (Visa/Mastercard) bezahlt. Die Angebotsart steht zur Wahl, wenn die System-Administration PayPal Checkout eingeschaltet hat und Sie die Rolle Autor:in, Lernressourcenverwalter:in oder Administrator:in haben. Warteliste und PayPal Checkout schliessen sich aus: PayPal Checkout steht zur Wahl, solange im Tab "Beschreibung" die Warteliste ausgeschaltet ist, und die Warteliste, solange kein Angebot mit Bezahlung besteht.

Sie können auch mehrere Angebote einrichten, die nebeneinander gelten. Ein Beispiel: in den ersten zwei Tagen "Frei verfügbar", danach nur mit Zugangscode oder gegen Bezahlung. Überschneiden sich zwei Angebote zeitlich, wählen Interessierte eines davon. Ein bestehendes Angebot ändern Sie jederzeit.

Sobald ein Angebot besteht, erscheint die Gruppe im Tab "[Veröffentlichte Gruppen](../Group_Membership.de.md)" unter `Gruppen > Veröffentlichte Gruppen`, wo andere sie finden und buchen. Buchen lässt sich eine Gruppe, solange sie den Status "Aktiv" hat, siehe Tab "Gruppen-Lebenszyklus" weiter unten [:octicons-tag-16:{ title="ab Release 20.0.0 (OO-7272)" }](https://track.frentix.com/issue/OO-7272). Bei einer Gruppe ohne Angebot fügen Betreuer:innen die Mitglieder im Tab "Mitglieder" hinzu.

Wer eine Gruppe gebucht hat, steht in der Liste der Teilnehmer:innen. Ab dann entscheidet allein diese Liste über den Zugang zur Gruppe, auch nach dem Ablauf des Angebots.

Entfernen Sie eine Person aus der Gruppe, bucht sie die Gruppe über ein noch gültiges Angebot erneut. Um eine erneute Buchung zu verhindern, ändern oder entfernen Sie das Angebot.

!!! tip "Tipp"

    Löschen Sie Angebote, die Sie nicht mehr brauchen, oder begrenzen Sie sie zeitlich.

### LTI 1.3 Zugangskonfiguration [:octicons-tag-16:{ title="ab Release 15.5 (OO-5206)" }](https://track.frentix.com/issue/OO-5206) {: #lti_access_configuration}

Unter den Angeboten zeigt der Tab den Bereich "LTI 1.3 Zugangskonfiguration". Damit holen Sie Personen aus einem anderen Lernmanagementsystem, zum Beispiel aus Moodle, direkt in die Gruppe: [LTI-Zugang zu einer Gruppe konfigurieren](../LTI_Share_groups.de.md)

Den Bereich sehen Administrator:innen und Gruppenverwalter:innen, wenn die LTI-Konfiguration der System-Administration ihre Rolle zulässt. Betreuer:innen mit der Rolle Autor:in sehen ihn, wenn die LTI-Freigabe für alle Gruppen gilt oder im Tab "Optionen" für diese Gruppe eingeschaltet ist.

## Tab Gruppen-Lebenszyklus [:octicons-tag-16:{ title="ab Release 16.1.0 (OO-5190)" }](https://track.frentix.com/issue/OO-5190)

Im Tab "Gruppen-Lebenszyklus" sehen Sie den Status der Gruppe, wann sie erstellt wurde, wann sie zuletzt genutzt wurde und wann die nächste Inaktivierung oder Löschung geplant ist. Hier setzen Sie eine aktive Gruppe inaktiv, löschen eine inaktive Gruppe oder reaktivieren sie. Mit "Von den automatischen Methoden ausschliessen" nehmen Sie die Gruppe vom automatischen Gruppen-Lebenszyklus aus, zum Beispiel eine Gruppe, die dauerhaft bestehen muss.

![Bestätigung vor dem Start der Inaktivierung, mit Hinweis auf die E-Mail an die verantwortlichen Personen und den Statuswechsel nach Ablauf der Frist](../assets/Gruppe_inaktivieren_173a.png){ class="shadow lightbox" title="Dialog Gruppe inaktivieren im Tab Gruppen-Lebenszyklus" }

Wie der automatische Gruppen-Lebenszyklus abläuft und wer ihn einrichtet, beschreibt das Administrationshandbuch: [Automatischer Gruppen-Lebenszyklus](../../../manual_admin/administration/Automatic_Group_Lifecycle.de.md)

## Tab Optionen [:octicons-tag-16:{ title="ab Release 17.0.0 (OO-6300)" }](https://track.frentix.com/issue/OO-6300) {: #options}

Im Tab "Optionen" erlauben Personen mit administrativer Rolle den Betreuer:innen dieser Gruppe zwei Dinge, die sonst Administrator:innen und Gruppenverwalter:innen vorbehalten sind:

* **Einladung externer Benutzer:innen für Gruppenbetreuer:innen mit Autor:innen-Rolle aktivieren**: Betreuer:innen mit der Rolle Autor:in laden im Tab "Mitglieder" externe Mitglieder ein.
* **"LTI 1.3"-Freigabe für Gruppenbetreuer:innen mit Autor:innen-Rolle aktivieren**: Betreuer:innen mit der Rolle Autor:in sehen im Tab "Freigabe" die "LTI 1.3 Zugangskonfiguration".

Den Tab gibt es nur, wenn die System-Administration für Einladungen oder für LTI 1.3 festgelegt hat, dass die Berechtigung pro Gruppe eingeschaltet werden muss. Administrator:innen und Gruppenverwalter:innen bearbeiten ihn, Principals sehen ihn nur zum Lesen.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Mitgliederverwaltung >](../../learningresources/Members_management.de.md)<br>
[Angebotsarten >](../../learningresources/Offer_Types.de.md)<br>
[Gruppenverwaltung >](../../area_modules/Group_Management.de.md)<br>
[Persönliche Werkzeuge: Kalender >](../../personal_menu/Calendar.de.md)<br>
[Wiki >](../../learningresources/Wiki.de.md)<br>
[Allgemeines zum Portfolio >](../../area_modules/Portfolio_General_Information.de.md)<br>
[Kursbaustein "Portfolioaufgabe" >](../../learningresources/Course_Element_Portfolio_Task.de.md)<br>
[Kursbaustein "OpenMeetings" >](../../learningresources/Course_Element_OpenMeetings.de.md)<br>
[Kursbaustein "Adobe Connect" >](../../learningresources/Course_Element_Adobe_Connect.de.md)<br>
[Kursbaustein "BigBlueButton" >](../../learningresources/bigbluebutton/index.de.md)<br>
[Kursbaustein "Microsoft Teams" >](../../learningresources/Course_Element_Microsoft_Teams.de.md)<br>
[Kursbaustein "Zoom" >](../../learningresources/zoom/index.de.md)<br>
[Gruppenwerkzeuge >](../Using_Group_Tools.de.md)<br>
[Gruppe verlassen >](../Leave_a_Group.de.md)<br>
[Gruppenmitglied werden >](../Group_Membership.de.md)<br>
[Kursbausteine im Kurseditor >](../../learningresources/General_Configuration_of_Course_Elements.de.md)<br>
[LTI-Zugang zu einer Gruppe konfigurieren >](../LTI_Share_groups.de.md)<br>
[Automatischer Gruppen-Lebenszyklus >](../../../manual_admin/administration/Automatic_Group_Lifecycle.de.md)

**Weiterführend**<br>
[Gruppen erstellen >](../Create_Groups.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../../basic_concepts/Roles/index.de.md)

[Zum Seitenanfang ^](#group_administration)

