# Themenbörse betreuen {: #topic_broker_coaching}

Ab Beginn des Auswahlzeitraums begleiten Kursbesitzer:innen und Betreuer:innen die Wahl in der Kursansicht: Sie sehen, wer schon gewählt hat, und korrigieren bei Bedarf Auswahl und Einschreibungen. Steht die Einschreibung auf "Manuell", lösen Kursbesitzer:innen nach dem Auswahlzeitraum die Zuteilung der Themen aus. Wählen Sie den Kursbaustein, stehen über seiner Ansicht drei Schaltflächen nebeneinander, die Segmente "Teilnehmer:innen", "Themen" und "Aktivitätslog". Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. Sie finden die Segmente unter:<br>
`Kurs > Kursbaustein "Themenbörse"`

Was Betreuer:innen dort bearbeiten dürfen, legen die Kursbesitzer:innen im Bereich ["Berechtigungen"](Topic_Broker_Setup.de.md#topic_broker_config_rights) fest, unter: `Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Konfiguration"`. Die Zuteilung von Hand starten nur Kursbesitzer:innen, siehe [Manuelle Einschreibung](#topic_broker_assignment_manually).

## Erfassen von Themen {: #topic_broker_coaching_capture_topics}

Kursbesitzer:innen erfassen die wählbaren Themen im Kurseditor unter: `Kurs > Administration > Kurseditor > Kursbaustein "Themenbörse" > Tab "Themen"`. Mit dem Recht ["Thema bearbeiten"](Topic_Broker_Setup.de.md#topic_broker_edit_topic) erfassen auch Sie als Betreuer:in Themen. Wählen Sie dazu in der Kursansicht den Kursbaustein und das Segment "Themen". Mit "Thema hinzufügen" erstellen Sie ein Thema. Mehrere Themen und ihre Dateien importieren Sie über den kleinen Pfeil daneben mit "Themen importieren", siehe [Themen importieren](Topic_Broker_Setup.de.md#topic_broker_import_topics).

![Themen als Betreuer:in erfassen: Thema hinzufügen legt eines an, der Pfeil daneben öffnet Themen importieren für mehrere](../assets/course_element_topic_broker_topics_coach_v3_de.png){ class="shadow lightbox" title="Segment Themen in der Kursansicht · 2026.12.23" }


[Zum Seitenanfang ^](#topic_broker_coaching)


## Ansicht der Themenwünsche {: #topic_broker_coaching_view_topic_requests}

Im Segment "Teilnehmer:innen" sehen Sie als Betreuer:in, wer die Themenwünsche schon abgegeben hat, auf der Warteliste steht oder schon eingeschrieben ist. Auf der Warteliste stehen alle gewählten Themen, in die eine Person noch nicht eingeschrieben ist, darum zeigt die Spalte "Warteliste" schon während der Auswahl eine Zahl. Ein gewähltes Thema trägt bis zur Einschreibung den Status "Priorisiert" und die Marke "Prio 1", "Prio 2" und so weiter: Die Zahl ist die Priorität, die die Person dem Thema gegeben hat. Mit Klick auf das + vor einem der Namen öffnet sich die Detailansicht.

![Statusfilter und Liste mit Boost, Eingeschrieben, Warteliste, Priorisiert und den Marken Prio 1 und Prio 2 je Person](../assets/course_element_topic_broker_participant_list1_v3_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen in der Kursansicht · 2026.12.16" }


!!! tip "Tipp"

    Haben Betreuer:innen das Recht "Teilnehmer:innen bearbeiten" erhalten, können sie jederzeit eingreifen und eine getroffene Auswahl übersteuern oder bei fehlender Auswahl eine Auswahl für die Person treffen.
    Mit "Thema auswählen" in der Detailansicht fügen sie der Person auch ein weiteres Thema hinzu.

    Nutzen Sie diese Möglichkeit nur in Ausnahmefällen.


[Zum Seitenanfang ^](#topic_broker_coaching)


## Themenzuordnung (Definitive Einschreibung ausstehend) {: #topic_broker_coaching_topic_assignment}

Im Segment "Teilnehmer:innen" zeigt der Status rechts neben dem Titel, in welcher Phase die Themenbörse steht:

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


## Automatische Einschreibung {: #topic_broker_assignment_automatically}

Haben Kursbesitzer:innen im Feld ["Einschreibung nach Ablauf der Frist auslösen"](Topic_Broker_Setup.de.md#topic_broker_trigger_enrollment) die Option "Automatisch" gewählt, startet der Zuordnungsalgorithmus kurze Zeit nach dem Schliessen des Auswahlzeitraums von selbst. (Wie lange der Prozess läuft, hängt z.B. von der Anzahl der Themen und Teilnehmer:innen ab.)

Der Zuordnungsalgorithmus läuft nur einmal. OpenOlat schreibt die Teilnehmer:innen anhand des gefundenen Zuordnungsergebnisses ein.

Betreuer:innen mit dem Recht "Teilnehmer:innen bearbeiten" können die Einschreibungen danach manuell nachbessern und abändern (siehe [Einschreibungen einer Person korrigieren](#topic_broker_adjustment)).

Nach einer automatischen Zuordnung erhalten alle Teilnehmer:innen, die eine Auswahl getroffen haben, eine E-Mail mit ihren Einschreibungen, auch wenn sie nicht in alle gewünschten Themen eingeschrieben sind. Wer keine Auswahl getroffen hat, erhält keine E-Mail.

[Zum Seitenanfang ^](#topic_broker_coaching)


## Manuelle Einschreibung {: #topic_broker_assignment_manually}

Steht das Feld ["Einschreibung nach Ablauf der Frist auslösen"](Topic_Broker_Setup.de.md#topic_broker_trigger_enrollment) auf "Manuell", starten Kursbesitzer:innen die Zuordnung nach Ende des Auswahlzeitraums selbst, im Segment "Teilnehmer:innen" mit dem Button "Einschreibevorgang starten". Er erscheint schon während der laufenden Auswahl und lässt sich anklicken, sobald der Auswahlzeitraum beendet ist.

![Zuteilung starten: Beim Status Definitive Einschreibung ausstehend lässt sich Einschreibevorgang starten anklicken](../assets/course_element_topic_broker_enrollment_start_v3_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen in der Kursansicht · 2026.12.23" }

Der Button öffnet die Seite "Einschreibevorgang" mit dem Resultat des ersten Durchlaufs.

Sie können die Zuordnung mehrmals berechnen. Die Ergebnisse können voneinander abweichen, weil der Algorithmus einen Zufallsfaktor enthält. Jeder Durchlauf zeigt bereits das beste von vielen berechneten Resultaten. Mit "Erneut ausführen" berechnen Sie einen weiteren Durchlauf. Die Durchläufe stehen in einem Dropdown, je mit der Zahl der Einschreibungen (E) und der Themen (T). "E: 5/6" heisst zum Beispiel: 5 von 6 Einschreibungen. "T: 1/3" heisst: 1 von 3 Themen erreicht die Mindestzahl an Teilnehmenden. Wählen Sie im Dropdown den Durchlauf, der für die endgültige Einschreibung gelten soll.

![Durchläufe vergleichen: Zahl der Einschreibungen und Themen je Durchlauf, darunter das Resultat im Detail](../assets/course_element_topic_broker_choose_a_run_v3_de.png){ class="shadow lightbox" title="Seite Einschreibevorgang · 2026.12.23" }

Mit einem der beiden Buttons am Ende der Seite schreibt OpenOlat die Teilnehmer:innen nach dem gewählten Durchlauf ein:

- "Einschreibungen akzeptieren" informiert die Teilnehmer:innen, die eine Auswahl getroffen haben, anschliessend per E-Mail über ihre Einschreibungen.
- "Einschreibungen akzeptieren ohne Benachrichtigung" schreibt sie ein, die Information der Teilnehmer:innen übernehmen Sie selbst.

In beiden Fällen bestätigen Sie den Schritt nochmals im Dialog "Einschreibungen akzeptieren" mit dem Häkchen "Einschreibungen akzeptieren" und dem Button "Akzeptieren". Danach stehen im persönlichen Kalender der Teilnehmer:innen statt der vorläufigen Einträge mit "BLOCKER:" vor dem Titel die Termine ihrer zugeteilten Themen, siehe [Themen im persönlichen Kalender](Topic_Broker_Participants.de.md#topic_broker_participant_calendar).

![Letzte Kontrolle vor dem Einschreiben: Zahl der Einschreibungen, Hinweis auf die E-Mail und Häkchen zur Bestätigung](../assets/course_element_topic_broker_confirm_assignment_v3_de.png){ class="shadow lightbox" title="Dialog Einschreibungen akzeptieren · 2026.12.23" }

!!! tip "Tipp"

    Stehen nach Klick auf "Akzeptieren" noch Personen auf der Warteliste eines gewünschten Themas oder ohne Auswahl, können Sie diese manuell zuordnen (siehe [Einschreibungen einer Person korrigieren](#topic_broker_adjustment)).<br>
    Das ist z.B. nötig für eine Person, die bis zum Ende des Auswahlzeitraums ohne gewähltes Thema geblieben ist, denn der Algorithmus ordnet nur Personen mit einer Auswahl zu.


[Zum Seitenanfang ^](#topic_broker_coaching)


## Optimierung durch Strategieanpassung [:octicons-tag-16:{ title="ab Release 20.1 (OO-8540)" }](https://track.frentix.com/issue/OO-8540) {: #topic_broker_adapt_strategy}

OpenOlat vergibt die Themen nach einer Optimierungsstrategie. Je nach Strategie erhalten möglichst viele Personen einen Platz, möglichst viele ihre erste Priorität oder möglichst viele Themen genug Teilnehmende. Bei automatischer Einschreibung gilt die Strategie aus dem Feld ["Optimierungsstrategie"](Topic_Broker_Setup.de.md#topic_broker_trigger_enrollment) im Tab "Konfiguration". Beim manuellen Einschreibevorgang wählen Kursbesitzer:innen die Strategie für jeden Durchlauf. Verwenden Sie dazu auf der Seite "Einschreibevorgang" den Link "Strategie anpassen" am rechten Rand bei den Angaben zur Optimierungsstrategie.

![Aktuelle Optimierungsstrategie mit ihrer Gewichtung prüfen und über den Link Strategie anpassen ändern](../assets/course_element_topic_broker_strategy1_v2_de.png){ class="shadow lightbox" title="Seite Einschreibevorgang · 2026.12.23" }

Es stehen dann folgende Strategien zur Auswahl:

* Maximale Anzahl Einschreibungen (Hohe Einschreibequote bei minimaler Warteliste)
* Maximale Prioritätsberücksichtigung (Hoher Grad an Erfüllung der Prioritäten der Teilnehmer:innen)
* Maximale Themenanzahl (Hohe Themenquote durch ausreichende Teilnehmerzahl)
* Individuell (Definieren Sie Ihre eigene Gewichtung und Feineinstellungen für die Prioritäten)

Mit "Übernehmen und ausführen" berechnet OpenOlat einen neuen Durchlauf mit der gewählten Strategie.

![Ziel der Zuteilung wählen: viele Einschreibungen, erfüllte Prioritäten, viele Themen oder eine eigene Gewichtung](../assets/course_element_topic_broker_strategy2_v2_de.png){ class="shadow lightbox" title="Dialog Strategie anpassen · 2026.12.23" }

Mit der Strategie "Individuell" bestimmen Sie über Regler, wie stark Einschreibungen, Prioritäten und Themen zählen. Dürfen die Teilnehmer:innen mindestens drei Themen wählen, stellen Sie zusätzlich ein, wie viel tiefere Prioritäten noch zählen: "Konstant" gewichtet alle Prioritäten gleich, bei "Linear" und "Logarithmisch" sinkt das Gewicht mit jeder Priorität. Nach dem "Knickpunkt", einer Priorität Ihrer Wahl, gilt die "Funktion nach Knickpunkt".

![Eigene Gewichtung mit Reglern für Einschreibungen, Prioritäten und Themen festlegen, Prioritäten fein einstellen](../assets/course_element_topic_broker_strategy3_v2_de.png){ class="shadow lightbox" title="Dialog Strategie anpassen, Strategie Individuell · 2026.12.23" }

[Zum Seitenanfang ^](#topic_broker_coaching)



## Einzelne Personen mit einem Boost bevorzugen {: #topic_broker_boost}

Mit dem Feld "Boost" können Kursbesitzer:innen und Betreuer:innen mit dem Recht "Teilnehmer:innen bearbeiten" pro Einzelperson eine Gewichtung ergänzen und so korrigierend eingreifen. Den Boost wählen Sie im Segment "Teilnehmer:innen" in der Detailansicht einer Person, die Sie mit dem Plus vor dem Namen öffnen. Das Feld lässt sich ändern, bis der Einschreibevorgang gestartet ist. Der Einschreibealgorithmus behandelt die Teilnehmer:innen mit einem Boost bevorzugt.

![Eine Person bei der Zuteilung bevorzugen: In ihrer geöffneten Detailansicht steht das Feld Boost auf 1-facher Bonus](../assets/course_element_topic_broker_boost_v3_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen in der Kursansicht · 2026.12.23" }

[Zum Seitenanfang ^](#topic_broker_coaching)


## Einschreibungen einer Person korrigieren {: #topic_broker_adjustment}

Bleibt eine Person ohne Thema oder passt eine Zuordnung nicht, korrigieren Kursbesitzer:innen und Betreuer:innen mit dem Recht ["Teilnehmer:innen bearbeiten"](Topic_Broker_Setup.de.md#topic_broker_edit_participants) die Auswahl dieser Person. Das geht in der Phase "Definitive Einschreibung ausstehend" und auch nach Abschluss der Einschreibung.

Wählen Sie dazu den Kursbaustein und klicken Sie im Segment "Teilnehmer:innen" auf das Plussymbol vor einem Namen in der Liste. Es öffnet sich die Detailansicht mit der Wahl und den Prioritäten dieser Person.

Hat die Person noch kein passendes Thema gewählt, fügen Sie es ihr mit "Thema auswählen" hinzu. Über die drei Punkte am Ende der Zeile eines Themas ändern Sie die Zuordnung:

- "Einschreiben" schreibt die Person in dieses Thema ein.
- "Einschreibung zurückziehen" hebt ihre Einschreibung auf. Das Thema bleibt in ihrer Auswahl.
- "Auswahl zurücksetzen" entfernt das Thema aus ihrer Auswahl und hebt eine bestehende Einschreibung auf.

Jede dieser Änderungen führt OpenOlat sofort im persönlichen Kalender der Person nach, auch vor Abschluss der Einschreibung (siehe [Themen im persönlichen Kalender](Topic_Broker_Participants.de.md#topic_broker_participant_calendar)).

![Zuordnung einer Person korrigieren: Ein Thema auf der Warteliste bietet Einschreiben und Auswahl zurücksetzen](../assets/course_element_topic_broker_enrollment_manually_v3_de.png){ class="shadow lightbox" title="Segment Teilnehmer:innen in der Kursansicht · 2026.12.23" }


[Zum Seitenanfang ^](#topic_broker_coaching)


## Export der Themenwünsche und Priorisierungen {: #topic_broker_export}

Um die Wünsche und Prioritäten aller Personen auszuwerten, laden Sie im Segment "Themen" mit dem Button "Daten exportieren" die ZIP-Datei "topicbroker.zip" herunter. Sie enthält alle Themen, Wünsche und Prioritäten als Excel-Datei (Inhalt siehe [Themen exportieren](Topic_Broker_Setup.de.md#topic_broker_export_topics)).

Den Button sehen Kursbesitzer:innen in der Kursansicht und im Kurseditor (Tab "Themen"), Betreuer:innen in der Kursansicht.

![Wünsche und Prioritäten als Betreuer:in mit dem Button Daten exportieren herunterladen](../assets/course_element_topic_broker_topic_export_coach_v3_de.png){ class="shadow lightbox" title="Segment Themen in der Kursansicht · 2026.12.23" }


[Zum Seitenanfang ^](#topic_broker_coaching)


## Einschreibungen eines Themas korrigieren {: #topic_broker_adjust_enrollment}

Auch in der Phase "Einschreibung abgeschlossen" korrigieren Kursbesitzer:innen und Betreuer:innen mit dem Recht "Teilnehmer:innen bearbeiten" noch Einschreibungen.

Wählen Sie dazu in der Kursansicht den Kursbaustein und das Segment "Themen". Öffnen Sie ein Thema mit Klick auf das "+" vor seinem Kennzeichen und klicken Sie auf "Einschreibungen bearbeiten".

![Abgeschlossene Einschreibungen korrigieren: Im geöffneten Thema öffnet Einschreibungen bearbeiten den Dialog](../assets/course_element_topic_broker_modify_enrollment1_v3_de.png){ class="shadow lightbox" title="Segment Themen in der Kursansicht · 2026.12.23" }

Im Dialog "Einschreibungen bearbeiten" heben Sie eine Einschreibung mit "Austragen" in der Zeile der betreffenden Person auf, auch eine automatisch erstellte. OpenOlat entfernt dann die Einträge dieses Themas aus dem persönlichen Kalender der Person. Unter "Warteliste" schreiben Sie eine Person mit "Einschreiben" in das Thema ein.

![Einschreibung einer Person mit Austragen aufheben, eine Person von der Warteliste mit Einschreiben aufnehmen](../assets/course_element_topic_broker_modify_enrollment2_v2_de.png){ class="shadow lightbox" title="Dialog Einschreibungen bearbeiten · 2026.12.23" }


[Zum Seitenanfang ^](#topic_broker_coaching)

---

## Aktivitätslog [:octicons-tag-16:{ title="ab Release 20.1 (OO-7901)" }](https://track.frentix.com/issue/OO-7901) {: #topic_broker_activitylog}

Fragt eine Person, warum sie in einem Thema steht oder wer eine Einstellung geändert hat, finden Kursbesitzer:innen und Betreuer:innen die Antwort im Segment "Aktivitätslog". Es zeigt, wann und von wem Konfiguration, Themen, Auswahlen und Einschreibungen geändert wurden, mit dem Original- und dem neuen Wert. Das Aktivitätslog einer einzelnen Person oder eines einzelnen Themas öffnen Sie auch über die drei Punkte am Ende der Zeile im Segment "Teilnehmer:innen" oder "Themen".

![Nachvollziehen, wer wann was geändert hat, mit Originalwert und neuem Wert je Eintrag](../assets/course_element_topic_broker_activitylog_v2_de.png){ class="shadow lightbox" title="Segment Aktivitätslog in der Kursansicht · 2026.12.23" }


[Zum Seitenanfang ^](#topic_broker_coaching)


## Weiterführende Informationen {: #further_information}

[Kursbaustein "Themenbörse" >](index.de.md)<br>
[Themenbörse einrichten >](Topic_Broker_Setup.de.md)<br>
[Themen wählen (Teilnehmer:innen) >](Topic_Broker_Participants.de.md)

[Zum Seitenanfang ^](#topic_broker_coaching)
