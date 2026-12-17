# Themenbörse betreuen {: #topic_broker_coaching}

Ab Beginn des Auswahlzeitraums begleiten Kursbesitzer:innen und Betreuer:innen die Wahl in der Kursansicht: Sie sehen, wer schon gewählt hat, und korrigieren bei Bedarf Auswahl und Einschreibungen. Steht die Einschreibung auf "Manuell", lösen Kursbesitzer:innen nach dem Auswahlzeitraum die Zuteilung der Themen aus. Die Tabs "Teilnehmer:innen", "Themen" und "Aktivitätslog" finden Sie unter:<br>
`Kurs > Kursbaustein "Themenbörse"`

Was Betreuer:innen dort bearbeiten dürfen, legen die Kursbesitzer:innen im Bereich ["Berechtigungen"](Topic_Broker_Setup.de.md#topic_broker_config_rights) fest, unter: `Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Konfiguration"`. Die Zuteilung von Hand starten nur Kursbesitzer:innen, siehe [Manuelle Einschreibung](#topic_broker_assignment_manually).

## Erfassen von Themen {: #topic_broker_coaching_capture_topics}

Die wählbaren Themen können schon durch Kursbesitzer:innen hinzugefügt und beschrieben worden sein, im Kurseditor unter: `Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Themen"`. Haben Kursbesitzer:innen Ihnen das Recht "Thema bearbeiten" erteilt, erfassen Sie als Betreuer:in ebenfalls Themen. Dazu wählen Sie in der Kursansicht den Kursbaustein und den Tab "Themen". Mit "Thema hinzufügen" erstellen Sie ein Thema. Über den kleinen Pfeil daneben und "Themen importieren" importieren Sie mehrere Themen und ihre Dateien, die Vorlagen dazu laden Sie im Fenster "Themen importieren" herunter (siehe [Themen importieren](Topic_Broker_Setup.de.md#topic_broker_import_topics)).

![Ansicht als Betreuer:in, markiert sind der Kursbaustein Themenbörse, der Tab Themen und der Eintrag Themen importieren](../assets/course_element_topic_broker_topics_coach_v2_de.png){ class="shadow lightbox" title="Tab Themen in der Kursansicht" }


[Zum Seitenanfang ^](#topic_broker_coaching)


## Ansicht der Themenwünsche {: #topic_broker_coaching_view_topic_requests}

Im Tab "Teilnehmer:innen" sehen Sie als Betreuer:in, wer die Themenwünsche schon abgegeben hat, auf der Warteliste steht oder schon eingeschrieben ist. Ein gewähltes Thema trägt bis zur Einschreibung den Status "Priorisiert" und die Marke "Prio 1", "Prio 2" und so weiter: Die Zahl ist die Priorität, die die Person dem Thema gegeben hat. Mit Klick auf das + vor einem der Namen öffnet sich die Detailansicht.

![Statusfilter und Liste mit Boost, Eingeschrieben, Warteliste, Priorisiert und den Marken Prio 1 und Prio 2 je Person](../assets/course_element_topic_broker_participant_list1_v3_de.png){ class="shadow lightbox" title="Tab Teilnehmer:innen in der Kursansicht · 2026.12.16" }


!!! tip "Tipp"

    Haben Betreuer:innen das Recht "Teilnehmer:innen bearbeiten" erhalten, können sie jederzeit eingreifen und eine getroffene Auswahl übersteuern oder bei fehlender Auswahl eine Auswahl für die Person treffen.
    Mit "Thema auswählen" in der Detailansicht fügen sie der Person auch ein weiteres Thema hinzu.

    Nutzen Sie diese Möglichkeit nur in Ausnahmefällen.


[Zum Seitenanfang ^](#topic_broker_coaching)


## Themenzuordnung (Definitive Einschreibung ausstehend) {: #topic_broker_coaching_topic_assignment}

Im Tab "Teilnehmer:innen" zeigt der Status rechts neben dem Titel, in welcher Phase die Themenbörse steht:

* "Nicht gestartet"
* "Auswahl im Gange"
* "Definitive Einschreibung ausstehend"
* "Einschreibung abgeschlossen"

Mit dem Ende des Auswahlzeitraums ist die Phase "Auswahl im Gange" beendet, auch wenn noch nicht alle Teilnehmer:innen gewählt haben. Der Status wechselt zu "Definitive Einschreibung ausstehend".

In dieser Phase ordnet OpenOlat Teilnehmer:innen und Themen einander zu, anhand der Themen- und Priorisierungswünsche und mit einem fairen Algorithmus ([Beschreibung des Algorithmus als PDF](../assets/OpenOlat_Project_Broker_Matching_Algorithm.pdf)). Sobald die Einschreibungen feststehen, wechselt der Status zu "Einschreibung abgeschlossen".

Einschreibung heisst hier: OpenOlat trägt jede Person in die Themen ein, die der Algorithmus ihr zuteilt. Wer diesen Schritt startet, legen Kursbesitzer:innen im Feld ["Einschreibung nach Ablauf der Frist auslösen"](Topic_Broker_Setup.de.md#topic_broker_trigger_enrollment) fest, unter: `Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Konfiguration"`.

* **"Automatisch"**: OpenOlat startet die Zuordnung kurz nach Ende des Auswahlzeitraums von selbst und schreibt die Teilnehmer:innen ein, siehe [Automatische Einschreibung](#topic_broker_assignment_automatically).
* **"Manuell"**: Kursbesitzer:innen starten die Zuordnung mit "Einschreibevorgang starten" und übernehmen das Ergebnis mit "Einschreibungen akzeptieren". Bis dahin bleibt der Status auf "Definitive Einschreibung ausstehend", siehe [Manuelle Einschreibung](#topic_broker_assignment_manually).

[Zum Seitenanfang ^](#topic_broker_coaching)


## Automatische Einschreibung/Themenzuordnung {: #topic_broker_assignment_automatically}

Haben Kursbesitzer:innen im Feld ["Einschreibung nach Ablauf der Frist auslösen"](Topic_Broker_Setup.de.md#topic_broker_trigger_enrollment) die Option "Automatisch" gewählt, startet der Zuordnungsalgorithmus kurze Zeit nach dem Schliessen des Auswahlzeitraums von selbst. (Wie lange der Prozess läuft, hängt z.B. von der Anzahl der Themen und Teilnehmer:innen ab.)

Der Zuordnungsalgorithmus läuft nur einmal. OpenOlat schreibt die Teilnehmer:innen anhand des gefundenen Zuordnungsergebnisses ein.

Betreuer:innen mit dem Recht "Teilnehmer:innen bearbeiten" können die Einschreibungen danach manuell nachbessern und abändern (siehe [Korrektur der Einschreibung](#topic_broker_adjustment)).

Nach einer automatischen Zuordnung erhalten alle Teilnehmer:innen, die eine Auswahl getroffen haben, eine E-Mail mit ihren Einschreibungen, auch wenn sie nicht in alle gewünschten Themen eingeschrieben sind. Wer keine Auswahl getroffen hat, erhält keine E-Mail.

[Zum Seitenanfang ^](#topic_broker_coaching)


## Manuelle Einschreibung (Themenzuordnung) {: #topic_broker_assignment_manually}

Haben Kursbesitzer:innen im Feld ["Einschreibung nach Ablauf der Frist auslösen"](Topic_Broker_Setup.de.md#topic_broker_trigger_enrollment) die Option "Manuell" gewählt, starten Kursbesitzer:innen den Zuordnungsalgorithmus selbst. Den Button "Einschreibevorgang starten" im Tab "Teilnehmer:innen" sehen nur Kursbesitzer:innen.

Den Zeitpunkt der Einschreibung bestimmen Sie selbst. Der Button öffnet die Seite "Einschreibevorgang". Während der Zuordnung steht der Kursbaustein weiter im Status "Definitive Einschreibung ausstehend".

![Ansicht als Besitzer:in, markiert sind der Status Definitive Einschreibung ausstehend und der Button Einschreibevorgang starten](../assets/course_element_topic_broker_enrollment_start_v2_de.png){ class="shadow lightbox" title="Tab Teilnehmer:innen in der Kursansicht" }

Bei manuellem Anstossen des Zuordnungsalgorithmus sind mehrere Durchläufe möglich. Die Ergebnisse weichen voneinander ab, weil im Algorithmus auch ein Zufallsfaktor enthalten ist. Jeder Durchlauf zeigt bereits das beste von vielen berechneten Resultaten. Mit "Erneut ausführen" berechnen Sie einen weiteren Durchlauf. Die Durchläufe stehen in einem Dropdown, daraus wählen Sie den Durchlauf aus, der für die endgültige Einschreibung gelten soll.

![Dropdown mit den Durchläufen 1 und 2 neben dem Button Erneut ausführen, darunter Ergebnisstatistik zu Einschreibungen, Themen und Teilnehmer:innen](../assets/course_element_topic_broker_choose_a_run_v2_de.png){ class="shadow lightbox" title="Seite Einschreibevorgang" }

Haben Sie sich für einen Durchlauf (ein Zuordnungsergebnis) entschieden, schreibt OpenOlat die Teilnehmer:innen nach dieser Zuordnung ein:

- "Einschreibungen akzeptieren" informiert die Teilnehmer:innen, die eine Auswahl getroffen haben, anschliessend per E-Mail über ihre Einschreibungen.
- "Einschreibungen akzeptieren ohne Benachrichtigung" schreibt ein, ohne E-Mail zu versenden.

In beiden Fällen bestätigen Sie den Schritt nochmals im Dialog "Einschreibungen akzeptieren" mit dem Häkchen "Einschreibungen akzeptieren" und dem Button "Akzeptieren". Danach stehen im persönlichen Kalender der Teilnehmer:innen statt der vorläufigen Einträge mit "BLOCKER:" vor dem Titel die Termine ihrer zugeteilten Themen, siehe [Themen im persönlichen Kalender](Topic_Broker_Participants.de.md#topic_broker_participant_calendar).

![Warnung mit der Zahl der Einschreibungen und dem Hinweis auf die E-Mail an die Teilnehmenden, darunter das Häkchen zur Bestätigung](../assets/course_element_topic_broker_confirm_assignment_v2_de.png){ class="shadow lightbox" title="Dialog Einschreibungen akzeptieren" }

!!! tip "Tipp"

    Stehen nach Klick auf "Akzeptieren" noch Personen auf der Warteliste oder ohne Auswahl, können Sie diese manuell zuordnen (siehe [Korrektur der Einschreibung](#topic_broker_adjustment)).<br>
    Das ist z.B. nötig für eine Person, die bis zum Ende des Auswahlzeitraums ohne gewähltes Thema geblieben ist, denn der Algorithmus ordnet nur Personen mit einer Auswahl zu.


[Zum Seitenanfang ^](#topic_broker_coaching)


## Optimierung durch Strategieanpassung [:octicons-tag-16:{ title="ab Release 20.1 (OO-8540)" }](https://track.frentix.com/issue/OO-8540) {: #topic_broker_adapt_strategy}

OpenOlat vergibt die Themen nach einer Optimierungsstrategie. Je nach Strategie erhalten möglichst viele Personen einen Platz, möglichst viele ihre erste Priorität oder möglichst viele Themen genug Teilnehmende. Beim manuellen Einschreibevorgang wählen Kursbesitzer:innen die Strategie selbst. Verwenden Sie dazu auf der Seite "Einschreibevorgang" den Link "Strategie anpassen" am rechten Rand bei den Angaben zur Optimierungsstrategie.

![Markierter Link Strategie anpassen bei der Optimierungsstrategie Maximale Anzahl Einschreibungen](../assets/course_element_topic_broker_strategy1_v1_de.png){ class="shadow lightbox" title="Seite Einschreibevorgang" }

Es stehen dann folgende Strategien zur Auswahl:

* Maximale Anzahl Einschreibungen (Hohe Einschreibequote bei minimaler Warteliste)
* Maximale Prioritätsberücksichtigung (Hoher Grad an Erfüllung der Prioritäten der Teilnehmer:innen)
* Maximale Themenanzahl (Hohe Themenquote durch ausreichende Teilnehmerzahl)
* Individuell (Definieren Sie Ihre eigene Gewichtung und Feineinstellungen für die Prioritäten)

Mit "Übernehmen und ausführen" berechnet OpenOlat einen neuen Durchlauf mit der gewählten Strategie.

![Optionen Maximale Anzahl Einschreibungen, Maximale Prioritätsberücksichtigung, Maximale Themenanzahl und Individuell mit dem Button Übernehmen und ausführen](../assets/course_element_topic_broker_strategy2_v1_de.png){ class="shadow lightbox" title="Dialog Strategie anpassen" }

![Strategie Individuell mit Gewichtungsreglern für Einschreibungen, Prioritäten und Themen sowie Feineinstellungen der Prioritätsfunktion](../assets/course_element_topic_broker_strategy3_v1_de.png){ class="shadow lightbox" title="Dialog Strategie anpassen, Strategie Individuell" }

[Zum Seitenanfang ^](#topic_broker_coaching)



## Einschreibung (Themenzuordnung) beeinflussen {: #topic_broker_boost}

Mit dem Feld "Boost" können Kursbesitzer:innen und Betreuer:innen mit dem Recht "Teilnehmer:innen bearbeiten" pro Einzelperson eine Gewichtung ergänzen und so korrigierend eingreifen. Den Boost wählen Sie im Tab "Teilnehmer:innen" in der Detailansicht einer Person, die Sie mit dem Plus vor dem Namen öffnen. Das Feld lässt sich ändern, bis der Einschreibevorgang gestartet ist. Der Einschreibealgorithmus behandelt die Teilnehmer:innen mit einem Boost bevorzugt.

![Geöffnete Detailansicht einer Person mit Dropdown Boost: Ohne, 1-facher Bonus, 2-facher Bonus](../assets/course_element_topic_broker_boost_v2_de.png){ class="shadow lightbox" title="Tab Teilnehmer:innen in der Kursansicht" }

[Zum Seitenanfang ^](#topic_broker_coaching)


## Korrektur der Einschreibung (Themenzuordnung) durch Betreuer:innen {: #topic_broker_adjustment}

Bleibt eine Person ohne Thema oder passt eine Zuordnung nicht, korrigieren Kursbesitzer:innen und Betreuer:innen mit dem Recht ["Teilnehmer:innen bearbeiten"](Topic_Broker_Setup.de.md#topic_broker_edit_participants) die Auswahl dieser Person, zum Beispiel in der Phase "Definitive Einschreibung ausstehend".

Wählen Sie dazu den Kursbaustein und klicken Sie im Tab "Teilnehmer:innen" auf das Plussymbol vor einem Namen in der Liste. Es öffnet sich die Detailansicht mit der Wahl und den Prioritäten dieser Person.

Über die drei Punkte am Ende der Zeile eines Themas schreiben Sie die Person mit "Einschreiben" in dieses Thema ein, ziehen eine Einschreibung mit "Einschreibung zurückziehen" zurück oder entfernen das Thema mit "Auswahl zurücksetzen" aus ihrer Auswahl. Jede dieser Änderungen führt OpenOlat sofort im persönlichen Kalender der Person nach, auch vor Abschluss der Einschreibung (siehe [Themen im persönlichen Kalender](Topic_Broker_Participants.de.md#topic_broker_participant_calendar)).

![Detailansicht einer Person mit geöffnetem Drei-Punkte-Menü eines Themas und den Optionen Einschreiben und Entfernen](../assets/course_element_topic_broker_enrollment_manually_v2_de.png){ class="shadow lightbox" title="Tab Teilnehmer:innen in der Kursansicht" }


[Zum Seitenanfang ^](#topic_broker_coaching)


## Export der Themenwünsche und Priorisierungen {: #topic_broker_export}

Um die Wünsche und Prioritäten aller Personen auszuwerten, laden Sie im Tab "Themen" mit dem Button "Daten exportieren" die ZIP-Datei "topicbroker.zip" herunter. Sie enthält alle Themen, Wünsche und Prioritäten als Excel-Datei (Inhalt siehe [Themen exportieren](Topic_Broker_Setup.de.md#topic_broker_export_topics)).

Den Button sehen Kursbesitzer:innen im Kurseditor und in der Kursansicht, Betreuer:innen in der Kursansicht.

![Ansicht als Betreuer:in mit markiertem Kursbaustein Themenbörse, Tab Themen und Button Daten exportieren](../assets/course_element_topic_broker_topic_export_coach_v2_de.png){ class="shadow lightbox" title="Tab Themen in der Kursansicht" }


[Zum Seitenanfang ^](#topic_broker_coaching)


## Korrektur abgeschlossener Einschreibungen durch Betreuer:innen {: #topic_broker_adjust_enrollment}

Auch in der Phase "Einschreibung abgeschlossen" korrigieren Kursbesitzer:innen und Betreuer:innen mit dem Recht "Teilnehmer:innen bearbeiten" noch Einschreibungen.

Wählen Sie dazu den Tab "Themen" und öffnen Sie durch Klick auf das "+" in der ersten Spalte ein Thema. Klicken Sie dann auf "Einschreibungen bearbeiten".

![Geöffnetes Thema im Status Einschreibung abgeschlossen mit markiertem Button Einschreibungen bearbeiten](../assets/course_element_topic_broker_modify_enrollment1_v2_de.png){ class="shadow lightbox" title="Tab Themen in der Kursansicht" }

Jede Einschreibung lässt sich wieder aufheben, auch eine automatisch erstellte. Klicken Sie dazu im Dialog "Einschreibungen bearbeiten" auf "Austragen" in der Zeile der betreffenden Person. OpenOlat entfernt dann die Einträge dieses Themas aus dem persönlichen Kalender der Person.

![Liste der eingeschriebenen Personen mit dem Link Austragen je Zeile, darunter die leere Warteliste](../assets/course_element_topic_broker_modify_enrollment2_v1_de.png){ class="shadow lightbox" title="Dialog Einschreibungen bearbeiten" }


[Zum Seitenanfang ^](#topic_broker_coaching)

---

## Aktivitätslog [:octicons-tag-16:{ title="ab Release 20.1 (OO-7901)" }](https://track.frentix.com/issue/OO-7901) {: #topic_broker_activitylog}

Fragt eine Person, warum sie in einem Thema steht oder wer eine Einstellung geändert hat, finden Kursbesitzer:innen und Betreuer:innen die Antwort im Tab "Aktivitätslog". Er zeigt, wann und von wem Konfiguration, Themen, Auswahlen und Einschreibungen geändert wurden, mit dem Original- und dem neuen Wert. Das Aktivitätslog einer einzelnen Person oder eines einzelnen Themas öffnen Sie auch über die drei Punkte am Ende der Zeile im Tab "Teilnehmer:innen" oder "Themen".

![Log-Einträge mit Datum, Kontext, Objekt, Aktivität, Original- und neuem Wert sowie der Person, die geändert hat](../assets/course_element_topic_broker_activitylog_v1_de.png){ class="shadow lightbox" title="Tab Aktivitätslog in der Kursansicht" }


[Zum Seitenanfang ^](#topic_broker_coaching)


## Weiterführende Informationen {: #further_information}

[Kursbaustein "Themenbörse" >](index.de.md)<br>
[Themenbörse einrichten >](Topic_Broker_Setup.de.md)<br>
[Themen wählen (Teilnehmer:innen) >](Topic_Broker_Participants.de.md)

[Zum Seitenanfang ^](#topic_broker_coaching)
