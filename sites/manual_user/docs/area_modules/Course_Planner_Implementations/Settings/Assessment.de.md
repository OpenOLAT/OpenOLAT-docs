# Durchführungen: Einstellungen - Bewertung [:octicons-tag-16:{ title="ab Release 21.0 (OO-9499)" }](https://track.frentix.com/issue/OO-9499){:target="_blank"} {: #tab_settings_assessment}

Der Unter-Tab "Bewertung" setzt voraus, dass die Zertifikatsprogramme auf der OpenOlat-Instanz eingeschaltet sind, was standardmässig der Fall ist. Er erscheint dann bei Durchführungen vom Typ Einzelkurs und bei jeder Durchführung, die bereits einem Zertifikatsprogramm zugeordnet ist. Hier verknüpfen Sie die Durchführung direkt mit einem Zertifikatsprogramm, ohne den Weg über das Programm selbst zu gehen.

Sie finden den Unter-Tab unter:<br>
`Course Planner > Durchführungen > "Ihre Durchführung" > Tab "Einstellungen" > "Bewertung"`

* Mit dem Schalter "Zertifikatsprogramm" blenden Sie die Auswahl eines Programms ein. Gespeichert ist die Verknüpfung erst, wenn Sie ein Programm ausgewählt haben; ohne Programm steht der Schalter beim nächsten Öffnen des Unter-Tabs wieder auf "Aus". Schalten Sie ihn bei verknüpftem Programm aus, folgt dieselbe Sicherheitsabfrage wie bei "Entfernen".
* Ist noch kein Programm verknüpft, wählen Sie über den Button "Auswählen" ein Programm aus. Der Dialog "Zertifikatsprogramm auswählen" zeigt Titel, Kennzeichen, Gültigkeitsdauer, Rezertifizierung und benötigte Kreditpunkte. Er listet nur Programme, deren "Administrative Freigabe" die Organisation des Produkts enthält. Zusätzlich müssen Sie Zertifikatsprogrammbesitzer:in des Programms sein oder in einer seiner Organisationen die Rolle Administrator:in, Principal oder Kursplaner:in haben. Bleibt die Liste leer, prüfen Sie zuerst die Administrative Freigabe des Programms.
* Ist ein Programm verknüpft, zeigt ein Panel den Programmtitel und, sofern gesetzt, das Kennzeichen. Gültigkeitsdauer und benötigte Kreditpunkte erscheinen dort, sofern sie am Programm hinterlegt sind, die Rezertifizierung nur, wenn sie am Programm eingeschaltet ist. Mit "Öffnen" öffnen Sie das Programm in einem neuen Tab, sofern Sie Zugriff auf das Programm haben. Mit "Entfernen" heben Sie die Verknüpfung auf; die Sicherheitsabfrage "Zertifikatsprogramm entfernen" bestätigt den Schritt. Teilnehmer:innen, die bereits ein Zertifikat erhalten haben, bleiben Mitglieder des Programms.

Den Schalter und die Buttons "Auswählen" und "Entfernen" bedienen Administrator:innen, Kursplaner:innen und Produktbesitzer:innen.

![Der Schalter Zertifikatsprogramm und der Button Auswählen, solange kein Programm verknüpft ist](../../assets/course_planner_implementations_tab_settings_assessment_v2_de.png){ class="shadow lightbox" title="Unter-Tab Bewertung der Einstellungen einer Durchführung · 2026.10.02" }

![Die Programmliste mit Titel, Kennzeichen, Gültigkeitsdauer, Rezertifizierung und benötigten Kreditpunkten](../../assets/course_planner_implementations_tab_settings_assessment_select_v2_de.png){ class="shadow lightbox" title="Dialog Zertifikatsprogramm auswählen · 2026.10.02" }

![Das verknüpfte Programm mit Gültigkeitsdauer, Rezertifizierung und den Aktionen Entfernen und Öffnen, angezeigt bei eingeschaltetem Schalter Zertifikatsprogramm](../../assets/course_planner_implementations_tab_settings_assessment_linked_v2_de.png){ class="shadow lightbox" title="Unter-Tab Bewertung der Einstellungen · 2026.10.02" }

Sie können eine Durchführung auch direkt im [Zertifikatsprogramm](../../Course_Planner_Certification_Programs.de.md#config_tab_implementations) hinzufügen.

Beim [Kopieren einer Durchführung](../Copy.de.md#copy) übernimmt OpenOlat die Verknüpfung zum Zertifikatsprogramm, sofern Sie die Berechtigung für das Programm besitzen. Fehlt die Berechtigung, zeigt der Assistent die Warnung "Das Zertifikatsprogramm kann aufgrund fehlender Berechtigungen nicht übernommen werden." Beim Kopieren entsteht ein Eintrag im Aktivitätslog des Programms.

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Course Planner: Zertifikatsprogramme >](../../Course_Planner_Certification_Programs.de.md)<br>
[Durchführungen: Element kopieren >](../Copy.de.md)

**Weiterführend**<br>
[Durchführungen: Einstellungen >](index.de.md)<br>
[Course Planner: Durchführungen >](../index.de.md)

[Zum Seitenanfang ^](#tab_settings_assessment)
