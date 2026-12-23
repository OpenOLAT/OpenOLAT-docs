# E-Mail Einstellungen {: #email_settings}

In den E-Mail Einstellungen legen Sie fest, ob jedes Konto eine eindeutige E-Mail-Adresse braucht, wohin OpenOlat E-Mails zustellt und wie die E-Mails aussehen. Sie liegen in der System-Administration unter:<br>
`Administration > Core-Konfiguration > E-Mail`

Die Seite hat zwei Segmente: "Einstellungen" mit den Vorgaben zur E-Mail-Adresse und zum OpenOlat Postfach, und "E-Mail-Vorlage" mit dem Aussehen der versendeten E-Mails.

## E-Mail-Adresse [:octicons-tag-16:{ title="ab Release 12.2 (OO-2981)" }](https://track.frentix.com/issue/OO-2981) {: #email_address}

Im Abschnitt "E-Mail-Adresse" definieren Sie, welche Einschränkungen für die E-Mail-Adresse der Benutzer:innen gelten. Unter jeder der beiden Optionen nennt ein Link die Anzahl der Konten ohne E-Mail-Adresse bzw. ohne eindeutige E-Mail-Adresse. Der Link öffnet die Liste dieser Konten in der Benutzerverwaltung. Sind die E-Mail-Adresse oder ihre Eindeutigkeit optional, stehen einige Funktionen von OpenOlat nicht zur Verfügung, zum Beispiel die Selbstregistrierung, Vitero und WebDAV.

![Unter Obligatorisch und Eindeutig zählt je ein Link die betroffenen Konten und öffnet ihre Liste](assets/e-mail_settings_email_address_v1_de.png){ class="shadow lightbox" title="Abschnitt E-Mail Adresse im Segment Einstellungen · 2026.11.26" }

### Obligatorisch

Wenn diese Option _nicht_ aktiviert ist, bedeutet dies, dass die E-Mail-Adresse für ein Konto optional ist. Dies führt jedoch zu Einschränkungen, da OpenOlat darauf ausgelegt ist, dass jede Person eine E-Mail-Adresse hinterlegt hat. Für Konten ohne E-Mail-Adresse treten folgende Einschränkungen auf (Liste nicht abschliessend):

  * Es werden keine realen E-Mails versendet.
  * Es werden keine Benachrichtigungen versendet.
  * Der Login mit der E-Mail-Adresse ist nicht möglich.
  * Das Passwort kann nicht zurückgesetzt werden.

### Eindeutig

