# Customizing: Benutzer:innen-Attribute {: #user_properties}

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix diese Konfiguration.

Welche Angaben OpenOlat zu einer Person führt, wie diese Angaben heissen und wo sie erscheinen, legen Systemadministrator:innen für die ganze Instanz fest. So bestimmen Sie an einer Stelle, welche Daten Ihre Organisation erhebt und welche Felder Personen im Profil, beim Erstellen eines Kontos oder bei der Selbstregistrierung ausfüllen. Sie finden die Einstellungen in der System-Administration unter:<br>
`Administration > Customizing > Benutzer:innen-Attribute`

Die Seite hat drei Tabs: "Attribute" für die einzelnen Angaben, "Verwendungskontexte" für die Stellen, an denen die Angaben erscheinen, und "Zurücksetzen" für die ganze Konfiguration auf einmal.

## Was ist ein Attribut? {: #user_properties_attribute}

Jedes Feld, das eine Person in ihrem Profil ausfüllt, ist ein Attribut: eine einzelne Angabe zu einer Person, zum Beispiel "Geburtsdatum" oder "Organisationseinheit / Studiengruppe". Ein Attribut ist für die ganze Instanz entweder aktiv oder deaktiviert.

Der Tab "Attribute" listet alle Attribute mit ihrem technischen Namen und ihrer Beschriftung. Dort ordnen Sie ein Attribut einer Gruppe zu und passen in der Spalte "Übersetzen" seine Beschriftung je Sprache an. Die Gruppe bestimmt, unter welcher Überschrift das Feld im Profil steht: Felder der Gruppe "account" stehen dort unter "Personalien".

## Was ist ein Verwendungskontext? {: #user_properties_context}

Dasselbe Attribut erscheint an vielen Stellen von OpenOlat: im Profil, als Spalte in der Tabelle der Benutzerverwaltung, im Formular zum Erstellen eines Kontos, beim Importieren von Benutzer:innen, in der Selbstregistrierung und in den Angaben der REST API. Jede dieser Stellen ist ein Verwendungskontext. Ein Verwendungskontext führt seine eigene Auswahl an Attributen und legt je Attribut fest, ob es dort zwingend ist. So kann eine Angabe in der Benutzerverwaltung stehen, ohne dass die Selbstregistrierung danach fragt.

Der Tab "Verwendungskontexte" listet alle Verwendungskontexte mit ihrem technischen Namen und einer Beschreibung. Das Profil heisst dort zum Beispiel "org.olat.user.ProfileFormController".

Ob eine Angabe an einer Stelle erscheint, entscheidet sich deshalb zweimal: am Attribut, das aktiv sein muss, und am Verwendungskontext, der das Attribut verwenden muss.

## Attribut aktivieren und deaktivieren [:octicons-tag-16:{ title="ab Release 21.1.1 (OO-9782)" }](https://track.frentix.com/issue/OO-9782) {: #user_properties_activate}

Braucht Ihre Organisation eine Angabe eine Zeit lang nicht, deaktivieren Sie das Attribut, statt es aus jedem Verwendungskontext einzeln zu entfernen. Dazu schalten Sie es im Tab "Attribute" in der Spalte "Aktiv" aus. Vor dem Deaktivieren fragt OpenOlat mit "Deaktivieren?" nach. Ein Attribut aktivieren Sie ohne Rückfrage.

Ein deaktiviertes Attribut blendet OpenOlat in allen Verwendungskontexten aus, also im Profil, in den Tabellen und in den Formularen. Die Werte, die Personen bereits erfasst haben, bleiben gespeichert. Die Attribute "Vorname", "Nachname", "E-Mail", "E-Mail-Adresse geändert" und "E-Mail Versand sperren" lassen sich nicht deaktivieren, ihr Schalter in der Spalte "Aktiv" lässt sich nicht umstellen.

