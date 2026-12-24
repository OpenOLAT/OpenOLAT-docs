# Modul Organisationen {: #organisations}

## Steckbrief

Name | Organisationen
---------|----------
Verfügbar seit | Release 13.0 (OO-3297)
Voreinstellung | eingeschaltet
Steuert | Organisationen und die Rollen, die auf eine Organisation begrenzt sind: [Organisationsrollen](../../manual_user/basic_concepts/Roles/index.de.md#org)

## Wozu dient das Modul "Organisationen"? {: #purpose}

Mit dem Modul "Organisationen" bilden Sie die Unternehmensstruktur in Organisationen ab. Rollen, Rechte und die Sichtbarkeit von Kursen und Inhalten können danach davon abhängen, zu welcher Organisation ein Konto gehört.

Systemadministrator:innen finden das Modul in der System-Administration und schalten es dort mit "Organisationen einschalten" ein oder aus:<br>
`Administration > Module > Organisationen`

Ist das Modul eingeschaltet, stehen über der Ansicht drei Schaltflächen nebeneinander, die Segmente "Konfiguration", "Organisationsstruktur" und "Organisationstypen". Als viertes kommt "E-Mail-Domänen-Zuordnungen" dazu, wenn Sie die E-Mail-Domänen-Zuordnung einschalten. Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter. Öffnen Sie eine einzelne Organisation, sind auch deren Angaben und Zuordnungen auf Segmente verteilt, zum Beispiel "Metadaten" und "Kontenverwaltung".

!!! info "frentix-Kund:innen"
    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Aktivierung.

## Konfiguration {: #tab_configuration}

Im Segment "Konfiguration" schalten Sie in der System-Administration das Modul und die Zusatzfunktionen ein, die Ihre Organisation braucht:<br>
`Administration > Module > Organisationen > Segment "Konfiguration"`

Das Segment enthält

* die Aktivierung des Moduls Organisationen
* die Aktivierung der E-Mail-Domänen-Zuordnung (nur sichtbar bei aktiviertem Modul Organisationen)
* die Aktivierung des Ordners für rechtliche Dokumente (nur sichtbar bei aktiviertem Modul Organisationen)
* die Aktivierung der [Debitorennummer](#customer_number) (nur sichtbar bei aktiviertem Modul Organisationen)
* den Abschnitt "Status", der die Standardorganisation nennt und warnt, wenn globale Rollen (Systemadministrator:in, Gruppenverwalter:in, Poolverwalter:in) ausserhalb der Standardorganisation vergeben sind oder mehrere Organisationen die Bezeichnung "default-org" tragen. Die Rollen verschieben Sie dort mit dem Button "Rollen in die Standardorganisation verschieben".

Die E-Mail-Domänen-Zuordnung bestimmt, in welche Organisation ein Konto kommt, das eine Person selbst anlegt. Ist sie eingeschaltet, nimmt die Selbstregistrierung nur E-Mail-Adressen an, deren Domäne bei einer Organisation als aktive [E-Mail-Domänen-Zuordnung](#tab_mail_domain_assignment) hinterlegt ist. OpenOlat ordnet das neue Konto dieser Organisation zu. Passen mehrere Organisationen, wählt die Person bei der Registrierung eine davon aus. Genauso prüft OpenOlat die Domäne, wenn eine Person ihr Konto beim ersten Login über einen Identitätsanbieter wie Microsoft 365 im Registrierungsdialog anlegt. Ändert eine Person ihre E-Mail-Adresse, kann ihr Konto in eine andere Organisation wechseln. Legen Sie Konten selbst an, importieren oder weisen Sie sie zu, warnt OpenOlat nur, siehe [Wo die Zuordnung wirkt](#mail_domain_effect).

### Debitorennummer [:octicons-tag-16:{ title="ab Release 21.1 (OO-9736)" }](https://track.frentix.com/issue/OO-9736){:target="_blank"} {: #customer_number}

Stellt Ihre Organisation Kurse in Rechnung, verbindet die Debitorennummer jede Buchung mit der Person oder Organisation, die Ihre Buchhaltung dafür führt. Die Debitorennummer ist die Nummer, unter der die Buchhaltung eine Person oder eine Organisation führt. Steht sie im Export der Buchungsaufträge, ordnet die Buchhaltung jede Buchung ohne Nachschlagen dem richtigen Konto zu.

Sie schalten die Debitorennummer in der System-Administration im Abschnitt "Debitorennummer" mit dem Schalter "Debitorennummer aktivieren" ein:<br>
`Administration > Module > Organisationen > Segment "Konfiguration"`

Der Abschnitt erscheint erst, wenn das Modul Organisationen eingeschaltet ist. Standardmässig ist der Schalter aus.

![Abschnitt Debitorennummer hervorgehoben, Schalter Debitorennummer aktivieren eingeschaltet, zwischen Rechtliche Dokumente und Status](assets/organisations_tab_config_v3_de.png){ class="shadow lightbox" title="Segment Konfiguration im Modul Organisationen · 2026.10.02" }

Ist der Schalter ein, steht das Feld "Debitorennummer" an drei Orten zur Verfügung:

* im Tab "Profil" eines Kontos in der Benutzerverwaltung, siehe [Kontoeinstellungen verwalten](../usermanagement/Configure_User.de.md#profile)
* im Segment [Metadaten](#edit_metadata) einer Organisation
* bei einer [Rechnungsadresse](#edit_billing_adresses) einer Organisation

Das Feld ist freiwillig und nimmt beliebigen Text an. Die Nummern der Organisationen blenden Sie im Segment [Organisationsstruktur](#tab_structure) mit "Spalten auswählen" als Spalte "Debitorennummer" ein. Im Course Planner zeigt OpenOlat die Nummer einer Person in der [Mitgliederliste einer Durchführung](../../manual_user/area_modules/Course_Planner_Implementations/Members.de.md#tab_members) und die Nummer einer Rechnungsadresse in der Rechnungsadresse eines Buchungsauftrags. Der [Report Buchungsaufträge](../../manual_user/area_modules/Reports_BookingOrders.de.md) enthält drei zusätzliche Spalten: die Debitorennummer der Person, die der Rechnungsadresse und die der Organisation, zu der die Rechnungsadresse gehört. Wie die drei Nummern in Tabellen, Rechnungsadresse und Export beschriftet sind, beschreibt [Durchführungen: Drei Debitorennummern](../../manual_user/area_modules/Course_Planner_Implementations/Members.de.md#customer_numbers).

Schalten Sie die Debitorennummer wieder aus, verschwindet das Feld aus allen Formularen, Anzeigen und Exporten. Die erfassten Nummern bleiben gespeichert und erscheinen wieder, sobald Sie die Debitorennummer erneut einschalten.


[Zum Seitenanfang ^](#organisations)

---

## Organisationsstruktur {: #tab_structure}

Im Segment "Organisationsstruktur" sehen Sie alle Organisationen mit ihren Unterorganisationen als Baumstruktur. Hier legen Sie Organisationen an, verschieben sie und öffnen eine Organisation, um ihre Angaben und Zuordnungen zu bearbeiten.

### Neue Organisationen erstellen und bearbeiten [:octicons-tag-16:{ title="ab Release 13.0 (OO-3298)" }](https://track.frentix.com/issue/OO-3298){:target="_blank"} {: #create_and_edit}

!!! info "frentix-Kund:innen"
    Eine Organisation lässt sich nicht direkt in eine Organisation verschieben, die in der Baumstruktur über ihr liegt. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Änderung.

Eine neue Organisation legen Sie mit dem Button "Neue Organisation erstellen" rechts oben an, eine Unterorganisation mit Klick auf die 3 Punkte der übergeordneten Organisation und "Unterorganisation erstellen". Beide Dialoge enthalten dieselben Felder wie das Segment [Metadaten](#edit_metadata).

![Baumstruktur der Organisationen, im Menü der 3 Punkte die Einträge Organisation verschieben und Unterorganisation erstellen](assets/organisations_tab_structure_v3_de.png){ class="shadow lightbox" title="Segment Organisationsstruktur im Modul Organisationen · 2026.11.18" }

Ist die [Debitorennummer](#customer_number) eingeschaltet, blenden Sie in der Liste der Organisationen über "Spalten auswählen" die Spalte "Debitorennummer" ein. Standardmässig ist sie ausgeblendet.

Eine bestehende Organisation verschieben Sie mit Klick auf die 3 Punkte und "Organisation verschieben". Notieren Sie vorher die Rechte, die Sie in ihr für [Linienvorgesetzte](#edit_linemanager) und [Ausbildungsverantwortliche](#edit_education_manager) gesetzt haben: OpenOlat setzt sie beim Verschieben zurück, danach setzen Sie sie neu. Im Fenster wählen Sie die Organisation, unter der sie künftig liegen soll, und bestätigen mit "Organisation verschieben". Ihre Unterorganisationen ziehen mit.

* **Zielorganisationen**: Das Fenster bietet die Organisationen an, unter denen der [Organisationstyp](#tab_types) der verschobenen Organisation erlaubt ist.
* **Vererbte Rollen**: Rollen, die die Organisation von ihrer bisherigen übergeordneten Organisation geerbt hat, entfallen; die vererbten Rollen der neuen übergeordneten Organisation kommen hinzu.
* **Gesperrtes Verschieben**: Fehlt "Organisation verschieben" unter den 3 Punkten, ist das Verschieben gesperrt: bei der [Standardorganisation](#edit_metadata) immer, bei anderen Organisationen durch ein externes System, das die Organisation verwaltet.

!!! info "Nach oben verschieben Sie in zwei Schritten"

    Soll eine Organisation unter eine Organisation, die in der Baumstruktur über ihr liegt, verschieben Sie sie zuerst in einen anderen Zweig der Baumstruktur, ausserhalb der Zielorganisation, und von dort in die Zielorganisation. Beim direkten Verschieben meldet OpenOlat "Eine Organisation kann nicht in eine ihr über- oder untergeordnete Organisation verschoben werden."

Wählen Sie in der Baumstruktur eine Organisation aus oder klicken Sie bei ihr unter den 3 Punkten auf "Bearbeiten", um ihre Metadaten und weiteren Zuordnungen anzupassen oder zu ergänzen.

Das Segment "Rechtliche Dokumente" finden Sie in der System-Administration unter:<br>
`Administration > Module > Organisationen > Segment "Organisationsstruktur" > "Name der Organisation" > Segment "Rechtliche Dokumente"`<br>
Ist der Ordner unter `Administration > Module > Organisationen > Segment "Konfiguration"` aktiviert, zeigt OpenOlat dieses Segment bei jeder Organisation. Die administrativen Rollen einer Organisation, ausser Autor:innen, öffnen den Ordner zusätzlich im [File Hub](../../manual_user/personal_menu/File_Hub.de.md) unter "Rechtliche Dokumente". Administrator:innen der Organisation können dort Dokumente zu organisationsspezifischen Belangen ablegen. Die übrigen administrativen Rollen haben nur Lesezugriff. [:octicons-tag-16:{ title="ab Release 20.0 (OO-8233)" }](https://track.frentix.com/issue/OO-8233){:target="_blank"}

![Leerer Ordner Rechtliche Dokumente einer Unterorganisation mit dem Button Dateien hochladen](assets/organisations_tab_structure_legal_documents_v2_de.png){ class="shadow lightbox" title="Segment Rechtliche Dokumente einer Organisation · 2026.11.18" }



### Metadaten {: #edit_metadata}

Sie finden das Segment in der System-Administration unter:<br>
`Administration > Module > Organisationen > Segment "Organisationsstruktur" > "Name der Organisation" > Segment "Metadaten"`

Im Segment "Metadaten" pflegen Sie die Angaben, an denen eine Organisation in OpenOlat erkannt wird. Neben der Bezeichnung und dem Namen tragen Sie einen Standort und eine Beschreibung ein. Ist die [Debitorennummer](#customer_number) eingeschaltet, steht zwischen Standort und Beschreibung zusätzlich das Feld "Debitorennummer". OpenOlat zeigt zwei Kennungen nur an: die ID, eine Nummer, die OpenOlat selbst vergibt, und die Externe ID. Ausserdem ordnen Sie hier den Organisationstyp zu, wie er im Segment [Organisationstypen](#tab_types) definiert ist. Welche Typen zur Wahl stehen, hängt vom Typ der übergeordneten Organisation ab. Jede Organisation hat höchstens eine übergeordnete Organisation.

Den Namen sehen Personen in der Baumstruktur und in jeder Liste, in der eine Organisation zur Wahl steht. Die Bezeichnung ist das Kürzel, an dem andere Systeme die Organisation finden, etwa der [Import im Course Planner](../../manual_user/area_modules/Course_Planner_Import_Export/index.de.md) oder die [REST-API](REST_API.de.md); in der Liste des Segments "Organisationsstruktur" steht sie in der Spalte "Org. ID". Vergeben Sie jede Bezeichnung nur einmal, damit der Import im Course Planner die Organisation findet.

Stammt Ihre Organisationsstruktur aus einem anderen System, enthält die Externe ID die Kennung der Organisation in diesem System. Das andere System setzt sie über die REST-API und findet die Organisation daran wieder, auch wenn sich Name oder Bezeichnung ändern. Gleicht Ihr OpenOlat die Organisationen mit [LDAP](Login_LDAP.de.md)-Gruppen ab, trägt der Abgleich bei einer Organisation ohne Externe ID den Namen der Gruppe ein.

Bei Organisationen, die Systemadministrator:innen selbst erstellt haben, lassen sich Bezeichnung und Name jederzeit ändern. Verwaltet ein externes System die Organisation, sind die beiden Felder gesperrt und damit ausgegraut. Ein solches System kann über die [REST-API](REST_API.de.md) auch die Debitorennummer einer Organisation setzen und das Feld dabei sperren.

Die Standardorganisation legt OpenOlat beim ersten Start mit dem Namen "OpenOLAT" und der Bezeichnung "default-org" an. An dieser Bezeichnung erkennt OpenOlat sie, deshalb ist das Feld "Bezeichnung" bei ihr immer gesperrt. Den Namen können Systemadministrator:innen jederzeit im Segment "Metadaten" ändern, etwa in den Namen der eigenen Organisation. Kurse, Lernressourcen und Rollen behalten dabei ihre Zuordnung. Die Standardorganisation bleibt dauerhaft an ihrem Platz in der Baumstruktur. Das Bild zeigt sie mit dem Namen und der Bezeichnung vom ersten Start.

![Markiertes Feld Bezeichnung mit dem ausgegrauten Wert default-org, darunter die Felder Name, Organisationstyp, Standort, Debitorennummer und Beschreibung](assets/organisations_edit_tab_metadata_v3_de.png){ class="shadow lightbox" title="Segment Metadaten der Standardorganisation · 2026.12.24" }

!!! note "Hinweis"

    Gleicht Ihr OpenOlat die Organisationen mit LDAP-Gruppen ab, ordnet es jeder LDAP-Gruppe die Organisation zu, deren Bezeichnung, Name oder Externe ID dem Namen der Gruppe entspricht. Gross- und Kleinschreibung spielen dabei keine Rolle. Wählen Sie für die Standardorganisation deshalb keinen Namen, den auch eine LDAP-Gruppe trägt. Sonst verwaltet LDAP die Mitglieder der Standardorganisation.



### Kontenverwaltung [:octicons-tag-16:{ title="ab Release 13.0 (OO-3299)" }](https://track.frentix.com/issue/OO-3299){:target="_blank"} {: #edit_account_managment}

Sie finden das Segment in der System-Administration unter:<br>
`Administration > Module > Organisationen > Segment "Organisationsstruktur" > "Name der Organisation" > Segment "Kontenverwaltung"`

![Geöffnetes Menü Konto hinzufügen mit den Rollen von Systemadministrator:in bis Benutzer:in, daneben die Konten der Organisation mit ihrer Rolle](assets/organisations_edit_tab_account_management_v2_de.png){ class="shadow lightbox" title="Segment Kontenverwaltung einer Organisation · 2026.11.18" }

Im Segment "Kontenverwaltung" legen Sie fest, wer in dieser Organisation welche Rolle hat. Die Liste zeigt die Konten der Organisation mit ihrer Rolle. Hat eine Person mehrere Rollen, steht sie je Rolle in einer eigenen Zeile. Die Rollen eines einzelnen Kontos vergeben Sie auch in der Benutzerverwaltung, siehe [Rollen zuweisen](../usermanagement/Assign_roles.de.md).

Mit "Konto hinzufügen" wählen Sie zuerst die Rolle aus. Im Dialog "Konto hinzufügen als" suchen Sie danach die Konten und fügen eines oder mehrere hinzu. Um eine Rolle wieder zu entziehen, markieren Sie die Zeilen und klicken auf "Entfernen". Ist eine Person in keiner anderen Organisation Benutzer:in, behält sie hier die Rolle Benutzer:in, damit sie einer Organisation zugeordnet bleibt. Verwaltet ein externes System die Mitglieder der Organisation, pflegen Sie die Rollen dort; beide Buttons sind dann ausgeblendet.

Das Symbol in der Spalte "Vererbung" nennt als Tooltip, wo eine Rolle gilt: "Rolle nur auf dieser Organisation", "Rolle wird auf untere Organisationen vererbt" oder "Rolle von einer übergeordneten Organisation geerbt". Beim Hinzufügen legt OpenOlat das selbst fest. Die Rolle Benutzer:in gilt nur in dieser Organisation, alle übrigen Rollen im Menü "Konto hinzufügen" gelten auch in den Unterorganisationen.



### Lernressourcen {: #edit_learning_resources}

Sie finden das Segment in der System-Administration unter:<br>
`Administration > Module > Organisationen > Segment "Organisationsstruktur" > "Name der Organisation" > Segment "Lernressourcen"`

![Liste der Kurse, die der Organisation direkt zugeordnet sind, darüber der Button "Kurse hinzufügen"](assets/organisations_edit_tab_learning_resources_v2_de.png){ class="shadow lightbox" title="Segment Lernressourcen einer Organisation · 2026.11.18" }

Im Segment "Lernressourcen" sehen Sie, welche Lernressourcen der Organisation direkt zugeordnet sind, und passen diese Zuordnung an. Die Lernressourcen einer Unterorganisation finden Sie in deren eigenem Segment "Lernressourcen".

Mit "Kurse hinzufügen" öffnen Sie einen Dialog, in dem Sie die Kurse über Segmente finden:

* **"Meine Einträge"** (vorausgewählt): die Kurse, deren Besitzer:in Sie sind
* **"Alle Einträge"**: zusätzlich die Kurse der Organisationen, in denen Sie Administrator:in sind
* **"Suchen"** und **"Admin. Suchen"**: je ein Suchformular für weitere Kurse. "Admin. Suchen" sehen Administrator:innen sowie Gruppenverwalter:innen mit den nötigen Rechten.

Markieren Sie die Kurse und ordnen Sie sie mit "Kurse hinzufügen" der Organisation zu. Um Lernressourcen wieder zu entfernen, markieren Sie die Zeilen in der Liste und klicken auf "Entfernen". OpenOlat fragt im Dialog "Lernressourcen entfernen" nach, bevor es die Zuordnung aufhebt.

"Kurse hinzufügen" findet nur Kurse. Tests, Videos und andere Lernressourcen ordnen Sie einer Organisation in der Administrativen Freigabe der Lernressource zu, beschrieben unter [Kurseinstellungen - Tab Freigabe](../../manual_user/learningresources/Course_Settings_Share/index.de.md#section_share). Für mehrere Lernressourcen gleichzeitig gibt es die [Sammelaktion im Autorenbereich](../../manual_user/area_modules/Authoring_BulkActions.de.md#bulk_administrative_access).

!!! warning "Achtung"

    Wollen Sie einen Kurs in eine andere Organisation verschieben, klicken Sie zuerst in der neuen Organisation auf "Kurse hinzufügen". Erst danach entfernen Sie den Kurs in der bisherigen Organisation mit "Entfernen". In der umgekehrten Reihenfolge kann der Kurs ohne Organisation dastehen, denn OpenOlat prüft beim Entfernen nicht, ob er noch einer anderen zugeordnet ist.

Bildungsprodukte ordnen Sie einer Organisation im Course Planner in der jeweiligen [Durchführung](../../manual_user/area_modules/Course_Planner_Implementations/index.de.md) zu.


### Linienvorgesetzte [:octicons-tag-16:{ title="ab Release 15.3 (OO-4915)" }](https://track.frentix.com/issue/OO-4915){:target="_blank"} {: #edit_linemanager}

Sie finden das Segment in der System-Administration unter:<br>
`Administration > Module > Organisationen > Segment "Organisationsstruktur" > "Name der Organisation" > Segment "Linienvorgesetzte"`

![Liste der Rechte für Linienvorgesetzte von Kurse und CPL-Produkte anzeigen bis "Passwort zurücksetzen" Aktion anzeigen, alle noch aus, eingerückte Rechte gesperrt](assets/organisations_edit_tab_line_management_v3_de.png){ class="shadow lightbox" title="Segment Linienvorgesetzte einer Organisation · 2026.12.24" }

Linienvorgesetzte sehen im Coaching den Lernfortschritt ihrer Mitarbeitenden. Welche Angaben und Aktionen ihnen dabei offenstehen, legen Sie in diesem Segment mit den Rechten fest. Die Rechte gelten für eine Organisation auf oberster Ebene der Baumstruktur und für alle ihre Unterorganisationen. Das Segment zeigt OpenOlat deshalb nur bei Organisationen auf oberster Ebene.

### Die Rechte im Einzelnen [:octicons-tag-16:{ title="ab Release 21.1 (OO-9490)" }](https://track.frentix.com/issue/OO-9490){:target="_blank"} {: #rights_linemanager}

Standardmässig ist kein Recht gesetzt. Ein eingerücktes Recht setzen Sie erst, wenn das Recht darüber gesetzt ist; nehmen Sie das obere Recht weg, entfernt OpenOlat auch die eingerückten. Ist ein Recht nicht gesetzt, fehlt der zugehörige Tab oder Button im Coaching ganz. Wie die Tabs für Linienvorgesetzte aussehen, zeigt [Coaching - Personen: Detailansicht einer Person](../../manual_user/area_modules/Coaching_People/Person_Detail_View.de.md#person_detail_view_tabs).

* **Kurse und CPL-Produkte anzeigen**: In der Detailansicht einer Person erscheint der Tab "Kurse".
    * **Kursfortschritt und Status anzeigen**: Die Personenliste und der Tab "Kurse" zeigen zusätzlich Fortschritt und Erfolgsstatus.
    * **Termine und Absenzen anzeigen**: Der Tab "Termine & Abwesenheiten" erscheint, wenn auch das Modul "Termine und Absenzen" eingeschaltet ist.
        * **Absenzen-Report**: Unter `Coaching > Reports` stehen die Reports der Kategorie "Absenzen" zur Verfügung.
    * **Leistungsnachweise anzeigen**: Die Tabs "Leistungsnachweise" und "Zertifikate" erscheinen.
        * **Externe Zertifikate hochladen**: Im Tab "Zertifikate" können Linienvorgesetzte externe Zertifikate für die Person hochladen.
* **Badges anzeigen**: Der Tab "Badges" erscheint.
* **Kreditpunkte anzeigen**: Der Tab "Kreditpunkte" erscheint, mit Kreditpunkteguthaben und Transaktionen der Person, nur lesend. Das Recht wirkt nur, wenn zusätzlich das [Modul Kreditpunkte](e-Assessment_Credit_Points.de.md) eingeschaltet ist.
* **Buchungen anzeigen**: Der Tab "Buchungen" erscheint, wenn auch das Modul Katalog eingeschaltet ist.
    * **Ausstehende Kursbuchungen**: Linienvorgesetzte sehen ausstehende Mitgliedschaften der Person und können sie akzeptieren oder ablehnen. Das gilt für Mitgliedschaften aus einer Buchung über ein Angebot mit der Option "Mit Bestätigung", siehe [Coaching - Ausstehende Mitgliedschaften](../../manual_user/area_modules/Coaching_Pending_Memberships.de.md#linemanager_educationmanager_confirm_membership).
    * **Buchungsaufträge-Report**: Unter `Coaching > Reports` stehen die Reports der Kategorie "Buchungsaufträge" zur Verfügung.
    * **Im Namen von jemandem buchen**: Der Button "Buchen im Namen von" erscheint.
* **Gruppen anzeigen**: Der Tab "Gruppen" erscheint.
* **Kurskalender anzeigen**: Der Tab "Kalender" erscheint.
* **Profil anzeigen**: Der Tab "Profil" erscheint, nur lesend.
    * **Profil editieren**: Im Tab "Profil" können Linienvorgesetzte die Angaben der Person bearbeiten.
        * **Konten erstellen**: In der Personenliste erscheint der Button "Konto erstellen".
        * **Administrative Eigenschaften editieren**: Der Tab "Profil" zeigt zusätzlich die Benutzerattribute, die in der Konfiguration der Benutzerattribute mit "Nur Administrator:innen" markiert sind.
    * **Aktivieren von Konten**: In der Personenliste erscheint der Button "Ausstehende Konten aktivieren", sobald ausstehende Konten vorliegen, siehe [Coaching - Personen: Linienvorgesetzte und Ausbildungsverantwortliche](../../manual_user/area_modules/Coaching_People/Line_Managers.de.md#linemanager_educationmanager_activate_accounts).
    * **Konten deaktivieren**: Der Tab "Konto" erscheint, mit dem sich der Status des Kontos ändern lässt.
* **"Kontaktieren" Aktion anzeigen**: Im Menü "Weitere Aktionen" der Detailansicht erscheint "Kontaktieren".
* **"Passwort zurücksetzen" Aktion anzeigen**: Im Menü "Weitere Aktionen" erscheint "Passwort zurücksetzen", ausser bei Personen mit der Rolle Autor:in oder einer höheren Rolle.

Personen mit einer [eigenen Rolle](../../manual_user/basic_concepts/Assign_Roles.de.md#role_assignment_relations) erhalten dieselben Rechte über die Rolle, nicht über die Organisation.


### Ausbildungsverantwortliche [:octicons-tag-16:{ title="ab Release 20.0 (OO-7839)" }](https://track.frentix.com/issue/OO-7839){:target="_blank"} {: #edit_education_manager}

Sie finden das Segment in der System-Administration unter:<br>
`Administration > Module > Organisationen > Segment "Organisationsstruktur" > "Name der Organisation" > Segment "Ausbildungsverantwortliche"`

![Dieselbe Liste der Rechte für Ausbildungsverantwortliche, hier alle ausser Absenzen-Report und Kreditpunkte anzeigen gesetzt](assets/organisations_edit_tab_education_manager_v2_de.png){ class="shadow lightbox" title="Segment Ausbildungsverantwortliche einer Organisation · 2026.10.26" }

Ausbildungsverantwortliche sehen im Coaching dieselbe Übersicht wie Linienvorgesetzte und übernehmen zusätzlich administrative Aufgaben. Welche Angaben und Aktionen ihnen offenstehen, legen Sie in diesem Segment mit den Rechten fest. Wie bei den Linienvorgesetzten gelten die Rechte für eine Organisation auf oberster Ebene und für alle ihre Unterorganisationen, und OpenOlat zeigt das Segment nur bei Organisationen auf oberster Ebene. Es bietet dieselben Rechte mit derselben Wirkung wie das Segment "Linienvorgesetzte", beschrieben unter [Die Rechte im Einzelnen](#rights_linemanager). Sie setzen sie für Ausbildungsverantwortliche getrennt.


### Rechnungsadressen [:octicons-tag-16:{ title="ab Release 20.0 (OO-8212)" }](https://track.frentix.com/issue/OO-8212){:target="_blank"} {: #edit_billing_adresses}

Sie finden das Segment in der System-Administration unter:<br>
`Administration > Module > Organisationen > Segment "Organisationsstruktur" > "Name der Organisation" > Segment "Rechnungsadressen"`

Bucht eine Person ein Angebot mit Rechnung, wählt sie eine Rechnungsadresse ihrer Organisation aus, statt die Adresse selbst einzugeben. Diese Rechnungsadressen hinterlegen Sie hier je Organisation mit "Erstellen". Das Formular öffnet sich im Dialog "Rechnungsadresse bearbeiten", auch beim Anlegen einer neuen Adresse. Zur Auswahl stehen der Person die aktiven Rechnungsadressen der Organisationen, in denen sie Benutzer:in ist.

Das Segment erscheint nur, wenn die Angebotsart "Rechnung" eingeschaltet ist. Sie wählen sie in der System-Administration unter "Verfügbare Angebotsart" aus:<br>
`Administration > Core-Konfiguration > Zugangskontrolle`, siehe [Core-Konfiguration](Core_functions/index.de.md).

Eine Rechnungsadresse besteht aus den Feldern "Identifikator", "Name / Firma", "Zusatz / Abteilung", "Adresszeile 1" bis "Adresszeile 4", "Postfach", "Region", "PLZ", "Ort" und "Land". Pflichtfelder sind "Identifikator", "Name / Firma", "Adresszeile 1", "Ort" und "Land".

Ist die [Debitorennummer](#customer_number) eingeschaltet, hat jede Rechnungsadresse, die Sie hier hinterlegen, zusätzlich das Feld "Debitorennummer", direkt unter "Identifikator". Ist eine Nummer erfasst, steht sie als erste Zeile der Rechnungsadresse, beschriftet mit "Deb.-Nr.:", überall wo OpenOlat die Adresse anzeigt: in der Detailansicht eines Buchungsauftrags im Course Planner, bei der Auswahl der Rechnungsadresse während der Buchung mit Rechnung und in den [eigenen Buchungsaufträgen](../../manual_user/personal_menu/Bookings.de.md) der Teilnehmer:innen.

![Feld Debitorennummer hervorgehoben, direkt unter dem Pflichtfeld Identifikator und über Name / Firma](assets/organisations_edit_tab_billing_addresses_v2_de.png){ class="shadow lightbox" title="Dialog Rechnungsadresse bearbeiten im Segment Rechnungsadressen · 2026.10.02" }


### E-Mail-Domänen-Zuordnungen {: #edit_mail_domain}

Sie finden das Segment in der System-Administration unter:<br>
`Administration > Module > Organisationen > Segment "Organisationsstruktur" > "Name der Organisation" > Segment "E-Mail-Domänen-Zuordnungen"`

![Zwei E-Mail-Domänen-Zuordnungen einer Organisation mit den Spalten Aktiv, Unter-Domänen erlaubt und Konten mit Domäne, darüber der Button E-Mail-Domänen-Zuordnung erstellen](assets/organisations_edit_tab_email_domain_v2_de.png){ class="shadow lightbox" title="Segment E-Mail-Domänen-Zuordnungen einer Organisation · 2026.11.18" }

Legen Personen ihr Konto per Selbstregistrierung selbst an, entscheidet die E-Mail-Domäne, ob die Registrierung möglich ist und zu welcher Organisation das neue Konto gehört. Hier hinterlegen Sie die E-Mail-Domänen dieser Organisation. Wie Sie eine Zuordnung anlegen und welche Regeln gelten, beschreibt der Abschnitt [E-Mail-Domänen-Zuordnungen](#tab_mail_domain_assignment).

[Zum Seitenanfang ^](#organisations)

---

## Organisationstypen {: #tab_types}

![Liste der Organisationstypen mit den Spalten Kennzeichen und Name, darüber der Button Organisationstyp erstellen](assets/organisations_tab_types_v2_de.png){ class="shadow lightbox" title="Segment Organisationstypen im Modul Organisationen · 2026.11.18" }

Mit Organisationstypen unterscheiden Sie die Arten von Organisationen in Ihrer Struktur, etwa Firma, Bereich und Abteilung. Sie legen sie in der System-Administration an unter:<br>
`Administration > Module > Organisationen > Segment "Organisationstypen"`

Ein Typ gibt jeder Organisation, der Sie ihn im Segment [Metadaten](#edit_metadata) zuordnen, eine nähere Bedeutung. Über das Feld "Untergeordnete Typen" können Sie mit den Typen auch eine Hierarchie abbilden, zum Beispiel `Firma --> Bereich --> Abteilung`.

Die Liste ist zu Beginn leer, die Typen legen Sie selbst an. Mit "Organisationstyp erstellen" legen Sie einen Typ an. Pflichtfelder sind "Kennzeichen", ein Kürzel für den Typ, und "Name", dazu kommt eine Beschreibung. Das Feld "CSS-Klasse" ist für externe Systeme gedacht: OpenOlat speichert den Wert mit dem Typ und gibt ihn über die [REST-API](REST_API.de.md) aus.

Im Feld "Untergeordnete Typen" wählen Sie die bestehenden Typen, die unter einer Organisation dieses Typs liegen dürfen. Im Segment "Metadaten" einer Unterorganisation bietet OpenOlat dann nur diese Typen an. Massgebend ist die nächste übergeordnete Organisation, die einen Typ hat. Alle Typen stehen zur Wahl, wenn die Organisation auf oberster Ebene liegt, wenn alle übergeordneten Organisationen ohne Typ sind oder wenn das Feld "Untergeordnete Typen" leer ist. Eine Unterorganisation behält ihren Typ, auch wenn Sie ihn später aus "Untergeordnete Typen" entfernen.

Beim [Verschieben](#create_and_edit) bietet OpenOlat nur Zielorganisationen ohne Typ an und solche, deren Typ den Typ der verschobenen Organisation unter "Untergeordnete Typen" führt. Steht der Typ der verschobenen Organisation nirgends unter "Untergeordnete Typen", ist jede Organisation als Ziel wählbar.


[Zum Seitenanfang ^](#organisations)

---

## E-Mail-Domänen-Zuordnungen [:octicons-tag-16:{ title="ab Release 20.0 (OO-8178)" }](https://track.frentix.com/issue/OO-8178){:target="_blank"} {: #tab_mail_domain_assignment}

![E-Mail-Domänen je Organisation mit den Spalten Aktiv, Unter-Domänen erlaubt und Konten mit Domäne](assets/organisations_tab_mail_domains_v2_de.png){ class="shadow lightbox" title="Segment E-Mail-Domänen-Zuordnungen im Modul Organisationen · 2026.11.18" }

Mit den E-Mail-Domänen-Zuordnungen schränken Sie die [Selbstregistrierung](Login_Self-Registration.de.md) auf bestimmte E-Mail-Domänen ein. OpenOlat nimmt dann nur E-Mail-Adressen an, deren Domäne bei einer Organisation als aktive Zuordnung hinterlegt ist, und ordnet das neue Konto dieser Organisation zu. Passen mehrere Organisationen, wählt die Person bei der Registrierung eine davon aus. Die Einschränkung gilt, sobald der Schalter ein ist. Legen Sie die Zuordnungen deshalb gleich nach dem Einschalten an: Die Selbstregistrierung braucht mindestens eine aktive Zuordnung.

Sie finden das Segment in der System-Administration unter:<br>
`Administration > Module > Organisationen > Segment "E-Mail-Domänen-Zuordnungen"`

!!! info "Sichtbarkeit"

    OpenOlat zeigt dieses Segment nur, wenn im Segment "Konfiguration" der Schalter "E-Mail-Domänen-Zuordnung einschalten" ein ist.

Mit "E-Mail-Domänen-Zuordnung erstellen" legen Sie eine Zuordnung an: Sie wählen die Organisation, tragen die Domäne ein und legen fest, ob die Zuordnung aktiv ist und ob Unter-Domänen erlaubt sind. Mit "*" als Domäne passt jede E-Mail-Adresse, für die keine genauere Zuordnung hinterlegt ist. Unter den 3 Punkten einer Zeile schalten Sie eine Zuordnung mit "Deaktivieren" aus und mit "Aktivieren" wieder ein. Konten, die schon zur Organisation gehören, bleiben dabei in ihr.

Die Liste zeigt die Zuordnungen aller Organisationen. Die Spalte "Unter-Domänen erlaubt" sagt, ob auch E-Mail-Adressen einer Unter-Domäne zur Organisation passen, etwa "hr.example.com" zur Domäne "example.com". Die Spalte "Konten mit Domäne" zählt die Konten der Organisation, deren E-Mail-Adresse zur Domäne passt.

### Wo die Zuordnung wirkt {: #mail_domain_effect}

Ausser bei der Selbstregistrierung zieht OpenOlat die Zuordnungen an den folgenden Stellen heran, sofern der Schalter "E-Mail-Domänen-Zuordnung einschalten" ein ist. Legt eine Person ihr Konto selbst an oder ändert sie ihre eigene E-Mail-Adresse, bestimmen die Zuordnungen die Organisation. Legen Sie Konten für andere an oder weisen Sie sie zu, warnt OpenOlat nur:

* **Erster Login über einen Identitätsanbieter:** Legt eine Person ihr Konto beim ersten Login über einen Identitätsanbieter wie Microsoft 365 oder Google im Registrierungsdialog an, gilt dasselbe wie bei der Selbstregistrierung. Die Identitätsanbieter binden Sie im [Cloud-Login](Login_Cloud_Login.de.md#first_login) an. OpenOlat bietet nur Organisationen an, deren aktive Zuordnung zur E-Mail-Adresse passt, und legt das Konto in der gewählten Organisation an. Passt keine Organisation, zeigt OpenOlat eine Fehlermeldung, und die Person kann eine andere E-Mail-Adresse eingeben. Legt OpenOlat das Konto ohne Registrierungsdialog an (Option "Interaktiven Registrierungsdialog überspringen, wenn möglich" im Cloud-Login), prüft es die Domäne nicht und legt das Konto in der Standardorganisation an.
* **Neue E-Mail-Adresse im eigenen Profil:** Ändert eine Person ihre E-Mail-Adresse auf eine andere Domäne, gleicht OpenOlat die neue Domäne mit den Zuordnungen ab. Gehört das Konto schon zu einer Organisation, zu der die Domäne passt, ändert sich nur die Adresse. Passt die Domäne zu einer anderen Organisation, verschiebt OpenOlat das Konto nach einer Bestätigung im Dialog "Organisation bearbeiten" dorthin; passen mehrere, wählt die Person eine davon aus. Das Konto verlässt dabei seine bisherigen Organisationen, und seine Rollen dort entfallen. Passt keine Organisation, zeigt OpenOlat den Dialog "Keine zugehörige Organisation gefunden", und die Adresse bleibt, wie sie war. Ändern Sie die Adresse eines anderen Kontos in der Benutzerverwaltung, gleicht OpenOlat nichts ab, und das Konto bleibt in seinen Organisationen.
* **Konto anlegen:** Passt beim [Erstellen eines Kontos](../usermanagement/Create_User.de.md#create_account) die E-Mail-Adresse nicht zu den aktiven Zuordnungen der gewählten Organisation, zeigt das Formular die Warnung "In der gewählten Organisation ist diese E-Mail-Domäne nicht zulässig." Das Konto lässt sich trotzdem anlegen.
* **Konten importieren:** Beim [Import](../usermanagement/Create_User.de.md#import_accounts) markiert OpenOlat in der Vorschau jede E-Mail-Adresse mit einem Warnsymbol, die nicht zu den aktiven Zuordnungen der Organisation passt, in die Sie importieren. Der Import legt diese Konten trotzdem an.
* **Konto einer Organisation zuweisen:** Auch mit "Organisation hinzufügen" bei den Rollen eines Kontos und wenn Sie in der Kontoliste mit "Kontoeinstellungen ändern" mehreren Konten gemeinsam nur die Rolle Benutzer:in geben, warnt OpenOlat, sobald eine E-Mail-Adresse nicht zu den aktiven Zuordnungen der gewählten Organisation passt. Ebenso warnt der Dialog "Externes Konto konvertieren", mit dem Sie das Konto einer eingeladenen Person in ein registriertes Konto umwandeln, wenn die Adresse nicht zu den aktiven Zuordnungen der Standardorganisation passt. In die Standardorganisation kommt das umgewandelte Konto. Die Zuweisung bleibt möglich.

Anders als bei der Selbstregistrierung schränkt eine Organisation ohne aktive Zuordnung hier nichts ein: Bei ihr erscheint keine dieser Warnungen.

[Zum Seitenanfang ^](#organisations)

---

## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Rollen und Rechte: Welche Rollen gibt es? >](../../manual_user/basic_concepts/Roles/index.de.md)<br>
[Kontoeinstellungen verwalten >](../usermanagement/Configure_User.de.md)<br>
[Course Planner: Durchführungen >](../../manual_user/area_modules/Course_Planner_Implementations/index.de.md)<br>
[Durchführungen: Mitglieder >](../../manual_user/area_modules/Course_Planner_Implementations/Members.de.md)<br>
[Reports: Buchungsaufträge >](../../manual_user/area_modules/Reports_BookingOrders.de.md)<br>
[Persönliche Werkzeuge: File Hub >](../../manual_user/personal_menu/File_Hub.de.md)<br>
[Course Planner: Import / Export >](../../manual_user/area_modules/Course_Planner_Import_Export/index.de.md)<br>
[REST-API >](REST_API.de.md)<br>
[LDAP >](Login_LDAP.de.md)<br>
[Rollen zuweisen >](../usermanagement/Assign_roles.de.md)<br>
[Kurseinstellungen - Tab Freigabe >](../../manual_user/learningresources/Course_Settings_Share/index.de.md)<br>
[Autorenbereich - Sammelaktionen >](../../manual_user/area_modules/Authoring_BulkActions.de.md)<br>
[Coaching - Personen >](../../manual_user/area_modules/Coaching_People/index.de.md)<br>
[Coaching - Ausstehende Mitgliedschaften >](../../manual_user/area_modules/Coaching_Pending_Memberships.de.md)<br>
[e-Assessment Administration: Kreditpunkte >](e-Assessment_Credit_Points.de.md)<br>
[Rollen und Rechte: Rollen zuweisen >](../../manual_user/basic_concepts/Assign_Roles.de.md)<br>
[Core-Konfiguration: Übersicht >](Core_functions/index.de.md)<br>
[Persönliche Werkzeuge: Buchungsaufträge >](../../manual_user/personal_menu/Bookings.de.md)<br>
[Selbstregistration >](Login_Self-Registration.de.md)<br>
[Cloud-Login >](Login_Cloud_Login.de.md)<br>
[Konto erstellen >](../usermanagement/Create_User.de.md)

**Weiterführend**<br>
[Benutzerverwaltung >](../usermanagement/index.de.md)<br>
[Modul Course Planner >](Modules_Course_Planner.de.md)

[Zum Seitenanfang ^](#organisations)