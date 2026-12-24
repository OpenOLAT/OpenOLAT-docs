---
title: Administrationshandbuch
description: Das Administrationshandbuch von OpenOlat mit der Einführung für Administrator:innen in den drei Phasen Wissen, Anwenden und Vertiefen und den Neuerungen im aktuellen Release.
hide:
  - toc
---

# Administrationshandbuch {: #admin_manual}

<p class="oo-mh-lede">Das Administrationshandbuch erklärt, wie Sie eine OpenOlat-Installation konfigurieren, erweitern und betreiben. Anleitungen Schritt für Schritt stehen im How-to.</p>

!!! note "Kapitel Installation nur auf Englisch"

    Das Kapitel "Installation und Betrieb" liegt nur auf Englisch vor. Alle anderen Kapitel dieses Handbuchs sind auf Deutsch verfügbar.

<!-- gen:video -->
<!-- /gen:video -->

## Einführung für Administrator:innen {: #phases}

In drei Phasen kommen Sie zur laufenden Installation: zuerst verstehen, dann installieren, dann anpassen. Wissen und Vertiefen stehen in diesem Handbuch, Anwenden in der Installationsanleitung. frentix begleitet Sie auf Wunsch in jeder Phase.

<div class="oo-mh-phasecards" markdown>

<article class="oo-mh-pcard oo-mh-pcard--know" id="phase_know" markdown>

<div class="oo-mh-pcard__band"><span class="oo-mh-pcard__kicker">Wissen</span><h3>Vor dem Start</h3></div>

<div class="oo-mh-pcard__body" markdown>

Fünf Stationen zeigen, was Sie vor dem Start verstehen und entscheiden, und was leicht verwechselt wird.

<!-- gen:authoring_path_tiles -->
<div class="oo-mh-stations" id="path" markdown>

1. [System <small>Betrieb und Auftritt</small>](admin_path/einrichten.de.md)
1. [Zugang <small>Wer hinein darf</small>](admin_path/zugang.de.md)
1. [Rollen <small>Konten und Organisation</small>](admin_path/rollen.de.md)
1. [Module <small>Welche Funktionen Sie brauchen</small>](admin_path/module.de.md)
1. [Prüfen und Anbinden <small>Prüfungen und externe Werkzeuge</small>](admin_path/anbinden.de.md)

</div>
<!-- /gen:authoring_path_tiles -->

[<i class="o_icon o_icon_start" aria-hidden="true"></i> Einführung für Administrator:innen](admin_path/index.de.md){ .oo-mh-pcard__go }

</div>

</article>

<article class="oo-mh-pcard oo-mh-pcard--apply" id="phase_apply" markdown>

<div class="oo-mh-pcard__band"><span class="oo-mh-pcard__kicker">Anwenden</span><h3>OpenOlat installieren</h3></div>

<div class="oo-mh-pcard__body" markdown>

Sie betreiben OpenOlat selbst? Die Installationsanleitung führt vom Systembenutzer auf dem Server über Tomcat und die Datenbank bis zum ersten Login. Sie liegt nur auf Englisch vor.

[<i class="o_icon o_icon_start" aria-hidden="true"></i> Installation guide](installation/installGuide.md){ .oo-mh-pcard__go }

<p class="oo-mh-pcard__aside" markdown>Lieber eine fertige Instanz? frentix betreibt OpenOlat für Sie und bietet Schulung, Workshop und Coaching für die Einrichtung an. Wenden Sie sich dafür an frentix.</p>

</div>

</article>

<article class="oo-mh-pcard oo-mh-pcard--deepen" id="phase_deepen" markdown>

<div class="oo-mh-pcard__band"><span class="oo-mh-pcard__kicker">Vertiefen</span><h3>An eigene Bedürfnisse anpassen</h3></div>

<div class="oo-mh-pcard__body" markdown>

Wenn die Installation läuft: Reports lesen, Lebenszyklen einrichten, Begriffe der Oberfläche anpassen, andere Systeme anbinden.

