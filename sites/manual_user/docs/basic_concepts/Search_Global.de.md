# Globale Suche {: #search_global}

Mit der globalen Suche finden Sie einen Begriff in ganz OpenOlat, auch im Text von Dokumenten. Sie öffnen sie über das Lupen-Symbol oben rechts in der Hauptnavigation.

Klicken Sie auf das Lupen-Symbol, geben Sie im aufgeklappten Feld einen Suchbegriff ein und bestätigen Sie mit der Eingabetaste oder mit einem Klick auf die Lupe rechts im Feld. Damit starten Sie die [Volltextsuche](Search_General/index.de.md#full_text_search): Die Treffer erscheinen im Dialog "Volltextsuche".

![Aufgeklapptes Suchfeld unter dem Lupen-Symbol der Hauptnavigation: Hier geben Sie den Suchbegriff ein und starten die Suche mit der Lupe rechts im Feld](assets/search_global_v2_de.png){ class="shadow lightbox" title="Hauptnavigation oben rechts · 2026.11.30" }


## Suchergebnisse [:octicons-tag-16:{ title="ab Release 20.1 (OO-8767)" }](https://track.frentix.com/issue/OO-8767) {: #search_results}

Die Suche findet, was OpenOlat in den Suchindex aufgenommen hat. Die Suchergebnisse zeigen davon nur Inhalte, auf die Sie zugreifen dürfen:

* Inhalte und Dokumente aus Kursen, in denen Sie Mitglied sind und auf die Sie als Kursmitglied Zugriff haben
* Inhalte und Dokumente aus Kursen, die unter `Kurs > Administration > Einstellungen > Freigabe` wie folgt freigegeben sind: "Ohne Buchung" oder "Frei verfügbar", siehe [Zugangskonfiguration / Freigabe](../learningresources/Access_configuration.de.md)
* Inhalte und Dokumente aus Gruppen, in denen Sie Mitglied sind
* Dokumente aus dem Dokumentenpool und der Bibliothek, auf die Sie Zugriff haben

Personendaten wie Profile, Visitenkarten oder persönliche Ordner nimmt OpenOlat nicht in den Suchindex auf, sie erscheinen deshalb nicht in den Suchergebnissen.


## Aktivierung {: #activation}

!!! info "Kontakt"

    Für eine Änderung wenden Sie sich an Ihre Organisation.

Das Lupen-Symbol erscheint, wenn die Suche für Ihre OpenOlat-Instanz eingeschaltet ist. Eingeschaltet wird die Suche in der Serverkonfiguration von OpenOlat; eine Änderung gilt erst ab dem nächsten Neustart. Wie OpenOlat den Suchindex aufbaut, legen Systemadministrator:innen in der System-Administration fest: `Administration > Core-Konfiguration > Volltextsuche`, siehe [Core-Konfiguration: Übersicht](../../manual_admin/administration/Core_functions/index.de.md).


## Weiterführende Informationen {: #further_information}

[Allgemeines zur Suche >](Search_General/index.de.md)<br>
[Zugangskonfiguration / Freigabe >](../learningresources/Access_configuration.de.md)<br>
[Core-Konfiguration: Übersicht >](../../manual_admin/administration/Core_functions/index.de.md)<br>
[Lokale Suche >](Search_Local.de.md)<br>
[Personensuche >](Search_Person.de.md)<br>
[Suche in einem Kurs >](Search_in_Course.de.md)<br>
[Suche im File Hub >](Search_in_FileHub.de.md)

[Zum Seitenanfang ^](#search_global)