Beim Deaktivieren bleibt die Konfiguration des Attributs in den Verwendungskontexten erhalten. Aktivieren Sie es wieder, erscheint es an denselben Stellen wie vorher und mit denselben Einstellungen zu "Zwingend", "Nur Administrator:innen" und "Benutzer:innen: nur lesend". So blenden Sie zum Beispiel das Geburtsdatum für ein Semester aus und danach unverändert wieder ein.

Steht ein Attribut beim Aktivieren in keinem Verwendungskontext, setzt OpenOlat es in die Verwendungskontexte, in denen die Systemkonfiguration es vorsieht, mit deren Einstellungen. In keinem Verwendungskontext stehen Attribute, die schon vor dem Update auf Release 21.1.1 deaktiviert waren, und Attribute, die "Default" oder "Minimal" im Tab "Zurücksetzen" deaktiviert hat.

## Verwendungskontexte einsehen und bearbeiten [:octicons-tag-16:{ title="ab Release 21.1.1 (OO-9782)" }](https://track.frentix.com/issue/OO-9782) {: #user_properties_context_edit}

Wo eine Angabe überall erscheint, zeigt der Tab "Attribute" in der Spalte "Verwendungskontexte": Die Zahl nennt je Attribut, wie viele Verwendungskontexte es verwenden. Ein Klick auf die Zahl öffnet den Tab "Verwendungskontexte", gefiltert auf dieses Attribut. Bei einem deaktivierten Attribut nennt die Zahl weiterhin die gespeicherten Verwendungskontexte, ist aber nicht anklickbar.

Im Tab "Verwendungskontexte" wählen Sie im Filter "Attribut" entweder "Alle aktiven Attribute" oder ein einzelnes aktives Attribut. Die Einträge nennen den technischen Namen und die Beschriftung, zum Beispiel "birthDay · Geburtsdatum". Die Spalte "Anzahl Attribute" zählt in jedem Verwendungskontext nur die aktiven Attribute.

![Filter Attribut auf birthDay gesetzt, die Liste zeigt nur die Verwendungskontexte mit diesem Attribut, oben rechts der Button Kontext hinzufügen für weitere](assets/admin_customizing_user_properties_contexts_filter_v1_de.png){ class="shadow lightbox" title="Tab Verwendungskontexte auf der Seite Benutzer:innen-Attribute · 2026.10.21" }

Ist die Liste auf ein Attribut gefiltert und verwenden es noch nicht alle Verwendungskontexte, erscheint oben rechts der Button "Kontext hinzufügen". Damit nehmen Sie das Attribut in weitere Verwendungskontexte auf, ohne jeden einzeln zu öffnen. Der Dialog "Kontext hinzufügen" listet alle Verwendungskontexte, die das Attribut noch nicht verwenden. Über das Suchfeld grenzen Sie die Liste nach Name oder Beschreibung ein. Ein Klick auf "Hinzufügen" in einer Zeile nimmt das Attribut sofort in diesen Verwendungskontext auf und öffnet dessen Dialog "Kontext bearbeiten".

![Suchfeld grenzt die Verwendungskontexte ohne das Attribut ein, mit Hinzufügen in einer Zeile nimmt OpenOlat das Attribut dort auf](assets/admin_customizing_user_properties_context_add_v1_de.png){ class="shadow lightbox" title="Dialog Kontext hinzufügen im Tab Verwendungskontexte · 2026.10.21" }

Im Dialog "Kontext bearbeiten" legen Sie fest, welche Attribute dieser Verwendungskontext zeigt (Spalte "Verwenden") und in welcher Reihenfolge. Ausserdem setzen Sie je Attribut die Einstellungen "Zwingend", "Nur Administrator:innen" und "Benutzer:innen: nur lesend". Denselben Dialog öffnen Sie auch über "Bearbeiten" in einer Zeile der Liste. Deaktivierte Attribute erscheinen darin nicht.

