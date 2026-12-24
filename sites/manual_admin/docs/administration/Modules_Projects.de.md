# Modul Projekte {: #module_projects}

## Steckbrief

Name | Projekte
---------|----------
Verfügbar seit | Release 18.0 (OO-6845)
Voreinstellung | eingeschaltet
Steuert | Den Bereich "Projekte" in der Hauptnavigation: [Projekte: Überblick](../../manual_user/area_modules/Project_Overview/index.de.md)

## Wozu dient das Modul "Projekte"? {: #purpose}

Im Bereich "Projekte" dokumentieren Benutzer:innen ihre Projekte, etwa mit Terminen, Dateien und To-dos. Mit diesem Modul schalten Systemadministrator:innen den Bereich ein und legen im Abschnitt "Berechtigungen" fest, wer Projekte und Projektvorlagen erstellen darf. Sie finden es in der System-Administration unter:<br>
`Administration > Module > Projekte`

![Weg zum Modul Projekte über die Einträge Module und Projekte, rechts der Schalter Modul "Projekte" und die Berechtigungen mit den Rollen, die Projekte und Vorlagen erstellen dürfen](assets/projects_admin_v2_de.png){ class="shadow lightbox" title="Modul Projekte in der System-Administration · 2026.12.22" }

## Einstellungen (Aktivierung des Moduls) {: #settings}

Mit dem Schalter Modul "Projekte" im Abschnitt "Einstellungen" schalten Systemadministrator:innen das Modul ein. Danach lassen sich Projekte erstellen.

## Berechtigungen {: #authorization}

Als Systemadministrator:in bestimmen Sie unter "Projekte und Vorlagen hinzufügen erlauben für", ob alle registrierten OpenOlat-Benutzer:innen ("Alle") oder nur bestimmte Rollen ("Rollenspezifisch") neue Projekte und Projektvorlagen erstellen dürfen. Bei "Rollenspezifisch" wählen Sie unter "Rollen" die berechtigten Rollen aus: Administrator:in, Projektverwalter:in oder Autor:in.

## Rollen {: #roles}

Als Systemadministrator:in sehen Sie hier neben den Autor:innen nur die beiden Organisationsrollen Projektverwalter:in und Administrator:in, weil es Rollen sind, die über mehrere Projekte hinweg agieren können.

Die übrigen Rollen und ihre Rechte werden im jeweiligen Projekt bestimmt.


## Rollen, projektübergreifend {: #roles_cross_project}

**Projektverwalter:in**

* Projektverwalter:innen können alle Projekte sehen, aktualisieren und verwalten, inklusive deren Mitglieder. Der "Inhalt" der Projekte (Termine, Dateien, To-dos, usw.) bleibt den Projektmitgliedern vorbehalten.
* Wie Besitzer:innen, Leiter:innen, das Projektbüro und Administrator:innen können sie die Leitungsrolle an andere vergeben.
* Sie haben Zugriff auf das Segment "Administration" im Bereich Projekte.

**Administrator:in**

* Gemeint ist die Organisationsrolle Administrator:in; die System-Administration öffnet dagegen die Systemrolle Systemadministrator:in. Die Rolle Administrator:in hat auf Projekte nur einen eingeschränkten Zugriff. Administrator:innen haben nur Einblick in ein Projekt, wenn sie auch Mitglied im Projekt sind. 
* Administrator:innen können sich zwar selbst zum Mitglied machen, aber das ist dann protokolliert. Auf diese Art soll missbräuchlicher Zugriff eingedämmt werden.


## Rollen, projektspezifisch {: #roles_specific}

Innerhalb eines Projektes können verschiedene Rollen vergeben werden, die nur für das jeweilige Projekt gelten. Die Rollen unterscheiden sich in den Rechten für das Projekt selbst, für die Mitglieder und für die Objekte des Projekts: Termine, To-dos, Entscheidungen, Dateien, Notizen und Meilensteine.

![Mitgliederverwaltung eines Projekts mit aufgeklapptem Bereich Rollen und Berechtigungen, der für jede Projektrolle zeigt, was sie im Projekt, bei den Mitgliedern und bei den Objekten darf](assets/projects_membersmanagement_roles_v2_de.png){ class="shadow lightbox" title="Rollen und Berechtigungen in der Mitgliederverwaltung eines Projekts · 2026.12.18" }

**Besitzer:in (Projektbesitzer:in)**

* Besitzer:in ist die Person, die ein neues Projekt anlegt. Die Rolle lässt sich weiteren Mitgliedern zuweisen.
* Besitzer:innen haben alle Rechte im Projekt. Sie bearbeiten das Projekt, verwalten die Mitglieder, können alle Objekte anlegen, bearbeiten und löschen und als einzige Projektrolle das gesamte Projekt löschen.

**Leiter:in (Projektleiter:in)**

