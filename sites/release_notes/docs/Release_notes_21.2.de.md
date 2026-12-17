
# Release Notes OpenOlat 21.2

![Release Grafik 21.2](assets/212/press-release-21.2_transparent.png)

* * *

:material-calendar-month-outline: **Releasedatum: 09.12.2026 • Letztes Update: 16.12.2026**

* * *

Drei Schwerpunkte prägen OpenOlat 21.2. Im **Coaching Tool** ist die Übersicht gezielt verbessert: Kurse und betreute Personen sind nicht mehr nach Besitzer:in und Betreuer:in getrennt, die Einstiegsseite ist kompakter, und die wichtigsten Informationen sind mit weniger Klicks erreichbar. Mit dem **MCP-Server** verbinden sich KI-Assistenten wie Claude oder ChatGPT direkt mit OpenOlat, immer mit den Rechten der jeweiligen Person. Und bei der **Barrierefreiheit** lässt sich OpenOlat an vielen Stellen sicherer mit Tastatur und Screenreader bedienen.

Die **Themenbörse** unterstützt neu Themen mit mehreren einzelnen Terminen. Termine und Durchführungszeiträume erscheinen direkt im persönlichen Kalender. Ein **einheitliches Farbsystem** sorgt für gleiche, gut lesbare Farben in der ganzen Anwendung.

Im Course Planner zeigt die neue Ansicht **«Personen»** alle Personen der Durchführungen auf einen Blick, und **Reports** lassen sich mit frei wählbarem Zeitraum erstellen. Lernressourcen sind dank neuem **Auswahldialog**, zusätzlicher Filter und neuer **Sortierung** schneller gefunden. Beim **Safe Exam Browser** sehen Teilnehmende jetzt genau, warum eine Prüfung nicht startet.

Zahlreiche Optimierungen bei Usability, Wording und Konsistenz runden das Release ab, vom neuen Sortiermenü in Tabellen bis zu rund 440 vereinheitlichten Texten.

![Anzahl Features und Bugs in Release 21.2](assets/212/Features_Improvements_Labels_21.2_DE.png)

Seit Release 21.1 wurden rund 115 neue Funktionen und Verbesserungen zu OpenOlat hinzugefügt, die wichtigsten sind hier zusammengefasst. Zusätzlich wurden über 130 Bugs behoben. Die komplette Liste der Änderungen in 21.1.x steht [hier](Release_notes_21.1.de.md){:target="_blank"}.

* * *

## Coaching Tool

<!-- karte: Kurse und Teilnehmende auf einen Blick. -->

