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

Wird ein Konto gelöscht,

* sollen manche Informationen unwiederbringlich gelöscht werden (z.B. Telefonnummer)
* können/sollen manche Informationen ohne Namen erhalten bleiben (z.B. Forumsbeitrag, ohne den ein Diskussionstrang seinen Sinn verlieren würde)
* müssen manche Informationen erhalten bleiben (z.B. Rechnungsadresse -> Aufbewahrungspflicht)

Dabei muss berücksichtigt werden, dass OpenOlat die Informationen an unterschiedliche Objekte bindet:

:octicons-person-24: = Information ist direkt an die **Person** gebunden<br>
:octicons-package-24: = Information wird zusammen mit einem **Kurs/einer Gruppe/o.a.** gespeichert<br>
:octicons-infinity-24: = Information wird im **OpenOlat-System** gespeichert

Am häufigsten gefragt wird nach den Medien im Media Center. Dort entscheidet eine einzige Frage über das Schicksal eines Mediums, und die Grafik zeigt sie mit ihren beiden Ausgängen.

![Entscheidungsbaum von der Kontolöschung bis zu erhalten oder endgültig gelöscht](assets/delete_user_media_decision_v1_de.svg){ class="shadow lightbox" title="Medien beim Löschen eines Kontos" }

|Information|Was geschieht damit?|
|---| ---------------------------------------- |
|`Benutzerverwaltung > Profil` :octicons-person-24: |**Gelöscht werden:** Anmeldename, Vorname, Nachname, E-Mail, E-Mail-Signatur, Geburtsdatum, Geschlecht, Telefon Privat, Telefon Mobil, Telefon Geschäft, Skype ID, XING Profilname, ICQ, Homepage, Strasse, Adresszusatz, Postfach, Postleitzahl, Region/Kanton, Stadt, Land, Institution, Institutionsnummer (Matrikelnummer), Institutions-E-Mail, Organisationseinheit, Studiengruppe, Studienfach, Persönlicher Text "Über mich", persönliches Profilbild  **Ausnahme:** Bei Personen mit einer administrativen Rolle bleiben Vorname und Nachname erhalten, siehe [Wessen Name bleibt erhalten?](#name_retention).|
|`Benutzerverwaltung > Visitenkarte` :octicons-person-24:|Alle Angaben auf der Visitenkarte werden aus dem Profil übernommen, deshalb stehen sie nach dem Löschen des Profils auch nicht mehr für die Visitenkarte zur Verfügung. Die Visitenkarte der Person wird nicht mehr in OpenOlat (z. B. im Forum oder bei Kommentaren) angezeigt.|
|`Benutzerverwaltung > Systemeinstellungen` :octicons-person-24: | Es werden alle Systemeinstellungen gelöscht: Allgemeine Systemeinstellungen (z.B. die Sprache), spezielle Systemeinstellungen (z.B die Startseite) und persönliche Werkzeuge.|
|`Benutzerverwaltung > Konto` :octicons-person-24:| Kontotyp, Erstellungsdatum des Kontos, Letzter Login und Kontoablauf werden gelöscht. Das Konto wird auf den Status "gelöscht" gesetzt. |
|**Rollen** :octicons-person-24: :octicons-package-24: | Die in der Benutzerverwaltung zugeteilten Rollen und Berechtigungen werden gelöscht. |
|`Benutzerverwaltung > Passwort` :octicons-person-24: | Das Passwort gelöschter Benutzer:innen wird unwiederbringlich gelöscht.|
|`Benutzerverwaltung > Authentifizierungen` :octicons-person-24: | Alle Authentifizierungsmöglichkeiten werden gelöscht.|
|`Benutzerverwaltung > Properties` :octicons-person-24: | Properties werden komplett gelöscht.|
|`Benutzerverwaltung > GUI-Einstellungen` :octicons-person-24: | Die GUI-Einstellungen werden komplett gelöscht.|
|**Buchungsaufträge** :octicons-person-24: :octicons-package-24: :octicons-infinity-24: |Buchungsaufträge bleiben erhalten, auch solche vom Typ "Rechnung". Der Name wird nicht separat im Buchungsauftrag gespeichert, sondern stammt aus dem Profil; nach dem Löschen ist er daher anonymisiert.|
|**Rechnungsadresse** :octicons-person-24: :octicons-package-24: :octicons-infinity-24: |Um Zahlungen nachvollziehen zu können (z.B. für Steuerbehörden), bleiben die Rechnungsadressen erhalten, samt den Namenszeilen der Adresse.|
|**Nachteilsausgleich** :octicons-person-24: | Erfasste Nachteilsausgleiche werden nicht gelöscht; sie bleiben mit dem anonymisierten Konto verknüpft bestehen. |
|**Abonnements** :octicons-person-24: | Abonnemente werden alle gelöscht.|
|**Beziehungen** :octicons-person-24: | Beziehungen zu anderen Benutzer:innen werden nicht aufgelöst. Sie bleiben bestehen und verweisen auf das anonymisierte Konto.|
|**Zugehörigkeit zu Organisationen** :octicons-person-24: | Die Mitgliedschaft in Organisationen wird gelöscht. |
|**Quota** :octicons-person-24: | Der persönliche Speicherplatz (Quota) samt zugehöriger Einstellungen wird gelöscht. |
|**Termine / Absenzen** :octicons-person-24: | Die Anwesenheitskontrollen und die Absenzen der Person werden gelöscht, ebenso ihre Anwesenheitsquote je Kurs.|
|**Kompetenzen** :octicons-person-24: | Kompetenzen werden gelöscht.|
|**Course-Planner-Rollen** :octicons-person-24: | Die Course-Planner-Rollen werden als Mitgliedschaften mit dem Konto gelöscht. |
|**Persönlicher Kalender** :octicons-person-24: | Der persönliche Kalender wird gelöscht.|
|**Chatverlauf** :octicons-person-24: | Die Chat-Nachrichten der Person werden gelöscht, ebenso ihr Eintrag in den Kontaktlisten und die Chat-Einstellungen. Gelöscht werden dabei die Beiträge, die diese Person geschrieben hat. Die Beiträge der Gesprächspartner:innen in denselben Unterhaltungen bleiben bestehen.|
|**Persönlicher Ordner** :octicons-person-24: |Der persönliche Ordner wird gelöscht.|
|**Portfolio** :octicons-person-24: | Mappen, deren einzige Besitzer:in die gelöschte Person ist, werden mit ihren Bereichen und Einträgen gelöscht. Mappen mit weiteren Besitzer:innen bleiben bestehen. Wenn gelöschte Mappen an andere Benutzer:innen frei gegeben wurden, sind sie auch dort nicht mehr abrufbar. Diese Zeile betrifft die eigenen Mappen, Bereiche und Einträge der gelöschten Person. Kommentare, die sie an fremden freigegebenen Einträgen hinterlassen hat, regelt die folgende Zeile "Kommentare".|
|**Kommentare** :octicons-person-24: :octicons-package-24: | Die Kommentare der gelöschten Person werden zusammen mit den angehängten Dateien gelöscht: in Kursen, an Videos, im Fragenpool, in Blogs, in Podcasts und in der Bibliothek. Zwei Arten von Kommentaren bleiben dagegen lesbar. Erstens die Kommentare an ePortfolio-Einträgen: Mit ihnen kommentieren und bewerten die übrigen Beteiligten die Portfolioarbeit, deshalb bleiben Text und angehängte Dateien unverändert bestehen. Das gilt auch für Kommentare, welche die gelöschte Person an ihren eigenen Seiten geschrieben hat, und für Kommentare an Mappen, die noch aus einer früheren Portfolio-Version stammen. Zweitens jeder Kommentar, auf den jemand geantwortet hat, überall in OpenOlat und nicht nur im ePortfolio: Ohne ihn verlieren die Antworten ihren Bezug. Wer einen erhaltenen Kommentar geschrieben hat, erscheint als "Unbekannte:r Benutzer:in", mit dem Icon eines gelöschten Kontos statt des Profilbilds und ohne Link auf die Visitenkarte. Trägt die gelöschte Person eine administrative Rolle, bleiben Vor- und Nachname sichtbar: siehe [Wessen Name bleibt erhalten?](#name_retention). Endgültig verschwinden die erhaltenen Kommentare samt ihren Dateien, sobald die zugehörige Seite, der Bereich, die Mappe oder der Kurs gelöscht wird. [:octicons-tag-16:{ title="ab Release 20.3.10 (OO-9632)" }](https://track.frentix.com/issue/OO-9632)|
|**persönliche To-dos** :octicons-person-24: | Die Zuweisung zum gelöschten Konto wird entfernt; der To-do-Eintrag selbst bleibt bestehen, ist danach aber niemandem mehr zugewiesen. (To-dos in Projekten: siehe unten) |
|**Mailbox** :octicons-person-24: |Mails, die in der Mailbox des persönlichen Menüs aufgeführt sind, werden gelöscht. (Die interne E-Mail-Box wird komplett gelöscht.)|
|**Empfänger:in einer Erinnerungsmail** :octicons-package-24: |Gehörte die gelöschte Person zu den möglichen Empfänger:innen einer Erinnerungsmail, wird die Mail nicht mehr an die gelöschte Person geschickt. (Die Empfängerliste wird zum Zeitpunkt der Prüfung der Regeln erstellt, deshalb erscheint eine gelöschte Person gar nicht mehr auf der Versandliste.)|
|**Mitgliedschaft in Gruppen** :octicons-person-24: :octicons-package-24: | Die Mitgliedschaften in Gruppen werden gelöscht. (Die Gruppen selbst werden nicht gelöscht, auch wenn die gelöschte Person sie erstellt hat und ihr einziges Mitglied ist. Es wird dann lediglich die gelöschte Person als Gruppenmitglied entfernt. War sie die einzige Gruppenbetreuer:in, wird ersatzweise das Administrator-Konto, das die Serverkonfiguration dafür festlegt, als Gruppenbetreuer:in eingetragen. Gruppen, die niemand mehr besucht, inaktiviert und löscht später der Gruppen-Lebenszyklus, sofern er eingeschaltet ist.)|
|**Mitgliedschaft in Projekten** :octicons-person-24: :octicons-package-24: |Die Mitgliedschaft in Projekten wird gelöscht und die Person ist nicht mehr in der Liste der Projektmitglieder zu finden. (To-dos, welche die gelöschte Person in einem Projekt erstellt hat, bleiben jedoch erhalten.)|
|**To-dos in Projekten** :octicons-person-24: |In Projekten bleiben die To-dos einer gelöschten Person erhalten, sind dann allerdings niemandem mehr zugewiesen. Auch bereits erledigte To-dos bleiben erhalten (ohne Angabe der Person, die dieses To-do zu erledigen hatte). Der Ablauf von Projekten bleibt so weiter ersichtlich. Unerledigte To-dos müssen aber neu zugeordnet werden.|
|**Mitgliedschaft in Kursen** :octicons-person-24: | Kursmitgliedschaften werden gelöscht, auch wenn die Rolle in diesem Kurs "Besitzer:in" und "Betreuer:in" war. War die gelöschte Person die einzige Besitzer:in, wird ersatzweise das Administrator-Konto, das die Serverkonfiguration dafür festlegt, als Besitzer:in des Kurses eingetragen. Dasselbe Konto ersetzt sie als Ersteller:in.|
|**Daten im Kursbaustein Aufgabe** :octicons-person-24: :octicons-package-24: |Innerhalb einer Aufgabe von der gelöschten Person erstellte und hochgeladene Dokumente werden gelöscht (z.B. draw.io, Word, Excel, ppt).|
|**Daten des Peer Reviews im Kursbaustein Aufgabe** :octicons-person-24: :octicons-package-24: | Die von der Person abgegebenen bzw. hochgeladenen Dateien werden gelöscht. Die Peer-Review-Datensätze (Zuordnungen, Bewertungen) bleiben erhalten und verweisen auf das anonymisierte Konto. |
|**Daten im Kursbaustein Teilnehmerordner** :octicons-person-24: :octicons-package-24: | Die Dateien der Person im Kursbaustein Teilnehmerordner werden gelöscht. |
|**Daten im Kursbaustein Forum** :octicons-person-24: :octicons-package-24: |Persönliche Forumsbeiträge und -kommentare werden nach der Löschung des Kontos anonymisiert und mit "unknown user" ausgewiesen.|
|**Daten im Kursbaustein BBB** :octicons-person-24: :octicons-package-24: |Die Einträge der Person als Teilnehmer:in von BBB-Meetings werden gelöscht.|
|**Daten im Kursbaustein Adobe Connect** :octicons-person-24: :octicons-package-24: |Alle von OpenOlat im Hintergrund gespeicherte Daten werden gelöscht.|
|**Daten im Kursbaustein Vitero** :octicons-person-24: :octicons-package-24: |Alle von OpenOlat im Hintergrund gespeicherte Daten werden gelöscht.|
|**Office for the web** :octicons-person-24: :octicons-package-24: |Alle von OpenOlat im Hintergrund gespeicherte Daten werden gelöscht.|
|**Testresultate** :octicons-person-24: | Sämtliche Testresultate (Test-Sessions inkl. Antworten und Ergebnissen) werden gelöscht. |
|**Leistungsnachweise** :octicons-person-24: | Alle Leistungsnachweise der Person werden gelöscht. |
|**Zertifikate** :octicons-person-24: | Zertifikate werden beim Löschen eines Kontos nicht gelöscht, unabhängig davon, ob sie einen QR-Code bzw. eine URL zur Verifizierung tragen. Sie bleiben erhalten und verweisen auf das anonymisierte Konto, sodass ihre Echtheit weiterhin bestätigt werden kann. Es ist sinnvoll, die zu löschenden Benutzer:innen vorher darauf hinzuweisen, dass sie ihre erworbenen Zertifikate unter `Persönliches Menü > Zertifikate` herunterladen.|
|**extern erworbene Zertifikate** :octicons-person-24: |OpenOlat-Benutzer:innen können auch extern erworbene Zertifikate in OpenOlat hochladen, um ihr Profil zu vervollständigen. Diese von der Person selbst hochgeladenen Zertifikate werden beim Löschen des Kontos ebenfalls nicht gelöscht und bleiben erhalten.|
|`Benutzerverwaltung > Badges` :octicons-person-24: | Badges bleiben bestehen, damit ihre Echtheit weiterhin bestätigt werden kann, gleich ob ein Badge mit der Verifizierung "Hosted" oder "Signed" vergeben wurde. Es ist dennoch sinnvoll, die zu löschenden Benutzer:innen vorher darauf hinzuweisen, dass sie ihre erworbenen Badges unter `Persönliches Menü > Badges` herunterladen. Wurden globale Badges vergeben, wird in der Liste der vergebenen globalen Badges an Stelle des Namens der Empfänger:in nur noch "unknown user" angezeigt. Systemadministrator:innen finden diese Liste in der System-Administration: `Administration > e-Assessment > OpenBadges > Vergebene globale Badges`. Es bleibt so noch ersichtlich, wann und durch wen ein globaler Badge einmal vergeben wurde. Auch wenn durch Klick auf "Widerrufen" der Badge entzogen wird, bleibt er als Listeneintrag mit dem Status "Widerrufen" in der Liste der vergebenen globalen Badges erhalten. |
|**Rolle Besitzer:in in Lernressourcen und Kurse** :octicons-package-24: | Lernressourcen und Kurse werden nicht gelöscht, wenn deren Besitzer:in gelöscht wird. Unabhängig davon, ob die Lernressource publiziert oder mit anderen Autor:innen geteilt oder nirgends referenziert/verwendet wurde. War die gelöschte Person die einzige Besitzer:in, wird ersatzweise das Administrator-Konto, das die Serverkonfiguration dafür festlegt, als Besitzer:in eingetragen. Dies gilt auch für Test-Lernressourcen.|
|**im Fragenpool enthaltene Fragen** :octicons-person-24: :octicons-package-24:| Fragen aus dem Fragenpool werden nur gelöscht, wenn die Person deren einzige Autor:in ist und die Einstellung "Fragen löschen, wenn Autor:in gelöscht" aktiviert ist. Fragen mit weiteren Autor:innen sowie alle Fragen bei deaktivierter Einstellung bleiben erhalten. |
|**im Media Center erstellte Elemente** :octicons-person-24: :octicons-package-24: | Entscheidend ist, ob das Medium in eine Seite eingebunden ist. Das gilt für den Kursbaustein "Seite" ebenso wie für ePortfolio-Seiten. Ist das Medium eingebunden, bleibt es erhalten und ist danach niemandem mehr zugeordnet. Ist es nirgends eingebunden, wird es endgültig gelöscht. Eine Freigabe im Media Center schützt das Medium nicht. Zu beachten: Die eigenen ePortfolio-Mappen der Person werden vorher gelöscht, sofern sie deren einzige Besitzerin ist. Medien, die nur dort eingebunden waren, verlieren dadurch ihre Einbindung und werden ebenfalls gelöscht. Erhaltene Medien finden Administrator:innen und Lernressourcenverwalter:innen unter `Persönliches Menü > Media Center > Segment "Medienverwaltung"`.<br> Es ist sinnvoll, die betroffene Person vor dem Löschen ihres Kontos zu bitten, benötigte Medien herunterzuladen. Soll ein Medium im System bleiben, muss es vorher in eine Seite eingebunden werden. |
|**externe Korrektor:innen** :octicons-package-24:| Werden Konten externer Korrektor:innen gelöscht, so erscheinen sie in den Listen der Korrekturaufträge nicht mehr. Ihr Vorname und Nachname bleiben aber erhalten, siehe [Wessen Name bleibt erhalten?](#name_retention). Die zugehörigen Korrekturauftrag-Datensätze werden entfernt; die für die Abrechnung relevanten Angaben (Korrekturzeit, "Erledigt am") bleiben im Excel-Report im Worksheet "Archive" erhalten. [:octicons-tag-16:{ title="ab Release 21.0 (OO-6914)" }](https://track.frentix.com/issue/OO-6914)|
|**Korrekturaufträge** :octicons-person-24: :octicons-package-24: | Werden Benutzer:innen gelöscht, die Korrekturaufträge als externe Korrektor:innen hatten, so gelten folgende Regeln:  1) **Bereits erledigte Korrekturaufträge** erscheinen entsprechend zugeordnet im Bewertungswerkzeug der Kursbesitzer:in.  2) **Noch nicht erledigte Korrekturaufträge** erscheinen auf der Liste "Offene Bewertungen" im Bewertungswerkzeug der Kursbesitzer:in.  3) Die Kursbesitzer:innen können nach Anwahl des betreffenden Test-Kursbausteins und einer Teilnehmer:in im **Änderungsverlauf** (Link am unteren Rand des Screens) nachsehen, wer korrigiert hat. Es sind dort auch die Namen inzwischen gelöschter Benutzer:innen noch ersichtlich.  Die Korrekturauftrag-Datensätze selbst werden beim Löschen entfernt; die für die Abrechnung relevanten Angaben (Korrekturzeit, "Erledigt am") bleiben im Excel-Report im Worksheet "Archive" erhalten (siehe [Test: Korrektur-Workflow, Report / Excel-Export](../../manual_user/learningresources/Test_correction_workflow.de.md#report_export)).|
|**Statistiken** :octicons-infinity-24: |Gelöschte Benutzer:innen sind in den Statistiken besuchter Kurse nicht mehr berücksichtigt.|
|**Umfrageergebnisse aus dem Qualitätsmanagement** :octicons-infinity-24: |Im Rahmen des Qualitätsmanagements ausgefüllte Formulare werden anonymisiert gespeichert und brauchen deshalb beim Löschen eines Benutzerkontos auch nicht gelöscht werden.|
|**Log-Tabellen** :octicons-infinity-24:| Log-Einträge werden beim Löschen nicht verändert. Sie enthalten keinen Namen, sondern nur die interne Nummer des Kontos; ob personenbezogen oder anonym geloggt wird, legt die Serverkonfiguration zum anonymen Logging fest. |


### Wessen Name bleibt erhalten? {: #name_retention}

Nach dem Löschen eines Kontos zeigen die Kurslogdaten und die Bewertungen bei einigen Personen weiterhin Vorname und Nachname, bei anderen nur die anonyme Kennung. Die folgende Liste sagt verbindlich, für wen der Name erhalten bleibt, etwa für die Antwort auf eine Datenschutzanfrage.

Diese Personen handeln in einer institutionellen Funktion, nicht als Privatperson. Ihre Einträge in den Kurslogdaten, ihre Bewertungen und ähnliche Aktionen sollen deshalb auch nach dem Löschen lesbar und zuordenbar bleiben.

Massgebend sind die Rollen, welche die Person zum Zeitpunkt der Löschung hat. Die Regel gilt für alle drei Löschwege dieser Seite, auch für die automatische Löschung durch den automatischen Kontolebenszyklus. Eine Einstellung dazu gibt es nicht.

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

Unabhängig von jeder Rolle bleibt ausserdem der Name externer Korrektor:innen erhalten, denen ein Korrekturauftrag zugeteilt war. Das ist keine Rolle im engeren Sinn: Es genügt, dass die Person in einem Korrekturauftrag als Korrektor:in eingetragen war.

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

Wer die Benutzerverwaltung erreicht, findet die gelöschten Konten mit Vorname, Nachname und Rollen in der [Kontosuche, Status "Gelöschte Konten"](Search_Users.de.md#status). Die Spalte "Rollen" zeigt, welche Rollen das Konto beim Löschen hatte. Mit der Aktion "Entfernen" löschen Sie Vorname und Nachname auch bei diesen Konten nachträglich.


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
[Drei Schritte zu Ihrer Mappe >](../../manual_user/portfolio/Three_steps_to_your_portfolio_binder.de.md)

[Zum Seitenanfang ^](#delete_user)
