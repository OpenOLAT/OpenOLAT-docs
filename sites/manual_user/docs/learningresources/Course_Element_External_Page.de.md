# Kursbaustein "Externe Seite" {: #external_page}

## Steckbrief

Name | Externe Seite
---------|----------
Icon | :o_icon_o_tu_icon:
Verfügbar seit | Neuauflage mit Release 18
Funktionsgruppe | [Andere](Course_Elements/Other/index.de.md)
Verwendungszweck | Anzeige von externen Webinhalten innerhalb eines OpenOlat-Kurses und Einbinden ins Kursmenü
Bewertbar | nein
Spezialität / Hinweis | Systemadministrator:innen schalten den Kursbaustein in der System-Administration ein. frentix empfiehlt den Einsatz nicht.

Mit dem Kursbaustein "Externe Seite" zeigen Sie eine Internetseite in Ihrem Kurs an und nehmen sie ins Kursmenü auf. Die Adresse tragen Sie in der Konfiguration im Tab "Seiteninhalt" ein. Für die Anzeige stehen drei Darstellungen zur Wahl:

  * "Eingebettet (Quelle verborgen)"
  * "Eingebettet (Quelle sichtbar)"
  * "Neues Browser-Fenster (Quelle sichtbar)"

"Quelle" meint die Internetadresse der externen Seite. Bei "Quelle verborgen" ruft OpenOlat die Seite ab und zeigt sie im Kurs, ohne dass Teilnehmende ihre Adresse sehen. Bei "Quelle sichtbar" lädt der Browser der Teilnehmenden die Seite direkt, eingebettet im Kurs oder in einem neuen Fenster. Die Unterschiede im Einzelnen beschreibt der Abschnitt [Darstellung konfigurieren](#display).

![Die eingebettete Webseite erscheint direkt im Kurs unter Titel und Beschreibung, das Kursmenü bleibt daneben sichtbar](assets/course_element_external_page_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Externe Seite aus Sicht der Teilnehmenden · 2026.12.24" }

Verlangt die externe Seite eine Anmeldung, hinterlegen Sie die Zugangsdaten in der Konfiguration, siehe [Seite passwortgeschützt](#password_protected). Diese Option steht bei der Darstellung "Eingebettet (Quelle verborgen)" zur Verfügung.

Typische Anwendungsfälle sind Seiten mit Datenbankabfragen, zum Beispiel ein Literaturrecherche-Tool oder Online-Übungen aus dem Web. Der Kursbaustein bindet externe Seiten über die Protokolle HTTP und HTTPS ein.

!!! warning "frentix empfiehlt, Domänen getrennt zu halten"

    Der Kursbaustein "Externe Seite" zeigt Inhalte einer fremden Domäne innerhalb
    Ihrer OpenOlat-Domäne an. Aus modernen Sicherheitsüberlegungen empfiehlt
    frentix, verschiedene Domänen nicht zu vermischen, und rät deshalb vom
    Einsatz dieses Kursbausteins ab.

    Eine Domäne ist die Internetadresse, unter der eine Seite ausgeliefert wird:
    Ihre OpenOlat-Instanz läuft unter einer eigenen Adresse, die eingebundene
    Seite unter einer anderen.

    Eine separate Adresse für Inhalte ([Inhaltsdomäne](../basic_concepts/Content_Domain.de.md)) nutzt dieser Kursbaustein nicht, auch
    wenn sie eingerichtet ist. Bei "Quelle sichtbar" lädt der Browser der
    Teilnehmenden die fremde Seite direkt von deren Adresse. Bei "Quelle
    verborgen" ruft OpenOlat die Seite ab und liefert sie unter der Adresse
    Ihrer OpenOlat-Instanz aus.

Verweisen Sie stattdessen mit der [Linkliste](Course_Element_Link_List.de.md) auf die Seite. Den Kursbaustein "Externe Seite" schalten Systemadministrator:innen in der System-Administration ein: `Administration > Module > Externe Seite`. Mehr dazu im Administrationshandbuch unter [Modul Externe Seite](../../manual_admin/administration/Modules_External_Page.de.md).

## Tab "Seiteninhalt" konfigurieren

Welche Seite der Kursbaustein zeigt und wie er sie darstellt, legen Sie im Kurseditor fest:<br>
`Kurs > Administration > Kurseditor > Kursbaustein wählen > Tab "Seiteninhalt"`

![Im Tab Seiteninhalt bestimmt das Feld URL, welche Seite erscheint, und die Auswahl darunter, ob sie eingebettet oder in einem neuen Fenster öffnet](assets/course_element_external_page_config_v1_de.png){ class="shadow lightbox" title="Kurseditor, Externe Seite, Tab Seiteninhalt · 2026.12.24" }

#### URL {: #url}

Im Pflichtfeld "URL" geben Sie die Webseite an, auf der die gewünschten externen Inhalte liegen, im Format _https://www.server.com/page.html_.

### Darstellung konfigurieren {: #display}

Im Tab "Seiteninhalt" wählen Sie unter "Darstellung konfigurieren" eine von drei Optionen. Die ersten beiden zeigen die externe Seite in einem iFrame. Das ist ein Rahmen, der eine Webseite innerhalb einer anderen Seite anzeigt.<br>
Ein iFrame eignet sich auch für aufwendige Webseiten: für Seiten, die selbst weitere Seiten in Rahmen einbetten, oder für Seiten mit mathematischen Formeln im Format MathML. Ist die externe Seite grösser als der Rahmen, erhält sie eigene Scrollbalken.

**Eingebettet (Quelle verborgen):** OpenOlat ruft die externe Seite ab und zeigt sie in einem iFrame im Kursfenster an. Wie sich die Bilder, Videos und Links der Seite verhalten, hängt von ihrem Pfad im HTML-Code ab:

- **Relativer Pfad**, zum Beispiel "bilder/foto.png": Der Inhalt erscheint, die Adresse der externen Seite bleibt verborgen.
- **Pfad mit "https://"**: Der Browser der Teilnehmenden lädt den Inhalt direkt unter dieser Adresse. Sie wird dadurch sichtbar.
- **Pfad mit Schrägstrich am Anfang**, zum Beispiel "/bilder/foto.png": Der Browser sucht den Inhalt auf Ihrer OpenOlat-Instanz statt bei der externen Seite. Er fehlt deshalb in der Anzeige.

Pflegen Sie die externe Seite selbst, verwenden Sie in ihrem HTML-Code relative Pfade. Aus "https://www.server.com/bilder/foto.png" oder "/bilder/foto.png" wird "bilder/foto.png", wenn der Ordner "bilder" neben der HTML-Datei liegt. Fehlen Inhalte einer fremden Seite, wählen Sie eine der beiden Darstellungen mit "Quelle sichtbar".

**Eingebettet (Quelle sichtbar):** Der Browser der Teilnehmenden ruft die externe Seite direkt ab und zeigt sie ebenfalls in einem iFrame an. Wer den Quellcode der OpenOlat-Seite ansieht, findet darin die Internetadresse der externen Seite.<br>
**Neues Browser-Fenster (Quelle sichtbar):** Der Kursbaustein zeigt die Schaltfläche "Lerninhalt anzeigen", die die externe Seite in einem neuen Browser-Fenster öffnet.<br>
Bei "Quelle sichtbar" prüfen Sie die Adresse selbst: Klicken Sie auf "Speichern", danach auf "Vorschau anzeigen" und kontrollieren Sie, ob die Seite erscheint. Manche Websites verbieten es, sie in fremde Seiten einzubetten. Bei "Eingebettet (Quelle sichtbar)" bleibt der Bereich dann leer oder zeigt eine Fehlermeldung des Browsers. Wählen Sie in diesem Fall "Neues Browser-Fenster (Quelle sichtbar)".

!!! tip "Wählen Sie die Variante nach Anzeige und Risiko"

    Bei "Eingebettet (Quelle verborgen)" ruft OpenOlat die Seite
    ab. Die externe Seite erhält dabei nur dann Daten über Ihre Teilnehmenden,
    wenn Systemadministrator:innen die [Weitergabe von Daten über Benutzer:innen](../../manual_admin/administration/Modules_External_Page.de.md#data_transfer)
    erlaubt haben. Dann übermittelt OpenOlat Anmeldename, E-Mail, Vorname,
    Nachname und IP-Adresse der Person, die die Seite aufruft. Bei den beiden
    anderen Varianten verbindet sich der Browser der Teilnehmenden direkt mit der
    externen Seite, die dabei die IP-Adresse der Teilnehmenden erhält. Wägen Sie
    Anzeige und Risiko gegeneinander ab und testen Sie die
    Darstellungsmöglichkeiten der Reihe nach, bis die verlinkte Seite wie
    gewünscht angezeigt wird.

#### Meldung "Unerreichbare URL" {: #unreachable_url}

!!! info "Kontakt"

    Soll OpenOlat eine Adresse im lokalen Netz Ihrer Organisation abrufen, wenden Sie sich für die Freigabe an Ihre Organisation.

Die Meldung "Unerreichbare URL" erscheint beim Feld "URL", wenn OpenOlat die externe Seite nicht abrufen kann. Bei der Darstellung "Eingebettet (Quelle verborgen)" prüft OpenOlat das bei jedem Speichern. Es gibt zwei Ursachen:<br>
**Die Seite antwortet nicht:** Öffnen Sie die Adresse in einem neuen Browser-Tab und korrigieren Sie sie bei Bedarf.<br>
**Die Adresse liegt im lokalen Netz Ihrer Organisation:** Sie ist nur im Netz Ihrer Organisation erreichbar, zum Beispiel eine Seite im Intranet. Der Schutz "SSRF-Mitigation" (Server-Side Request Forgery) weist sie ab. Er verhindert, dass jemand über OpenOlat auf interne Dienste Ihrer Organisation zugreift. [:octicons-tag-16:{ title="ab Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310) Steht im Kurs statt der Seite nur "Error", hat der Schutz die Adresse erst beim Aufruf abgewiesen.<br>
Für Seiten im lokalen Netz wählen Sie die Darstellung "Neues Browser-Fenster (Quelle sichtbar)". Dort ruft der Browser der Teilnehmenden die Seite direkt ab. Soll die Seite eingebettet mit verborgener Quelle erscheinen, braucht es eine Ausnahme in der Serverkonfiguration. Was der Schutz im Einzelnen prüft, steht im [Administrationshandbuch unter SSRF-Mitigation](../../manual_admin/administration/Login_Security.de.md#ssrf).

#### Seite passwortgeschützt {: #password_protected}

Diese Option steht nur bei der Darstellung "Eingebettet (Quelle verborgen)" zur Verfügung. Sie passt zu Seiten, deren Webserver beim Aufruf eine Anmeldung über den Browser verlangt (Basic-Authentifizierung). Sie erkennen das daran, dass der Browser beim Öffnen der Seite ein eigenes Anmeldefenster zeigt. Schalten Sie die Option ein, erscheinen die Felder "Anmeldename" und "Passwort". OpenOlat meldet sich mit diesen Zugangsdaten bei jedem Abruf beim Webserver der externen Seite an. Die Zugangsdaten gelten für alle Teilnehmenden gemeinsam. Sie werden unverschlüsselt in der Konfiguration des Kursbausteins gespeichert und sind damit in jeder Kurskopie und in jedem Kursexport enthalten. Tragen Sie hier keine persönlichen Zugangsdaten ein.


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Andere >](Course_Elements/Other/index.de.md)<br>
[Inhaltsdomäne >](../basic_concepts/Content_Domain.de.md)<br>
[Kursbaustein "Linkliste" >](Course_Element_Link_List.de.md)<br>
[Modul Externe Seite >](../../manual_admin/administration/Modules_External_Page.de.md)<br>
[Administrationshandbuch: Sicherheit >](../../manual_admin/administration/Login_Security.de.md)

**Weiterführend**<br>
[Kursbaustein "HTML-Seite" >](Course_Element_HTML_Page.de.md)<br>
[Kursbaustein "LTI-Seite" >](Course_Element_LTI_Page.de.md)

[Zum Seitenanfang ^](#external_page)
