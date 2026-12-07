# Echtheit eines Badges prüfen {: #verification}

Jemand legt Ihnen einen Badge vor, etwa in einer Bewerbung, und Sie möchten sicher sein, dass er echt ist und nicht verändert wurde. OpenOlat prüft eine Badge-Datei und zeigt, ob der Badge rechtmässig vergeben wurde.

Die Prüfung in OpenOlat führen Systemadministrator:innen in der System-Administration durch:

1. Öffnen Sie `Administration > e-Assessment > OpenBadges > Tab "Verifizierung"`.
2. Laden Sie die Badge-Datei hoch oder ziehen Sie sie per Drag and Drop in das Feld. Die Badge-Datei ist die Bilddatei im Format PNG oder SVG, die eine Person mit "Badge herunterladen" gespeichert hat. Sie enthält die Angaben des Badges.
3. Klicken Sie auf "Badge verifizieren".

OpenOlat zeigt das Ergebnis unter "Verifizierungs-Bericht". Die Einzelheiten beschreibt das Administrationshandbuch unter [e-Assessment Administration: OpenBadges](../../../manual_admin/administration/e-Assessment_openBadges.de.md#verification).

Sind Sie nicht Systemadministrator:in, wenden Sie sich mit der Badge-Datei an die Administration Ihrer OpenOlat-Instanz. Ohne Datei hilft der öffentliche Link des Badges: Die öffentliche Seite zeigt die Angaben des Badges, bei einem digital signierten Badge mit dem Abzeichen "Verifiziert".

[Zum Seitenanfang ^](#verification)

---

## Digital signierte Badges [:octicons-tag-16:{ title="ab Release 20.1 (OO-8288)" }](https://track.frentix.com/issue/OO-8288) {: #signed}

Standard ist die hostbasierte Prüfung: Sie holt die Angaben des Badges bei der OpenOlat-Instanz ab, die ihn vergeben hat. Zusätzlich lassen sich Badges digital signieren. Die Signatur belegt, dass der Badge von Ihrer OpenOlat-Instanz stammt und unverändert ist. Ein digital signierter Badge zeigt unter "Meine Badges" und auf seiner öffentlichen Seite das Abzeichen "Verifiziert".

Ob neue Badges signiert werden, legen Systemadministrator:innen in der System-Administration fest, unter `Administration > e-Assessment > OpenBadges > Tab "Konfiguration"` bei "Verifizierung".

[Zum Seitenanfang ^](#verification)

---

## Weiterführende Informationen {: #further_information}

[e-Assessment Administration: OpenBadges >](../../../manual_admin/administration/e-Assessment_openBadges.de.md)<br>
[Badges >](index.de.md)<br>
[Vergebene Badges ansehen >](View_Awarded_Badges.de.md)

[Zum Seitenanfang ^](#verification)
