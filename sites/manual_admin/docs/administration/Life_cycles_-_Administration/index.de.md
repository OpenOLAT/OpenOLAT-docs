# Lebenszyklen: Übersicht {: #lifecycles}

## Steckbrief

Name | Lebenszyklen
---------|----------
Verfügbar seit | Release 16.1 (2021)

## Wozu dient das Menü "Lebenszyklen"? {: #purpose}

![Die drei Einträge Gruppen, Kurse und Konto im aufgeklappten Menü Lebenszyklen der System-Administration](../assets/admin_lifecycles_overview_v1_de.png){ class="shadow lightbox aside-left-lg" }

Im Menü "Lebenszyklen" legen Systemadministrator:innen einmal fest, nach welchen Fristen nicht mehr gebrauchte Gruppen, Kurse und Konten inaktiviert, beendet oder gelöscht werden. So bleibt die Instanz übersichtlich, ohne dass jemand jedes Objekt einzeln prüft. Sie finden das Menü in der System-Administration unter:<br>
`Administration > Lebenszyklen`

Hier stellen Sie drei der vier Lebenszyklen von OpenOlat ein. Jeder hat einen eigenen Auslöser:

- **Gruppen-Lebenszyklus:** die Zeit ohne Besuch
- **Kurs-Lebenszyklus:** das Kursende
- **Automatischer Kontolebenszyklus:** die Zeit ohne Anmeldung

Der vierte, der Durchführungs-Lebenszyklus, gehört zum Course Planner. Er ändert den Status von Durchführungen und löscht nichts. Eingestellt wird er dort: am Elementtyp für alle Durchführungen dieses Typs oder abweichend an der einzelnen Durchführung. Wie das geht, steht unter [Automatisierung konfigurieren](../../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.de.md#tab_settings_automation). [:octicons-tag-16:{ title="ab Release 21.0 (OO-9452)" }](https://track.frentix.com/issue/OO-9452)

---

## Menüpunkte {: #menu_items}

Suchen Sie einen Menüpunkt, sagt Ihnen die Übersicht in einem Satz, wozu er dient, und führt Sie mit dem Link zu seiner Beschreibung. Die Tabelle folgt der Reihenfolge des Menüs "Lebenszyklen".

| Menüpunkt | Wozu |
|---|---|
| [Gruppen](../Automatic_Group_Lifecycle.de.md) | Gruppen nach einer Zeit ohne Besuch inaktivieren, löschen und unwiderruflich löschen. |
| [Kurse](../Automatic_Course_Lifecycle.de.md) | Kurse nach dem Kursende beenden, in den Papierkorb verschieben und endgültig löschen. |
| [Konto](Account_Lifecycle.de.md) | Konten nach einer Zeit ohne Anmeldung automatisch deaktivieren und löschen und die Benachrichtigungen zum Kontoablauf festlegen, also für Konten mit einem Ablaufdatum. |

[Zum Seitenanfang ^](#lifecycles)

## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Kontosuche >](../../usermanagement/Search_Users.de.md)<br>
[Konto erstellen >](../../usermanagement/Create_User.de.md)<br>
[Wie manage ich Lebenszyklen von Gruppen, Kursen oder Benutzerkonten? >](../../../manual_how-to/lifecycle/lifecycle.de.md)<br>
[Modul Course Planner >](../Modules_Course_Planner.de.md)

[Zum Seitenanfang ^](#lifecycles)
