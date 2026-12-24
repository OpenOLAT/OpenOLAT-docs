# Durchführungen: Einstellungen - Automatisierung [:octicons-tag-16:{ title="ab Release 21.0 (OO-9578)" }](https://track.frentix.com/issue/OO-9578){:target="_blank"} {: #tab_settings_automation}

Soll ein Kurs mehrfach und dabei immer gleich verwendet werden, legen Sie ihn als Template an. OpenOlat erstellt die Kurse dann für jede Durchführung aus dem Template. Die [Instanziierung](../Content.de.md#content_course_templates) lässt sich automatisch auf einen bestimmten Zeitpunkt legen und rollenspezifisch steuern, zum Beispiel einige Tage vor Beginn einer Durchführung zugänglich für Betreuer:innen. Bis dahin arbeiten die Templatebesitzer:innen noch am Template, während die organisatorische Planung im Course Planner bereits läuft.

Im Unter-Tab "Automatisierung" des Tabs "Einstellungen" legen Sie fest, wann Kurse automatisch [instanziiert](../Content.de.md#content_course_templates) und wann Statuswechsel automatisch ausgelöst werden.

Der Unter-Tab erscheint bei Elementen, deren Elementtyp die Verwendung "Durchführung" oder "Element" hat. Bei der Verwendung "Durchführung oder Element (legacy)" fehlt er.

**Geltungsbereich der Automatisierungsregeln:**

Automatisierungsregeln entstehen auf zwei Ebenen:

* **Elementtyp-Ebene** in der System-Administration unter `Administration > Module > Course Planner > Segment "Elementtypen"`: Systemadministrator:innen hinterlegen Standardregeln für jeden Elementtyp. Diese Regeln gelten als Vorlage für alle Elemente dieses Typs.
* **Element-Ebene** unter `Course Planner > Durchführungen > "Ihre Durchführung" > Tab Einstellungen > Automatisierung`: Für jedes einzelne Element entscheiden Sie, ob die Regeln des Elementtyps übernommen oder individuell überschrieben werden sollen.

Für das einzelne Element stehen zwei Modi zur Wahl:

* **Vom Typ "Elementtyp" übernehmen**: Das Element verwendet die Standardregeln des Elementtyps. Die Beschriftung nennt den Namen des Typs und ob dort Regeln aktiv sind. Passen Systemadministrator:innen die Vorlage an, wirkt sich das automatisch auf alle Elemente aus, die diesen Modus verwenden.
* **Überschreiben**: Das Element verwendet abweichende, individuell konfigurierte Regeln, unabhängig vom Elementtyp.

**Typen von Automatisierungsregeln:**

| Typ | Auslöser |
|---|---|
| Bei Statuswechsel | OpenOlat löst eine Aktion aus, sobald der Durchführungs- oder Elementstatus einen bestimmten Wert annimmt. |
| Zeitgesteuert | OpenOlat löst eine Aktion relativ zum Beginn oder Ende des Durchführungszeitraums aus. |

Zeitgesteuerte Regeln rechnen ab dem Beginn oder dem Ende im [Durchführungszeitraum](Execution.de.md#tab_settings_execution). Hat ein Element selbst kein solches Datum, gilt das Datum des nächsten übergeordneten Elements, das eines hat. Fehlt es auch dort, führt OpenOlat die Regel nicht aus. Bei einer eintägigen Durchführung ist der Durchführungstag zugleich Beginn und Ende.

**Ausführung der Regeln:**

Aktivierte Automatisierungen laufen einmal täglich zu einer festen Uhrzeit. Die Uhrzeit nennt der Informationstext oberhalb der Konfiguration.

Sobald mindestens eine Regel aktiv ist, zeigt der Kopfbereich der Durchführung oberhalb der Tabs unter "Automatisierung" das Datum der nächsten Ausführung. Steht keine Ausführung mehr an, erscheint dort ein Strich.

**Tabelle der Regeln:**

Unter der Konfiguration listet eine Tabelle die Regeln des Elements. Die Tabs "Alle", "Relevant", "Durchführung" und "Inhalt" darüber grenzen die Liste ein; bei Elementen mit der Verwendung "Element" heisst der dritte Tab "Element". Vorgewählt ist "Relevant", der Tab zeigt nur die eingeschalteten Regeln. "Durchführung" und "Inhalt" zeigen die Regeln, die die Durchführung selbst bzw. ihre Kurse betreffen. Die Spalten nennen je Regel "Kontext", "Automatisierung", "Zielstatus" und "Bedingung", dazu unter "Der Durchführungsstatus ist", bei Elementen "Der Elementstatus ist", den Status, den die Durchführung bzw. das Element für die Ausführung haben muss, sowie "Geplante Ausführung" und "Ausführungsdatum". Der Schalter in der Spalte "Regel" zeigt, ob die Regel eingeschaltet ist.

![Der Modus Überschreiben und die Tabelle der Regeln mit Kontext, Automatisierung, Zielstatus, Bedingung und geplanter Ausführung](../../assets/course_planner_implementations_tab_settings_automation_v4_de.png){ class="shadow lightbox" title="Unter-Tab Automatisierung der Einstellungen einer Durchführung · 2026.10.02" }

[Zu den Elementtypen und Automatisierungsregeln (Administrationshandbuch) >](../../../../manual_admin/administration/Modules_Course_Planner.de.md#tab_element_types)<br>
[Zu den To-dos auf CPL-Elementen >](../Todos.de.md#element_tab_todos)

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Durchführungen: Kursinhalt >](../Content.de.md)<br>
[Durchführungen: Einstellungen - Durchführung >](Execution.de.md)<br>
[Modul Course Planner (Administrationshandbuch) >](../../../../manual_admin/administration/Modules_Course_Planner.de.md)<br>
[Durchführungen: To-dos >](../Todos.de.md)

**Weiterführend**<br>
[Durchführungen: Einstellungen >](index.de.md)<br>
[Course Planner: Durchführungen >](../index.de.md)

[Zum Seitenanfang ^](#tab_settings_automation)
