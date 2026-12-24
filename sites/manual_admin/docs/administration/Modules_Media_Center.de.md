# Modul Media Center {: #module_media_center}

## Steckbrief

Name | Media Center
---------|----------
Verfügbar seit | Release 18.0 (2023)
Steuert | Lizenzpflicht, Taxonomien und Freigaben der Medien im [Media Center](../../manual_user/personal_menu/Media_Center.de.md)

## Wozu dient das Modul "Media Center"? {: #purpose}

Im Media Center legen alle Personen ihre Medien ab und verwenden sie in Seiten, Formularen und Portfolios wieder. Mit diesem Modul legen Sie fest, ob neue Medien eine Lizenzangabe brauchen, aus welchen Taxonomien Medien ihre Fachbereiche erhalten und auf welchen Wegen welche Rollen Medien freigeben dürfen.

Systemadministrator:innen konfigurieren das Media Center in der System-Administration unter:<br>
`Administration > Module > Media Center`

![Weg zum Modul Media Center über die Einträge Module und Media Center, rechts alle Einstellungen auf einer Seite: Lizenzen, Taxonomie und Freigaben](assets/modules_media_center_admin_v3_de.png){ class="shadow lightbox" title="Modul Media Center in der System-Administration · 2026.12.22" }

Die Quota (Speicherplatz) des Media Centers stellen Sie in der System-Administration ein, unter:<br>
`Administration > Core-Konfiguration > Dateien und Ordner > Segment "Quotas"`

