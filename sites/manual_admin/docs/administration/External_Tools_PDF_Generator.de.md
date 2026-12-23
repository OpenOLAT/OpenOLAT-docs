# Externe Werkzeuge: PDF Generator [:octicons-tag-16:{ title="ab Release 13.2 (OO-3784)" }](https://track.frentix.com/issue/OO-3784){:target="_blank"} {: #pdf_generator}

Damit Benutzer:innen zum Beispiel ihre Testresultate als PDF erhalten, binden Sie hier einen PDF-Dienst an.

In OpenOlat können an verschiedenen Orten PDFs erzeugt werden, z.B. Zertifikate aus HTML-Vorlagen, Testresultate, Mitgliederlisten, [Infoseiten von Lernressourcen und Durchführungen](../../manual_user/learningresources/General_Functions_Infopage/Download_PDF.de.md#print) oder ähnliches.
Diese Funktionen stehen nur zur Verfügung, wenn in der System-Administration unter `Administration > Externe Werkzeuge > PDF Generator` der Schalter "PDF Dienst" eingeschaltet und unter "Generator" ein Dienst konfiguriert ist. Fehlen Zertifikate aus HTML-Vorlagen, prüfen Sie zuerst diese beiden Einstellungen. Ohne PDF-Dienst fehlt auf der Infoseite die Schaltfläche "Als PDF herunterladen". [:octicons-tag-16:{ title="ab Release 21.1 (OO-9299)" }](https://track.frentix.com/issue/OO-9299){:target="_blank"}

[Zum Seitenanfang ^](#pdf_generator)


## Gotenberg (empfohlen) [:octicons-tag-16:{ title="ab Release 17.2.4 (OO-6886)" }](https://track.frentix.com/issue/OO-6886){:target="_blank"} {: #gotenberg}

Gotenberg ist ein PDF Generator, der auf Google Chrome oder Chromium und Docker basiert.

Mehr Informationen zu Gotenberg finden Sie auf [Gotenberg](https://gotenberg.dev/docs/getting-started/introduction) und [GitHub](https://github.com/gotenberg/gotenberg).

Wie Sie den PDF-Dienst Gotenberg installieren und konfigurieren, erfahren Sie im [Installationshandbuch](../installation/gotenbergPdf.md).

[Zum Seitenanfang ^](#pdf_generator)


## Athena PDF (veraltet) {: #athena}

[AthenaPDF](https://www.athenapdf.com) ist ein
PDF Generator, der auf Electron und Docker basiert. Diese Implementation
benutzt die Micro-Service-Variante.

Mehr Informationen zu AthenaPDF finden Sie unter
[GitHub](https://github.com/arachnys/athenapdf/tree/master/weaver).

Wie Sie den PDF-Dienst AthenaPDF installieren und konfigurieren, erfahren Sie im [Installationshandbuch](../installation/athenaPdf.md).

[Zum Seitenanfang ^](#pdf_generator)


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Infoseite: Als PDF herunterladen >](../../manual_user/learningresources/General_Functions_Infopage/Download_PDF.de.md)<br>
[Website Gotenberg >](https://gotenberg.dev/docs/getting-started/introduction)<br>
[GitHub: Gotenberg >](https://github.com/gotenberg/gotenberg)<br>
[Install Gotenberg PDF >](../installation/gotenbergPdf.md)<br>
[Website AthenaPDF >](https://www.athenapdf.com)<br>
[GitHub: AthenaPDF >](https://github.com/arachnys/athenapdf/tree/master/weaver)<br>
[Install AthenaPDF >](../installation/athenaPdf.md)

**Weiterführend**<br>
[Externe Werkzeuge: Übersicht >](External_Tools_-_Administration/index.de.md)<br>
[e-Assessment Administration: Zertifikate >](e-Assessment_Certificates.de.md)

[Zum Seitenanfang ^](#pdf_generator)
