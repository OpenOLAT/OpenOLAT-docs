# Externe Werkzeuge: edu-sharing {: #edusharing}

Sollen Autor:innen Lerninhalte aus der Bildungscloud edu-sharing in ihre Kurse einbinden, richten Sie die Anbindung einmal für alle Kurse ein. edu-sharing vernetzt Lernplattformen: Lerninhalte, Metadaten und Werkzeuge sind darüber auffindbar und in allen angeschlossenen Systemen nutzbar. Systemadministrator:innen schalten das Modul ein und geben den Kursbaustein "edu-sharing" frei, in der System-Administration unter:<br>
`Administration > Externe Werkzeuge > edu-sharing`

OpenOlat unterstützt edu-sharing 8.x und 9.x sowie edu-sharing 10 ab Version 10.0.6. Welche Version angebunden ist, erkennt OpenOlat selbst, siehe [Version prüfen und Verbindung testen](#edusharing_version).

Sie richten die Anbindung in vier Schritten ein. Mit dem Schlüssel aus Schritt 2 weist sich OpenOlat bei edu-sharing aus, mit dem Schlüssel aus Schritt 3 verschlüsselt OpenOlat die Kennung der Person, die einen Inhalt öffnet.

1. Schalten Sie das Modul "edu-sharing" und darunter den "Kursbaustein" ein. Geben Sie die URL des edu-sharing-Servers, die Application ID, unter der edu-sharing Ihr OpenOlat führt, und als Host die IP-Adresse Ihres OpenOlat ein. Speichern Sie.
2. Klicken Sie auf "Schlüssel generieren" und speichern Sie.
3. Klicken Sie auf "Importieren" und speichern Sie. OpenOlat holt den öffentlichen Schlüssel von edu-sharing über die gespeicherte URL und trägt ihn ein.
4. Binden Sie OpenOlat in edu-sharing als Applikation an. Dafür braucht edu-sharing die URL mit den Metadaten von OpenOlat. Ersetzen Sie `your.openolat.domain` durch die Adresse Ihres OpenOlat:<br>
    `https://your.openolat.domain/olat/edusharing/metadata`

Wie Autor:innen die Inhalte im Kurs einbinden, steht im Benutzerhandbuch: [Kursbaustein "edu-sharing"](../../manual_user/learningresources/Course_Element_edu_Sharing.de.md)

[Zum Seitenanfang ^](#edusharing)


## Version prüfen und Verbindung testen [:octicons-tag-16:{ title="ab Release 21.2 (OO-9614)" }](https://track.frentix.com/issue/OO-9614){:target="_blank"} {: #edusharing_version}

Nach der Einrichtung und nach jedem Update von edu-sharing kontrollieren Sie hier, ob OpenOlat und edu-sharing zusammenarbeiten. Sie sehen die erkannte Version und testen die Verbindung mit einem Klick, unter:<br>
`Administration > Externe Werkzeuge > edu-sharing`

Von der Version hängt die Signatur ab, mit der sich OpenOlat bei edu-sharing ausweist. OpenOlat wählt das passende Verfahren selbst: SHA512withRSA bei edu-sharing 10, SHA1withRSA bei edu-sharing 8.x und 9.x. Nur mit dem passenden Verfahren nimmt edu-sharing die Anfragen an. Dann können Autor:innen Inhalte auswählen, und Kurse zeigen sie an.

Damit OpenOlat die Version erkennt, muss die URL gespeichert sein und der OpenOlat-Server den edu-sharing-Server erreichen. Das Ergebnis steht im Feld "Version von edu-sharing" unter dem Feld "URL":

| Anzeige im Feld | Bedeutung |
|---|---|
| Versionsnummer, "Signatur SHA512withRSA" | OpenOlat hat edu-sharing 10 erkannt. |
| Versionsnummer, "Signatur SHA1withRSA" | OpenOlat hat edu-sharing 8.x oder 9.x erkannt. Läuft bei Ihnen inzwischen edu-sharing 10, klicken Sie auf "Version prüfen". |
| "Nicht erkannt, Signatur SHA1withRSA wird verwendet" | OpenOlat hat vom edu-sharing-Server keine Versionsangabe erhalten. Kontrollieren Sie, ob die URL stimmt und ob der OpenOlat-Server den edu-sharing-Server erreicht. Klicken Sie danach auf "Version prüfen". Mit edu-sharing 10 funktioniert die Anbindung erst, wenn OpenOlat die Version erkannt hat. |

![Drei Fälle nach der Anfrage beim edu-sharing-Server: Signaturverfahren gemeldet, nur Version gemeldet, keine Antwort](assets/admin_external_tools_edusharing_version_signature_v1_de.svg){ class="shadow lightbox" title="Versionserkennung und Signatur bei edu-sharing · 2026.12.22" }

Drei Buttons fragen die Version neu ab:

- **"Version prüfen"** unter dem Feld fragt die Version bei der gespeicherten URL ab.
- **"Speichern"** übernimmt Ihre Einstellungen und prüft danach die Version. Klicken Sie darauf, wenn Sie die URL geändert haben.
- **"Test"** am Ende des Formulars prüft die Version und meldet Sie danach mit Ihrem OpenOlat-Konto bei edu-sharing an. Funktioniert die Verbindung, erscheint "Die Anmeldung bei edu-sharing war erfolgreich." Erscheint "Die Anmeldung bei edu-sharing war nicht erfolgreich.", kontrollieren Sie zuerst das Feld "Version von edu-sharing" und danach die vier Schritte der Einrichtung.

!!! warning "Nach dem Update auf edu-sharing 10: Version prüfen"

    Klicken Sie nach dem Update auf "Version prüfen" und kontrollieren Sie, dass das Feld "Version von edu-sharing" den Text "Signatur SHA512withRSA" zeigt. OpenOlat merkt sich die erkannte Version und signiert bis zur nächsten Prüfung oder bis zum nächsten Neustart weiter mit SHA1withRSA. Bis dahin zeigen Kurse keine edu-sharing-Inhalte.

    Läuft OpenOlat auf mehreren Servern, erkennt jeder OpenOlat-Server die neue Version erst nach "Version prüfen" auf diesem Server oder nach einem Neustart.

!!! info "edu-sharing 10 braucht den Rendering-Service RS1"

    Der klassische Rendering-Service von edu-sharing (RS1) ist der Dienst, über den OpenOlat die Inhalte im Kurs anzeigt. Er muss auch mit edu-sharing 10 installiert bleiben. Klären Sie das vor dem Update mit der Stelle, die Ihren edu-sharing-Server betreibt, und ebenso, wenn Kurse trotz "Signatur SHA512withRSA" keine Inhalte zeigen.

[Zum Seitenanfang ^](#edusharing)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbaustein "edu-sharing" >](../../manual_user/learningresources/Course_Element_edu_Sharing.de.md)

**Weiterführend**<br>
[Externe Werkzeuge: Übersicht >](External_Tools_-_Administration/index.de.md)<br>
[Website edu-sharing >](https://edu-sharing.com/)

[Zum Seitenanfang ^](#edusharing)
