# Kurs-Badges vergeben [:octicons-tag-16:{ title="ab Release 18.0 (OO-7003)" }](https://track.frentix.com/issue/OO-7003) {: #award_a_course-badge}

Ihr Badge ist erstellt, und Ihre Teilnehmer:innen sollen ihn erhalten, sobald sie das Ziel erreichen. OpenOlat vergibt einen Kurs-Badge automatisch nach Regeln, die Sie beim Erstellen festlegen, oder Sie vergeben ihn von Hand. Jede Person, die einen Badge erhält, bekommt eine E-Mail mit dem Badge im Anhang, bei automatischer und bei manueller Vergabe.

Ob ein Badge automatisch vergeben wird, legen Sie im Assistenten im Schritt "Vergabekriterien" unter "Vergabeverfahren" fest, siehe [Badges erstellen und bearbeiten](Create_and_Edit_Badges.de.md#badge_tool).

[Zum Seitenanfang ^](#award_a_course-badge)

---

## Wer Kurs-Badges vergibt {: #award_right}

* **Kursbesitzer:innen** dürfen Badges immer von Hand vergeben.
* **Administrator:innen und Lernressourcenverwalter:innen** vergeben und bearbeiten Badges wie Kursbesitzer:innen, erstellen aber keine neuen.
* **Betreuer:innen** vergeben Badges nur, wenn es im Kurs erlaubt ist. Kursbesitzer:innen erlauben es unter `Kurs > Administration > Einstellungen > Tab "Bewertung" > Abschnitt "Badges"`: Bei "Manuelle Vergabe von Badges ermöglichen" kreuzen sie "für Betreuer:innen" an. Danach sehen Betreuer:innen in der Kurs-Administration den Menüpunkt "Badges". Sie bearbeiten und vergeben Badges, erstellen aber keine neuen.

Mehr zu diesen Einstellungen unter [Kurseinstellungen - Tab Bewertung](../Course_Settings_Assessment/index.de.md#section_badges).

[Zum Seitenanfang ^](#award_a_course-badge)

---

## Kurs-Badges automatisch vergeben [:octicons-tag-16:{ title="ab Release 19.0 (OO-7073)" }](https://track.frentix.com/issue/OO-7073) {: #award_criteria}

Wählen Sie im Assistenten im Schritt "Vergabekriterien" das Vergabeverfahren "Automatisch vergeben" und legen Sie eine oder mehrere Regeln fest. Mehrere Regeln verknüpft OpenOlat mit "Und". Der Badge wird vergeben, sobald alle Bedingungen erfüllt sind.

Für Kurs-Badges stehen diese Kriterien zur Auswahl:

* **Kurs bestanden**: Der Kurs ist bestanden. Das Kriterium greift nur, wenn der Kurs "Bestanden" berechnet.
* **Kurs-Score**: Die Punktzahl des Kurses erreicht einen definierten Vergleichswert.
* **Kursbaustein bestanden**: Der gewählte bewertbare Kursbaustein ist bestanden.
* **Kursbaustein-Score**: Die Punktzahl eines bewertbaren Kursbausteins erreicht einen definierten Vergleichswert.
* **Ein anderer Badge wurde bereits erworben**: Ein weiterer Badge dieses Kurses wurde bereits erworben.

In Lernpfadkursen stehen zusätzlich zur Auswahl:

* **Kursbaustein-Erledigungskriterium erfüllt** [:octicons-tag-16:{ title="ab Release 19.1 (OO-8046)" }](https://track.frentix.com/issue/OO-8046): Das Erledigungskriterium des gewählten Kursbausteins ist erfüllt.
* **Lernpfad-Fortschritt**: Der Kursfortschritt erreicht einen definierten Prozentwert.

Die Auswahl für "Kursbaustein bestanden" und "Kursbaustein-Score" enthält die bewertbaren Kursbausteine des Kurses, zum Beispiel Test, Aufgabe oder Checkliste. Strukturbausteine stehen in dieser Auswahl nicht, auch nicht im Assistenten aus dem Tab "Badges" eines Strukturbausteins. Für einen Badge nach Abschluss eines Kursabschnitts wählen Sie die bewertbaren Kursbausteine innerhalb des Abschnitts als Bedingungen, je eine Regel "Kursbaustein bestanden" pro Kursbaustein, siehe [Badges erstellen und bearbeiten](Create_and_Edit_Badges.de.md#create_for_course_elements).

[Zum Seitenanfang ^](#award_a_course-badge)

---

## Kurs-Badges manuell vergeben {: #award_manually}

Einen Badge mit dem Vergabeverfahren "Nur manuell vergeben" vergeben Sie immer von Hand. Das Verfahren wählen Sie beim Erstellen des Badges im Schritt "Vergabekriterien". Auch einen automatisch vergebenen Badge können Sie zusätzlich von Hand vergeben, etwa an eine Person, die das Kriterium ausserhalb von OpenOlat erfüllt hat.

So vergeben Sie einen Badge von Hand:

1. Öffnen Sie `Kurs > Administration > Badges`.
2. Klappen Sie mit dem Plus-Symbol am Zeilenanfang die Details des Badges auf, oder öffnen Sie mit einem Klick auf den Namen die Detailseite.
3. Klicken Sie auf "Manuell vergeben". Der Button erscheint, sobald der Kurs veröffentlicht ist.
4. Wählen Sie im Fenster "Badge vergeben" die Personen aus.
5. Klicken Sie auf "Badge vergeben".

Kursbesitzer:innen finden "Manuell vergeben" auch im Menü mit den drei Punkten am Zeilenende.

Die Liste der Badges mit denselben Buttons erreichen Sie im Kurs auch bei einem bewertbaren Kursbaustein, etwa einem Test: Öffnen Sie den Kursbaustein und klicken Sie oben auf das Segment "Badges".

Schon beim Erstellen eines Badges wählen Sie Empfänger:innen im letzten Schritt "Empfänger" aus.

[Zum Seitenanfang ^](#award_a_course-badge)

---

## Kurs-Badges im Bewertungswerkzeug vergeben {: #award_in_assessment_tool}

Im Bewertungswerkzeug vergeben Sie Badges an mehrere Personen auf einmal oder direkt bei der Bewertung einer Person. Der Button "Badge vergeben" erscheint nur, wenn der Kurs Badges hat. Betreuer:innen sehen ihn, wenn ihnen die manuelle Vergabe erlaubt ist.

### An mehrere Personen vergeben {: #award_bulk}

1. Öffnen Sie `Kurs > Administration > Bewertungswerkzeug`.
2. Wählen Sie links den Kurs oder einen bewertbaren Kursbaustein.
3. Markieren Sie im Segment "Teilnehmer:innen" die Personen.
4. Klicken Sie auf "Badge vergeben".
5. Wählen Sie unter "Badge" einen der Badges des Kurses und bestätigen Sie mit "Badge vergeben".

### An eine Person vergeben {: #award_person}

Öffnen Sie im Bewertungswerkzeug die Ansicht der Person. Im Abschnitt "Badges" sehen Sie ihre Badges. Mit dem Button "Badge vergeben" vergeben Sie einen weiteren.

Mehr zum Bewertungswerkzeug unter [Bewertungswerkzeug: Teilnehmer:innen](../Assessment_tool_tab_Users.de.md).

[Zum Seitenanfang ^](#award_a_course-badge)

---

## Weiterführende Informationen {: #further_information}

[Badges erstellen und bearbeiten >](Create_and_Edit_Badges.de.md)<br>
[Kurseinstellungen - Tab Bewertung >](../Course_Settings_Assessment/index.de.md)<br>
[Bewertungswerkzeug: Teilnehmer:innen >](../Assessment_tool_tab_Users.de.md)<br>
[Badges >](index.de.md)<br>
[Vergebene Badges ansehen >](View_Awarded_Badges.de.md)<br>
[Bewertungswerkzeug - Übersicht >](../Assessment_tool_overview/index.de.md)<br>
[Wie vergebe ich in meinem Kurs Badges? >](../../../manual_how-to/badges/badges.de.md)

[Zum Seitenanfang ^](#award_a_course-badge)
