# Drei Schritte zu Ihrem Formular {: #form_three_steps}

Hier erfahren Sie, wie Sie ein Formular erstellen, einrichten und in einen Kurs einbinden. Formulare erstellen Sie im Autorenbereich, dafür brauchen Sie die Rolle Autor:in.

## Schritt 1: Lernressource Formular erstellen

1. Im [Autorenbereich](../area_modules/Authoring/index.de.md) das Menü "Erstellen" öffnen und "Formular" wählen: `Autorenbereich > Erstellen > Formular`
2. Einen Titel für das Formular eingeben und auf "Erstellen" klicken.
3. OpenOlat öffnet die [Einstellungen](../learningresources/Course_Settings/index.de.md) der neuen Formular-Lernressource. Weitere Einstellungen nehmen Sie hier gleich oder später vor, zum Beispiel eine Lizenz im Tab "Metadaten".

!!! info "Wichtig"

    Für ein [Formular in Kursen](../learningresources/Forms_in_Courses.de.md), die Ihnen gehören, genügen die Einstellungen, mit denen OpenOlat es anlegt. Den Tab "Freigabe" richten Sie ein, wenn andere Autor:innen das Formular in ihren Kursen einbinden sollen oder wenn Sie es als eigenständige Lernressource mit eigener Mitgliederverwaltung verwenden.

!!! tip "Tipp"

    Eine Formular-Lernressource lässt sich sehr unterschiedlich einsetzen. Berücksichtigen Sie die spätere Verwendung deshalb schon beim Titel, zum Beispiel mit einem passenden Kürzel am Anfang. So finden Sie das Formular später schneller und ordnen es leichter zu.

## Schritt 2: Formular gestalten und fertigstellen

