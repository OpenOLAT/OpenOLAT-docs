# Projekte: Mitgliederverwaltung {: #member_management}

Projektbesitzer:innen, Projektleiter:innen und das Projektbüro nehmen Mitglieder in ein Projekt auf und verwalten sie. Wer ein Projekt für sich anlegt, ist automatisch Projektbesitzer:in.

Sie öffnen die Mitgliederverwaltung im Projekt über das 3-Punkte-Menü rechts oben: `Projekte > Segment "Meine Projekte" > Projekt wählen > 3-Punkte-Menü > "Mitgliederverwaltung"`.

![Weg zur Mitgliederverwaltung: Segment Meine Projekte, das geöffnete Projekt und im 3-Punkte-Menü rechts oben der Eintrag Mitgliederverwaltung](assets/project_member_management_open_v1_de.png){ class="shadow lightbox" title="3-Punkte-Menü eines Projekts im Segment Meine Projekte · 2026.12.18" }

Die Mitgliederverwaltung zeigt alle Mitglieder mit ihrer Rolle. Weitere Personen nehmen Sie mit dem Button "Mitglieder hinzufügen" auf.

![Mitgliederliste eines Projekts mit der Rolle jedes Mitglieds und dem Button Mitglieder hinzufügen, mit dem Sie weitere Personen aufnehmen](assets/project_member_management_members_v1_de.png){ class="shadow lightbox" title="Seite Mitgliederverwaltung eines Projekts · 2026.12.18" }

!!! info "Wichtig"

    Das Segment "Administration" im Bereich Projekte sehen Administrator:innen und Projektverwalter:innen.

[Zum Seitenanfang ^](#member_management)

---


## Externe Mitglieder {: #external}

Sollen auch Personen im Projekt mitarbeiten, die nicht in OpenOlat als Benutzer:innen registriert sind, laden Sie sie als externe Mitglieder ein: In der Mitgliederverwaltung wählen Sie im Pulldown des Buttons "Mitglieder hinzufügen" die Option "Externe Mitglieder einladen". Die eingeladene Person erhält eine E-Mail mit einem Link. Öffnet sie den Link, führt ein Assistent sie zuerst durch die Registrierung, danach ist sie angemeldet. Ihr Konto gilt standardmässig 180 Tage ab dem Tag der Einladung.

![Pulldown des Buttons Mitglieder hinzufügen mit der Option Externe Mitglieder einladen, über die Sie Personen ohne OpenOlat-Konto einladen](assets/project_member_management_invite_external_v1_de.png){ class="shadow lightbox" title="Button Mitglieder hinzufügen in der Mitgliederverwaltung eines Projekts · 2026.12.18" }

!!! info "Wichtig"

    "Externes Mitglied" ist keine OpenOlat-Rolle. Ein externes Mitglied kann alle Rollen erhalten, ausser Besitzer:in (Rolle, mit der das ganze Projekt gelöscht werden kann).

[Zum Seitenanfang ^](#member_management)

---


## Rollen {: #roles}

|    | Projekt| Objekte im Projekt | Mitglieder verwalten | externe Mitglieder verwalten |
| ------------------------------------------------------------- | :--------------: | :--------------: | :--------------: | :--------------: |
|                                                                                       |
|**Besitzer:in (Projektbesitzer:in)** | anlegen, bearbeiten, abschliessen, löschen | anlegen, bearbeiten, löschen | anlegen, bearbeiten, löschen, kann Leitungsrolle vergeben | anlegen, bearbeiten, löschen |
|**Leiter:in (Projektleiter:in)**| bearbeiten, abschliessen | anlegen, bearbeiten, abschliessen, löschen | anlegen, bearbeiten, löschen, kann Leitungsrolle vergeben | anlegen, bearbeiten, löschen |
|**Projektbüro** | bearbeiten, abschliessen | anlegen, bearbeiten, löschen | anlegen, bearbeiten, löschen, kann Leitungsrolle vergeben | anlegen, bearbeiten, löschen |
|**Teilnehmer:in (Projektmitarbeiter:in)**              | nur lesen | anlegen, bearbeiten, eigene löschen            | :material-cancel: |     :material-cancel:    |
|**Business-Analyst:in / Lieferant:in**         | nur lesen           | anlegen, bearbeiten, eigene löschen | :material-cancel:| :material-cancel: |
|**Sponsor:in / Auftraggeber:in**          | nur lesen           | nur lesen | :material-cancel: | :material-cancel: |
|**Lenkungsausschuss**         | nur lesen          | nur lesen | :material-cancel:| :material-cancel: |
| Rollen, die über mehrere Projekte hinweg agieren können:                                                                                                   |
|**Projektverwalter:in**                                        | anlegen, bearbeiten, abschliessen, löschen, Segment "Administration" im Bereich Projekte      | sieht keine Inhalte | anlegen, bearbeiten, löschen, kann Leitungsrolle vergeben | anlegen, bearbeiten, löschen  |
|**Administrator:in**                                         | anlegen, bearbeiten, abschliessen, löschen, Segment "Administration" im Bereich Projekte      | hat nur Einblick in ein Projekt, wenn auch Mitglied*       | anlegen, bearbeiten, löschen, kann Leitungsrolle vergeben | anlegen, bearbeiten, löschen  |


*Administrator:innen können sich zwar selbst zum Mitglied machen, aber das ist dann protokolliert. Auf diese Art soll missbräuchlicher Zugriff eingedämmt werden.

[Zum Seitenanfang ^](#member_management)

---


## Weiterführende Informationen {: #further_information}

[Projekte: Überblick >](Project_Overview/index.de.md)<br>
[Projekte - Administration >](Project_Admin.de.md)<br>
[Modul Projekte >](../../manual_admin/administration/Modules_Projects.de.md)

[Zum Seitenanfang ^](#member_management)

