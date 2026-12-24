# Kursbaustein "JupyterHub" {: #jupyterhub}


## Steckbrief

Name | JupyterHub
---------|----------
Icon | ![JupyterHub Icon](assets/course_element_jupyterhub_icon.png){ class=size24 }
Verfügbar seit | Release 18
Funktionsgruppe | [Wissensvermittlung](Course_Elements/Knowledge_Transfer/index.de.md)
Verwendungszweck | Bereitstellung von Jupyter-Images
Bewertbar | nein
Spezialität / Hinweis | Beta-Version


Mit dem Kursbaustein starten Teilnehmende direkt aus dem Kurs eine Jupyter-Umgebung. Darin bearbeiten sie im Browser Notebooks, also Dokumente, die Text und ausführbaren Programmcode verbinden. Kursbesitzer:innen legen fest, welches Jupyter-Image, also welche vorbereitete Umgebung, dabei startet, und müssen die Umgebung nicht selbst an die Teilnehmenden verteilen.

Verlangt der Server, auf dem die Umgebung läuft (Hub), eine Zustimmung, sehen Teilnehmende beim ersten Öffnen des Kursbausteins, welche ihrer Daten an den externen Server gehen: Vorname, Nachname, E-Mail-Adresse und Anmeldename. Mit "Ich stimme der Datenübertragung zu" willigen sie ein. Danach erscheint der Button "Jupyter Hub starten", der die Jupyter-Umgebung in einem neuen Fenster öffnet. Bei späteren Besuchen steht dieser Button gleich bereit. Wer die Zustimmung einstellt, steht unter [Zustimmung zur Datenübertragung](#data_transmission).

![Vor dem ersten Start sehen Teilnehmende, welche ihrer Daten an den externen Server gehen, und stimmen der Übertragung zu](assets/course_element_jupyterhub_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein JupyterHub aus Sicht der Teilnehmenden · 2026.12.24" }

Voraussetzung ist, dass in der System-Administration unter `Administration > Externe Werkzeuge > JupyterHub` der Kursbaustein eingeschaltet und mindestens ein Hub eingerichtet ist, siehe [Externe Werkzeuge: JupyterHub](../../manual_admin/administration/External_Tools_JupyterHub.de.md). Weitere Informationen zu JupyterHub finden Sie auf [Jupyter.org](https://jupyter.org/hub).

## Kursbaustein konfigurieren [:octicons-tag-16:{ title="ab Release 18.0.0 (OO-6901)" }](https://track.frentix.com/issue/OO-6901){:target="_blank"}

Welche Jupyter-Umgebung die Teilnehmenden starten, legen Sie im Kurseditor im Tab "JupyterHub Konfiguration" fest. Im Feld "Hub" wählen Sie einen der Hubs, die in der System-Administration eingerichtet sind. Zur Auswahl stehen nur aktive Hubs [:octicons-tag-16:{ title="ab Release 21.0 (OO-9565)" }](https://track.frentix.com/issue/OO-9565){:target="_blank"}.

![Feld Hub im Tab JupyterHub Konfiguration: der gewählte Hub bestimmt die angezeigten Werte für CPU und RAM, darunter das Feld Image](assets/course_element_jupyterhub_config_v1_de.png){ class="shadow lightbox" title="Tab JupyterHub Konfiguration im Kurseditor · 2026.10.20" }

Unter dem Hub zeigt der Tab die Werte "CPU (Garantie)", "CPU (Limite)", "RAM (Garantie)" und "RAM (Limite)", sofern sie in der System-Administration für den Hub festgelegt sind. Sie gelten für jede gestartete Umgebung und lassen sich hier nicht ändern.

Im Pflichtfeld "Image" tragen Sie den Namen des Jupyter-Images ein, das der Hub startet, zum Beispiel `jupyter/scipy-notebook`. Wählen Sie einen anderen Hub, leert OpenOlat das Feld "Image". Welche Images zur Verfügung stehen, erfahren Sie bei den Personen, die den Hub betreiben.

Je nach Einrichtung des Hubs zeigt der Tab zusätzlich einen "Info-Text" und den Button "Image prüfen". Mit dem Button prüfen Sie, ob das eingetragene Image verfügbar ist.

Wird ein Hub später inaktiv gesetzt, zeigt das Feld "Hub" die Warnung "Dieser JupyterHub wurde inaktiviert und wird nicht mehr funktionieren." Teilnehmende sehen dann statt der Jupyter-Umgebung die Meldung "Jupyter Hub inaktiv". Wählen Sie in diesem Fall einen anderen Hub.

### Zustimmung zur Datenübertragung {: #data_transmission}

Ob Teilnehmende vor dem ersten Start der Übertragung ihrer Daten zustimmen, legen Systemadministrator:innen beim Hub fest. Überlassen sie den Entscheid den Kursbesitzer:innen, zeigt der Tab "JupyterHub Konfiguration" eine Option zum Unterdrücken der Zustimmung. Kreuzen Sie sie an, überträgt OpenOlat die Daten beim Start ohne Frage nach der Zustimmung, und Teilnehmende sehen von Anfang an den Button "Jupyter Hub starten".

## Weiterführende Informationen {: #further_information}

[Wissensvermittlung >](Course_Elements/Knowledge_Transfer/index.de.md)<br>
[Externe Werkzeuge: JupyterHub >](../../manual_admin/administration/External_Tools_JupyterHub.de.md)<br>
[Jupyter.org >](https://jupyter.org/hub)<br>
[Kursbausteine im Überblick >](Course_Elements/index.de.md)<br>
[Kursbaustein "LTI-Seite" >](../learningresources/Course_Element_LTI_Page.de.md)

[Zum Seitenanfang ^](#jupyterhub)
