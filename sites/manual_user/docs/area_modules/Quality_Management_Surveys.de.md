# Qualitätsmanagement: Umfragen {: #Quality_Management_Surveys}


## Womit werden Umfragen erstellt?

Eine Umfrage im Qualitätsmanagement beruht auf einer Formular-Lernressource. Sie binden das Formular nicht in einen Kursbaustein ein (Kursbaustein "Formular", "Umfrage" oder "Bewertung"), sondern direkt im Modul Qualitätsmanagement. Zum konfigurierten Zeitpunkt verschickt OpenOlat von dort einen Link an die Zielgruppe, die Sie ebenfalls im Modul festlegen. Über diesen Link finden die Empfänger:innen die Fragen.


!!! note "Hinweis"

    Bitte unterscheiden Sie:

    * **Lernressource "Formular"** (entspricht einem Blatt Papier mit Fragen)
    * **[Kursbaustein "Formular"](../learningresources/Course_Element_Form.de.md)**<br>
    In diesen Kursbaustein wird eine Formular-Lernressource eingebunden.
    * **[Kursbaustein "Umfrage"](../learningresources/Course_Element_Survey.de.md)**<br>
    Auch in diesen Kursbaustein wird eine Formular-Lernressource eingebunden. Im Unterschied zum Kursbaustein "Formular" können die Eintragungen der Teilnehmer:innen in die Formular-Lernressource jedoch anonym gemacht werden. Ausserdem wird ein Report mit Statistiken erzeugt.



## Wo werden die Formulare erstellt?

Die Formular-Lernressourcen für das Qualitätsmanagement erstellen Sie mit der Rolle Autor:in [im Autorenbereich](../area_modules/Authoring/index.de.md), wie alle anderen Lernressourcen auch: `Autorenbereich > Erstellen > Formular`. Danach wählen Sie das Formular im Qualitätsmanagement aus:

* **[Datenerhebung](../area_modules/Quality_Management_Data_Collections.de.md):** im Dialog "Formular auswählen"<br>
`Qualitätsmanagement > Datenerhebungen > Button "Datenerhebung erstellen"`
* **[Datenerhebungsgenerator](../area_modules/Quality_Management_Data_Collection_Generators.de.md):** im Dialog "Auswählen"<br>
`Qualitätsmanagement > Datenerhebungsgeneratoren > "Ihr Generator" > Tab "Konfiguration" > Button "Auswählen"`<br>
In diesem Dialog legen Sie mit der Rolle Autor:in auch direkt ein neues Formular an, mit "Erstellen" oder "Datei importieren".



## Wer erstellt die Formulare für das Qualitätsmanagement?

