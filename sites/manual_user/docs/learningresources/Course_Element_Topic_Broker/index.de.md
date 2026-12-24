# Kursbaustein "Themenbörse" {: #topic_broker}

## Steckbrief {: #profile}

Name | Themenbörse
---------|----------
Icon | :o_icon_o_icon_topicbroker:
Verfügbar seit | Release 19
Funktionsgruppe | [Verwaltung und Organisation](../Course_Elements/Administration_and_Organisation/index.de.md)
Verwendungszweck | faire Verteilung von Themen auf die Teilnehmer:innen nach ihren Prioritäten
Bewertbar | nein
Spezialität / Hinweis | In der Themenbörse ordnen die Teilnehmer:innen ihre Themenwünsche nach Prioritäten, und OpenOlat bildet daraus nach Ende des Auswahlzeitraums die Zuteilungen. Auch im Kursbaustein ["Themenvergabe"](../Course_Element_Topic_Assignment.de.md) wählen Teilnehmer:innen je nach Konfiguration mehrere Themen, im Kursbaustein ["Einschreibung"](../Course_Element_Enrolment.de.md) mehrere Gruppen, wenn "Mehrere Eintragungen erlauben" angehakt ist. Dort schreiben sie sich aber mit ihrer Wahl selbst ein, ohne Prioritäten.

Mit dem Kursbaustein "Themenbörse" verteilen Sie Themen fair auf die Teilnehmer:innen eines Kurses. Die Themenbörse arbeitet in zwei Schritten:<br>
1. Schritt: Alle Teilnehmer:innen wählen die Themen, die sie bearbeiten möchten, und legen deren Priorität fest.<br>
2. Schritt: OpenOlat teilt die Themen den Teilnehmer:innen zu.

Weil OpenOlat erst nach Ende des Auswahlzeitraums zuteilt, haben alle Teilnehmer:innen bis dahin dieselbe Chance, unabhängig davon, wann sie ihre Wünsche abgeben.

In der Kursansicht sehen Teilnehmer:innen zuoberst den Ablauf, den Auswahlzeitraum und wie viele Themen sie wählen und am Ende erhalten. Unter "Angebotene Themen" übernehmen sie ein Thema mit "Hinzufügen" in die Liste "Meine Themen". Die Reihenfolge in dieser Liste bestimmt die Priorität.

![Teilnehmende sehen Ablauf und Auswahlzeitraum, darunter ihre noch leeren Prioritäten 1 bis 3 und die angebotenen Themen, die sie mit "Hinzufügen" wählen](../assets/course_element_topic_broker_view_v1_de.png){ class="shadow lightbox" title="Kursbaustein Themenbörse in der Kursansicht · 2026.12.24" }

Diese Seite erklärt, wie die Themenbörse funktioniert. Die Arbeit selbst beschreibt je Rolle eine eigene Seite: [Themenbörse einrichten](Topic_Broker_Setup.de.md) für Kursbesitzer:innen, [Themenbörse betreuen](Topic_Broker_Coaching.de.md) für Betreuer:innen und Kursbesitzer:innen, [Themen wählen (Teilnehmer:innen)](Topic_Broker_Participants.de.md) für Teilnehmer:innen.


## Funktionsweise {: #topic_broker_functionality}