1. Wählen Sie im Menü "Administration" der Formular-Lernressource den Eintrag "Formulareditor": `Formular > Administration > Formulareditor`. Sie gelangen in den [Formulareditor](../learningresources/Form_Editor/index.de.md).
2. Das neue Formular enthält bereits ein Layout mit einer Spalte. Brauchen Sie weitere Bereiche, wählen Sie "Neues Layout einfügen" und eine der angezeigten Layoutvorlagen. Jeder Bereich eines Layouts hat einen eigenen Button "Inhalt hinzufügen", mit dem Sie im nächsten Schritt Inhalte einfügen. [:octicons-tag-16:{ title="ab Release 20.2 (OO-9019)" }](https://track.frentix.com/issue/OO-9019)
3. "Inhalt hinzufügen" wählen und das gewünschte Element auswählen. Starten Sie am besten mit einem "Titel" und fügen Sie mit dem Element "Text" einen kurzen Einstiegstext hinzu, um die Benutzer:innen entsprechend zu informieren.

    Für das nächste Element klicken Sie wieder auf "Inhalt hinzufügen". Oder Sie klicken bei einem eingefügten Element auf die 3 Punkte und wählen "Davor hinzufügen" oder "Danach hinzufügen". Sie sehen wieder die Auswahl aller Elemente.

4. Wählen Sie danach die gewünschten Fragetypen aus, zum Beispiel "Rubrik", "Einzelauswahl", "Mehrfachauswahl", "Datei hochladen" oder "Textblock", und bei Bedarf organisatorische Elemente. Was die einzelnen Elemente können, steht unter [Formular-Elemente](../learningresources/Form_Elements/index.de.md). Die Einstellungen eines Elements legen Sie im [Inspektor](../learningresources/Form_Editor/index.de.md#edit_content_element) fest.

5. Wiederholen Sie den Vorgang, bis das Formular fertig ist. Wiederkehrende Elemente kopieren Sie mit "Duplizieren" im Menü unter den 3 Punkten des Elements. Die Reihenfolge ändern Sie, indem Sie ein Element am Doppelkreuz an eine andere Stelle ziehen.

6. Wenn Sie fertig sind, schliessen Sie den Editor mit einem Klick auf den Titel des Formulars in der Krümelnavigation. Das Formular ist jetzt gespeichert, und Sie sehen es so, wie es die Benutzer:innen ausfüllen.

Weitere Einzelheiten zum Formulareditor finden Sie auf der Seite [Der Formulareditor](../learningresources/Form_Editor/index.de.md).

## Schritt 3: Formular im Kurs einbinden

1. Gehen Sie in den [Autorenbereich](../area_modules/Authoring/index.de.md). Ihre Kurse finden Sie in den Tabs "Meine Kurse" und "Meine Einträge", als Favoriten markierte Kurse im Tab "Favoriten". Öffnen Sie den Kurs, in den Sie das Formular einbinden möchten.
2. Öffnen Sie den [Kurseditor](../../manual_how-to/my_first_course/my_first_course.de.md): `Kurs > Administration > Kurseditor`

    Wählen Sie unter "Kursbausteine einfügen" den [Kursbaustein](../learningresources/Course_Elements/index.de.md) "Formular", "Umfrage" oder ["Bewertung"](../learningresources/Course_Element_Assessment.de.md). Wofür sich welcher Kursbaustein eignet, beschreibt die Seite [Formulare in Kursen](../learningresources/Forms_in_Courses.de.md) mit Links zu den Kursbausteinen.

3. Gehen Sie im Kursbaustein in den Tab "Formular" oder "Umfrage" und klicken Sie auf "Auswählen". Mehr zum Dialog unter [Lernressource auswählen](../learningresources/General_Configuration_of_Course_Elements.de.md#select_learning_resource).

    Beim Kursbaustein "Bewertung" schalten Sie im Tab "Bewertung" die "Rubrik-Bewertung" ein und klicken auf "Rubrik-Formular auswählen".

4. Der Dialog "Formular auswählen" zeigt zuerst Ihre eigenen Formulare. Klicken Sie auf die Zeile des vorbereiteten Formulars und dann auf "Auswählen". Ein neu erstelltes Formular steht im Status "Vorbereitung". Der Dialog empfiehlt dann in einem Tipp den Status "Veröffentlicht"; mit "Auswählen" übernehmen Sie das Formular trotzdem.

5. Im Tab des Kursbausteins zeigt "Vorschau" das eingebundene Formular. Mit "Lernressource bearbeiten" öffnen Sie die Formular-Lernressource, um sie zu bearbeiten, siehe [Der Formulareditor](../learningresources/Form_Editor/index.de.md).

6. Richten Sie bei Bedarf die weiteren Tabs des Kursbausteins ein.

7. Publizieren Sie zum Schluss den Kurs. Erst dann sehen die Teilnehmenden das Formular und füllen es aus. Dafür braucht der Kurs ausserdem den Status "Veröffentlicht" und eine passende [Zugangskonfiguration](../learningresources/Access_configuration.de.md).

    Klicken Sie dafür in der Krümelnavigation auf den Titel des Kurses. Der Dialog "Nicht publizierte Änderungen" fragt, ob Sie die Änderungen publizieren möchten. "Automatisch publizieren" publiziert alle Änderungen. "Manuell publizieren" wählen Sie, um nur einen Teil der Änderungen zu publizieren oder um die Freigabe oder den Kursstatus anzupassen. Oder Sie klicken in der Werkzeugleiste des Kurseditors auf "Publizieren".

!!! info "Wichtig"

    Eine Formular-Lernressource erstellen Sie auch direkt im Kurs, im Kursbaustein "Formular", "Umfrage" oder "Bewertung". Auch auf diesem Weg entsteht eine neue Formular-Lernressource, die Sie danach im Autorenbereich finden.

!!! tip "Tipp"

    Prüfen Sie im Lernpfadkurs, ob die Einstellungen vorheriger Kursbausteine oder des obersten Kursbausteins den Zugang zum Formular einschränken, zum Beispiel durch sequenzielle Lernschritte oder Erledigungskriterien im [Tab "Lernpfad"](../learningresources/Learning_path_course_Course_editor.de.md).

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Autorenbereich - Übersicht >](../area_modules/Authoring/index.de.md)<br>
[Kurseinstellungen >](../learningresources/Course_Settings/index.de.md)<br>
[Formulare in Kursen >](../learningresources/Forms_in_Courses.de.md)<br>
[Der Formulareditor >](../learningresources/Form_Editor/index.de.md)<br>
[Formular-Elemente >](../learningresources/Form_Elements/index.de.md)<br>
[Wie erstelle ich meinen ersten OpenOlat-Kurs? >](../../manual_how-to/my_first_course/my_first_course.de.md)<br>
[Kursbausteine im Überblick >](../learningresources/Course_Elements/index.de.md)<br>
[Kursbaustein "Bewertung" >](../learningresources/Course_Element_Assessment.de.md)<br>
[Kursbausteine im Kurseditor >](../learningresources/General_Configuration_of_Course_Elements.de.md)<br>
[Zugangskonfiguration / Freigabe >](../learningresources/Access_configuration.de.md)<br>
[Lernpfadkurs - Kurseditor >](../learningresources/Learning_path_course_Course_editor.de.md)

**Weiterführend**<br>
[Frageregeln in Formularen >](../learningresources/Form_Question_Rules.de.md)<br>
[Kursbaustein "Formular" >](../learningresources/Course_Element_Form.de.md)<br>
[Kursbaustein "Umfrage" >](../learningresources/Course_Element_Survey.de.md)

[Zum Seitenanfang ^](#form_three_steps)