## Konfiguration zurücksetzen [:octicons-tag-16:{ title="ab Release 21.1.1 (OO-9781)" }](https://track.frentix.com/issue/OO-9781) {: #user_properties_reset}

Nach vielen einzelnen Änderungen ist oft nicht mehr nachvollziehbar, welche Einstellung woher stammt. Mit dem Tab "Zurücksetzen" kehren Sie zu einem festen Stand zurück. Die Auswahlliste "Vordefinierte Konfiguration laden:" bietet zwei vordefinierte Konfigurationen:

  * **Default** stellt die Systemkonfiguration wieder her, also den Stand einer neuen Installation.
  * **Minimal** verwendet dieselben Verwendungskontexte, aber nur mit den Attributen "Anmeldename", "Vorname", "Nachname" und "E-Mail". Diese Konfiguration passt, wenn Ihre Instanz so wenige Angaben zu Personen wie möglich führen soll.

OpenOlat berechnet beide aus der Systemkonfiguration der installierten Version. Sie berücksichtigen deshalb jedes Attribut und jeden Verwendungskontext dieser Version, auch nach einem Update.

Ein Zurücksetzen ersetzt alle Einstellungen der Tabs "Attribute" und "Verwendungskontexte": welche Attribute aktiv sind, ihre Gruppen und in jedem Verwendungskontext die verwendeten Attribute, ihre Reihenfolge und die Einstellungen "Zwingend", "Nur Administrator:innen" und "Benutzer:innen: nur lesend". Eigene Anpassungen gehen dabei verloren. Beschriftungen, die Sie in der Spalte "Übersetzen" angepasst haben, bleiben erhalten.

!!! warning "Achtung"
    OpenOlat lädt die gewählte Konfiguration sofort nach "OK", ohne Rückfrage. Der Schritt lässt sich nicht rückgängig machen. Notieren Sie Ihre Einstellungen vorher, wenn Sie sie später wieder herstellen wollen.

Unter der Auswahlliste fasst eine Notiz beide Konfigurationen zusammen. Nach "OK" meldet OpenOlat "Vordefinierte Konfiguration wurde geladen...".

![Auswahlliste Vordefinierte Konfiguration laden mit dem Eintrag Default, darunter die Notiz zu Default und Minimal und dass eigene Anpassungen verloren gehen](assets/admin_customizing_user_properties_reset_v1_de.png){ class="shadow lightbox" title="Tab Zurücksetzen auf der Seite Benutzer:innen-Attribute · 2026.10.20" }

### Skype ID, Xing, LinkedIn und ICQ {: #user_properties_social_media}

Die Attribute "Skype ID", "Xing", "LinkedIn" und "ICQ" sind in der Systemkonfiguration deaktiviert. Auf einer neuen Installation und nach "Default" erscheinen sie deshalb weder im Profil noch in der Benutzerverwaltung. Braucht Ihre Organisation eines davon, aktivieren Sie es im Tab "Attribute" in der Spalte "Aktiv".

Auf einer bestehenden Installation hängt es davon ab, ob die Einstellungen dieser Seite schon einmal gespeichert wurden. Wurden sie nie geändert, sind die vier Attribute nach dem Update ebenfalls deaktiviert. Wurden sie schon einmal geändert, bleiben die vier Attribute so, wie sie gespeichert sind, bis Sie "Default" laden. Werte, die Personen bereits erfasst haben, löscht OpenOlat in keinem Fall.

[Zum Seitenanfang ^](#user_properties)


## Weiterführende Informationen {: #further_information}

**Weiterführend**<br>
[Customizing: Übersicht >](Customizing/index.de.md)<br>
[E-Mail Einstellungen >](E-Mail_Settings.de.md)<br>
[Kontoeinstellungen verwalten >](../usermanagement/Configure_User.de.md)<br>
[Selbstregistration >](Login_Self-Registration.de.md)

[Zum Seitenanfang ^](#user_properties)
