# Externe Werkzeuge: JupyterHub [:octicons-tag-16:{ title="ab Release 18.0.0 (OO-6901)" }](https://track.frentix.com/issue/OO-6901){:target="_blank"} {: #jupyter}

Sollen Lernende im Kurs mit Jupyter-Notebooks arbeiten, binden Sie hier einen oder mehrere Hubs an. Kursbesitzer:innen müssen danach im Kursbaustein nur noch den Hub wählen und das Image eintragen, also den Namen der vorbereiteten Jupyter-Umgebung, zum Beispiel `jupyter/scipy-notebook`. Die Einstellungen finden Sie in der System-Administration unter:<br>
`Administration > Externe Werkzeuge > JupyterHub`

Mit JupyterHub starten Lernende aus dem Kurs heraus eine Jupyter-Umgebung. Welches Image der Hub dabei startet, legt der Kursbaustein fest. OpenOlat bindet den Hub über LTI 1.3 an. Deshalb muss das Modul "LTI 1.3" in der System-Administration eingeschaltet sein, siehe [LTI 1.3 Integrationen](LTI_Integrations/index.de.md):<br>
`Administration > Externe Werkzeuge > LTI > Konfiguration`

Einen Hub richten Sie in der System-Administration ein: `Administration > Externe Werkzeuge > JupyterHub > Hub-Konfiguration hinzufügen`. Die Schaltfläche erscheint, sobald "JupyterHub Kursbaustein" eingeschaltet ist. Im Feld "JupyterHub URL" tragen Sie die Adresse des Hubs ein. Aus dieser Adresse bildet OpenOlat die Umleitungs-URI und die übrigen LTI-Adressen selbst:

| Angabe | Adresse |
|---|---|
| Umleitungs-URI(s) (Redirect URL) | `<JupyterHub URL>/hub/lti13/oauth_callback` |
| URL der Authentifizierungsanforderung (Initiate Login URL) | `<JupyterHub URL>/hub/lti13/oauth_login` |
| Öffentlicher Schlüsselsatz (JWKS URL) | `<JupyterHub URL>/hub/lti13/jwks` |

Ändern Sie eine Hub-Konfiguration, setzt OpenOlat diese Adressen beim Speichern neu. Die "Client ID" erzeugt OpenOlat ebenfalls selbst und zeigt sie im Formular an.

Wie Kursbesitzer:innen den Kursbaustein einrichten, steht im Benutzerhandbuch: [Kursbaustein "JupyterHub"](../../manual_user/learningresources/Course_Element_JupyterHub.de.md)

[Zum Seitenanfang ^](#jupyter)


## Hub-Konfigurationen {: #jupyter_hub_configurations}

Wird ein Hub nicht mehr angeboten, etwa nach Semesterende, deaktivieren Sie ihn, statt ihn zu löschen. Die Konfiguration bleibt erhalten, im Kurseditor steht der Hub nicht mehr zur Auswahl, und die Kursbausteine, die ihn noch verwenden, weisen darauf hin.

Die Liste "Hub-Konfigurationen" finden Sie in der System-Administration unter `Administration > Externe Werkzeuge > JupyterHub`. Sie zeigt jeden Hub mit Status, Client ID, CPU und RAM. Die Liste öffnet im Tab "Aktiv"; der Tab "Alle" zeigt auch die inaktiven Hubs, und der Filter "Status" schränkt die Liste auf aktive oder inaktive Hubs ein [:octicons-tag-16:{ title="ab Release 21.0 (OO-9565)" }](https://track.frentix.com/issue/OO-9565){:target="_blank"}. Die Spalte "Anwendungen / Teilnehmer:innen" zählt die Kursbausteine, die den Hub verwenden. Ein Klick auf die Zahl listet sie mit Kurs und Zahl der Teilnehmenden auf.

![Liste der Hub-Konfigurationen mit den Tabs Alle und Aktiv; im Menü Weitere Aktionen eines aktiven Hubs steht Deaktivieren](assets/admin_external_tools_jupyterhub_hub_list_v1_de.png){ class="shadow lightbox" title="Liste Hub-Konfigurationen in der System-Administration · 2026.10.20" }

Das Menü "Weitere Aktionen" (Symbol mit drei Punkten) am Ende jeder Zeile bietet diese Aktionen:

* **Deaktivieren**: Der Hub wird sofort inaktiv, ohne gelöscht zu werden. Im Kurseditor steht er nicht mehr zur Auswahl. Kursbausteine, die ihn verwenden, zeigen im Tab "JupyterHub Konfiguration" eine Warnung, und Teilnehmende sehen statt der Jupyter-Umgebung die Meldung "Jupyter Hub inaktiv".
* **Aktivieren**: Erscheint bei einem inaktiven Hub und macht ihn wieder wählbar und startbar.
* **Bearbeiten**: Öffnet die Hub-Konfiguration, wie die Spalte "Bearbeiten".
* **Kopieren**: Legt eine neue Hub-Konfiguration mit denselben Angaben und einer eigenen Client ID an. Ihr Name trägt den Zusatz "(Kopie)".
* **Löschen**: Ist nur möglich, solange kein Kursbaustein den Hub verwendet. Sonst meldet OpenOlat "Hub-Konfiguration noch in Verwendung"; deaktivieren Sie den Hub in diesem Fall.

[Zum Seitenanfang ^](#jupyter)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[LTI 1.3 Integrationen >](LTI_Integrations/index.de.md)<br>
[Kursbaustein "JupyterHub" >](../../manual_user/learningresources/Course_Element_JupyterHub.de.md)

**Weiterführend**<br>
[Externe Werkzeuge: Übersicht >](External_Tools_-_Administration/index.de.md)

[Zum Seitenanfang ^](#jupyter)