Das Coaching Tool ist in 21.2 übersichtlicher und schneller zu bedienen. Bisher verteilten sich Kurse und Personen auf getrennte Ansichten für Betreuer:innen und Besitzer:innen. Wer beide Rollen hatte, musste zwischen den Ansichten wechseln. Neu stehen alle Kurse in einer einzigen Liste, und der Filter **[«Rollen»](https://docs.openolat.org/de/manual_user/area_modules/Coaching_Courses/#courses_filters){:target="_blank"}** grenzt sie bei Bedarf ein. Unter **«Personen»** werden alle betreuten Teilnehmenden zusammengeführt. Auch Klassenlehrer:innen sehen jetzt ihre Kurse und deren Teilnehmende.

Die Einstiegsseite zeigt statt grosser Launcher ein **[kompaktes Menü](https://docs.openolat.org/de/manual_user/area_modules/Coaching/#tools){:target="_blank"}**, das sich dem verfügbaren Platz anpasst: erweitert mit einer kurzen Beschreibung pro Eintrag oder reduziert als Liste. Dieselbe Navigation gilt im Course Planner. Menüpunkte und Widgets erscheinen nur noch, wenn Rolle und eingeschaltete Module dazu passen. Ab :octicons-tag-24: Release 21.2.1 sehen [Absenzenverwalter:innen](https://docs.openolat.org/de/manual_user/area_modules/Coaching/Who_Sees_What/#availability){:target="_blank"} das Coaching Tool nur noch, wenn sie zusätzlich eine Rolle in Kursen haben.

![Einstiegsseite Coaching Tool mit erweiterter Navigation und Widgets](assets/212/coaching_tools_v4_de.png){ class="shadow lightbox" title="Einstiegsseite Coaching Tool mit erweiterter Navigation und Widgets" }

Die **[Widgets](https://docs.openolat.org/de/manual_user/area_modules/Coaching/Widgets/#widgets){:target="_blank"}** der Einstiegsseite sind kompakter: Kennzahlen erscheinen als Karten, das Termin-Widget blättert wochenweise, und das Kurs-Widget zeigt die zehn relevantesten Kurse statt fünf. Über die Visitenkarte einer betreuten Person öffnet die neue Aktion **«In Coaching öffnen»** deren Ansicht im Coaching Tool in einem neuen Tab.

* * *

## MCP-Server

<!-- karte: KI-Assistenten sicher mit OpenOlat verbinden. -->

Mit dem neuen **MCP-Server** verbinden sich KI-Assistenten wie Claude oder ChatGPT direkt mit OpenOlat. Bisher gab es dafür nur die allgemeine REST API. Über das Model Context Protocol (MCP) beantwortet ein KI-Assistent Fragen zu Kursen, Terminen und Abonnements, etwa «Was steht diese Woche an?». In Projekten legt er auf Wunsch auch To-dos und weitere Inhalte an oder ändert sie. Dabei sieht und tut er nur, was die Person selbst in OpenOlat darf.

Den Zugang richtet jede Person selbst mit einem persönlichen **MCP-Token** ein und kann ihn jederzeit widerrufen.

<!-- ![SCREENSHOT: Einstellungen, Tab MCP, Dialog «Neues MCP-Token»](assets/212/XXXX.png){ class="shadow lightbox" title="SCREENSHOT" } -->

Der MCP-Server ist standardmässig ausgeschaltet. Die Administration schaltet ihn ein und legt mit **MCP-Profilen** fest, welche Tools eine Rolle oder Person nutzen darf. Die Limite für Anfragen und das Audit-Log sorgen für Kontrolle.

* * *

## Barrierefreiheit

<!-- karte: Besser bedienbar mit Tastatur und Screenreader. -->

Wer OpenOlat mit der Tastatur oder einem Screenreader bedient, kommt in 21.2 an vielen Stellen sicherer ans Ziel. Bisher löste die Eingabetaste in Formularen immer «Speichern» aus, egal welche Schaltfläche gerade angewählt war. Neu löst sie genau diese Schaltfläche aus.

Auch sonst bleibt der **Fokus** dort, wo gearbeitet wird: in Aktionsmenüs, in Tabellen und in Dialogen. Tabellen haben ein neues **Sortiermenü**, das die aktuelle Sortierung zeigt und sich gut mit der Tastatur bedienen lässt. Zahlreiche Elemente wie Fortschrittsbalken, Zeitfelder, Schieberegler und der HTML-Editor sind jetzt für Screenreader verständlich beschriftet.

![Kursliste mit geöffnetem Sortiermenü «Tabelle sortieren» und sichtbarem Fokusrahmen](assets/212/Table_sorting_menu_and_focus_frame_DE.png){ class="shadow lightbox" title="Kursliste mit geöffnetem Sortiermenü «Tabelle sortieren» und sichtbarem Fokusrahmen" }

* * *

## Themenbörse: Einzeltermine und Kalender

<!-- karte: Themen mit Einzelterminen, direkt im Kalender. -->

In der **Themenbörse** wählen Teilnehmende Themen nach Priorität, und OpenOlat berechnet daraus die Einschreibung. Bisher hatte ein Thema nur einen Durchführungszeitraum. Neu kann ein Thema auch aus **Einzelterminen** bestehen, etwa wenn dafür mehrere fest geplante Termine vorgesehen sind. Jeder Termin kann Ort und Beschreibung enthalten. Dürfen sich Themen nicht überschneiden, vergleicht OpenOlat auch die einzelnen Termine und weist während der Themenwahl darauf hin, wenn gewählte Themen kollidieren. Berücksichtigt wird dann höchstens eines davon.

![Thema mit mehreren Einzelterminen](assets/212/Topic_broker_specific_dates_DE.png){ class="shadow lightbox" title="Thema mit mehreren Einzelterminen" }

Die Durchführungszeiträume und Termine erscheinen jetzt auch im **persönlichen Kalender**: während der Themenwahl als provisorische Reservation, nach der Einschreibung als bestätigte Termine der zugeteilten Themen.

![Persönlicher Kalender mit provisorischen und bestätigten Terminen](assets/212/Topic_broker_blocked_and_enrolled_events_DE.png){ class="shadow lightbox" title="Persönlicher Kalender mit provisorischen und bestätigten Terminen" }

* * *

## Einheitliches Farbsystem

<!-- karte: Einheitliche, gut lesbare Farben überall. -->

Bisher hatte jede Farbauswahl in OpenOlat ihre eigene Farbliste. Neu schöpfen alle aus einer gemeinsamen **Palette**, überall mit denselben Farbnamen und ergänzt um die Farben des Systemlayouts. Das gilt etwa für Kalender, Projekte, Seiteneditor und Badges. Bestehende Farben bleiben erhalten: Das Update ordnet sie dem passenden Farbton zu, der sich dabei leicht ändern kann.

![Einheitliche Farbauswahl am Beispiel Projekt-Termin](assets/212/Uniform_color_palette_calendar_event_DE.png){ class="shadow lightbox" title="Einheitliche Farbauswahl am Beispiel Projekt-Termin" }

Alle Farben sind auf gute **Lesbarkeit** geprüft. Schrift auf farbigem Hintergrund, Fokusrahmen und Ränder erreichen einen ausreichenden Kontrast.

Auch die **Statusfarben** folgen jetzt einheitlichen Regeln. Einige bekannte Status ändern dadurch ihre Farbe, zum Beispiel im Lernpfad «Gestartet» von Gelb zu Blau und «Korrigieren» von Grün zu Gelb.

* * *

## Course Planner

### Personen

<!-- karte: Alle Personen des Course Planner im Überblick. -->

Bisher liessen sich Mitglieder nur pro Durchführung anzeigen. Neu führt die Ansicht **[«Personen»](https://docs.openolat.org/de/manual_user/area_modules/Course_Planner_People/#people_list){:target="_blank"}** direkt auf der Einstiegsseite des Course Planner alle Personen zusammen, die in einer Produktdurchführung oder in einem ihrer Elemente eine Rolle haben, übergreifend für alle zugänglichen Durchführungen. Reiter filtern nach Rolle, dazu kommt eine Sammelaktion zur Kontaktaufnahme. Ein Klick auf eine Person zeigt ihre Produktdurchführungen und Buchungen, mit den passenden Rechten auch ihre Kreditpunkte.

![Ansicht «Personen» im Course Planner mit Filtern und Rollen](assets/212/course_planner_people_list_v1_de.png){ class="shadow lightbox" title="Ansicht «Personen» im Course Planner mit Filtern und Rollen" }

### Konfigurierbare Reports

<!-- karte: Reports mit frei wählbarem Zeitraum erstellen. -->

Reports im Course Planner und im Coaching Tool wurden um zusätzliche Informationen ergänzt und lassen sich jetzt flexibler erstellen. Bisher gab es für jeden Zeitraum eine eigene Vorlage. Neu gibt es jeden Report nur noch einmal, und beim Erstellen fragt OpenOlat nach dem gewünschten **Zeitraum**, zum Beispiel die letzten vier Wochen, ein Geschäftsjahr oder alle Daten. Wer regelmässig Buchungsaufträge auswertet, holt sich mit **«Nur Änderungen seit»** nur die Neuerungen seit einem Stichtag. Titel und Info des fertigen Reports zeigen, was gewählt wurde.

![Einstellungen für dynamischen Report im Coaching Tool](assets/212/Coaching_dynamic_report_DE.png){ class="shadow lightbox" title="Einstellungen für dynamischen Report im Coaching Tool" }

### Weitere Verbesserungen

* **[Farbe für Produkte](https://docs.openolat.org/de/manual_user/area_modules/Course_Planner_Products/#create_product_color){:target="_blank"}:** Produkte lassen sich mit einer eigenen Farbe kennzeichnen, die auch bei den zugehörigen Durchführungen und Elementen erscheint. Bisher galt überall die Primärfarbe.
* **Belegungsstatus:** Katalog und Course Planner zeigen auf einen Blick, ob noch Plätze frei sind oder ein Angebot aus- oder überbucht ist.
* **[Widgets](https://docs.openolat.org/de/manual_user/area_modules/Course_Planner_Implementations/Overview/#tab_overview){:target="_blank"}:** Die Widgets zu Katalog, Kursinhalt und Mitgliedern sind übersichtlicher und zeigen Angebote, Kurse und Belegung mit den wichtigsten Kennzahlen und direkten Aktionen.
* **Debitorennummer:** Es ist jetzt klar erkennbar, ob eine Debitorennummer zur Person, zur Rechnungsadresse oder zur Organisation gehört, auch im Buchungsauftragsreport.
* **Produktdurchführungen:** So heisst der bisherige Reiter «Bildungsprodukte» in der Benutzerverwaltung. Er zeigt auch Einzelkurs-Durchführungen und Durchführungen in Vorbereitung.
* **Zertifikatsprogramm:** Durchführungen werden im gleichen Dialog wie im Course Planner ausgewählt.
* **Import:** Der Import im Course Planner liest Zeitangaben im englischen Format mit AM und PM.

* * *

## Kurse und Lernressourcen

### Neuer Auswahldialog für Lernressourcen

<!-- karte: Lernressourcen schneller finden und auswählen. -->

Wer einen Test in einen Kurs einbindet oder eine Portfoliovorlage wählt, findet die passende Lernressource jetzt schneller. Der **Auswahldialog** arbeitet neu wie der Autorenbereich, bisher fehlten dessen Filter. Tabs wie «Meine Tests» oder «Für mich freigegeben», zusätzliche eigene Filter und eine Suche führen direkt zum Ziel, und ein Klick auf die Zeile genügt zur Auswahl.

Ab :octicons-tag-24: Release 21.2.1 nutzt auch das Qualitätsmanagement diesen Dialog, und für Formulare gelten dort und im Course Planner dieselben Regeln wie im Kurs. Ist eine gewählte Lernressource nicht veröffentlicht oder nicht zur Einbindung bestimmt, empfiehlt ein Hinweis den Status «Veröffentlicht» und den Verwendungszweck «Einbindung».

![Auswahldialog für Testressourcen mit Registerkarten und (eigenen) Filtern](assets/212/Selection_dialog_for_test_with_filters_DE.png){ class="shadow lightbox" title="Auswahldialog für Testressourcen mit Registerkarten und (eigenen) Filtern" }

### Filter im Autorenbereich

<!-- karte: Lernressourcen gezielter filtern. -->

Im Autorenbereich helfen neue Filter, Lernressourcen gezielter zu finden, etwa nach **Kennzeichen**, **Zeitabschnitt** oder **Durchführungszeitraum**. Die Filter lassen sich bei Bedarf einblenden. Neu merkt sich OpenOlat, welche Filter sichtbar sind, in allen Tabellen mit gespeicherten Einstellungen. Bisher waren sie beim nächsten Aufruf wieder ausgeblendet.

### Sortierung der Kursliste

<!-- karte: Wichtige Kurse stehen oben. -->

Kurslisten lassen sich jetzt so sortieren, dass die wichtigen Kurse oben stehen. **[«Meistgenutzte»](https://docs.openolat.org/de/manual_user/area_modules/Courses/#sort){:target="_blank"}** zeigt Kurse zuerst, die oft und kürzlich gestartet wurden, **«Neueste»** Kurse mit neuer Mitgliedschaft. **«Relevanz»** verbindet beides und bringt neue Kurse zuerst nach oben. Das gilt in «Meine Kurse», im Autorenbereich und im Coaching Tool. Dafür entfallen in «Meine Kurse» die bisherigen Optionen «Zuletzt besucht», «Erstellungsdatum» und «Zuletzt geändert».

### Standardwerte für den Kursbaustein Struktur

<!-- karte: Struktur-Bausteine einheitlich vorkonfigurieren. -->

Die Administration legt jetzt fest, wie ein neu angelegter Kursbaustein **Struktur** aussieht, etwa mit automatischer Übersicht und in einer oder zwei Spalten. Bisher waren diese Werte fest vorgegeben. Die Vorgabe greift auch beim obersten Baustein jedes neuen Kurses. Bereits vorhandene Strukturen ändern sich nicht.

### Weitere Verbesserungen

* **[Kurskalender](https://docs.openolat.org/de/manual_user/learningresources/Course_Settings_Toolbar/#calendar){:target="_blank"}:** Eine neue Option in der Toolbar erlaubt Betreuer:innen, Termine im Kurskalender anzulegen, zu ändern und zu löschen. Bisher durften das nur Besitzer:innen.
* **Eingebettete Lernressourcen:** Kursbausteine wie Formular, Umfrage, SCORM oder Wiki zeigen die eingebundene Lernressource einheitlich an. Fehlt sie, lässt sie sich direkt auswählen, erstellen oder importieren.
* **Löschen und Wiederherstellen:** Nach dem Löschen oder Wiederherstellen schliesst sich die Lernressource automatisch. Der Status «Papierkorb» heisst neu «Gelöscht».
* **edu-sharing:** OpenOlat unterstützt edu-sharing 10 und erkennt die Version selbst. Inhalte aus edu-sharing werden sicherer dargestellt.

* * *

## e-Assessment und Testing

### Safe Exam Browser: ein Dialog pro Ursache

<!-- karte: Klare Hinweise beim Start mit SEB. -->

Lässt sich eine Prüfung mit dem **Safe Exam Browser** nicht starten, sehen Teilnehmende jetzt genau, woran es liegt. Bisher zeigte OpenOlat immer dieselbe Fehlermeldung. Neu erscheint für jede Ursache ein eigener, neutraler Hinweis: wenn der Safe Exam Browser fehlt, veraltet ist oder eine andere Konfiguration nutzt. Der Hinweis nennt jeweils den nächsten Schritt, etwa die nötige Version. Das gilt im Prüfungsmodus und in der Prüfungseinsicht.

<!-- ![SCREENSHOT: Dialog «Bitte aktualisieren Sie den Safe Exam Browser» mit Mindestversion](assets/212/XXXX.png){ class="shadow lightbox" title="SCREENSHOT" } -->

### Weitere Verbesserungen

* **Korrekturwerkzeug:** Wer eine Antwort korrigiert, sperrt sie für alle anderen, egal ob diese nach «Fragen» oder nach «Teilnehmer:innen» korrigieren. So überschreibt niemand eine fremde Korrektur.
* **KI-Korrektur:** Enthält eine Freitextantwort Anweisungen an die KI, lehnt OpenOlat sie mit einem Hinweis ab. Unplausibel hohe Punktzahlen werden begrenzt.

* * *

## UX, Usability

* **Status-Auswahl:** Status erscheinen in der Auswahl mit farbigem Symbol statt mit farbigem Hintergrund.
* **Tabellen ohne Mehrfachauswahl:** Der Spaltenkopf zeigt kein Verbotssymbol mehr.
* **Tags:** Ausgewählte Tags werden sofort übernommen, die Schaltfläche «Übernehmen» entfällt.
* **Empty Screens:** Hinweise in leeren Listen passen sich dem verfügbaren Platz an, etwa in Widgets, Tabellen und Formularen.
* **Rollen:** Die Rollen erscheinen in der Benutzerverwaltung überall in derselben Reihenfolge. «Alle Systembenutzer:innen» heisst neu «Alle Rollen».
* **Gelöschte Konten:** Gelöschte Konten erscheinen als «Unbekannte:r Benutzer:in» statt als «unknown user».
* **Profilbilder:**
    * Tabellen zeigen die Spalte einheitlich mit dem Tooltip «Profilbild», der Excel-Export enthält sie nicht.
    * Die Ansicht «Personen» im Coaching Tool und im [Course Planner](https://docs.openolat.org/de/manual_user/area_modules/Course_Planner_People/#people_list_columns){:target="_blank"} zeigt das Profilbild. Im Coaching Tool ist die Spalte «Status» dafür standardmässig ausgeblendet (:octicons-tag-24: Release 21.2.1)

* * *

## Weiteres, kurz notiert

* **Sprachen und Wording:** Rund 440 Texte in Deutsch und Englisch sind vereinheitlicht. Französisch, Italienisch, Slowakisch, Polnisch und Spanisch sind vollständig auf dem Stand von 21.2.
* **Projekte:** Notizen zeigen Tabellen, durchgestrichenen Text und Aufgabenlisten jetzt auch in der Leseansicht. Beim Verlinken von Objekten erscheinen Termine mit Datum und Uhrzeit.

* * *

## Administratives / Technisches

* **Datenbank:** OpenOlat unterstützt nur noch PostgreSQL und Oracle. Installationen mit MySQL müssen vor dem Update auf PostgreSQL migrieren.
* **Java und Tomcat:**
    * OpenOlat 21.2 braucht Java 25 und Tomcat 11.
    * Mit Tomcat 11 öffnet ein Klick auf das Bild einer Kachel im Katalog wieder die Taxonomiestufe, auch im Web-Katalog (:octicons-tag-24: Release 21.2.1)
* **Systemlayouts:** Eigene Systemlayouts müssen an das neue Farbsystem angepasst und mit Dart Sass ab 1.97.1 erstellt werden. Schlägt das fehl, bleibt das bisherige CSS erhalten.
* **Monitoring:** Der neue Endpunkt `/metrics` liefert Kennzahlen im Prometheus-Format. Er ist standardmässig ausgeschaltet und nur von erlaubten IP-Adressen erreichbar.
* **WebSocket:** Das neue Modul meldet Änderungen sofort an den Browser. Es ist standardmässig ausgeschaltet, und der Proxy muss WebSocket-Verbindungen durchlassen.
* **REST API:**
    * Reports des Course Planner sind über REST abrufbar, und Benutzer:innen lassen sich nach Änderungsdatum abfragen.
    * Die Sitzungsstatistik zählt nur noch echte Klicks. Diagramme des Fünf-Minuten-Werts sinken nach dem Update auf die echte Klickzahl.
    * Microsoft-Teams-Meetings von Terminen lassen sich mit allen Einstellungen der Oberfläche lesen, anlegen, ändern und löschen (:octicons-tag-24: Release 21.2.1)
* **Qualitätsmanagement:** Das Startereignis «Täglich» für Datenerhebungsgeneratoren entfällt. Das Update schaltet betroffene Generatoren aus.
* **Taxonomie:** Der Import einer Taxonomie liest ZIP, Excel und CSV. Der Import über ein Textfeld entfällt.
* **Bibliotheken:** Unter anderem Hibernate 7.4.17, Spring 7.0.11, Infinispan 16.3.2 und Apache POI 6.0.0 sind aktualisiert.

* * *

## Systemadministratoren: Neue Funktionen aktivieren / konfigurieren

!!! note "Vor dem Update auf 21.2: Server und Umsysteme"

    Folgende Arbeiten fallen bei einem Update auf Release 21.2 ausserhalb von OpenOlat an:

    * [x] Datenbank vor dem Update von MySQL auf PostgreSQL migrieren und `db.vendor` anpassen
    * [x] Java 25 und Tomcat 11 vor dem Update installieren
    * [x] Eigene Systemlayouts an das neue Farbsystem anpassen und mit Dart Sass ab 1.97.1 neu erstellen
    * [x] Im Reverse Proxy WebSocket-Verbindungen zu `/ws/notifications` durchlassen
    * [x] Monitoring bei Bedarf an den Endpunkt `/metrics` anbinden und den Pfad im Reverse Proxy sperren

!!! note "Checkliste nach Update auf 21.2"

    Folgende Funktionen werden nach einem Update auf Release 21.2 in der `Administration` aktiviert oder konfiguriert:

    * [x] MCP-Server einschalten, Self-Service und MCP-Profile prüfen, die vier Standardprofile sind ausgeschaltet: `Core-Konfiguration > MCP-Server`
    * [x] WebSocket einschalten: `Core-Konfiguration > WebSocket`
    * [x] Rechte der Kursplaner:innen prüfen, es bleiben «Kursfortschritt und Status anzeigen», «Termine und Absenzen anzeigen» und «Kreditpunkte anzeigen»: `Module > Course Planner > Kursplaner:in`
    * [x] Standardwerte für den Kursbaustein Struktur festlegen: `Module > Kursbausteine > Struktur`
    * [x] Version von edu-sharing prüfen, Darstellung der Inhalte und erlaubte Hosts festlegen: `Externe Werkzeuge > edu-sharing`
    * [x] Debitorennummer bei Bedarf aktivieren, Spalten unterscheiden neu Benutzer:in, Rechnung und Organisation: `Module > Organisationen`
    * [x] [Rechte «Ausstehende Kursbuchungen» und «Buchungsaufträge-Report» prüfen, sie steuern die Menüpunkte im Coaching Tool](https://docs.openolat.org/de/manual_user/area_modules/Coaching/Who_Sees_What/#visibility){:target="_blank"}: `Module > Organisationen`
    * [x] Technische Benutzer:innen für den Abruf von Reports eintragen: `Module > Course Planner > Reports über REST`
    * [x] Benutzer:innen-Attribut Debitorennummer für die Buchungsliste prüfen: `Customizing > Benutzer:innen-Attribute > Verwendungskontexte`
    * [x] Entfernte Properties der Farblisten löschen: `olat.properties` (`color.list`, `color.default`, `ceditor.table.styles`, `video.marker.styles`)
    * [x] Endpunkt `/metrics` bei Bedarf einschalten und den Zugriff festlegen: `olat.properties` (`metrics.enabled`, `metrics.allowed.ips`, `metrics.token`)
    * [x] Gewichtung der Sortierungen «Relevanz» und «Meistgenutzte» bei Bedarf anpassen: `olat.properties` (`course.activity.halflife.days`, `course.newness.weight`, `course.newness.halflife.days`)

* * *

## Weitere Informationen

* [YouTrack Release Notes 21.2.1](https://track.frentix.com/releaseNotes/OO?q=fix%20version:%2021.2.1&title=Release%20Notes%2021.2.1){:target="_blank"}
* [YouTrack Release Notes 21.2.0](https://track.frentix.com/releaseNotes/OO?q=fix%20version:%2021.2.0&title=Release%20Notes%2021.2.0){:target="_blank"}