Formular-Lernressourcen für das Qualitätsmanagement erstellen Autor:innen. Jedes Formular, das eine Autor:in erstellt, lässt sich im Qualitätsmanagement verwenden, sobald es dafür [freigegeben](#forms_of_other_owners) ist.

Mit der Rolle Qualitätsverwalter:in wählen Sie im Qualitätsmanagement vorhandene Formulare aus. Möchten Sie die Fragen selbst formulieren und das Formular dafür erstellen, brauchen Sie zusätzlich die Rolle Autor:in.


### Formulare anderer Personen verwenden {: #forms_of_other_owners}

Im Dialog "Formular auswählen" einer Datenerhebung finden Sie das Formular einer anderen Person unter "Für mich freigegeben" und "Alle", wenn alle drei Bedingungen erfüllt sind: [:octicons-tag-16:{ title="ab Release 21.2.1 (OO-10204)" }](https://track.frentix.com/issue/OO-10204)

* Die Besitzer:innen haben die Option "einbinden" gesetzt.
* Das Formular gehört einer Organisation an, in der Sie Qualitätsverwalter:in sind. Sind Sie nur Administrator:in, gilt die Organisation, in der Sie diese Rolle haben.
* Das Formular hat den [Status](../learningresources/Access_configuration.de.md#access-configuration) "Review", "Freigabe Betreuer:innen" oder "Veröffentlicht".

Im Dialog "Auswählen" eines Datenerhebungsgenerators sehen Qualitätsverwalter:innen ein solches Formular, wenn die Option "einbinden" gesetzt ist und es den Status "Veröffentlicht" hat. Haben sie zusätzlich die Rolle Autor:in, sehen sie es schon ab dem Status "Review".

Die Option "einbinden" setzen die Besitzer:innen des Formulars hier:<br>
`Lernressource > Administration > Einstellungen > Tab "Freigabe" > Optionen unter "Autor:innen können ..."`<br>
Auf demselben Weg geben Sie Ihre eigenen Formulare frei. Andere Autor:innen finden ein Formular, sobald mindestens eine der Optionen gesetzt ist. Was die Optionen "einbinden", "kopieren" und "Inhalt exportieren" erlauben, beschreibt der Abschnitt [Administrative Freigabe](../learningresources/Access_configuration.de.md#administrative-release).


## Was sollte ein Qualitätsmanagements-Formular enthalten?

Lernressourcen vom Typ "Formular" erstellen Sie im Autorenbereich und bauen sie im [Formulareditor](../learningresources/Form_Editor/index.de.md) auf. Jedes Element, das der Formulareditor anbietet, lässt sich in das Formular einfügen.

Häufig wird ein Rubrik-Element mit einer Likertskala verwendet. Mit Feldern für Freitext-Eingaben können persönliche Kommentare ermöglicht werden. Wenn keine Felder zur Angabe des Namens angelegt werden, bleibt die Umfrage anonym.

![Ein Rubrik-Element verbindet eine Frage mit einer fünfstufigen Skala, hier zur Vorbereitung des Unterrichts, rechts der Inspector mit Typ und Anzahl Schritte](assets/quality_management_rubric_v2_de.png){ class="shadow lightbox" title="Formulareditor einer Formular-Lernressource · 2026.12.22" }

Wenn ein Formular für Befragungen im Rahmen des Qualitätsmanagements verwendet wird, ist ein einheitliches Formular für alle Teilnehmer:innen und Kurse erforderlich. Die enthaltenen Fragen sollten dem entsprechend allgemein formuliert sein und dem jeweiligen Verwendungszweck angepasst sein, z.B.

* Startbefragung
* Dozierendenbeurteilung
* Zwischenbefragung
* Abschlussbefragung
* Ad-hoc-Befragungen

Es kommen also relativ wenige Standardfragebogen zum Einsatz, und ein Fragebogen entspricht einer Analyse.


## Änderung von Formularen für das Qualitätsmanagement

Einmal verwendete Formular-Lernressourcen können nur noch minimal bearbeitet werden. Abänderungen würden das Ergebnis verfälschen, weil dadurch die neu Befragten andere Fragen beantworten würden als vor der Änderung Befragte.

Soll mit neuen Formular-Lernressourcen gearbeitet werden, kann die bisherige Lernressource im Autorenbereich kopiert und die Kopie abgeändert werden. Anschliessend sollte die Formular-Lernressource für die weiteren Datenerhebungen zu einem günstigen Stichtag ausgetauscht werden.


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Kursbaustein "Formular" >](../learningresources/Course_Element_Form.de.md)<br>
[Kursbaustein "Umfrage" >](../learningresources/Course_Element_Survey.de.md)<br>
[Autorenbereich - Übersicht >](../area_modules/Authoring/index.de.md)<br>
[Qualitätsmanagement: Datenerhebung >](../area_modules/Quality_Management_Data_Collections.de.md)<br>
[Qualitätsmanagement: Datenerhebungsgeneratoren >](../area_modules/Quality_Management_Data_Collection_Generators.de.md)<br>
[Zugangskonfiguration / Freigabe >](../learningresources/Access_configuration.de.md)<br>
[Der Formulareditor >](../learningresources/Form_Editor/index.de.md)

**Weiterführend**<br>
[Qualitätsmanagement: Übersicht >](../area_modules/Quality_Management/index.de.md)

[Zum Seitenanfang ^](#Quality_Management_Surveys)