* Leiter:innen haben dieselben Rechte wie die Besitzer:innen, ausgenommen das Löschen des gesamten Projekts. Sie bearbeiten das Projekt, verwalten die Mitglieder und können alle Objekte anlegen, bearbeiten und löschen.

**Projektbüro**

* Mitglieder des Projektbüros übernehmen organisatorische Aufgaben und haben dieselben Rechte wie die Leiter:innen. Sie bearbeiten das Projekt, verwalten die Mitglieder und können alle Objekte anlegen, bearbeiten und löschen.

**Teilnehmer:in (Projektmitarbeiter:in)**

* Teilnehmer:innen können Objekte anlegen, alle Objekte bearbeiten und die selbst erstellten löschen. Das Projekt und die Mitglieder können sie lesen.
* Der Begriff "Teilnehmer:in" zeigt die Analogie zu Kursteilnehmer:innen.

**Business-Analyst:in / Lieferant:in**

* Business-Analyst:innen / Lieferant:innen haben dieselben Rechte wie die Teilnehmer:innen. Sie können Objekte anlegen, alle Objekte bearbeiten und die selbst erstellten löschen. Das Projekt und die Mitglieder können sie lesen.

**Sponsor:in / Auftraggeber:in**

* Sponsor:innen / Auftraggeber:innen verfolgen das Projekt, ohne operativ mitzuarbeiten. Sie können das Projekt, die Mitglieder und alle Objekte lesen.

**Lenkungsausschuss**

* Mitglieder des Lenkungsausschusses haben dieselben Rechte wie die Sponsor:innen / Auftraggeber:innen. Sie können das Projekt, die Mitglieder und alle Objekte lesen.
* Der Lenkungsausschuss heisst auch Steering Committee, Steering Board, Steuerungsausschuss, Lenkungskreis, Steuerungskreis, Controlboard oder Entscheidungsgremium.


## Projektmitglieder  {: #project_members}

In der Regel fügen die Leiter:innen die Projektmitglieder hinzu, in der "Mitgliederverwaltung" des Projekts mit "Mitglieder hinzufügen". Die "Mitgliederverwaltung" öffnen sie im geöffneten Projekt über das 3-Punkte-Menü rechts oben. (In der Regel liegt die Projektleitung bei der Person, die das neue Projekt anlegt.) Dabei weisen sie jedem Mitglied auch seine Rolle im Projekt zu.

![Weg zur Mitgliederverwaltung: Segment Meine Projekte, das geöffnete Projekt und im 3-Punkte-Menü rechts oben der Eintrag Mitgliederverwaltung](assets/projects_membersmanagement_open_v2_de.png){ class="shadow lightbox" title="3-Punkte-Menü eines Projekts im Segment Meine Projekte · 2026.12.18" }

"Mitglieder hinzufügen" öffnet einen Assistenten. In seinem letzten Schritt "E-Mail-Benachrichtigung" legen Sie fest, ob die neuen Projektmitglieder eine E-Mail mit dem Link zum Projekt erhalten. Externe Mitglieder erhalten mit ihrer Einladung einen Link. Nach dem Aufruf des Links führt ein Assistent sie durch die Registrierung, siehe [Externe Mitglieder](#external_members).

![Mitgliederliste eines Projekts mit der Rolle jedes Mitglieds und dem Button Mitglieder hinzufügen, mit dem die Leitung weitere Personen aufnimmt](assets/projects_membersmanagements_members_v2_de.png){ class="shadow lightbox" title="Mitgliederverwaltung eines Projekts · 2026.12.18" }


## Externe Mitglieder  {: #external_members}

Sollen auch Personen im Projekt mitarbeiten, die nicht in OpenOlat als Benutzer:innen registriert sind, können sie als externe Mitglieder eingeladen werden. Die Nutzungsdauer ist für sie standardmässig auf 180 Tage begrenzt, siehe [Externe Benutzer:innen](Guest_and_invitation.de.md#externals).

![Pulldown des Buttons Mitglieder hinzufügen mit der Option Externe Mitglieder einladen, über die Personen ohne OpenOlat-Konto eingeladen werden](assets/projects_membersmanagement_add_external_v2_de.png){ class="shadow lightbox" title="Button Mitglieder hinzufügen in der Mitgliederverwaltung eines Projekts · 2026.12.18" }



!!! info "Wichtig"

    "Externes Mitglied" ist keine Rolle. Ein externes Mitglied kann jede Rolle im Projekt erhalten, ausser Besitzer:in. Nur die Besitzer:innen dürfen das ganze Projekt löschen, und dieses Recht bleibt registrierten OpenOlat-Benutzer:innen vorbehalten.


## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Projekte: Überblick >](../../manual_user/area_modules/Project_Overview/index.de.md)<br>
[Projekte - Administration >](../../manual_user/area_modules/Project_Admin.de.md)<br>
[Module: Übersicht >](Modules/index.de.md)

[Zum Seitenanfang ^](#module_projects)