* An der Themenbörse wählen die Teilnehmer:innen des Kurses. Betreuer:innen begleiten die Wahl.
* Zur Wahl stehen ein oder mehrere Themen.
* Die Teilnehmer:innen ordnen ihre gewählten Themen nach Priorität.
* Je Thema legen Sie fest, wie viele Personen es mindestens und höchstens erhalten, und beschränken es auf Wunsch auf Gruppen.
* Sie legen fest, wie viele Themen jede Person wählt und für wie viele sie eingeschrieben wird.
* Die Themenwahl ist auf den Auswahlzeitraum beschränkt.
* Nach dem Auswahlzeitraum berechnet OpenOlat aus den Prioritäten, wer welche Themen erhält. Die Berechnung startet automatisch oder durch die Kursbesitzer:innen, empfohlen ist das manuelle Anstossen.
* Findet ein Thema zu festen Zeiten statt, erfassen Sie einen Zeitraum oder einzelne Termine. Beispiele für verschiedene Anwendungsfälle finden Sie unter [Durchführung eines Themas](Topic_Broker_Setup.de.md#topic_broker_execution).

[Zum Seitenanfang ^](#topic_broker)

## Der Algorithmus für die Themenzuordnung [:octicons-tag-16:{ title="ab Release 19.0 (OO-7555)" }](https://track.frentix.com/issue/OO-7555) {: #topic_broker_algorithm}

Funktioniert ein Auswahl- und Zuordnungsverfahren nach dem Prinzip "first-come - first-serves" (wer zuerst kommt, wird zuerst bedient), dann ist dies unfair. Man kennt dies von der Vergabe von Tickets für Fussballspiele und Konzerte. Benutzer:innen mit besserer Internetverbindung werden bevorzugt, genauso wie Benutzer:innen, die zum Zeitpunkt der Veröffentlichung sofort Zeit für die Anmeldung haben.

Das Problem ist als "Stable Matching" Problem bekannt. Details zur Implementierung in OpenOlat finden Sie hier: [OpenOlat_Project_Broker_Matching_Algorithm.pdf](../assets/OpenOlat_Project_Broker_Matching_Algorithm.pdf)

Die Zuteilung der Themen im Kursbaustein "Themenbörse" geschieht deshalb in 2 Schritten:

- Wahl der Themen und Angabe der persönlichen Prioritäten (erste Wahl, zweite Wahl, usw.).
- Nach Ende des Auswahlzeitraums ordnet OpenOlat die Themen zu. Wünschen mehr Personen ein Thema mit erster Priorität, als Plätze vorhanden sind, verteilt der faire Algorithmus die Plätze anhand der Angaben zur zweiten Priorität.


![Vier Phasen von Nicht gestartet bis Einschreibung abgeschlossen, in der dritten Phase teilt der Algorithmus die Themen zu](../assets/course_element_topic_broker_periods_v2_de.svg){ class="shadow lightbox" title="Phasen der Themenbörse · 2026.12.17" }


!!! info "Wichtig"

    OpenOlat verteilt die Themen unter den Teilnehmer:innen, die bis zum Ende des Auswahlzeitraums Themen gewählt haben. Wer danach in den Kurs kommt, erhält sein Thema nur noch von Hand, siehe [Einschreibungen einer Person korrigieren](Topic_Broker_Coaching.de.md#topic_broker_adjustment). Für Kurse, in die laufend neue Teilnehmer:innen kommen, eignen sich deshalb die Kursbausteine ["Themenvergabe"](../Course_Element_Topic_Assignment.de.md) und ["Einschreibung"](../Course_Element_Enrolment.de.md), in denen sich Teilnehmer:innen mit ihrer Wahl selbst einschreiben.

[Zum Seitenanfang ^](#topic_broker)


## Wer kann wählbare Themen erfassen? {: #topic_broker_eligible_topics}

* Per Voreinstellung erfassen die Kursbesitzer:innen die Themen.

* Kursbesitzer:innen erteilen Betreuer:innen das Recht "Thema bearbeiten" im Bereich "Berechtigungen" unter: `Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Konfiguration"`. Die Betreuer:innen erfassen Themen dann in der Kursansicht unter: `Kurs > Kursbaustein "Themenbörse" > Segment "Themen"`.

* Am selben Ort erteilen Kursbesitzer:innen Betreuer:innen auch das Recht "Teilnehmer:innen bearbeiten" (Thema zuweisen, Priorisierung anpassen, Teilnehmer:innen ein- oder ausschreiben).

* Themen lassen sich auch aus einer Excel-Tabelle importieren, siehe [Themen importieren](Topic_Broker_Setup.de.md#topic_broker_import_topics).


[Zum Seitenanfang ^](#topic_broker)

---

## Themenbörse einrichten {: #overview_setup}

Für Kursbesitzer:innen: Im Kurseditor legen Sie fest, wann und wie viele Themen die Teilnehmer:innen wählen, welche eigenen Felder ein Thema beschreiben und welche Themen zur Wahl stehen, mit ihrer Durchführung. Themen exportieren und importieren Sie dort auch.

[Themenbörse einrichten >](Topic_Broker_Setup.de.md)


## Themenbörse betreuen {: #overview_coaching}

Für Betreuer:innen und Kursbesitzer:innen: In der Kursansicht begleiten Sie die Wahl und korrigieren bei Bedarf Auswahl und Einschreibungen. Steht die Einschreibung auf "Manuell", lösen Kursbesitzer:innen nach dem Auswahlzeitraum die Zuteilung der Themen aus.

[Themenbörse betreuen >](Topic_Broker_Coaching.de.md)


## Themen wählen (Teilnehmer:innen) {: #overview_participants}

Für Teilnehmer:innen: Sie wählen und priorisieren Themen, sehen nach der Zuteilung, für welche Themen Sie eingeschrieben sind, und finden die Termine Ihrer Themen im persönlichen Kalender.

[Themen wählen (Teilnehmer:innen) >](Topic_Broker_Participants.de.md)


---

## Weiterführende Informationen {: #further_information}

[Verwaltung und Organisation >](../Course_Elements/Administration_and_Organisation/index.de.md)<br>
[Kursbaustein "Themenvergabe" >](../Course_Element_Topic_Assignment.de.md)<br>
[Kursbaustein "Einschreibung" >](../Course_Element_Enrolment.de.md)<br>
[Persönliche Werkzeuge >](../../personal_menu/Personal_Tools/index.de.md)<br>
[Persönliche Werkzeuge: Kalender >](../../personal_menu/Calendar.de.md)<br>
[Kursbaustein "Auswahl" >](../Course_Element_Selection.de.md)<br>
[Importvorlagen >](../../basic_concepts/Import_Templates.de.md)

[Zum Seitenanfang ^](#topic_broker)