Siehe auch [Dateien und Ordner](Files_and_Folders.de.md#files_and_folders_quotas).<br>
[Zum Seitenanfang ^](#module_media_center)

---

## Lizenzen {: #licences}

Wer sicherstellen will, dass jedes neue Medium im Media Center eine Lizenzangabe trägt, macht die Lizenz hier zum Pflichtfeld. Dazu aktivieren Sie die Checkbox "Lizenzprüfung bei neuen Medien erzwingen". Sie wirkt, wenn in der System-Administration unter `Administration > Core-Konfiguration > Lizenzen` bei "Lizenzen aktivieren in" das Media Center ausgewählt ist.

[Mehr zur Verwendung von Lizenzen >](Licenses.de.md)<br>
[Zum Seitenanfang ^](#module_media_center)

---


## Taxonomie {: #taxonomy}

Damit sich Medien im Media Center nach Fächern ordnen und filtern lassen, erhalten sie Fachbereiche: Taxonomieebenen aus den Taxonomien, die das Media Center verwendet. Das Feld dafür heisst in den Metadaten eines Mediums "Themen/Fachbereiche". Da OpenOlat mehrere Taxonomien nebeneinander verwalten kann, legen Systemadministrator:innen im Abschnitt "Taxonomie" im Feld "Verknüpfte Taxonomien" fest, welche Taxonomien das Media Center verwendet. Ist dort keine Taxonomie ausgewählt, verwendet das Media Center die Taxonomien, die in der System-Administration unter `Administration > Module > Lernressource` im Feld "Taxonomie" ausgewählt sind. Ist auch dort keine ausgewählt, stehen im Media Center keine Fachbereiche zur Wahl.

Dieselben Taxonomien gelten an drei Stellen: im Feld "Themen/Fachbereiche", im Filter "Fachbereich Pfade" des Media Centers und bei der KI, wenn sie einem Bild einen Fachbereich vorschlägt. Was die KI dafür voraussetzt, beschreibt die Seite [Modul Taxonomie](Modules_Taxonomy.de.md#ai_matching).

Weitere Informationen finden Sie auf der Seite [Modul Taxonomie](Modules_Taxonomy.de.md). Wie die Bereiche ihre Taxonomie wählen, erklärt die Seite [Taxonomie: Bereiche](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.de.md) im Benutzerhandbuch.

[Zum Seitenanfang ^](#module_media_center)

---


## Freigaben [:octicons-tag-16:{ title="ab Release 18.1 (OO-7274)" }](https://track.frentix.com/issue/OO-7274) {: #shares}

Werden Inhalte im Media Center abgelegt, können sie zur Verwendung durch andere freigegeben werden. Welche Freigabemöglichkeiten den Autor:innen und anderen Rollen zur Verfügung stehen, legen Systemadministrator:innen im Abschnitt "Freigaben" fest.

Für "Mit Benutzer:in", "Mit Gruppe" und "Mit Kurs" wählen Sie jeweils "Alle" oder "Rollenspezifisch". Mit "Alle" dürfen alle Benutzer:innen auf diesem Weg freigeben, auch ohne zusätzliche Rolle. Mit "Rollenspezifisch" wählen Sie die Rollen Autor:in, Lernressourcenverwalter:in und Administrator:in einzeln aus. "Mit Organisation" steht nur den Rollen Lernressourcenverwalter:in und Administrator:in offen, die Sie dort einzeln auswählen.


| Meine Rolle           | Wenn "Mit Benutzer:in"<br>durch Admins erlaubt wurde | Wenn "Mit Kurs"<br>durch Admins erlaubt wurde | Wenn "Mit Gruppe"<br> durch Admins erlaubt wurde | Wenn "Mit Organisation"<br> durch Admins erlaubt wurde |
| ----------------- | ---------------------| ------ | ------ | ------------ |
| Ich bin Benutzer:in (ohne zusätzliche Rollen)| Ich kann Mitbenutzer:innen Zugriff geben, wenn sie zu Organisationseinheiten gehören, in denen sie zur Nutzung des Media Centers berechtigt sind. | Ich kann Mitbenutzer:innen in allen Kursen Zugriff geben, wenn sie dort Besitzer:in sind. | Ich kann Mitbenutzer:innen in allen Gruppen Zugriff geben, wenn die Mitbenutzer:innen Gruppenmitglieder sind. | Teilen/Freigabe von Mediendateien ist nicht möglich |
| Ich bin Autor:in | Ich kann Mitbenutzer:innen Zugriff geben, wenn sie zu Organisationseinheiten gehören, in denen sie zur Nutzung des Media Centers berechtigt sind. | Ich kann Mitbenutzer:innen in allen Kursen Zugriff geben, wenn sie dort Besitzer:in sind. | Ich kann Mitbenutzer:innen in allen Gruppen Zugriff geben, wenn die Mitbenutzer:innen Gruppenmitglieder sind. | Teilen/Freigabe von Mediendateien ist nicht möglich |
| Ich bin Lernressourcenverwalter:in | Ich kann Mitbenutzer:innen Zugriff geben, wenn sie zu Organisationseinheiten gehören, in denen sie zur Nutzung des Media Centers berechtigt sind. | Ich kann Mitbenutzer:innen in allen Kursen ihrer Organisationseinheiten Zugriff geben, wenn sie dort berechtigt sind, das Media Center zu nutzen. | Ich kann Mitbenutzer:innen in allen Gruppen Zugriff geben, wenn die Mitbenutzer:innen Gruppenmitglieder sind. | Ich kann Mitbenutzer:innen aus allen Organisationseinheiten Zugriff geben, wenn sie dort berechtigt sind, das Media Center zu nutzen. |
| Ich bin Administrator:in  | Ich kann Mitbenutzer:innen Zugriff geben, wenn sie zu Organisationseinheiten gehören, in denen sie zur Nutzung des Media Centers berechtigt sind.| Ich kann Mitbenutzer:innen in allen Kursen ihrer Organisationseinheiten Zugriff geben, wenn sie dort berechtigt sind, das Media Center zu nutzen. | Ich kann Mitbenutzer:innen in allen Gruppen Zugriff geben. | Ich kann Mitbenutzer:innen aus allen Organisationseinheiten Zugriff geben, wenn sie dort berechtigt sind, das Media Center zu nutzen. |


[Zum Seitenanfang ^](#module_media_center)

---


## Weiterführende Informationen {: #further_information}

[Dateien und Ordner >](Files_and_Folders.de.md)<br>
[Lizenzen >](Licenses.de.md)<br>
[Modul Taxonomie >](Modules_Taxonomy.de.md)<br>
[Taxonomie: Bereiche >](../../manual_user/basic_concepts/Taxonomy_Concept/Taxonomy_Areas.de.md)<br>
[Media Center: Konzept >](../../manual_user/basic_concepts/Media_Center_Concept/index.de.md)<br>
[Persönliche Werkzeuge: Das Media Center >](../../manual_user/personal_menu/Media_Center.de.md)<br>
[Kontoeinstellungen verwalten >](../usermanagement/Configure_User.de.md)

[Zum Seitenanfang ^](#module_media_center)
