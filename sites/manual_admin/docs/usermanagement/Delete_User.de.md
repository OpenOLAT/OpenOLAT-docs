# Benutzer:in löschen {: #delete_user}


## Was geschieht beim Löschen eines Kontos? [:octicons-tag-16:{ title="ab Release 12.5 (OO-3476)" }](https://track.frentix.com/issue/OO-3476)

Wird das Konto einer Person gelöscht, ist sie in OpenOlat nicht mehr als registriert bekannt und nicht mehr auffindbar.

Beim Löschen wird das Konto nicht aus der Datenbank entfernt, sondern anonymisiert: Der Anmeldename wird durch eine anonyme Kennung ersetzt, die Profildaten werden geleert. Objekte, die mit dem Konto verknüpft sind (z. B. Beiträge, Zertifikate, Buchungsaufträge), bleiben dadurch bestehen, verweisen aber nur noch auf das anonymisierte Konto. In der Tabelle unten wird deshalb zwischen "gelöscht", "anonymisiert" und "erhalten" unterschieden.

Für die **Arbeitsergebnisse** dieser Person gelten beim Löschen ihres Kontos eigene Regeln. Siehe unten: [Was wird gelöscht?](#del_properties)


## Wer darf Konten von Benutzer:innen löschen?

Wer ein Konto endgültig entfernen will, braucht dafür die Rolle Administrator:in. Nur ihr zeigt die Benutzerverwaltung über der Trefferliste den Button "Konto löschen".

Die Benutzerverwaltung selbst erreichen mehrere Rollen:

* Benutzerverwalter:in
* Rollenverwalter:in
* Principal
* Administrator:in
* Systemadministrator:in

Diese Rollen suchen Konten. Was sie an einem Konto ändern dürfen, zeigen die Buttons über der Trefferliste, sobald ein Konto markiert ist:

* Administrator:innen erhalten "Kontoeinstellungen ändern", "Status ändern" und "Konto löschen".
* Rollenverwalter:innen erhalten "Kontoeinstellungen ändern" und "Status ändern".
* Benutzerverwalter:innen erhalten "Kontoeinstellungen ändern". Den Status eines Kontos ändern sie im Tab "Konto" des einzelnen Kontos.
* Principals und Systemadministrator:innen ohne die Rolle Administrator:in erhalten keinen dieser Buttons und sehen im Tab "Konto" kein Feld "Status".

Bei Konten mit der Rolle Administrator:in, Systemadministrator:in oder Rollenverwalter:in lässt sich der Status im Tab "Konto" nicht ändern.

Den Bereich "Konten löschen" sehen in der Standardversion von OpenOlat nur Administrator:innen. Manche OpenOlat-Versionen zeigen ihn zusätzlich Benutzerverwalter:innen und Rollenverwalter:innen, beschränkt auf die Organisationen, in denen sie diese Rolle haben. Das ist keine Einstellung der System-Administration. Den Button "Konto löschen" erhalten sie auch dort nicht, löschen also selbst keine Konten. Systemadministrator:innen lösen Löschungen zusätzlich über den automatischen Kontolebenszyklus aus.

[Zum Seitenanfang ^](#delete_user)

---


## Variante 1: über die Kontosuche {: #delete_user_var1}

**Schritt 1:**<br>
Suchen Sie in der Kontosuche die Konten, die Sie löschen wollen:<br>
`Benutzerverwaltung > Kontosuche`

**Schritt 2:**<br>
Markieren Sie im Suchergebnis die zu löschenden Benutzer:innen in der Checkbox am Anfang der Zeile. Sobald mindestens 1 Person markiert ist, erscheint u.a. der Button "Konto löschen" über der Liste.

![Kontrollkästchen einer Zeile angehakt, darüber erscheint der Button Konto löschen](assets/delete_user_var1_step2_v2_de.png){ class="shadow lightbox" title="Trefferliste der Kontosuche · 2026.12.07" }

**Schritt 3:**<br>
Nach Klick auf diesen Button erscheint nochmals eine Sicherheitsabfrage, die Sie bestätigen müssen.

![Sicherheitsabfrage Konto löschen mit Warnhinweis und Kontrollkästchen Bestätigung, das vor dem Löschen anzuhaken ist](assets/delete_user_var1_step3_v2_de.png){ class="shadow lightbox" title="Sicherheitsabfrage über der Kontosuche · 2026.12.07" }

[Zum Seitenanfang ^](#delete_user)

---

## Variante 2: mit Suche nach Konten ohne Aktivität / deaktivierten Konten [:octicons-tag-16:{ title="ab Release 15.1 (OO-4460)" }](https://track.frentix.com/issue/OO-4460){:target="_blank"} {: #delete_user_var2}

**Schritt 1:**<br>
Auch über den Link "Konten löschen" wählen Sie Konten aus und löschen sie:<br>
`Benutzerverwaltung > Konten löschen`

![Link Konten löschen in der Werkzeugleiste über dem Suchformular](assets/delete_user_var2_step1_v2_de.png){ class="shadow lightbox" title="Werkzeugleiste der Kontosuche · 2026.12.07" }

**Schritt 2:**<br>
Die potenziellen Kandidat:innen für eine Löschung sind auf 3 Tabs vorsortiert. Sie zeigen die Konten vor der Deaktivierung, nach der Deaktivierung und vor der Löschung:

**Tab "Konten ohne Aktivität":** Benutzer:innen, die sich seit einer eingestellten Anzahl Tage nicht mehr angemeldet haben und deren Konto noch nicht inaktiv ist. Die Anzahl Tage legen Systemadministrator:innen in der System-Administration im Feld "Anzahl Tage vor Deaktivierung" fest: `Administration > Lebenszyklen > Konto`. Ist dort der Schalter "Konten nach Inaktivität deaktivieren" ausgeschaltet, erscheinen die Konten, sobald diese Anzahl Tage abgelaufen ist. Ist er eingeschaltet, erscheinen sie schon zu Beginn der Reaktionsfrist. Die Reaktionsfrist ist die Zeit zwischen der Warnung per E-Mail und der Deaktivierung. Wie viele Tage vor der Deaktivierung die Warnung kommt, steht im Feld "Anzahl Tage vor Mailbenachrichtigung".

**Tab "Deaktivierte Konten":** Benutzer:innen, deren Konto automatisch oder manuell deaktiviert wurde und deshalb den Status "Inaktiv" trägt.

**Tab "Bereit zu löschen":** Benutzer:innen mit inaktivem Konto, deren letzte Anmeldung länger zurückliegt als die Anzahl Tage im Feld "Anzahl Tage vor Deaktivierung". Ist der Schalter "Inaktive Konten löschen" eingeschaltet, erscheinen die Konten auch hier schon früher, und zwar um die Reaktionsfrist der Deaktivierung. Massgebend ist für diesen Tab also die letzte Anmeldung, nicht das Feld "Anzahl Tage vor Löschung": Ein Konto, das der automatische Kontolebenszyklus deaktiviert hat, steht deshalb in der Regel schon hier, bevor die automatische Löschung fällig ist.

Räumen Sie Wegwerf- oder Importkonten auf, finden Sie Konten, mit denen sich nie jemand angemeldet hat, im Tab "Deaktivierte Konten", sobald sie inaktiv sind, gleich ob von Hand mit "Status ändern" oder automatisch deaktiviert. Die Tabs "Konten ohne Aktivität" und "Bereit zu löschen" wählen nach der letzten Anmeldung aus und zeigen solche Konten deshalb nie. Der automatische Kontolebenszyklus erfasst sie trotzdem: Ist "Konten nach Inaktivität deaktivieren" eingeschaltet, deaktiviert er sie, gerechnet ab dem Erstellungsdatum des Kontos. Ist "Inaktive Konten löschen" eingeschaltet, löscht er sie, sobald sie so viele Tage inaktiv waren, wie das Feld "Anzahl Tage vor Löschung" angibt, gerechnet ab dem Inaktivierungsdatum. Wann die Löschung fällig ist, zeigt dann im Tab "Konto" des einzelnen Kontos das Feld "Tage bis Löschung".

Auf allen drei Tabs lässt sich die Liste mit dem Filter "Inaktivierung" nach Zeitraum einschränken. Beim Öffnen eines Tabs ist der Filter ausgeblendet. Er erscheint nach einem Klick auf den Pfeil unter den Tabs, der beim Darüberfahren mit der Maus "Suchfilter einblenden" anzeigt. Im Filter wählen Sie eine der beiden Optionen, geben eine Zahl ein, wählen Tage, Wochen, Monate oder Jahre und klicken auf "Übernehmen":

* "Kontoablauf in den nächsten" zeigt noch nicht deaktivierte Konten mit hinterlegtem Ablaufdatum, deren Deaktivierung in den gewählten Zeitraum fällt.
* "Inaktiv seit den letzten" zeigt Konten, die im gewählten Zeitraum deaktiviert wurden.

!!! info "Konfiguration des automatischen Kontolebenszyklus"
    Der automatische Kontolebenszyklus läuft in zwei Schritten: Deaktivierung und Löschung. Unabhängig davon deaktiviert der Kontoablauf ein Konto an seinem hinterlegten Ablaufdatum. Welche Fristen und Benachrichtigungen gelten, wird in der System-Administration festgelegt: `Administration > Lebenszyklen > Konto`<br>
    [Details zum automatischen Kontolebenszyklus](../administration/Life_cycles_-_Administration/Account_Lifecycle.de.md)

![Drei Tabs Konten ohne Aktivität, Deaktivierte Konten und Bereit zu löschen, darunter der geöffnete Filter Inaktivierung](assets/delete_user_var2_step2_v2_de.png){ class="shadow lightbox" title="Ansicht Konten löschen in der Kontosuche · 2026.12.08" }

**Schritt 3:**<br>
Markieren Sie die zu löschenden Benutzer:innen in der Checkbox am Anfang der Zeile. Sobald mindestens 1 Person markiert ist, erscheint u.a. der Button "Konto löschen" über der Liste.

![Markierte Zeile im Tab Deaktivierte Konten, darüber der Button Konto löschen neben Kontoeinstellungen ändern und Status ändern](assets/delete_user_var2_step3_v2_de.png){ class="shadow lightbox" title="Ansicht Konten löschen in der Kontosuche · 2026.12.08" }

**Schritt 4:**<br>
Nach Klick auf diesen Button erscheint nochmals eine Sicherheitsabfrage, die Sie bestätigen müssen.

[Zum Seitenanfang ^](#delete_user)

---

## Variante 3: Automatisches Löschen {: #delete_user_var3}

Ist im automatischen Kontolebenszyklus der Schalter "Inaktive Konten löschen" eingeschaltet, löscht OpenOlat ein inaktives Konto ohne weiteres Zutun, sobald es nach der Deaktivierung so viele Tage inaktiv war, wie das Feld "Anzahl Tage vor Löschung" angibt.

[Details zum automatischen Kontolebenszyklus >](../administration/Life_cycles_-_Administration/Account_Lifecycle.de.md)<br>
[Wie manage ich Lebenszyklen von Gruppen, Kursen oder Benutzerkonten? >](../../manual_how-to/lifecycle/lifecycle.de.md#user_account_lifecycle)

[Zum Seitenanfang ^](#delete_user)

---

## Was wird gelöscht? {: #del_properties}

Bevor Sie ein Konto löschen, sehen Sie hier, welche Informationen verloren gehen und welche bestehen bleiben. Grundsätzlich gilt:

* Persönliche Angaben löscht OpenOlat endgültig, zum Beispiel die Telefonnummer.
* Arbeitsergebnisse, die andere noch brauchen, bleiben ohne Namen erhalten, zum Beispiel ein Forumsbeitrag, ohne den eine Diskussion ihren Sinn verliert.
* Angaben mit Aufbewahrungspflicht bleiben vollständig erhalten, zum Beispiel die Rechnungsadresse.

Wo ein Arbeitsergebnis ohne Namen erhalten bleibt, steht an der Stelle des Namens "Unbekannte:r Benutzer:in", auf Englisch "Unknown user". OpenOlat setzt diese Bezeichnung bei jeder Löschung von selbst ein, auch wenn der automatische Kontolebenszyklus das Konto löscht. Bei bestimmten Personen, zum Beispiel bei Administrator:innen, Autor:innen und externen Korrektor:innen, bleibt der Name stehen, siehe [Wessen Name bleibt erhalten?](#name_retention).

Im Forum, bei Badges und bei Kommentaren erscheint die Bezeichnung in der Sprache, die die lesende Person eingestellt hat. Andere Listen, zum Beispiel ein Ordner in der Spalte "Erstellt von", zeigen sie in der Standardsprache der OpenOlat-Instanz. Ist die Standardsprache Englisch, steht deshalb im Ordner "Unknown user", während dieselbe Person im Forum "Unbekannte:r Benutzer:in" heisst. Die Standardsprache legen Systemadministrator:innen in der System-Administration fest: `Administration > Core-Konfiguration > Sprache und Region`. [:octicons-tag-16:{ title="ab Release 21.2 (OO-9819)" }](https://track.frentix.com/issue/OO-9819)

Am häufigsten gefragt wird nach den Medien im Media Center. Zuerst löscht OpenOlat die eigenen ePortfolio-Mappen der Person. Ein Medium bleibt erhalten, wenn es danach noch in eine Seite eingebunden ist:

![Entscheidungsbaum: Ein Medium, das in eine Seite eingebunden ist, bleibt nach der Kontolöschung erhalten, alle anderen Medien werden endgültig gelöscht](assets/delete_user_media_decision_v1_de.svg){ class="shadow lightbox" title="Medien beim Löschen eines Kontos" }

Die Symbole in der Tabelle zeigen, woran OpenOlat eine Information bindet:

:octicons-person-24: = direkt an die Person<br>
:octicons-package-24: = an einen Kurs, eine Gruppe oder ein ähnliches Objekt<br>
:octicons-infinity-24: = an das OpenOlat-System

|Information|Was geschieht damit?|
|---| ---------------------------------------- |
|`Benutzerverwaltung > Profil` :octicons-person-24: |**Gelöscht werden:** Anmeldename, Vorname, Nachname, E-Mail, E-Mail-Signatur, Geburtsdatum, Geschlecht, Telefon Privat, Telefon Mobil, Telefon Geschäft, Skype ID, XING Profilname, ICQ, Homepage, Strasse, Adresszusatz, Postfach, Postleitzahl, Region/Kanton, Stadt, Land, Institution, Institutionsnummer (Matrikelnummer), Institutions-E-Mail, Organisationseinheit, Studiengruppe, Studienfach, Persönlicher Text "Über mich", persönliches Profilbild  **Ausnahme:** Bei Personen mit einer administrativen Rolle bleiben Vorname und Nachname erhalten, siehe [Wessen Name bleibt erhalten?](#name_retention).|
|`Benutzerverwaltung > Visitenkarte` :octicons-person-24:|Die Visitenkarte verschwindet überall in OpenOlat, zum Beispiel im Forum und bei Kommentaren. Ihre Angaben stammen aus dem Profil und werden mit ihm gelöscht.|
|`Benutzerverwaltung > Systemeinstellungen` :octicons-person-24: | Es werden alle Systemeinstellungen gelöscht: allgemeine Systemeinstellungen (z. B. die Sprache), spezielle Systemeinstellungen (z. B. die Startseite) und persönliche Werkzeuge.|
|`Benutzerverwaltung > Konto` :octicons-person-24:| Das Konto erhält den Status "Gelöscht". Erstellungsdatum und Datum der letzten Anmeldung bleiben erhalten. Sie stehen in der Kontosuche in der Tabelle [Gelöschte Konten](Search_Users.de.md#status). |
|**Rollen** :octicons-person-24: :octicons-package-24: | Die in der Benutzerverwaltung zugeteilten Rollen und Berechtigungen werden gelöscht. |
|`Benutzerverwaltung > Passwort` :octicons-person-24: | Das Passwort gelöschter Benutzer:innen wird unwiederbringlich gelöscht.|
|`Benutzerverwaltung > Authentifizierungen` :octicons-person-24: | Alle Authentifizierungsmöglichkeiten werden gelöscht.|
|`Benutzerverwaltung > Attribute` :octicons-person-24: | Attribute werden komplett gelöscht.|
|`Benutzerverwaltung > GUI-Einstellungen` :octicons-person-24: | Die GUI-Einstellungen werden komplett gelöscht.|
|**Buchungsaufträge** :octicons-person-24: :octicons-package-24: :octicons-infinity-24: |Buchungsaufträge bleiben erhalten, auch solche vom Typ "Rechnung". Der Name im Buchungsauftrag stammt aus dem Profil und wird mit ihm anonymisiert. Ausnahmen: siehe [Wessen Name bleibt erhalten?](#name_retention).|
|**Rechnungsadresse** :octicons-person-24: :octicons-package-24: :octicons-infinity-24: |Um Zahlungen nachvollziehen zu können (z. B. für Steuerbehörden), bleiben die Rechnungsadressen erhalten, samt den Namenszeilen der Adresse.|
|**Nachteilsausgleich** :octicons-person-24: | Erfasste Nachteilsausgleiche bleiben erhalten und verweisen auf das anonymisierte Konto. |
|**Abonnements** :octicons-person-24: | Alle Abonnements werden gelöscht.|
|**Beziehungen** :octicons-person-24: | Beziehungen zu anderen Benutzer:innen bleiben erhalten und verweisen auf das anonymisierte Konto.|
|**Zugehörigkeit zu Organisationen** :octicons-person-24: | Die Mitgliedschaft in Organisationen wird gelöscht. |
|**Quota** :octicons-person-24: | Der persönliche Speicherplatz (Quota) samt zugehöriger Einstellungen wird gelöscht. |
|**Termine und Absenzen** :octicons-person-24: | Die Anwesenheitskontrollen der Person mit den darin erfassten Absenzen werden gelöscht, ebenso ihre Anwesenheitsquote je Kurs. Abmeldungen und Dispense bleiben erhalten und verweisen auf das anonymisierte Konto.|
|**Kompetenzen** :octicons-person-24: | Kompetenzen werden gelöscht.|
|**Course-Planner-Rollen** :octicons-person-24: | Die Course-Planner-Rollen werden als Mitgliedschaften mit dem Konto gelöscht. |
|**Persönlicher Kalender** :octicons-person-24: | Der persönliche Kalender wird gelöscht.|
|**Chatverlauf** :octicons-person-24: | Die Chat-Nachrichten der Person werden gelöscht, ebenso ihr Eintrag in den Kontaktlisten und die Chat-Einstellungen. Die Beiträge der Gesprächspartner:innen in denselben Unterhaltungen bleiben bestehen.|
|**Persönlicher Ordner** :octicons-person-24: |Der persönliche Ordner wird gelöscht.|
|**Portfolio** :octicons-person-24: | Mappen, deren einzige Besitzer:in die gelöschte Person ist, werden mit ihren Bereichen und Einträgen gelöscht. Sie verschwinden auch bei den Personen, für die sie freigegeben waren. Mappen mit weiteren Besitzer:innen und Mappen-Vorlagen bleiben bestehen.|
|**Kommentare** :octicons-person-24: :octicons-package-24: | Die Kommentare der gelöschten Person werden zusammen mit den angehängten Dateien gelöscht: in Kursen, an Videos, im Fragenpool, in Blogs, in Podcasts und in der Bibliothek. Zwei Arten von Kommentaren bleiben mit Text und Dateien lesbar:<br>1) Kommentare an ePortfolio-Einträgen, weil sie zur Bewertung der Portfolioarbeit gehören. Das gilt auch für Kommentare der Person an ihren eigenen Seiten und an Mappen aus einer früheren Portfolio-Version.<br>2) Kommentare, auf die jemand geantwortet hat, überall in OpenOlat. Ohne sie verlieren die Antworten ihren Bezug.<br>Als Verfasser:in steht dort "Unbekannte:r Benutzer:in", mit dem Icon eines gelöschten Kontos an der Stelle des Profilbilds. Hatte die Person eine administrative Rolle, bleiben Vor- und Nachname sichtbar, siehe [Wessen Name bleibt erhalten?](#name_retention).<br>Die erhaltenen Kommentare und ihre Dateien verschwinden, sobald die zugehörige Seite, der Bereich, die Mappe oder der Kurs gelöscht wird. [:octicons-tag-16:{ title="ab Release 20.3.10 (OO-9632)" }](https://track.frentix.com/issue/OO-9632)|
|**Persönliche To-dos** :octicons-person-24: | Der To-do-Eintrag bleibt erhalten und ist danach niemandem mehr zugewiesen. To-dos in Projekten: siehe unten. |
|**Internes Postfach** :octicons-person-24: |Alle E-Mails im Postfach des persönlichen Menüs werden gelöscht.|
|**Empfänger:in einer Erinnerungsmail** :octicons-package-24: |OpenOlat stellt die Empfängerliste einer Erinnerungsmail bei jeder Prüfung der Regeln neu zusammen. Nach dem Löschen gehen die Mails nur noch an die übrigen Empfänger:innen.|
|**Mitgliedschaft in Gruppen** :octicons-person-24: :octicons-package-24: | Die Mitgliedschaften in Gruppen werden gelöscht. War die gelöschte Person die einzige Gruppenbetreuer:in, wird ersatzweise das Administrator-Konto, das die Serverkonfiguration dafür festlegt, als Gruppenbetreuer:in eingetragen.<br>Die Gruppen selbst bleiben bestehen, auch wenn die gelöschte Person ihr einziges Mitglied war. Gruppen, die niemand mehr besucht, inaktiviert und löscht später der Gruppen-Lebenszyklus, sofern er eingeschaltet ist.|
|**Mitgliedschaft in Projekten** :octicons-person-24: :octicons-package-24: |Die Mitgliedschaft in Projekten wird gelöscht.|
|**To-dos in Projekten** :octicons-person-24: |Alle To-dos der Person bleiben erhalten, auch erledigte und solche, die sie für andere erstellt hat. So bleibt der Ablauf des Projekts ersichtlich. Die To-dos, die ihr zugewiesen waren, sind danach niemandem mehr zugewiesen. Weisen Sie unerledigte To-dos neu zu.|
|**Mitgliedschaft in Kursen** :octicons-person-24: | Kursmitgliedschaften werden gelöscht, auch wenn die Rolle in diesem Kurs "Besitzer:in" und "Betreuer:in" war. War die gelöschte Person die einzige Besitzer:in, wird ersatzweise das Administrator-Konto, das die Serverkonfiguration dafür festlegt, als Besitzer:in des Kurses eingetragen. Dasselbe Konto ersetzt sie als Ersteller:in.|
|**Daten im Kursbaustein Aufgabe** :octicons-person-24: :octicons-package-24: |Innerhalb einer Aufgabe von der gelöschten Person erstellte und hochgeladene Dokumente werden gelöscht (z. B. draw.io, Word, Excel, PowerPoint).|
|**Daten des Peer Reviews im Kursbaustein Aufgabe** :octicons-person-24: :octicons-package-24: | Die von der Person abgegebenen bzw. hochgeladenen Dateien werden gelöscht. Die Peer-Review-Datensätze (Zuordnungen, Bewertungen) bleiben erhalten und verweisen auf das anonymisierte Konto. |
|**Daten im Kursbaustein "Teilnehmer:innen Ordner"** :octicons-person-24: :octicons-package-24: | Die Dateien der Person im Kursbaustein "Teilnehmer:innen Ordner" werden gelöscht. |
|**Daten im Kursbaustein Forum** :octicons-person-24: :octicons-package-24: |Die Forumsbeiträge der Person bleiben erhalten, auch ihre Antworten auf andere Beiträge. An der Stelle des Namens steht "Unbekannte:r Benutzer:in". Hatte die Person eine administrative Rolle, bleiben Vor- und Nachname sichtbar, siehe [Wessen Name bleibt erhalten?](#name_retention).|
|**Daten im Kursbaustein BBB** :octicons-person-24: :octicons-package-24: |Die Einträge der Person als Teilnehmer:in von BBB-Meetings werden gelöscht.|
|**Daten im Kursbaustein Adobe Connect** :octicons-person-24: :octicons-package-24: |Die in OpenOlat gespeicherte Verknüpfung mit dem Adobe-Connect-Konto der Person wird gelöscht.|
|**Daten im Kursbaustein Vitero** :octicons-person-24: :octicons-package-24: |Das Konto der Person auf dem Vitero-Server wird gelöscht. In der Serverkonfiguration lässt sich diese Löschung ausschalten.|
|**Office for the web** :octicons-person-24: :octicons-package-24: |Die in OpenOlat gespeicherten Zugriffe der Person auf Dokumente im Editor werden gelöscht.|
|**Testresultate** :octicons-person-24: | Sämtliche Testresultate (Test-Sessions inkl. Antworten und Ergebnissen) werden gelöscht. |
|**Leistungsnachweise** :octicons-person-24: | Alle Leistungsnachweise der Person werden gelöscht. |
|**Zertifikate** :octicons-person-24: | Zertifikate bleiben erhalten und verweisen auf das anonymisierte Konto, mit und ohne QR-Code oder URL zur Verifizierung. So lässt sich ihre Echtheit weiterhin bestätigen. Bitten Sie die Person vor dem Löschen, ihre Zertifikate herunterzuladen: `Persönliches Menü > Zertifikate`.|
|**Extern erworbene Zertifikate** :octicons-person-24: |Zertifikate, welche die Person selbst in OpenOlat hochgeladen hat, bleiben ebenfalls erhalten.|
|`Benutzerverwaltung > Badges` :octicons-person-24: | Badges bleiben bestehen, damit ihre Echtheit weiterhin bestätigt werden kann. Bitten Sie die Person vor dem Löschen, ihre Badges herunterzuladen: `Persönliches Menü > Badges`.<br>In der Liste der vergebenen globalen Badges steht an der Stelle des Namens der Empfänger:in "Unbekannte:r Benutzer:in". Hatte die Person eine administrative Rolle, bleiben Vor- und Nachname sichtbar, siehe [Wessen Name bleibt erhalten?](#name_retention). Wann und durch wen der Badge vergeben wurde, ist weiterhin ersichtlich. Ein Badge, den Sie mit "Widerrufen" entziehen, bleibt mit dem Status "Widerrufen" in der Liste. Systemadministrator:innen finden die Liste in der System-Administration: `Administration > e-Assessment > OpenBadges > Vergebene globale Badges`. |
|**Rolle Besitzer:in in Lernressourcen und Kursen** :octicons-package-24: | Lernressourcen und Kurse bleiben erhalten, auch Tests und Lernressourcen, die weder publiziert noch in einem Kurs verwendet sind. War die gelöschte Person die einzige Besitzer:in, wird ersatzweise das Administrator-Konto, das die Serverkonfiguration dafür festlegt, als Besitzer:in eingetragen.|
|**Im Fragenpool enthaltene Fragen** :octicons-person-24: :octicons-package-24:| Fragen aus dem Fragenpool werden nur gelöscht, wenn die Person deren einzige Autor:in ist und in der System-Administration unter `Administration > e-Assessment > Fragenpool` die Einstellung "Fragen löschen, wenn Autor:in gelöscht" aktiviert ist. Fragen mit weiteren Autor:innen sowie alle Fragen bei deaktivierter Einstellung bleiben erhalten. |
|**Im Media Center erstellte Elemente** :octicons-person-24: :octicons-package-24: | **Vor dem Löschen:** Bitten Sie die Person, benötigte Medien herunterzuladen. Soll ein Medium im System bleiben, binden Sie es vorher in eine Seite ein. Eine Freigabe im Media Center schützt das Medium nicht.<br>**Bleibt erhalten:** ein Medium, das in den Kursbaustein "Seite" oder in eine ePortfolio-Seite eingebunden ist, auch in die Seite einer anderen Person. Es ist danach niemandem mehr zugeordnet. Administrator:innen und Lernressourcenverwalter:innen finden es unter `Persönliches Menü > Media Center > Segment "Medienverwaltung"`.<br>**Wird endgültig gelöscht:** ein Medium, das nirgends eingebunden ist, oder nur in einer ePortfolio-Mappe, die mit dem Konto gelöscht wird. |
|**Externe Korrektor:innen** :octicons-package-24:| OpenOlat entfernt die Person aus den Listen der Korrekturaufträge. Ihr Vorname und Nachname bleiben erhalten, siehe [Wessen Name bleibt erhalten?](#name_retention). Was mit ihren Aufträgen geschieht, steht in der nächsten Zeile. [:octicons-tag-16:{ title="ab Release 21.0 (OO-6914)" }](https://track.frentix.com/issue/OO-6914)|
|**Korrekturaufträge** :octicons-person-24: :octicons-package-24: | **Erledigte Aufträge** der externen Korrektor:in werden gelöscht, die Bewertungen der Teilnehmer:innen bleiben erhalten. Wer korrigiert hat, sehen Kursbesitzer:innen im Bewertungswerkzeug beim Test-Kursbaustein der Teilnehmer:in ganz unten im "Änderungsverlauf".<br>**Noch nicht erledigte Aufträge** stehen im Bewertungswerkzeug der Kursbesitzer:in in der Liste "Offene Bewertungen".<br>**Für die Abrechnung** bleiben Korrekturzeit und "Erledigt am" im Excel-Report im Worksheet "Archive" erhalten (siehe [Test: Korrektur-Workflow, Report / Excel-Export](../../manual_user/learningresources/Test_correction_workflow.de.md#report_export)).|
|**Statistiken** :octicons-infinity-24: |Die Kursstatistiken zählen Zugriffe ohne Bezug zu einer Person. Die Zugriffe der gelöschten Person bleiben darin enthalten.|
|**Umfrageergebnisse aus dem Qualitätsmanagement** :octicons-infinity-24: |Im Rahmen des Qualitätsmanagements ausgefüllte Formulare speichert OpenOlat anonymisiert. Sie bleiben deshalb erhalten.|
|**Log-Tabellen** :octicons-infinity-24:| Log-Einträge bleiben erhalten. Sie enthalten statt eines Namens die interne Nummer des Kontos. Beim Herunterladen der Kurslogdaten ergänzt OpenOlat Vor- und Nachname, soweit das Konto sie noch enthält, siehe [Wessen Name bleibt erhalten?](#name_retention). Ob personenbezogen oder anonym geloggt wird, legt die Serverkonfiguration zum anonymen Logging fest. |


### Wessen Name bleibt erhalten? {: #name_retention}

Nach dem Löschen eines Kontos zeigen Forum, Badges, Bewertungen und Kurslogdaten bei einigen Personen weiterhin Vorname und Nachname. Bei allen anderen steht an dieser Stelle "Unbekannte:r Benutzer:in", in den Kurslogdaten die anonyme Kennung, die beim Löschen den Anmeldenamen ersetzt. Die folgende Liste sagt verbindlich, für wen der Name erhalten bleibt, etwa für die Antwort auf eine Datenschutzanfrage.

Diese Personen handeln in einer institutionellen Funktion. Ihre Einträge in den Kurslogdaten, ihre Bewertungen und ähnliche Aktionen sollen deshalb auch nach dem Löschen lesbar und zuordenbar bleiben.

Massgebend sind die Rollen, welche die Person zum Zeitpunkt der Löschung hat. Die Regel ist fest vorgegeben und gilt für alle drei Löschwege dieser Seite, auch für die Löschung durch den automatischen Kontolebenszyklus.

Vorname und Nachname bleiben erhalten, wenn die Person mindestens eine dieser Rollen hat:

* Systemadministrator:in
* Administrator:in
* Benutzerverwalter:in
* Lernressourcenverwalter:in
* Gruppenverwalter:in
* Poolverwalter:in
* Kursplaner:in
* Autor:in
* Besitzer:in einer Lernressource, zum Beispiel eines Kurses

Unabhängig von jeder Rolle bleibt ausserdem der Name externer Korrektor:innen erhalten. Es genügt, dass die Person in einem Korrekturauftrag als Korrektor:in eingetragen war.

Bei allen anderen Rollen wird der Name anonymisiert. Dazu gehören:

* Rollenverwalter:in
* Absenzenverwalter:in
* Qualitätsverwalter:in
* Projektverwalter:in
* Selectusverwalter:in
* Linienvorgesetzte:r
* Ausbildungsverantwortliche:r
* Principal
* Betreuer:in eines Kurses oder einer Gruppe
* Teilnehmer:in
* Benutzer:in
* Einladung (eingeladene Person)
* Gast

"Administrativ" ist hier also enger gefasst als bei der Vergabe von Rollen in der Benutzerverwaltung. Auch Rollenverwalter:innen und Qualitätsverwalter:innen verlieren beim Löschen ihren Namen.

Wer die Benutzerverwaltung erreicht, findet die gelöschten Konten in der [Kontosuche, Status "Gelöschte Konten"](Search_Users.de.md#status). Vorname und Nachname stehen dort bei den Konten, deren Name erhalten blieb. Die Spalte "Rollen" zeigt, welche Rollen das Konto beim Löschen hatte. Mit der Aktion "Entfernen" in der letzten Spalte löschen Sie Vorname und Nachname auch bei diesen Konten endgültig.


[Zum Seitenanfang ^](#delete_user)

---



## Wann kann ein Konto nicht gelöscht werden? {: #none_deleted_user}

Konten mit dem Status **"Aktiv und nicht löschbar"** können nicht gelöscht werden, weder manuell noch automatisch. In der Kontosuche erscheinen sie zwar und lassen sich auch markieren, beim Löschen nimmt OpenOlat sie aber aus der Auswahl heraus. Dieser Status wird typischerweise für Systemkonten wie das Administrator-Konto vergeben.

Bei der **automatischen Löschung** über den automatischen Kontolebenszyklus greift zusätzlich eine Sicherung: Würde der Anteil der auf einmal zu löschenden Konten an allen aktiven und inaktiven Konten einen Prozentwert erreichen oder überschreiten, bricht die automatische Löschung vollständig ab. Der Prozentwert ist Teil der Serverkonfiguration, Standard sind 50 Prozent.


[Zum Seitenanfang ^](#delete_user)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Automatischer Kontolebenszyklus >](../administration/Life_cycles_-_Administration/Account_Lifecycle.de.md)<br>
[Wie manage ich Lebenszyklen von Gruppen, Kursen oder Benutzerkonten? >](../../manual_how-to/lifecycle/lifecycle.de.md)<br>
[Test: Korrektur-Workflow >](../../manual_user/learningresources/Test_correction_workflow.de.md)<br>
[Kontosuche >](Search_Users.de.md)

**Weiterführend**<br>
[Benutzerverwaltung >](index.de.md)<br>
[Kontoeinstellungen verwalten >](Configure_User.de.md)<br>
[Datenschutz >](Data_protection.de.md)<br>
[Media Center: Konzept >](../../manual_user/basic_concepts/Media_Center_Concept/index.de.md)<br>
[Meine Mappen >](../../manual_user/area_modules/My_portfolio_binders.de.md)

[Zum Seitenanfang ^](#delete_user)
