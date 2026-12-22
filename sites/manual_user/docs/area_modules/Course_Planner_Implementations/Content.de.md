# Durchführungen: Kursinhalt {: #tab_content}

Im Tab "Kursinhalt" legen Sie fest, mit welchen Kursen eine Durchführung arbeitet: mit fertigen Kursen oder mit einem Kurstemplate, aus dem OpenOlat den Kurs erst später erstellt. So sehen Sie an einer Stelle, ob die Durchführung ihre Kurse schon hat.

Die Liste zeigt die Kurse, die direkt der Durchführung zugeordnet sind, mit den Spalten "Typ", "Titel", "Erstellt durch" und "Status", je nach Konfiguration auch "Zeitabschnitt". Die Kurse eines Elements der Durchführung stehen im Tab "Kursinhalt" dieses Elements. Die Spalte "Ref." nennt die Anzahl Termine eines Kurses; ein Klick auf die Zahl listet die Termine auf.

Sie finden den Tab unter:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab "Kursinhalt"`

Braucht diese Durchführung abweichend von der ursprünglichen Struktur weitere Kurse, fügen Sie sie mit dem Button "Kurs hinzufügen" rechts oben hinzu.

Der Dialog "Kurs hinzufügen" bietet nur Kurse mit dem Verwendungszweck "Verwendung im Course Planner" an. Davon zeigt er Ihre eigenen Kurse, Kurse, die für die Organisation des Produkts oder eine ihrer Unterorganisationen freigegeben sind, und Kurse, die Sie über eine Rolle in der Organisation des Kurses verwalten. Er öffnet auf dem Tab "Meine Kurse". Kurse anderer Besitzer:innen finden Sie im Tab "Suche". Fehlt ein Kurs, meldet OpenOlat keinen Grund. Die drei Bedingungen und was Sie bei einem fehlenden Kurs tun, finden Sie hier:<br>
[Welche Kurse der Dialog "Kurs hinzufügen" zeigt >](../../../manual_how-to/course_planner_courses/course_planner_courses.de.md#add_course_dialog)<br>
[Einstellung in den Kursen des Produkts >](../Course_Planner_Products.de.md#course_settings)

Ist es der erste Kurs der Durchführung, ordnet OpenOlat die bestehenden Termine der Durchführung diesem Kurs zu und meldet "Der Kurs wurde erfolgreich hinzugefügt und die bestehenden Termine dem Kurs zugeordnet." Im Kurs schaltet OpenOlat dabei die Termin- und Absenzenverwaltung ein, falls sie noch ausgeschaltet ist.

Einen einzelnen Kurs entfernen Sie aus dieser Durchführung über "Entfernen" unter den 3 Punkten am Ende seiner Zeile.<br>
Um mehrere Kurse zu entfernen, markieren Sie sie mit den Checkboxen der ersten Spalte. Dann erscheinen über der Liste die Buttons "Status ändern" und "Entfernen".

![Zwei markierte Kurse und darüber die Buttons Status ändern und Entfernen, rechts oben der Button Kurs hinzufügen](../assets/course_planner_implementations_tab_content_v2_de.png){ class="shadow lightbox" title="Tab Kursinhalt einer Durchführung · 2026.09.30" }

## Automatisch gesteuerte Kursinhalte [:octicons-tag-16:{ title="ab Release 20.0 (OO-8467)" }](https://track.frentix.com/issue/OO-8467){:target="_blank"} {: #content_automation}

Steuern Automatisierungsregeln den Inhalt dieser Durchführung, erscheint oberhalb der Liste der Abschnitt "Übersicht Automatisierung". Aufgeführt sind nur aktive Regeln, die den Inhalt betreffen. Zu jeder Regel sehen Sie die Art der Regel, also "Instanziierung" oder den Zielstatus, dazu das Datum der geplanten Ausführung und die Bedingung, die die Ausführung auslöst. Über den Link "Einstellungen" wechseln Sie direkt zur [Konfiguration der Automatisierung](Settings/Automation.de.md#tab_settings_automation).

![Die Infobox Übersicht Automatisierung mit Art, geplantem Ausführungsdatum und auslösender Bedingung je Regel sowie dem Link Einstellungen](../assets/course_planner_implementations_tab_content_automation_v1_de.png){ class="shadow lightbox" title="Tab Kursinhalt einer Durchführung" }

## Kurstemplates als Kursinhalt [:octicons-tag-16:{ title="ab Release 20.0 (OO-8424)" }](https://track.frentix.com/issue/OO-8424){:target="_blank"} {: #content_course_templates}

Steht beim Elementtyp der Durchführung "Inhalt" auf "Einzelkurs", können Sie auch ein Kurstemplate hinzufügen, das erst später instanziiert wird. Während der Planung im Course Planner ist der Kurs damit nur angekündigt, aber noch nicht hinzugefügt. Erst wenn die Durchführung tatsächlich stattfindet, zum Beispiel weil genügend Buchungsaufträge vorliegen, entsteht der Kurs aus dem Template und kommt zur Durchführung hinzu (Instanziierung).

Ein Template empfiehlt sich für einen Kurs, der immer gleich wiederkehrt.

![Der Abschnitt Kurstemplate unterhalb der noch leeren Kursliste, mit dem Button Kurstemplate hinzufügen für ein Kurstemplate, das später instanziiert wird](../assets/course_planner_implementations_tab_content_template1_v2_de.png){ class="shadow lightbox" title="Tab Kursinhalt einer Durchführung · 2026.09.30" }

Die Buttons "Kurs hinzufügen" und "Kurstemplate hinzufügen" werden inaktiv, sobald die Anzahl Kurse oder Templates hinzugefügt ist, die dem gewählten Durchführungstyp entsprechen.

### Erstellung von Kurstemplates {: #create_course_templates}

Ein Kurs wird zum Kurstemplate, wenn Sie in seinen Einstellungen den Verwendungszweck "Template" wählen:<br>
`Kurs > Administration > Einstellungen > Tab Freigabe > Abschnitt Verwendung`<br>
Ein Template hat keine eigene Mitgliederverwaltung, weil Sie die Mitglieder je Durchführung im Course Planner hinzufügen.

!!! info "Wichtig"

    OpenOlat kopiert das Template. Ändern Sie das Template später, bleiben die bereits erstellten Kopien unverändert.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wie kann ich mit dem Course Planner einen Kurs in mehreren Durchführungen planen und durchführen? >](../../../manual_how-to/course_planner_courses/course_planner_courses.de.md)<br>
[Course Planner: Produkte >](../Course_Planner_Products.de.md)<br>
[Durchführungen: Einstellungen - Automatisierung >](Settings/Automation.de.md)

**Weiterführend**<br>
[Course Planner: Durchführungen >](index.de.md)

[Zum Seitenanfang ^](#tab_content)
