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

Für Seiten, die eine Authentifizierung erfordern und deren Quelle verborgen ist, können Sie "Seite passwortgeschützt" aktivieren und die notwendigen Zugangsdaten eintragen, siehe [Seite passwortgeschützt](#password_protected).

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

Im Tab "Seiteninhalt" legen Sie fest, welche Seite der Kursbaustein zeigt und wie er sie Ihren Teilnehmenden darstellt.

#### URL {: #url}

Im Pflichtfeld "URL" geben Sie die Webseite an, auf der die gewünschten externen Inhalte liegen, im Format _https://www.server.com/page.html_.

#### Darstellung konfigurieren {: #display}

Für die Darstellung wählen Sie eine von drei Optionen. Die ersten beiden zeigen die Seite in einem «iframe».<br>
Eingebettete Frames («iframe») verhalten sich wie eigene Browser-Fenster, die jedoch Bestandteil der HTML-Seite des Ursprungsfensters sind.<br>
Vorteil von «iframe»: Sie können beliebige Inhalte (komplexe Webseiten in verschachtelten Frames, mathML etc.) in OpenOlat anzeigen lassen.<br>
Nachteil von «iframe»: Die Inhalte erscheinen unter Umständen mit eigenen Scroll-Balken.<br>
**Eingebettet (Quelle verborgen):** OpenOlat ruft die externe Seite ab und zeigt sie in einem sog. «iframe» im Kursfenster an. Die Internet-Adresse der externen Seite ist für Teilnehmende nicht sichtbar. Damit die Seite vollständig auf diesem Weg angezeigt wird, dürfen die eingebundenen HTML-Seiten Ressourcen wie Bilder, Videos oder Links nur mit relativen Pfaden wie "bilder/foto.png" ansprechen. Inhalte hinter absoluten Pfaden wie "https://..." oder hinter Pfaden, die mit einem Schrägstrich beginnen, wie "/public", lädt der Browser der Teilnehmenden direkt bei der externen Seite; deren Adresse wird dabei sichtbar.<br>
Bei dieser Option ruft OpenOlat die Adresse beim Speichern testweise auf. Erreicht OpenOlat die Seite nicht, erscheint beim Feld "URL" die Meldung "Unerreichbare URL". Ursache ist entweder eine Seite, die nicht antwortet, oder eine Adresse im lokalen Netz, die der Schutz "SSRF-Mitigation" der System-Administration abweist. Weist der Schutz die Adresse erst beim Aufruf im Kurs ab, zeigt der Kursbaustein statt der Seite nur "Error". Eine Adresse aus dem lokalen Netz lässt sich nur über eine Ausnahme in der Serverkonfiguration freigeben, siehe [Sicherheit](../../manual_admin/administration/Login_Security.de.md#ssrf). [:octicons-tag-16:{ title="ab Release 21.1 (OO-9310)" }](https://track.frentix.com/issue/OO-9310)<br>
**Eingebettet (Quelle sichtbar):** Der Browser der Teilnehmenden ruft die externe Seite direkt ab und zeigt sie ebenfalls in einem «iframe» an. Wer den Quellcode der OpenOlat-Seite ansieht, findet darin die Internet-Adresse der externen Seite. OpenOlat ruft die Adresse beim Speichern nicht auf.<br>
**Neues Browser-Fenster (Quelle sichtbar):** Der Kursbaustein zeigt eine Schaltfläche, die die externe Seite in einem neuen Browser-Fenster öffnet. OpenOlat ruft die Adresse beim Speichern nicht auf.

!!! tip "Wählen Sie die Variante nach Anzeige und Risiko"

    Die drei Varianten unterscheiden sich nicht nur darin, wie die Seite
    angezeigt wird. Bei "Eingebettet (Quelle verborgen)" ruft OpenOlat die Seite
    ab. Die externe Seite erhält dabei nur dann Daten über Ihre Teilnehmenden,
    wenn Systemadministrator:innen die [Weitergabe von Daten über Benutzer:innen](../../manual_admin/administration/Modules_External_Page.de.md#data_transfer)
    erlaubt haben. Dann übermittelt OpenOlat Anmeldename, E-Mail, Vorname,
    Nachname und IP-Adresse der Person, die die Seite aufruft. Bei den beiden
    anderen Varianten verbindet sich der Browser der Teilnehmenden direkt mit der
    externen Seite, die dabei die IP-Adresse der Teilnehmenden erhält. Wägen Sie
    Anzeige und Risiko gegeneinander ab und testen Sie die
    Darstellungsmöglichkeiten der Reihe nach, bis die verlinkte Seite wie
    gewünscht angezeigt wird.

#### Seite passwortgeschützt {: #password_protected}

Diese Option steht nur bei der Darstellung "Eingebettet (Quelle verborgen)" zur Verfügung. Sie passt zu Seiten, deren Webserver beim Aufruf eine Anmeldung über den Browser verlangt (Basic-Authentifizierung). Schalten Sie die Option ein, erscheinen die Felder "Anmeldename" und "Passwort". OpenOlat meldet sich mit diesen Zugangsdaten bei jedem Abruf beim Webserver der externen Seite an. Die Zugangsdaten gelten für alle Teilnehmenden gemeinsam. Sie werden unverschlüsselt in der Konfiguration des Kursbausteins gespeichert und sind damit in jeder Kurskopie und in jedem Kursexport enthalten. Tragen Sie hier keine persönlichen Zugangsdaten ein.


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Andere >](Course_Elements/Other/index.de.md)<br>
[Inhaltsdomäne >](../basic_concepts/Content_Domain.de.md)<br>
[Kursbaustein "Linkliste" >](Course_Element_Link_List.de.md)<br>
[Modul Externe Seite >](../../manual_admin/administration/Modules_External_Page.de.md)<br>
[Sicherheit >](../../manual_admin/administration/Login_Security.de.md)

**Weiterführend**<br>
[Kursbaustein "HTML-Seite" >](Course_Element_HTML_Page.de.md)<br>
[Kursbaustein "LTI-Seite" >](Course_Element_LTI_Page.de.md)

[Zum Seitenanfang ^](#external_page)