Ist diese Option ausgeschaltet, können mehrere Konten dieselbe E-Mail-Adresse haben. Das hat unter anderem diese Folgen:

  * **Login**: Alle Personen melden sich mit dem Anmeldenamen an. Der Login mit der E-Mail-Adresse ist auf der ganzen Plattform deaktiviert, auch für Konten mit einer eindeutigen E-Mail-Adresse.
  * **Passwort zurücksetzen**: Personen, deren E-Mail-Adresse zu mehreren Konten gehört, geben dafür den Anmeldenamen ein.
  * **Massenbewertung**: Bewerten Betreuende viele Teilnehmende auf einmal, kann eine E-Mail-Adresse auf mehrere Konten passen. Die Person, die bewertet, [wählt dann das Konto selbst aus](../../manual_how-to/bulk_assessment/bulk_assessment.de.md#several_accounts).

!!! warning "Achtung"

    Ist die E-Mail-Adresse optional oder nicht eindeutig, erreicht eine E-Mail nicht jede Person über ihre E-Mail-Adresse. Aktivieren Sie deshalb das interne [OpenOlat Postfach](#e-mail-inbox-and-outbox): Dort erhält jede Person ihre E-Mails auch ohne eigene E-Mail-Adresse.

## E-Mail-Postfach und Versand {: #e-mail-inbox-and-outbox}

OpenOlat verfügt über ein internes Postfach, das alle in OpenOlat gesendeten und empfangenen E-Mails im persönlichen Postfach jeder Person auflistet: [Persönliche Werkzeuge: E-Mail](../../manual_user/personal_menu/E-Mail.de.md). Das OpenOlat Postfach ist eine optionale Komponente.

### Internes Postfach aktivieren

  * Ist das OpenOlat Postfach ausgeschaltet, so werden alle in OpenOlat erstellten E-Mails ausschliesslich an die persönliche E-Mail-Adresse versandt. Das OpenOlat Postfach ist in den persönlichen Werkzeugen nicht sichtbar.
  * Ist das OpenOlat Postfach eingeschaltet, so werden alle empfangenen und gesendeten E-Mails im persönlichen Postfach jeder Person aufgelistet.

Unter "Standardeinstellung für E-Mail Versand" legen Sie als Systemadministrator:in das Standardverhalten fest. Die Auswahl lässt sich ändern, wenn "Internes Postfach aktivieren" gewählt ist. Zur Wahl stehen:

  * "E-Mails an das interne Postfach zustellen"
  * "E-Mails an das interne Postfach und die persönliche E-Mail-Adresse zustellen"

Jede Person kann zudem in ihren persönlichen [Einstellungen](../../manual_user/personal_menu/Settings.de.md#mail_delivery) unter "E-Mail Versand" selbst festlegen, wohin OpenOlat ihre E-Mails zustellt: `Persönliches Menü > Einstellungen > Tab "System"`. Diese eigene Wahl überschreibt Ihre Standardeinstellung. Die Standardeinstellung gilt nur für die Personen, die selbst noch keine Wahl getroffen haben. Ohne gültige E-Mail-Adresse im Profil findet in keinem Fall eine Zustellung nach aussen statt.

Unabhängig von beiden Einstellungen leitet jede Person einzelne Nachrichten aus dem Postfach an ihre eigene Adresse weiter: [Persönliche Werkzeuge: E-Mail](../../manual_user/personal_menu/E-Mail.de.md#forward).

### Posteingang und Postausgang [:octicons-tag-16:{ title="ab Release 12.2 (OO-2982)" }](https://track.frentix.com/issue/OO-2982)

Für den Posteingang und den Postausgang legen Sie getrennt fest, was eine Person über die weiteren Empfänger:innen einer E-Mail sieht. In beiden Bereichen stehen dieselben zwei Kontrollkästchen zur Verfügung:

  * "Namen der Empfänger anzeigen"
  * "E-Mail-Adressen anzeigen"

## E-Mail-Vorlage {: #template}

Sollen die E-Mails aus OpenOlat zum Erscheinungsbild Ihrer Organisation passen, ändern Sie als Systemadministrator:in die E-Mail-Vorlage. Sie ist der HTML-Rahmen, in den OpenOlat jede E-Mail setzt, und bestimmt das Aussehen aller E-Mails. Sie finden sie in der System-Administration unter:<br>
`Administration > Core-Konfiguration > E-Mail > Segment "E-Mail-Vorlage"`

Den Text einer einzelnen E-Mail legen Sie dort fest, wo die E-Mail entsteht ([Texte einzelner E-Mails](#mail_texts)), oder im Sprachanpassungswerkzeug ([Texte der System-E-Mail-Vorlagen](#system_mails)).

Eine versendete E-Mail besteht aus vier Teilen: Die Vorlage nimmt den Text der E-Mail und die Fusszeile auf, das CSS (Formatangaben für HTML) liefert Schriften und Farben.

![CSS, Vorlage, Text und Fusszeile ergeben zusammen die versendete E-Mail](assets/e-mail_settings_template_structure_v1_de.svg){ class="shadow lightbox" title="Aufbau einer versendeten E-Mail · 2026.12.23" }

### E-Mail-Vorlage bearbeiten {: #edit_template}

Im Feld "E-Mail-Vorlage" ändern Sie den HTML-Code der Vorlage. Zwei Variablen müssen darin vorkommen. OpenOlat ersetzt sie beim Versand:

  * **$content**: der Text der E-Mail. Er ist in der Regel an die Sprache der Empfänger:in angepasst.
  * **$footer**: die Fusszeile. Verschickt eine Person die E-Mail, erscheint die Fusszeile in der Sprache dieser Person. Den Text der Fusszeile ändern Sie für jede Sprache mit dem [Sprachanpassungswerkzeug](../../manual_how-to/language_adaption_tool/language_adaption_tool.de.md) (Übersetzungsschlüssel `footer.no.userdata` und `footer.with.userdata` im Paket `org.olat.core.util.mail`).

!!! warning "Achtung"

    Prüfen Sie vor dem Speichern, ob `$content` in der Vorlage steht. Fehlt die Variable, kommt die E-Mail ohne ihren Text an, nur mit Betreff und Fusszeile. OpenOlat warnt weder beim Speichern noch beim Versand.

Kopieren Sie die Vorlage vor grösseren Änderungen in eine Textdatei. Daraus stellen Sie den früheren Stand wieder her. Mit "Speichern" gilt die geänderte Vorlage für alle E-Mails, die OpenOlat danach versendet.

### Schriften und Farben der E-Mails {: #template_css}

Schriften, Farben und das Aussehen der Buttons in den E-Mails stammen aus dem Theme, das auch das Aussehen Ihrer ganzen Instanz festlegt. Das Feld "CSS" über der Vorlage zeigt diese Formate zum Nachschlagen. Es ist schreibgeschützt, weil die Formate zum Theme gehören.

Jedes Format gehört zu einer Klasse, einem Namen, den Sie einem HTML-Element geben, zum Beispiel `<div class="o_email_content">$content</div>`. Damit die Formate in Ihrer Vorlage wirken, verwenden Sie diese Klassen im HTML-Code:

| Klasse | Wofür |
|---|---|
| `o_email_body` | Rahmen um die ganze E-Mail, die übrigen Klassen stehen darin |
| `o_email_content` | Bereich mit dem Text der E-Mail (`$content`) |
| `o_email_footer` | Bereich mit der Fusszeile (`$footer`) |
| `o_email_button` | Link, der als Button erscheint |

Das CSS wechselt mit dem Theme. Ein anderes installiertes Theme wählen Sie auf der Seite [Customizing: Darstellung](Customizing_Layout.de.md#layout) in der Liste "Systemlayout". Damit ändern Sie das Aussehen der ganzen Instanz. Ein angepasstes Theme bringt eigene Formate für die E-Mails mit. Dafür wenden Sie sich bei gehosteten Instanzen an den Betreiber.

### Vorschau der E-Mail {: #template_preview}

Wie eine E-Mail mit Ihrer Vorlage aussieht, prüfen Sie am Bildschirm: Klicken Sie unter dem Feld "E-Mail-Vorlage" auf "Speichern" und danach auf "Vorschau". Die gespeicherte Vorlage gilt damit bereits für neue E-Mails. Der Dialog "E-Mail-Vorschau" zeigt einen Beispieltext in dieser Vorlage.

![Beispieltext im Aussehen der gespeicherten Vorlage, mit Titelbalken, Button und Fusszeile](assets/e-mail_settings_template_preview_v1_de.png){ class="shadow lightbox" title="Dialog E-Mail-Vorschau im Segment E-Mail-Vorlage · 2026.12.23" }

Die Vorschau verwendet ein Beispiel ohne absendende und empfangende Person. Die Fusszeile kann deshalb in einer anderen Sprache erscheinen als die Oberfläche, im Bild auf Englisch.

Fehlt Ihre letzte Änderung in der Vorschau, speichern Sie sie und öffnen Sie die Vorschau erneut. Bis zum Speichern steht die Änderung nur im Feld "E-Mail-Vorlage", auch nach dem Neuladen der Seite.

Eine ungespeicherte Änderung verwerfen Sie, indem Sie zu einem anderen Menüpunkt wechseln und zurückkehren. Das Feld zeigt dann wieder die gespeicherte Vorlage.

### Zurücksetzen auf Default {: #template_reset}

Nach einer missratenen Änderung stellen Sie die Vorlage wieder her, die OpenOlat mitliefert: Klicken Sie auf "Zurücksetzen auf Default" und bestätigen Sie die Rückfrage.

!!! danger "Achtung"

    Mit der Bestätigung löscht OpenOlat Ihre eigene Vorlage endgültig. Kopieren Sie den HTML-Code vorher in eine Textdatei, wenn Sie Teile davon weiterverwenden möchten.

### Texte einzelner E-Mails {: #mail_texts}

Mehrere Funktionen von OpenOlat bringen einen eigenen Mailtext mit. Diesen Text passen Sie in der jeweiligen Funktion an, nicht in der E-Mail-Vorlage:

  * [Erinnerungen im Kurs](../../manual_user/learningresources/Course_Reminders.de.md#text): Betreff und Mailtext jeder Erinnerung, mit eigenen Variablen.
  * [Kursbaustein "E-Mail"](../../manual_user/learningresources/Course_Element_EMail.de.md): Betreff und Nachricht als Vorlage für die E-Mails, die der Kursbaustein versendet.
  * [Kursbaustein "Test"](../../manual_user/learningresources/Course_Element_Test/Test_Setup.de.md#tab_email_confirmation): Betreff und Mailtext der Bestätigung nach der Testabgabe, wahlweise aus der Vorlage oder als eigener Text.
  * [Kursbaustein "Aufgabe"](../../manual_user/learningresources/Course_Element_Task/Task_Setup.de.md#submission): vorformulierter Text der Bestätigung nach der endgültigen Abgabe, im Tab "Abgabe" anpassbar.
  * [Korrektur-Workflow eines Tests](../../manual_user/learningresources/Test_correction_workflow.de.md#tab_configuration): Mailtext für die Benachrichtigung der Korrektor:innen, wahlweise als eigener Text oder aus einer Vorlage.
  * [Zertifikatsprogramm](../../manual_user/area_modules/Course_Planner_Certification_Programs.de.md#config_tab_messages): Vorlagen der vorbereiteten Benachrichtigungen und der Erinnerungen zur Rezertifizierung, im Tab "Meldungen" anpassbar.
  * [Mitgliederverwaltung](../../manual_user/learningresources/Members_management.de.md#add_members): Im letzten Schritt des Assistenten "Mitglieder hinzufügen" formulieren Sie die E-Mail an die neuen Mitglieder, ebenfalls mit Variablen.
  * [e-Assessment Administration: Test](e-Assessment_Test.de.md#tab_correction-workflow): systemweit vorformulierte Texte für die E-Mails an die Beteiligten des Korrektur-Workflows, in mehreren Sprachen.
  * [Automatischer Kontolebenszyklus](Life_cycles_-_Administration/Account_Lifecycle.de.md): Benachrichtigungen vor und nach Kontoablauf, Deaktivierung und Löschung, je Schritt einzeln formulierbar.
  * [Automatischer Gruppen-Lebenszyklus](Automatic_Group_Lifecycle.de.md): Benachrichtigungen vor und nach der Inaktivierung sowie vor und nach der Löschung einer Gruppe.

### Texte der System-E-Mail-Vorlagen {: #system_mails}

Viele E-Mails entstehen ohne Zutun einer Person: der Validierungscode bei der Registrierung, die Meldung vor dem Ablauf eines Kontos oder die Bestätigung beim Eintritt in eine Gruppe. Den Text dieser E-Mails legt eine System-E-Mail-Vorlage fest. Für diese Vorlagen gibt es kein Textfeld in der System-Administration. Ihr Text ist unter einem Übersetzungsschlüssel im Paket der jeweiligen Funktion abgelegt.

Anpassen lässt sich der Text mit dem Sprachanpassungswerkzeug in der System-Administration unter:<br>
`Administration > Customizing > Sprachanpassungswerkzeug`

Die Anleitung [Wie verwende ich das Sprachanpassungswerkzeug?](../../manual_how-to/language_adaption_tool/language_adaption_tool.de.md) zeigt Schritt für Schritt, wie Sie den Übersetzungsschlüssel zu einem Text finden und seinen Wert ändern.

Die Hürde liegt dabei nicht im Werkzeug, sondern im Auffinden des Übersetzungsschlüssels: Die Mailtexte verteilen sich über die Pakete aller Funktionen, die E-Mails versenden. Am schnellsten führt die [Suche des Sprachanpassungswerkzeugs](../../manual_how-to/language_adaption_tool/language_adaption_tool.de.md#search_in_key_or_translation) zum Ziel: Geben Sie ein Wort aus dem Mailtext als "Suchbegriff" ein, wählen Sie bei "suchen in" die Optionen "Übersetzung" (durchsucht den Text statt des Schlüssels) und "Sprache" (durchsucht alle Texte, auch noch nicht angepasste) und in der Liste der Pakete den Eintrag "Alle Pakete".

## E-Mail Signatur [:octicons-tag-16:{ title="ab Release 18.0 (OO-6616)" }](https://track.frentix.com/issue/OO-6616) {: #signature}

Mit der E-Mail Signatur hängt OpenOlat den persönlichen Text einer Person an das Ende der E-Mails, die diese Person aus OpenOlat heraus über ein E-Mail-Formular verschickt, zum Beispiel über den Kursbaustein "E-Mail", den Kursbaustein "Liste der Teilnehmer:innen" oder die Mitgliederverwaltung. Der Text steht im E-Mail-Formular am Ende der Nachricht und lässt sich dort vor dem Versand noch bearbeiten. Die Signatur erfasst jede Person selbst: [Persönliche Konfiguration: Profil](../../manual_user/personal_menu/Profile/index.de.md).

Auf einer neuen Installation steht das Feld "E-Mail Signatur" bereits im Profil: Das Attribut "emailSignature" ist in der Systemkonfiguration aktiv und im Verwendungskontext des Profils enthalten. Fehlt das Feld im Profil Ihrer Instanz, weicht deren gespeicherte Konfiguration davon ab. Prüfen Sie dann zwei Stellen in der System-Administration unter:<br>
`Administration > Customizing > Benutzer:innen-Attribute`

Was ein Attribut und ein Verwendungskontext sind, erklärt die Seite [Benutzer:innen-Attribute](Customizing_User_Properties.de.md#user_properties).

**Schritt 1: Tab "Attribute", Zeile "emailSignature" aktivieren**

<details>
    <summary>Screen</summary>
	<img src="../assets/e-mail_settings_activate1_v2_de.png" alt="Schalter in der Spalte Aktiv gibt emailSignature systemweit frei" class="shadow lightbox" title="Tab Attribute auf der Seite Benutzer:innen-Attribute · 2026.10.20" />
</details>

**Schritt 2: Tab "Verwendungskontexte", in der Zeile "org.olat.user.ProfileFormController" auf "Bearbeiten" klicken**

<details>
    <summary>Screen</summary>
	<img src="../assets/e-mail_settings_activate2_v2_de.png" alt="Link Bearbeiten in der Zeile org.olat.user.ProfileFormController öffnet die Attributliste dieses Verwendungskontexts" class="shadow lightbox" title="Tab Verwendungskontexte auf der Seite Benutzer:innen-Attribute · 2026.10.20" />
</details>

Im Dialog "Kontext bearbeiten" schalten Sie in der Zeile "emailSignature" den Schalter in der Spalte "Verwenden" ein. Erst damit steht das Feld im Profil zur Verfügung.

<details>
    <summary>Screen</summary>
	<img src="../assets/e-mail_settings_activate3_v2_de.png" alt="Eingeschalteter Schalter Verwenden in der Zeile emailSignature gibt das Feld für das persönliche Profil frei" class="shadow lightbox" title="Dialog Kontext bearbeiten · 2026.10.20" />
</details>

Empfohlen ist, in dieser Zeile nur "Verwenden" einzuschalten. "Zwingend", "Nur Administrator:innen" und "Benutzer:innen: nur lesend" bleiben aus: So erfasst jede Person ihre Signatur freiwillig und ändert sie selbst. Diese Einstellung entspricht der Systemkonfiguration.

![Nur Verwenden eingeschaltet, Zwingend, Nur Administrator:innen und Benutzer:innen: nur lesend ausgeschaltet in der Zeile emailSignature](assets/e-mail_settings_activate4_v1_de.png){ class="shadow lightbox" title="Dialog Kontext bearbeiten" }

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Wie und wo kann ich eine Massenbewertung vornehmen? >](../../manual_how-to/bulk_assessment/bulk_assessment.de.md)<br>
[Persönliche Werkzeuge: E-Mail >](../../manual_user/personal_menu/E-Mail.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](../../manual_user/personal_menu/Settings.de.md)<br>
[Wie verwende ich das Sprachanpassungswerkzeug? >](../../manual_how-to/language_adaption_tool/language_adaption_tool.de.md)<br>
[Customizing: Darstellung >](Customizing_Layout.de.md)<br>
[Erinnerungen >](../../manual_user/learningresources/Course_Reminders.de.md)<br>
[Kursbaustein "E-Mail" >](../../manual_user/learningresources/Course_Element_EMail.de.md)<br>
[Test einrichten >](../../manual_user/learningresources/Course_Element_Test/Test_Setup.de.md)<br>
[Aufgabe einrichten >](../../manual_user/learningresources/Course_Element_Task/Task_Setup.de.md)<br>
[Test: Korrektur-Workflow >](../../manual_user/learningresources/Test_correction_workflow.de.md)<br>
[Course Planner: Zertifikatsprogramme >](../../manual_user/area_modules/Course_Planner_Certification_Programs.de.md)<br>
[Mitgliederverwaltung >](../../manual_user/learningresources/Members_management.de.md)<br>
[e-Assessment Administration: Test >](e-Assessment_Test.de.md)<br>
[Automatischer Kontolebenszyklus >](Life_cycles_-_Administration/Account_Lifecycle.de.md)<br>
[Automatischer Gruppen-Lebenszyklus >](Automatic_Group_Lifecycle.de.md)<br>
[Persönliche Konfiguration: Profil >](../../manual_user/personal_menu/Profile/index.de.md)<br>
[Customizing: Benutzer:innen-Attribute >](Customizing_User_Properties.de.md)

**Weiterführend**<br>
[Core-Konfiguration: Übersicht >](Core_functions/index.de.md)<br>
[Selbstregistration >](Login_Self-Registration.de.md)<br>
[WebDAV >](WebDAV.de.md)

[Zum Seitenanfang ^](#email_settings)
