# Coaching - Kurse {: #courses}


![Neben dem Fokus Kurse listet der Fokus Weitere Ressourcen Ihre eigenen Lernressourcen, hier ein Wiki, ein Formular und einen Test, mit Filter-Tabs, Filtern und Status](assets/coaching_courses2_v5_de.png){ class="shadow lightbox" title="Kurse im Coaching, Fokus Weitere Ressourcen · 2026.12.09" }


### WELCHE Kurse und Lernressourcen zeigt die Kursliste? {: #courses_which}

Die Kursliste öffnen Sie auf der [Einstiegsseite des Coachings](Coaching/index.de.md) mit dem Button "Kurse". Sie zeigt die Kurse und Lernressourcen, für die Sie zuständig sind, aufgeteilt in zwei Fokus-Einträge:

* **Kurse** [:octicons-tag-16:{ title="ab Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946){:target="_blank"}: Kurse mit dem [Verwendungszweck](../learningresources/General_Functions_Concept.de.md#usage) "Eigenständig" oder "Verwendung im Course Planner", die Sie besitzen oder in denen Sie Klassenlehrer:in oder Betreuer:in sind. Dazu kommen Lernressourcen mit dem Verwendungszweck "Eigenständig", die keine Kurse sind, zum Beispiel ein Test, wenn Sie sie besitzen oder in ihnen Betreuer:in sind.
* **Weitere Ressourcen** [:octicons-tag-16:{ title="ab Release 20.1.5 (OO-8870)" }](https://track.frentix.com/issue/OO-8870){:target="_blank"}: Lernressourcen mit dem Verwendungszweck "Einbindung" oder "Template", die Sie besitzen, zum Beispiel ein Test, ein Wiki oder eine Kursvorlage.

Den Button "Kurse" sehen Sie als Besitzer:in, Betreuer:in oder Klassenlehrer:in. Als Besitzer:in genügt auch eine andere Lernressource als ein Kurs, etwa ein Test oder ein Wiki. Die genauen Bedingungen aller Buttons zeigt der Abschnitt [Wer sieht welchen Button?](Coaching/Who_Sees_What.de.md#visibility).

Die Fokus-Auswahl über der Liste erscheint nur, wenn Ihnen zusätzlich der Fokus "Weitere Ressourcen" angeboten wird; wann das der Fall ist, steht im Tipp darunter. Sonst zeigt die Kursliste direkt den Fokus "Kurse". Im Bild am Seitenanfang stehen beide Fokus-Einträge zur Verfügung, gewählt ist "Weitere Ressourcen".

!!! tip "Hier finden Sie Ihre eingebundenen Ressourcen und Ihre Vorlagen"

    Der Fokus "Weitere Ressourcen" richtet sich an Personen ohne Autor:innenrechte. Sie sehen ihn, wenn Sie mindestens eine Lernressource mit dem Verwendungszweck "Einbindung" oder "Template" im Status "Vorbereitung" bis "Beendet" besitzen und weder die Rolle Autor:in noch Lernressourcenverwalter:in noch Administrator:in besitzen. Mit einer dieser Rollen verwalten Sie dieselben Ressourcen im [Autorenbereich](Authoring/index.de.md); der Fokus wird Ihnen dann nicht angeboten. Für alle anderen Besitzer:innen ist er der einzige Weg zu einer Lernressource, die in einem fremden Kurs eingebunden ist.

Bis Release 21.1 standen an Stelle des Fokus "Kurse" die beiden Fokus-Einträge "Als Betreuer:in" und "Als Besitzer:in". Nach der Rolle unterscheiden Sie heute mit dem Filter "Rollen", siehe [Vordefinierte Filter-Tabs und Filter](#courses_filters).

![Bis 21.1 drei Fokus-Einträge, ab 21.2 der Fokus Kurse mit den Quellen Besitzer:in, Klassenlehrer:in und Betreuer:in, je mit Start-Status und Zählregel, dazu Weitere Ressourcen unverändert](assets/coaching_courses_scope_v1_de.svg){ class="shadow lightbox" title="Fokus-Einträge der Kursliste im Coaching bis 21.1 und ab 21.2 · 2026.12.09" }

Im Fokus "Kurse" führt OpenOlat die Kurse aus drei Rollen in einer Liste zusammen:

* **Besitzer:in**: Kurse, die Sie besitzen, in allen Status von "Vorbereitung" bis "Beendet".
* **Klassenlehrer:in** [:octicons-tag-16:{ title="ab Release 21.2 (OO-9111)" }](https://track.frentix.com/issue/OO-9111){:target="_blank"}: Kurse von [Durchführungen](Course_Planner_Implementations/index.de.md) des Course Planners, in denen Sie Klassenlehrer:in sind, in den Status "Freigabe Betreuer:innen", "Veröffentlicht" und "Beendet". Diese Rolle gibt es nur, wenn der Course Planner eingeschaltet ist.
* **Betreuer:in**: Kurse, in denen Sie Betreuer:in sind, in den Status "Freigabe Betreuer:innen", "Veröffentlicht" und "Beendet".

Jeder Kurs steht nur einmal in der Liste. Haben Sie in einem Kurs mehrere dieser Rollen, gilt die erste in der Reihenfolge Besitzer:in, Klassenlehrer:in, Betreuer:in. Diese Rolle bestimmt auch, wen die Zahlen der Zeile zählen. In Kursen, die Sie besitzen, zählen die Spalten alle Teilnehmenden des Kurses. In Kursen, in denen Sie Klassenlehrer:in oder Betreuer:in sind, zählen sie nur die Teilnehmenden, die Sie in dieser Rolle betreuen: Betreuen Sie zum Beispiel nur eine Gruppe des Kurses, zählen nur deren Teilnehmende. Die Spalte "Teilnehmer:innen" kann deshalb weniger Personen nennen, als im Kurs eingeschrieben sind.

[Zum Seitenanfang ^](#courses)

---

### Vordefinierte Filter-Tabs und Filter [:octicons-tag-16:{ title="ab Release 20.0.4 (OO-8677)" }](https://track.frentix.com/issue/OO-8677) {: #courses_filters}

Oberhalb der Liste stehen vordefinierte Filter-Tabs zur Verfügung. Sie schränken ein, welche Kurse angezeigt werden. Im Fokus "Kurse" stehen sechs Tabs bereit:

* **Favoriten**: nur die von Ihnen als Favorit markierten Kurse.
* **Alle**: alle Kurse unabhängig vom Status.
* **Relevant** [:octicons-tag-16:{ title="ab Release 20.2.2 (OO-9167)" }](https://track.frentix.com/issue/OO-9167) (Standard beim Öffnen): Kurse im Status "Veröffentlicht" und "Freigabe Betreuer:innen", also die aktuell aktiven Kurse, bei denen Handlungsbedarf bestehen kann. Besitzen Sie Kurse, zeigt der Tab zusätzlich die Status "Vorbereitung" und "Review" [:octicons-tag-16:{ title="ab Release 21.2 (OO-10075)" }](https://track.frentix.com/issue/OO-10075){:target="_blank"}.
* **Veröffentlicht**: nur Kurse im Status "Veröffentlicht".
* **Freigabe Betreuer:innen**: nur Kurse im Status "Freigabe Betreuer:innen".
* **Beendet**: nur Kurse im Status "Beendet".

Im Fokus "Kurse" bietet der Filter "Status" die Status "Vorbereitung" und "Review" an, sobald Sie Kurse besitzen. Haben Sie mehr als eine der drei Rollen, erscheint zusätzlich der Filter "Rollen" mit den Werten "Als Kursbesitzer:in", "Als Klassenlehrer:in" und "Als Betreuer:in". Damit grenzen Sie die Liste auf die Kurse einer Rolle ein, zum Beispiel auf die Kurse, die Sie nur betreuen. Ein Kurs zählt dabei zu der Rolle, mit der er in der Liste steht [:octicons-tag-16:{ title="ab Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946){:target="_blank"}.

Im Fokus "Weitere Ressourcen" stehen dieselben sechs Tabs zur Verfügung [:octicons-tag-16:{ title="ab Release 21.2 (OO-10075)" }](https://track.frentix.com/issue/OO-10075){:target="_blank"}. Weil Sie diese Ressourcen besitzen, umfasst "Relevant" hier die Status "Vorbereitung", "Review", "Freigabe Betreuer:innen" und "Veröffentlicht". Standard beim Öffnen ist hier "Alle". Für eingebundene Ressourcen und Vorlagen lädt OpenOlat keine Kursstatistiken. Deshalb fehlen hier die Filter zu Besuchen, Bewertungen, Teilnehmendenzahl und Zertifikaten. Verfügbar sind hier die Filter "Favoriten", "Durchführungszeitraum", "Status", "Durchführungsformat" und "Typ". Gehören Ihre Ressourcen zu Bildungsprodukten, kommt der Filter "Produkte" dazu. Ein Durchführungsformat tragen nur Kurse, Kursvorlagen eingeschlossen. Tests, Wikis und andere Lernressourcen fallen bei aktivem Filter "Durchführungsformat" aus der Liste.

Betreuen Sie viele Kurse, finden Sie mit dem Filter "Durchführungsformat" die Kurse mit ähnlichem Betreuungsaufwand zusammen, etwa die Kurse im Selbststudium, deren Fortschritt laufend zu prüfen ist. Der Filter steht in beiden Fokus-Einträgen bereit und grenzt die Liste auf Kurse eines oder mehrerer Formate ein, zum Beispiel auf alle Präsenzveranstaltungen [:octicons-tag-16:{ title="ab Release 21.0.6 (OO-9879)" }](https://track.frentix.com/issue/OO-9879){:target="_blank"}.

Zur Wahl stehen alle Formate, die in der System-Administration unter `Administration > Module > Kurs > Segment "Durchführungsformate"` definiert sind, siehe [Modul Kurs](../../manual_admin/administration/Modules_Course.de.md#implementation_formats). Das Format eines Kurses wird im Kurs unter `Kurs > Administration > Einstellungen`, Tab "Metadaten" gewählt, siehe [Durchführungsformat](../learningresources/Course_Settings_Metadata.de.md#educational_type). Kurse ohne gewähltes Format erscheinen bei aktivem Filter nicht.

![Filter Durchführungsformat auf Blended Learning und Selbststudium gesetzt, die Spalte Durchführungsformat zeigt nur noch diese Formate](assets/coaching_courses_educational_type_filter_v2_de.png){ class="shadow lightbox" title="Kurse im Coaching, Filter Durchführungsformat · 2026.12.09" }

Weitere Informationen zum allgemeinen Umgang mit Filtern und Filter-Tabs finden Sie unter [Mit Tabellen arbeiten](../basic_concepts/Table_Concept.de.md). Ein Tab dieser Ansicht lässt sich auch als [persönliche Startseite](../personal_menu/Settings.de.md#landing_page) festlegen.

[Zum Seitenanfang ^](#courses)

---

### Kurse suchen {: #courses_search}

Mit dem Suchfeld oberhalb der Liste grenzen Sie die Kurse nach Titel, Kennzeichen oder externer ID ein. Die Suche unterscheidet nicht zwischen Gross- und Kleinschreibung. Ohne weitere Zeichen findet sie alle Kurse, die den Suchbegriff an beliebiger Stelle enthalten.

Kennen Sie die genaue Schreibweise nicht, setzen Sie den Stern `*` als Platzhalter ein. Er steht für beliebig viele beliebige Zeichen [:octicons-tag-16:{ title="ab Release 20.3.7 (OO-9630)" }](https://track.frentix.com/issue/OO-9630){:target="_blank"}:

* `Blog*` findet Kurse, deren Titel mit "Blog" beginnt.
* `*2026` findet Kurse, deren Titel auf "2026" endet.
* `ab*cd` findet Kurse, deren Titel mit "ab" beginnt und auf "cd" endet, unabhängig davon, was dazwischen steht.

Am Anfang oder am Ende des Begriffs wirkt der Stern im Bereich [Kurse](Courses.de.md) gleich. Steht er in der Mitte, findet die Suche dort beide Teile an beliebiger Stelle im Titel.

[Zum Seitenanfang ^](#courses)

---

### Kurse sortieren [:octicons-tag-16:{ title="ab Release 21.2 (OO-9943)" }](https://track.frentix.com/issue/OO-9943){:target="_blank"} {: #courses_sort}

Betreuen oder besitzen Sie viele Kurse, bringen Sie die Liste mit dem Sortier-Button in die Reihenfolge, die Sie gerade brauchen: nach Ihrer Nutzung, nach dem Beginn Ihrer Rolle im Kurs oder nach einer Spalte wie "Titel". Klicken Sie auf den rechten Teil des Sortier-Buttons rechts oben über der Liste und wählen Sie im Menü ein Kriterium. Über dem Trennstrich stehen "Meistgenutzte", "Neueste" und "Relevanz", darunter die sortierbaren Spalten.

![Sortier-Button mit aktivem Kriterium Meistgenutzte, im Menü über dem Trennstrich Meistgenutzte, Neueste und Relevanz](assets/coaching_courses_sort_v1_de.png){ class="shadow lightbox" title="Kurse im Coaching, Sortiermenü · 2026.12.23" }

* **Meistgenutzte:** ordnet danach, wie oft und wie kürzlich Sie einen Kurs geöffnet haben. Kurse, die Sie nie geöffnet haben, stehen immer am Ende der Liste, auch wenn Sie die Reihenfolge umkehren.
* **Neueste:** ordnet danach, seit wann Sie Ihre Rolle im Kurs haben. Haben Sie in einem Kurs mehrere Rollen, zählt die erste in der Reihenfolge Besitzer:in, Klassenlehrer:in, Betreuer:in.
* **Relevanz:** verbindet beides, Ihre Nutzung und wie neu Ihre Rolle im Kurs ist. Ab dem dritten Öffnen eines Kurses zählt allein Ihre Nutzung.

Solange Sie kein anderes Kriterium wählen, ist die Liste nach "Meistgenutzte" sortiert. OpenOlat merkt sich Ihre Wahl für Ihren nächsten Besuch der Liste.

Stehen die gesuchten Kurse am anderen Ende der Liste, kehren Sie die Reihenfolge um: Klicken Sie auf den linken Teil des Sortier-Buttons, der das aktive Kriterium nennt. Mehr zum Sortier-Button lesen Sie unter [Mit Tabellen arbeiten](../basic_concepts/Table_Concept.de.md#sorting).

Die Sortierung "Relevanz" bestimmt die Reihenfolge der Kurse. Der [Filter-Tab "Relevant"](#courses_filters) wählt dagegen aus, welche Kurse in der Liste erscheinen, und zwar nach ihrem Status, zum Beispiel "Veröffentlicht".

Bei "Meistgenutzte" und "Relevanz" zählt jedes Öffnen eines Kurses als Besuch, und ältere Besuche zählen mit der Zeit immer weniger. Wie sich diese Berechnung auf die Liste "Meine Kurse" auswirkt, beschreibt [Kurse finden: Kurse sortieren](Courses.de.md#sort).

[Zum Seitenanfang ^](#courses)

---

### WAS zeigt die Liste? [:octicons-tag-16:{ title="ab Release 20.1.1 (OO-8806)" }](https://track.frentix.com/issue/OO-8806) {: #courses_what}

!!! tip "Tipp"

    Mit Klick auf die kleinen Buttons rechts oben über der Liste können Sie jederzeit zwischen der Listenansicht und der Tabellenansicht wechseln.

![Tabellenansicht, gewählt über die beiden Ansichtsbuttons: je Kurs Zeitabschnitt, Beginn, Ende, Status, Teilnehmer:innen, Nicht besucht und Letzter Besuch](assets/coaching_courses3_v5_de.png){ class="shadow lightbox" title="Kurse im Coaching in der Tabellenansicht · 2026.12.09" }


Sie sehen auf einen Blick zum Beispiel

* welche Kurse Sie besitzen und in welchen Sie Klassenlehrer:in oder Betreuer:in sind,
* wie viele Teilnehmende Sie in diesen Kursen begleiten
* und wie weit die Bearbeitung dieser Kurse insgesamt fortgeschritten ist.

Von dieser Liste aus können Sie gezielt in einen Kurs und das dortige Bewertungswerkzeug wechseln.<br>
Ein Klick auf einen Kursnamen führt direkt zum Kurs. Dort können Sie weiter gezielt zu einzelnen Teilnehmenden navigieren und Leistungsübersichten oder das Absenzenmanagement anzeigen lassen.

Welche Spalten angezeigt werden, können Sie selbst festlegen, indem Sie rechts oben auf das Zahnrad-Icon klicken.

* **ID** (eindeutige Nummer)
* **Favorit**
* **Typ** (Symbol für den Typ der Lernressource, bei Kursen ein Würfel)
* **Technischer Typ** (z.B. "Lernpfad" oder "Herkömmlicher Kurs")
* **Titel**
* **Ext. ID** (externe ID, die einer anderen Systematik folgen kann als die von OpenOlat automatisch vergebene ID)
* **Kennzeichen**
* **Zeitabschnitt** (Zeitabschnitt, den der Kurs als Durchführungszeitraum nutzt, zum Beispiel ein Semester) [:octicons-tag-16:{ title="ab Release 21.2 (OO-10075)" }](https://track.frentix.com/issue/OO-10075){:target="_blank"}
* **Zeitabschnitt Beschr.** (Beschreibung dieses Zeitabschnitts) [:octicons-tag-16:{ title="ab Release 21.2 (OO-10075)" }](https://track.frentix.com/issue/OO-10075){:target="_blank"}
* **Beginn** (Beginn des Durchführungszeitraums dieses Kurses)
* **Ende** (Ende des Durchführungszeitraums dieses Kurses)
* **Durchführungsformat** (Format, das im Kurs unter `Kurs > Administration > Einstellungen`, Tab "Metadaten" gewählt ist, zum Beispiel "Präsenzveranstaltung"; standardmässig ausgeblendet)
* **Ref.** (Anzahl der Produkte, deren Durchführungen diesen Kurs verwenden, nur bei eingeschaltetem Course Planner. Ein Klick auf die Zahl öffnet ein Fenster mit diesen Produkten und einem Link zu jedem Produkt. Als Besitzer:in sehen Sie alle Produkte, in den übrigen Rollen nur die Produkte, in deren Durchführungen Sie diese Rolle haben.)
* **Status** (Status der Lernressource, zum Beispiel "Freigabe Betreuer:innen", "Veröffentlicht" oder "Beendet")
* **Teilnehmer:innen** (Anzahl der Teilnehmenden, gezählt nach Ihrer Rolle im Kurs, siehe [WELCHE Kurse und Lernressourcen zeigt die Kursliste?](#courses_which))
* **Besucht** (Anzahl der Teilnehmenden, die diesen Kurs schon einmal besucht haben)
* **Nicht besucht** (Anzahl der Teilnehmenden, die diesen Kurs noch nie besucht haben)
* **Letzter Besuch** (Zeitpunkt, zu dem zuletzt Teilnehmende den Kurs besucht haben)
* **ø Fortschritt** (Durchschnitt aus den Fortschrittswerten aller Teilnehmenden, die den Kurs schon einmal besucht haben)
* **Erfolgsstatus** (grafisch und in Zahlen: "Bestanden" | "Nicht bestanden" | "Keine Angabe")
* **Bestanden**
* **Nicht bestanden**
* **Keine Angabe**
* **ø Punkte** (durchschnittliche Punktzahl aller Teilnehmenden, die diesen Kurs bereits bearbeitet haben)
* **Zertifikate** (Anzahl der Zertifikate, die in diesem Kurs bereits ausgestellt wurden)
* **Bewertungswerkzeug** (anklickbares Symbol, das direkt zum Bewertungswerkzeug dieses Kurses führt)
* **Infoseite** (anklickbares Info-Symbol, ein Kreis mit "i". Ein Klick öffnet die Infoseite des Kurses dieser Zeile mit den Angaben, die im Kurs unter `Kurs > Administration > Einstellungen` eingegeben wurden.) [:octicons-tag-16:{ title="ab Release 21.1 (OO-9758)" }](https://track.frentix.com/issue/OO-9758){:target="_blank"}

Standardmässig ausgeblendet sind die Spalten ID, Technischer Typ, Ext. ID, Zeitabschnitt Beschr., Durchführungsformat, Besucht, Bestanden, Nicht bestanden und Keine Angabe. Die Spalten "Zeitabschnitt" und "Zeitabschnitt Beschr." gibt es nur, wenn das [Modul Zeitabschnitte](../../manual_admin/administration/Modules_Time_Period.de.md) eingeschaltet ist.

Den Erfolgsstatus zeigt die Liste nur für Kurse, die einen Erfolgsstatus haben. Liefert der oberste Kursbaustein, im Kurseditor der Eintrag mit dem Kurstitel, keinen Erfolgsstatus, bleiben die Spalten "Erfolgsstatus", "Bestanden" und "Nicht bestanden" leer. Die Spalte "Keine Angabe" zählt weiterhin [:octicons-tag-16:{ title="ab Release 21.2 (OO-10092)" }](https://track.frentix.com/issue/OO-10092){:target="_blank"}.

Am rechten Rand jeder Zeile öffnet das Drei-Punkte-Menü die Aktionen zu diesem Eintrag: "Bewertungswerkzeug", "Infoseite" und "In neuem Tab öffnen". Den Eintrag "Bewertungswerkzeug" enthält das Menü nur bei Kursen und Tests.

Im Fokus "Weitere Ressourcen" zeigt die Liste keine Teilnehmenden-, Fortschritts- und Zertifikatsspalten und kein Bewertungswerkzeug, weder als Spalte noch im Drei-Punkte-Menü. Verfügbar sind hier die Spalten ID, Favorit, Typ, Technischer Typ, Titel, Ext. ID, Kennzeichen, Zeitabschnitt, Zeitabschnitt Beschr., Beginn, Ende, Durchführungsformat, Ref., Status und Infoseite.

!!! tip "Genaue Zahlen zum Erfolgsstatus"

    Fahren Sie mit der Maus über den grafischen Balken in der Spalte "Erfolgsstatus". Ein Tooltip zeigt die genauen Zahlen mit Anteil in Prozent, zum Beispiel "Bestanden: 12 (60%) | Nicht bestanden: 3 (15%) | Keine Angabe: 5 (25%)" [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9229)" }](https://track.frentix.com/issue/OO-9229){:target="_blank"}.


[Zum Seitenanfang ^](#courses)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Coaching - Übersicht >](Coaching/index.de.md)<br>
[Funktionskonzept Kurse und Lernressourcen >](../learningresources/General_Functions_Concept.de.md)<br>
[Coaching - Wer sieht was? >](Coaching/Who_Sees_What.de.md)<br>
[Course Planner: Durchführungen >](Course_Planner_Implementations/index.de.md)<br>
[Autorenbereich - Übersicht >](Authoring/index.de.md)<br>
[Modul Kurs >](../../manual_admin/administration/Modules_Course.de.md)<br>
[Modul Zeitabschnitte >](../../manual_admin/administration/Modules_Time_Period.de.md)<br>
[Kurseinstellungen - Tab Metadaten >](../learningresources/Course_Settings_Metadata.de.md)<br>
[Mit Tabellen arbeiten >](../basic_concepts/Table_Concept.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](../personal_menu/Settings.de.md)<br>
[Kurse finden >](Courses.de.md)

**Weiterführend**<br>
[Bewertungswerkzeug - Übersicht >](../learningresources/Assessment_tool_overview/index.de.md)<br>
[Coaching: Personen >](Coaching_People/index.de.md)<br>
[Coaching: Bildungsprodukte >](../../manual_user/area_modules/Coaching_Educational_Products.de.md)<br>
[Coaching: Termine / Absenzen >](../../manual_user/area_modules/Coaching_Events_Absences.de.md)<br>
[Coaching: Bewertungsaufträge >](../area_modules/Coaching_Assessment_Orders.de.md)<br>
[Coaching: Reports >](../../manual_user/area_modules/Coaching_Reports/index.de.md)<br>
[Coaching: Gruppen >](../../manual_user/area_modules/Coaching_Groups.de.md)<br>
[Coaching: Auftragsverwaltung >](../../manual_user/area_modules/Coaching_Order_Management.de.md)<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../basic_concepts/Roles/index.de.md)

[Zum Seitenanfang ^](#courses)