[<i class="o_icon o_icon_start" aria-hidden="true"></i> Reports](administration/Reports.de.md){ .oo-mh-pcard__go }<br>
[<i class="o_icon o_icon_start" aria-hidden="true"></i> Lebenszyklen](administration/Life_cycles_-_Administration/index.de.md){ .oo-mh-pcard__go }<br>
[<i class="o_icon o_icon_start" aria-hidden="true"></i> Sprachanpassungswerkzeug](administration/Customizing_Language_Adaption_Tool.de.md#language_adaption_tool){ .oo-mh-pcard__go }<br>
[<i class="o_icon o_icon_start" aria-hidden="true"></i> REST-API](administration/REST_API.de.md){ .oo-mh-pcard__go }

</div>

</article>

</div>

<!-- gen:news -->
## Neu in 21.1 {: #new_in_21}

Diese Funktionen müssen nach dem Update in der System-Administration aktiviert oder konfiguriert werden.

<div class="oo-mh-news" markdown>

<div class="oo-mh-new" markdown>

[Startseite: Regeln nach Rolle](administration/Landing_pages.de.md#role_based){ .oo-mh-new__title }

`Administration > Core-Konfiguration > Startseite`

[Release Notes: Administratives / Technisches](../release_notes/Release_notes_21.1.de.md#administratives-technisches){ .oo-mh-new__rn }

</div>

<div class="oo-mh-new" markdown>

[SSRF Mitigation](administration/Login_Security.de.md#ssrf){ .oo-mh-new__title }

`Administration > Login > Sicherheit`

[Release Notes: Administratives / Technisches](../release_notes/Release_notes_21.1.de.md#administratives-technisches){ .oo-mh-new__rn }

</div>

<div class="oo-mh-new" markdown>

[KI: Vorgabe für Personen](administration/External_Tools_AI.de.md#ai_user_default){ .oo-mh-new__title }

`Administration > Externe Werkzeuge > KI-Modul > Segment "KI-Funktionen"`

[Release Notes: KI-Einstellungen](../release_notes/Release_notes_21.1.de.md#ki-einstellungen-kontrolle-uber-automatische-ki-funktionen){ .oo-mh-new__rn }

</div>

<div class="oo-mh-new" markdown>

[Terminaufzeichnung Microsoft Teams](administration/Teams_module.de.md#meeting_recording){ .oo-mh-new__title }

`Administration > Externe Werkzeuge > Microsoft Teams`

[Release Notes: Aufzeichnung von Teams-Terminen](../release_notes/Release_notes_21.1.de.md#aufzeichnung-von-teams-terminen){ .oo-mh-new__rn }

</div>

<div class="oo-mh-new" markdown>

[Debitorennummer](administration/Modules_Organisations.de.md#customer_number){ .oo-mh-new__title }

`Administration > Module > Organisationen > Segment "Konfiguration"`

[Release Notes: Debitorennummer](../release_notes/Release_notes_21.1.de.md#debitorennummer){ .oo-mh-new__rn }

</div>

</div>

Die ganze Checkliste nach dem Update, mit weiteren Punkten zur REST API, zu den Benutzer:innen-Attributen, zur Infoseite, zum Kontolebenszyklus und zu den Zertifikaten, steht in den Release Notes: [Checkliste nach Update auf 21.1](../release_notes/Release_notes_21.1.de.md#systemadministratoren-neue-funktionen-aktivieren-konfigurieren)
<!-- /gen:news -->

## Nachschlagen {: #reference}

<div class="grid cards" markdown>

-   :fontawesome-solid-sliders:{ .lg .middle } __System und Core-Konfiguration__

    ---

    Hier legen Sie fest, wie sich die gesamte Installation verhält und wie sie auftritt: die Grundlagen, die Core-Konfiguration und das Customizing Ihres OpenOlat.

    [:octicons-arrow-right-24: System](administration/System.de.md)

    [:octicons-arrow-right-24: Core-Konfiguration](administration/Core_functions/index.de.md)

    [:octicons-arrow-right-24: Startseite](administration/Landing_pages.de.md)

    [:octicons-arrow-right-24: Customizing](administration/Customizing/index.de.md)

    [:octicons-arrow-right-24: Reports](administration/Reports.de.md)

-   :fontawesome-solid-right-to-bracket:{ .lg .middle } __Login und Zugang__

    ---

    Hier entscheiden Sie, wer Ihre Installation erreicht und wie sich Personen anmelden. Die Einstellungen umfassen die Login-Methoden, die Passwortregeln, die Selbstregistration und den Zugang für Gäste.

    [:octicons-arrow-right-24: Login](administration/Login/index.de.md)

    [:octicons-arrow-right-24: Sicherheit](administration/Login_Security.de.md)

    [:octicons-arrow-right-24: Passwort und Authentifizierung](administration/Login_Password_and_Authentication.de.md)

    [:octicons-arrow-right-24: Selbstregistration](administration/Login_Self-Registration.de.md)

    [:octicons-arrow-right-24: Anonyme Gäste und externe Benutzer:innen](administration/Guest_and_invitation.de.md)

-   :fontawesome-solid-cubes:{ .lg .middle } __Module__

    ---

    Ein Modul schaltet eine Funktion für die gesamte Installation frei und legt ihre Standardwerte fest. Ohne das passende Modul erscheint die Funktion weder im Kurs noch in der Gruppe oder im persönlichen Menü.

    [:octicons-arrow-right-24: Module: Übersicht](administration/Modules/index.de.md)

    [:octicons-arrow-right-24: Modul Kurs](administration/Modules_Course.de.md)

    [:octicons-arrow-right-24: Modul Katalog](administration/Modules_Catalog_2.0.de.md)

    [:octicons-arrow-right-24: Modul Course Planner](administration/Modules_Course_Planner.de.md)

    [:octicons-arrow-right-24: Modul Gruppen](administration/Modules_Groups.de.md)

-   :o_icon_o_icon_qpool:{ .lg .middle } __e-Assessment__

    ---

    Tests, Fragenpool, Zertifikate und Kreditpunkte werden zentral konfiguriert. Diese Einstellungen gelten für jeden Kurs, in dem Lernende bewertet werden.

    [:octicons-arrow-right-24: e-Assessment: Übersicht](administration/e-Assessment_Administration/index.de.md)

    [:octicons-arrow-right-24: Fragenpool](administration/eAssessment_Question_bank.de.md)

    [:octicons-arrow-right-24: Test](administration/e-Assessment_Test.de.md)

    [:octicons-arrow-right-24: Zertifikate](administration/e-Assessment_Certificates.de.md)

    [:octicons-arrow-right-24: Kreditpunkte](administration/e-Assessment_Credit_Points.de.md)

-   :fontawesome-solid-plug:{ .lg .middle } __Externe Werkzeuge und Integrationen__

    ---

    OpenOlat verbindet sich mit Videokonferenzsystemen, Dokumenteneditoren, KI-Anbietern und LTI-Werkzeugen. Jede Integration wird hier einmal konfiguriert und steht danach im Kurs zur Verfügung.

    [:octicons-arrow-right-24: Externe Werkzeuge: Übersicht](administration/External_Tools_-_Administration/index.de.md)

    [:octicons-arrow-right-24: LTI 1.3 Integrationen](administration/LTI_Integrations/index.de.md)

    [:octicons-arrow-right-24: Modul BigBlueButton](administration/BigBlueButton_module.de.md)

    [:octicons-arrow-right-24: Zoom-Integration](administration/Zoom.de.md)

    [:octicons-arrow-right-24: KI-Modul](administration/External_Tools_AI.de.md)

-   :fontawesome-solid-credit-card:{ .lg .middle } __Lebenszyklen und Bezahlung__

    ---

    Lebenszyklen räumen Kurse, Gruppen und Benutzerkonten auf, die nicht mehr gebraucht werden. Die Bezahlungsmodule legen fest, wie Buchungen bezahlt werden.

    [:octicons-arrow-right-24: Lebenszyklen](administration/Life_cycles_-_Administration/index.de.md)

    [:octicons-arrow-right-24: Automatischer Gruppen-Lebenszyklus](administration/Automatic_Group_Lifecycle.de.md)

    [:octicons-arrow-right-24: Bezahlungsmodule](administration/Payment_modules/index.de.md)

    [:octicons-arrow-right-24: Rechnung](administration/Payment_Invoice.de.md)

    [:octicons-arrow-right-24: PayPal Konfiguration](administration/Payment_PayPal.de.md)

-   :fontawesome-solid-users:{ .lg .middle } __Benutzerverwaltung__

    ---

    Benutzerverwalter:innen und Administrator:innen erstellen Benutzerkonten, weisen Rollen zu und pflegen die Benutzerdaten. Dieses Kapitel behandelt auch den Datenschutz und das Löschen von Benutzerkonten.

    [:octicons-arrow-right-24: Benutzerverwaltung: Übersicht](usermanagement/index.de.md)

    [:octicons-arrow-right-24: Konto erstellen](usermanagement/Create_User.de.md)

    [:octicons-arrow-right-24: Rollen zuweisen](usermanagement/Assign_roles.de.md)

    [:octicons-arrow-right-24: Kontoeinstellungen verwalten](usermanagement/Configure_User.de.md)

    [:octicons-arrow-right-24: Datenschutz](usermanagement/Data_protection.de.md)

-   :fontawesome-solid-server:{ .lg .middle } __Installation und Betrieb (nur auf Englisch)__

    ---

    Dieses Kapitel richtet sich an alle, die den Server betreiben. Es beschreibt die Installation, das Update und die Hilfsprogramme, die OpenOlat für Bilder, Videos und die PDF-Erzeugung braucht.

    [:octicons-arrow-right-24: Installation guide](installation/installGuide.md)

    [:octicons-arrow-right-24: Update guide](installation/updateGuide.md)

    [:octicons-arrow-right-24: imageMagick](installation/imageMagick.md)

    [:octicons-arrow-right-24: MySQL DB](installation/mysql.md)

    [:octicons-arrow-right-24: Windows support](installation/windows.md)

</div>

[Zum Seitenanfang ^](#admin_manual)
