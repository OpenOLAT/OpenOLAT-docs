# Fragenpool: Administration {: #question_bank_administration}

## Konfiguration durch Poolverwalter:innen {: #pool_manager}

Poolverwalter:in ist eine [Rolle](../basic_concepts/Roles/index.de.md#org), die Administrator:innen oder Rollenverwalter:innen OpenOlat-Benutzer:innen zuweisen.

Poolverwalter:innen richten den Fragenpool ein, etwa seine Pools, Fachbereiche und Stufen. Die Fragen selbst bearbeiten sie nicht. Mit den Rechten "alle Fragen sehen und die Metadaten bearbeiten" und "den Status einer Frage beliebig ändern" ändern sie zusätzlich die [Metadaten](Item_Detailed_View.de.md) und den Status aller Fragen.

Die Administration des Fragenpools, der Bereich "Administration" im Menü links des Fragenpools, umfasst fünf Bereiche zur Organisation des Fragenpools. Administrator:innen sehen alle fünf. Poolverwalter:innen sehen die Bereiche, für die ihnen die System-Administration das Recht erteilt hat, im Abschnitt "Rechte Poolverwalter:in" unter: `Administration > e-Assessment > Fragenpool`. Mehr dazu unter [e-Assessment Administration: Fragenpool](../../manual_admin/administration/eAssessment_Question_bank.de.md).

  * Beurteilungsprozess
  * Fachbereich
  * Pool-Verwaltung
  * Fragetyp
  * Stufe

---

### Beurteilungsprozess [:octicons-tag-16:{ title="ab Release 12.3 (OO-3111)" }](https://track.frentix.com/issue/OO-3111){:target="_blank"} {: #assessment_process}

![Seite Beurteilungsprozess mit Beurteilungsmethode, Anzahl Beurteilungen, Sternen der Untergrenze und Sichtbarkeit von finalen Fragen: hier legen Sie fest, wann eine Frage final ist](assets/question_bank_administration_assessment_process_v2_de.png){ class="shadow lightbox" title="Seite Beurteilungsprozess im Bereich Administration · 2026.12.01" }

Geben Autor:innen ihre Fragen in den [Beurteilungsprozess](Question_Bank_Review_Process.de.md), legen Sie hier fest, wann eine Frage als geprüft gilt und den Status "Final" erhält. Jede Person, die eine Frage beurteilt, gibt ihr eine Bewertung von einem bis fünf Sternen. Die Einstellungen wirken, sobald Systemadministrator:innen den Beurteilungsprozess in der System-Administration eingeschaltet haben: `Administration > e-Assessment > Fragenpool`.

* **"Beurteilungsmethode"**: Zur Wahl steht "Untergrenze". Eine Frage erhält den Status "Final", sobald die festgelegte Anzahl Bewertungen vorliegt und keine Bewertung unter der Untergrenze liegt. Liegt eine Bewertung unter der Untergrenze, setzt OpenOlat die Frage sofort auf "Revision", auch wenn noch nicht alle Bewertungen vorliegen.
* **"Anzahl Beurteilungen pro Frage"**: Wie viele Bewertungen eine Frage braucht, bevor sie den Status "Final" erhalten kann.
* **"Untergrenze für positive Beurteilung"**: Wie viele Sterne von fünf jede Bewertung mindestens erreichen muss.
* **"Sichtbarkeit von finalen Fragen"**: Wer den Bereich "Final" sieht. Mit "Verwalter:in" sind es die Personen mit der Kompetenz "Verwalten" im Fachbereich der Frage, mit "Verwalter:in, Dozent:in" zusätzlich die Personen mit der Kompetenz "Unterrichten".

[Zum Seitenanfang ^](#question_bank_administration)

---

### Fachbereich {: #subject}

![Seite Fachbereich mit dem Button Neue Taxonomieebene erstellen und der Tabelle mit Ebene, Kennzeichen, Externe ID und Unterebenen, so sehen Sie, wie Fachbereiche verschachtelt sind](assets/question_bank_administration_subject_v2_de.png){ class="shadow lightbox" title="Seite Fachbereich im Bereich Administration · 2026.11.02" }

Mit Fachbereichen verschlagworten Sie Fragen (Items) nach ihrem Fach. OpenOlat zeigt die Fachbereiche in einer hierarchischen Struktur. Diese bildet zum Beispiel in Ausbildungsorganisationen mögliche Studiengänge ab, in der Privatwirtschaft eventuell Organisationseinheiten.

Hinter den Fachbereichen steht eine [Taxonomie](../../manual_admin/administration/Modules_Taxonomy.de.md): Jeder Fachbereich ist eine Ebene dieser Taxonomie. Neue Fachbereiche fügen Sie mit der Schaltfläche "Neue Taxonomieebene erstellen" oder mit "Taxonomieebenen importieren" hinzu. Bestehende Fachbereiche bearbeiten Sie ebenfalls hier.

Eine Frage kommt nur mit einem Fachbereich in den Beurteilungsprozess. Autor:innen wählen ihn beim Erstellen der Frage, in ihren Metadaten oder im Dialog, mit dem sie den Beurteilungsprozess starten. Beurteilen dürfen die Frage alle Personen, die im selben Fachbereich die Kompetenz "Unterrichten" oder "Verwalten" haben. Diese Kompetenzen ordnen Sie den Personen hier zu: Wählen Sie einen Fachbereich und öffnen Sie den Tab "Kompetenzen". Über den Fachbereich findet OpenOlat so zu jeder Frage die Personen, die sie beurteilen.

[Zum Seitenanfang ^](#question_bank_administration)

---

### Pool-Verwaltung {: #pool}

![Button Pool erstellen und Tabelle der Pools mit Öffentlich, Name, Bearbeiten, Besitzer:innen und Löschen: hier legen Sie Pools an, bearbeiten und beschränken sie](assets/question_bank_administration_pool_admin_v2_de.png){ class="shadow lightbox" title="Seite Pool-Verwaltung im Bereich Administration · 2026.12.01" }

Ein Pool ist eine Sammlung von Fragen im Fragenpool, über die Autor:innen Testfragen untereinander austauschen.

Neue Pools fügen Sie mit der Schaltfläche "Pool erstellen" hinzu. Bestehende Pools bearbeiten oder löschen Sie in der Tabelle der Pools.

Pools können entweder öffentlich sein (und stehen damit automatisch allen Autor:innen zur Verfügung) oder nicht öffentlich. Bei einem nicht öffentlichen Pool beschränken Sie den Zugriff auf ausgesuchte Personen, zum Beispiel auf die Mitarbeiter:innen einer Abteilung.

![Symbol Pool](assets/share_pool_64_0_434343_none.png){ class="aside-right lightbox" }

Diese Personen fügen Sie dem Pool über den Link "Besitzer:innen" hinzu. Danach sehen sie den Pool im Bereich [Freigaben](Question_Bank/index.de.md#sharing_options) des Fragenpools, so wie alle Autor:innen dort die öffentlichen Pools sehen. Ein Pool erscheint dort mit dem nebenstehenden Icon.

![Symbol Gruppenfreigabe](assets/group.png){ class="aside-right lightbox" }

Pools erstellen nur Administrator:innen und Poolverwalter:innen mit dem Recht für die Pool-Verwaltung. Für einen selbst gewählten Personenkreis geben Autor:innen ihre Fragen stattdessen für eine [Gruppe](../groups/index.de.md) frei. Solche Gruppenfreigaben erscheinen mit dem nebenstehenden Icon.

![Bereich Freigaben mit den Pools und einer Gruppe, ein Pool und die Gruppe sind mit ihren Symbolen markiert, so unterscheiden Sie einen Pool von einer Gruppenfreigabe am Symbol vor dem Namen](assets/question_bank_administration_pool_type_v2_de.png){ class="shadow lightbox" title="Bereich Freigaben im Fragenpool · 2026.12.01" }

[Zum Seitenanfang ^](#question_bank_administration)

**Pool erstellen**

![Dialog Pool erstellen mit Name und Öffentlich, dahinter der Button Pool erstellen und die Spalten Bearbeiten und Besitzer:innen, so sehen Sie, wo Sie einen Pool anlegen und ändern](assets/question_bank_administration_pool_create_v2_de.png){ class="shadow lightbox" title="Dialog Pool erstellen in der Pool-Verwaltung · 2026.11.02" }

Die Schaltfläche und der Dialog "Pool erstellen" sowie die Spalten der Tabelle in der Pool-Verwaltung:

* **"Pool erstellen"**: Die Schaltfläche öffnet den Dialog "Pool erstellen".
* **"Name"**: Geben Sie den Namen des neuen Pools ein.
* **"Öffentlich"**: Legen Sie fest, ob der Pool öffentlich (für alle Autor:innen sichtbar) oder nicht öffentlich sein soll. Bei einem nicht öffentlichen Pool legen Sie unter "Besitzer:innen" fest, welche Benutzer:innen Zugriff auf den Pool erhalten.
* **"Bearbeiten"**: Für bestehende Pools ändern Sie hier den Namen und die Sichtbarkeit.
* **"Besitzer:innen"**: Fügen Sie Besitzer:innen hinzu oder entfernen Sie diese.

[Zum Seitenanfang ^](#question_bank_administration)

---

### Fragetyp {: #type}

Der Fragetyp gibt an, wie eine Frage aufgebaut ist und wie Teilnehmende sie beantworten, zum Beispiel Single Choice, Lückentext oder Hotspot. Welche Fragetypen OpenOlat bietet, beschreibt die Seite [Fragetypen](Question_Bank_Question_Types/index.de.md).

Beim Erstellen einer Frage wählen Sie ihren Fragetyp. Beim Bearbeiten und beim Import bestimmt OpenOlat ihn selbst aus dem Aufbau der Frage. Ändern lässt er sich nicht. Die [Detailansicht](Item_Detailed_View.de.md#metadata_item_analysis) einer Frage zeigt ihn im Metadatum "Typ" im Bereich "Itemanalyse". In den Fragenlisten finden Sie die Fragen eines Typs mit dem Filter "Typ".

**Fragetyp beim Import**

Beim Import einer ZIP-Datei oder eines Tests aus dem Autorenbereich erkennt OpenOlat den Fragetyp jeder Frage aus ihrem Inhalt. Sie müssen nichts angeben.

Beim [Excelimport](Question_Bank_Import_Questions.de.md#excelimport) legt die Zeile "Type" den Fragetyp fest. Ohne diese Zeile und einen der zehn Werte aus der Vorlage übernimmt OpenOlat die Frage nicht als eigene Frage. Prüfen Sie deshalb vor dem Import, dass jede Frage mit der Zeile "Type" beginnt. Der Schritt "Übersicht" des Imports zeigt, welche Fragen OpenOlat mit welchem Fragetyp erkannt hat.

[Zum Seitenanfang ^](#question_bank_administration)

---

### Stufe {: #level}

![Seite Stufe mit dem Button Stufe erstellen und der Tabelle der Stufen mit den Spalten Stufe, Übersetzung und Löschen, so sehen Sie, wo Sie Stufen anlegen und übersetzen](assets/question_bank_administration_level_v2_de.png){ class="shadow lightbox" title="Seite Stufe im Bereich Administration · 2026.12.01" }

Mit Stufen ordnen Sie Fragen zusätzlich ein, vergleichbar mit einer Schwierigkeitsstufe. Hier erstellen Sie die Stufen, die den Ausbildungsleveln in Ihrem Kontext entsprechen.

Die Stufe einer Frage weisen Sie in der [Detailansicht](Item_Detailed_View.de.md#metadata_general) im Metadatum "Stufe" unter "Allgemein" zu. So ordnen Sie zum Beispiel die Schwierigkeit einer Frage einer Stufe zu.

Beispiele für Stufen im schulischen Kontext sind:

* Unterstufe
* Oberstufe
* Gymnasium
* Bachelor
* Master 

In einem Unternehmenskontext könnten Stufen so aussehen:

* ohne Berufsausbildung
* mit Berufsausbildung
* Führungsfunktion
* Administration
* Kader
* Management

Neue Stufen erstellen Sie mit dem Button "Stufe erstellen" rechts oben.

Übersetzen Sie jede Stufe in jede Sprache, die in Ihrer OpenOlat-Instanz eingeschaltet ist. Klicken Sie dazu in der Spalte "Übersetzung" auf die Zeile der Stufe. Der Dialog "Übersetzung" zeigt ein Feld für jede eingeschaltete Sprache. Tragen Sie den Namen der Stufe in jeder Sprache ein und klicken Sie auf "OK".

[Zum Seitenanfang ^](#question_bank_administration)

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../basic_concepts/Roles/index.de.md)<br>
[Fragenpool: Detailansicht einer Frage und Metadaten >](Item_Detailed_View.de.md)<br>
[e-Assessment Administration: Fragenpool >](../../manual_admin/administration/eAssessment_Question_bank.de.md)<br>
[Fragenpool: Beurteilungsprozess >](Question_Bank_Review_Process.de.md)<br>
[Modul Taxonomie >](../../manual_admin/administration/Modules_Taxonomy.de.md)<br>
[Fragenpool: Übersicht >](Question_Bank/index.de.md)<br>
[Gruppen >](../groups/index.de.md)<br>
[Fragetypen >](Question_Bank_Question_Types/index.de.md)<br>
[Fragenpool: Fragen importieren >](Question_Bank_Import_Questions.de.md)

**Weiterführend**<br>
[Fragenpool: Freigabemöglichkeiten >](Question_Pool_Sharing_Options.de.md)<br>
[Fragenpool: Fragen erstellen >](Question_Bank_Create_Questions.de.md)

[Zum Seitenanfang ^](#question_bank_administration)
