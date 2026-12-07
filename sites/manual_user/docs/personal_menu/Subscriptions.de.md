# Persönliche Werkzeuge: Abonnements {: #subscriptions}

![Eintrag Abonnements, mit Rahmen markiert, an erster Stelle im Abschnitt Persönliche Werkzeuge des persönlichen Menüs: Einstieg zur Übersicht der Änderungen in allen abonnierten Elementen](assets/pers_menu_subscriptions_v4_de.png){ class="aside-right lightbox" }

## Steckbrief

Name | Abonnements
---------|----------
Icon | :o_icon_o_icon_notification:
Verfügbar seit | Release 7.1 oder früher
Funktionsgruppe | Persönliche Werkzeuge
Verwendungszweck | Änderungen in abonnierten Kursen, Gruppen, Projekten und Mappen verfolgen
Spezialität / Hinweis | Steht auch eingeladenen externen Personen zur Verfügung

:octicons-device-camera-video-24: **Video-Einführung**: [Abonnements](<https://www.youtube.com/embed/h9gOqt7TR7Q>){:target="_blank"}


Abonnieren Sie Elemente in Kursen, Gruppen, Projekten und Mappen, um rasch zu erfahren, was sich dort geändert hat.

Folgende Elemente sind abonnierbar:

  * Forum
  * Ordner
  * Wiki
  * Kalender
  * Aufgabe
  * Dateidiskussion
  * Mappen (Portfolio 2.0)
  * Mitteilungen
  * Teilnehmer:innen Ordner
  * Blog
  * Podcast
  * Video
  * Projekte [:octicons-tag-16:{ title="ab Release 18.0 (OO-6980)" }](https://track.frentix.com/issue/OO-6980)

<br>

## Abonnement einrichten {: #activate_abo}

Klicken Sie in einem abonnierbaren Kursbaustein auf das Glockensymbol rechts oben, sehen Sie die Übersicht der Neuerungen, die in diesem Kursbaustein angefallen sind.

Schalten Sie in diesem Popup-Fenster "Abonnieren" ein, erhalten Sie alle Benachrichtigungen über Neuerungen in diesem Kursbaustein automatisch. Sie müssen die Glockensymbole der einzelnen Kursbausteine dann nicht mehr selbst prüfen.

![Das gerahmte Glockensymbol öffnet den Schalter Abonnieren, die Zeiträume Letzte 7 Tage, Letzte 4 Wochen und Letzte 6 Monate sowie die letzte Nachricht](assets/pers_menu_subscriptions_activate_v1_de.png){ class="shadow lightbox" title="Popup Abonnements im Kursbaustein Forum" }

Bei einer Mappe, ob eigene oder an Sie freigegebene, steht das Glockensymbol nicht in einem Kursbaustein, sondern in der Mappe selbst: Öffnen Sie die Mappe, wechseln Sie in den Tab "Änderungsprotokoll" und klicken Sie rechts oben neben der Überschrift auf das Glockensymbol. Im Popup-Fenster schalten Sie "Abonnieren" ein. Mehr dazu unter [Meine Mappen](../area_modules/My_portfolio_binders.de.md).

[Zum Seitenanfang ^](#subscriptions)

---


## Ansicht der Benachrichtigungen aus Abonnements {: #view_notifications}

Unter "Abonnements" im persönlichen Menü können Sie alle Ihre Neuigkeiten gesammelt einsehen. Haben Sie "Abonnements" in den Einstellungen unter [Persönliche Werkzeuge](Settings.de.md#personal_tools) als Werkzeug ausgewählt, steht es stattdessen als Symbol in der Hauptnavigation.

Auf der Übersichtsseite, im **Tab "Neuigkeiten"**, wählen Sie unter "Änderungen seit" den Zeitraum und lassen sich die Änderungen anzeigen. Mit "Neuigkeiten per E-Mail verschicken" erhalten Sie die Liste zusätzlich per E-Mail.

![Gerahmtes Datumsfeld Änderungen seit legt den Zeitraum fest, darunter die Änderungen je Abonnement, rechts der Button Neuigkeiten per E-Mail verschicken](assets/subscriptions_news_v2_de.png){ class="shadow lightbox" title="Tab Neuigkeiten auf der Seite Abonnements · 2026.12.07" }

Alle Ihre Abonnements sind im **Tab "Abonnements"** aufgelistet. Mit dem Schalter in der Spalte "Status" setzen Sie ein Abonnement vorübergehend aus, mit dem Papierkorb-Symbol löschen Sie es.

![Liste aller Abonnements mit Filter nach Bereich; gerahmt die Spalte Status mit Schalter EIN oder AUS und der Papierkorb je Zeile zum Aussetzen oder Löschen](assets/subscriptions_subscriptions_v2_de.png){ class="shadow lightbox" title="Tab Abonnements auf der Seite Abonnements · 2026.12.07" }

Sie können sich auch mittels **RSS** über den Änderungsverlauf informieren lassen (siehe unten).

Wie oft Sie Änderungsmeldungen per E-Mail erhalten, oder ob Sie keine E-Mail erhalten wollen, legen Sie fest unter:<br>
`Persönliches Menü > Einstellungen > Tab "System" > Allgemeine Systemeinstellungen > E-Mail-Benachrichtigung`

Die E-Mails selbst verschickt OpenOlat nach einem Zeitplan, der in der Serverkonfiguration für die ganze Instanz festgelegt ist; im Standard läuft der Versand alle zwei Stunden. Endet Ihr Intervall zwischen zwei Läufen des Versands, kommt die E-Mail erst mit dem nächsten Lauf. Haben Sie "ausgeschaltet" gewählt, erhalten Sie keine E-Mail, die Neuigkeiten sehen Sie aber weiterhin hier im Tab "Neuigkeiten". Mehr dazu: [Einstellungen: E-Mail-Benachrichtigung](Settings.de.md#notification_interval)

Ist das **Portal** aktiviert, werden die Änderungsmeldungen auch dort unter "Meine Benachrichtigungen" angezeigt.

!!! note "Beispiel: Neue Testresultate"

    Personen mit Zugriff auf das Bewertungswerkzeug (z.B. Betreuer:innen oder Kursbesitzer:innen) können sich benachrichtigen lassen, wenn neue Testresultate eingegangen sind. Benutzerverwalter:innen können sich benachrichtigen lassen, wenn sich neue Benutzer:innen registriert haben.

[Zum Seitenanfang ^](#subscriptions)

---


## Globale Abos [:octicons-tag-16:{ title="ab Release 17.2.4 (OO-6739)" }](https://track.frentix.com/issue/OO-6739) {: #global_subscriptions}

Ist das globale Abonnement für Lernressourcen aktiviert, werden die Statusänderungen Ihrer Lernressourcen unter den persönlichen Abonnements im Tab "Neuigkeiten" aufgelistet und zusätzlich in der E-Mail mit den Neuigkeiten aus Ihren Abonnements aufgeführt.

Die Funktion ist standardmässig aktiviert und gilt für Besitzer:innen von Kursen und Lernressourcen. Im Tab "Abonnements" schalten Besitzer:innen das globale Abonnement aus oder wieder ein; löschen lässt es sich nicht.


!!! note "Beispiel: Benachrichtigung über Statuswechsel von Lernressourcen"

    Besitzer:innen von Kursen und Lernressourcen müssen mitunter informiert werden, wenn sich der Status ihrer Ressourcen durch andere Autor:innen oder, bei Verwendung des automatischen Kurs-Lebenszyklus, systemgesteuert ändert. Dies kann beispielsweise wichtig sein, wenn mehrere verantwortliche Personen einen Kurs gemeinsam administrieren oder der Kurs explizit auf den Status "Beendet" oder "Gelöscht" gesetzt wird.

[Zum Seitenanfang ^](#subscriptions)

---


## Abonnements abbestellen {: #unsubscribe}

Wenn Sie das Abonnement nicht mehr wollen, können Sie es an gleicher Stelle wie "Abonnieren" abbestellen oder im Tab "Abonnements" mit dem Papierkorb-Symbol löschen.

Das Abonnement erlischt ausserdem, wenn Sie nicht mehr Mitglied im entsprechenden Kurs oder in der entsprechenden Gruppe sind (direktes Mitglied oder Mitglied via Gruppe).

!!! note "Hinweis"

    In der **Benutzerverwaltung** werden sämtliche Abonnements einer Person angezeigt. Benutzerverwalter:innen können sie dort auch löschen.

[Zum Seitenanfang ^](#subscriptions)

---


## Neuigkeiten per RSS {: #rss}

**Warum sollte ich wissen, was RSS ist?**

Dank RSS sind Sie schnell und komfortabel über Änderungen in von Ihnen abonnierten Foren und Ordnern informiert. Auf einen Blick sehen Sie die Überschriften neuer Beiträge und was seit Ihrem letzten Besuch geschehen ist. Ausserdem erhalten Sie die entsprechenden Links, um direkt an den "Ort des Geschehens" in OpenOlat zu springen. Alles, was Sie für diesen Service benötigen, ist die Internet-Adresse der für Sie bereitgestellten RSS-Datei und ein sogenannter RSS-Reader.

**Wo finde ich die Adresse der RSS-Datei?**

Öffnen Sie den Tab "RSS-News-Feed" und klicken Sie auf den Link mit dem Symbol ![Symbol RSS](assets/icon_rss_small.png). Ein neues Browser-Fenster öffnet sich. Ignorieren Sie den Inhalt der Seite und kopieren Sie die Webadresse (URL) in die Zwischenablage. Fügen Sie die Webadresse dann in Ihren RSS-Reader ein.

![Tab RSS-News-Feed mit dem persönlichen Link OpenOlat-Neuigkeiten und RSS-Symbol, dessen Webadresse in den RSS-Reader kommt](assets/subscriptions_rss_v2_de.png){ class="shadow lightbox" title="Tab RSS-News-Feed auf der Seite Abonnements · 2026.12.07" }


**Wie komme ich an einen RSS-Reader?**

Wir empfehlen folgende Suchbegriffe: _RSS reader_, _RSS newsreader_, _feedreader_, um einen für Sie geeigneten RSS-Reader zu finden.

[Zum Seitenanfang ^](#subscriptions)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Meine Mappen >](../area_modules/My_portfolio_binders.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](Settings.de.md)

**Weiterführend**<br>
[Kursbaustein "Mitteilungen" >](../learningresources/Course_Element_Notifications.de.md)<br>
[Startseite >](../../manual_admin/administration/Landing_pages.de.md)<br>
[Core-Konfiguration: Übersicht >](../../manual_admin/administration/Core_functions/index.de.md)<br>
[Kontoeinstellungen verwalten >](../../manual_admin/usermanagement/Configure_User.de.md)<br>
[Wikipedia-Artikel zu RSS >](http://en.wikipedia.org/wiki/Rss_feed)

**youtube**<br>
[Abonnements](<https://www.youtube.com/embed/h9gOqt7TR7Q>){:target="_blank"}

[Zum Seitenanfang ^](#subscriptions)
