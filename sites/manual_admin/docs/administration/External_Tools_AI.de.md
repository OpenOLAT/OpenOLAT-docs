# Externe Werkzeuge: KI-Modul {: #ai}

!!! info "frentix-Kund:innen"

    Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Einstellungen in den Segmenten "KI-Anbieter", "KI-Funktionen" und "KI-Verarbeitungs-Pools". frentix unterstützt bei der Wahl von Anbieter und Modell, beim API-Schlüssel und beim Betrieb eines selbst gehosteten Modells.

In OpenOlat werden Sie an verschiedenen Stellen durch KI unterstützt. Damit diese Stellen arbeiten, binden Sie im KI-Modul die KI-Anbieter an, die Sie verwenden. Das KI-Modul unterstützt mehrere KI-Anbieter; welcher Anbieter und welches Modell verwendet wird, legen Sie pro KI-Funktion fest [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9253)" }](https://track.frentix.com/issue/OO-9253){:target="_blank"}.

Das KI-Modul ist Teil der externen Werkzeuge, siehe [Externe Werkzeuge: Übersicht >](External_Tools_-_Administration/index.de.md). Es liegt in der System-Administration, Systemadministrator:innen konfigurieren es dort. Nur die Rolle Systemadministrator:in öffnet die System-Administration, auch Administrator:innen erreichen sie ohne diese Rolle nicht. Wie Rollen vergeben werden, beschreibt [Rollen zuweisen >](../usermanagement/Assign_roles.de.md).

## Konfiguration {: #config}

Die Einstellungen des KI-Moduls finden Sie in der System-Administration unter:<br>
`Administration > Externe Werkzeuge > KI-Modul`

Die Seite trägt den Titel "Künstliche Intelligenz". Über der Ansicht stehen vier Schaltflächen nebeneinander, die Segmente. Das aktive Segment ist hervorgehoben, ein Klick auf ein anderes wechselt die Ansicht darunter:

* **"KI-Anbieter"**: die verwendeten KI-Dienste anbinden und mit einem API-Schlüssel hinterlegen.
* **"KI-Funktionen"**: pro Funktion festlegen, ob KI genutzt wird und mit welchem Anbieter und Modell.
* **"KI-Verarbeitungs-Pools"**: steuern, wie viele KI-Aufrufe gleichzeitig verarbeitet werden.
* **"Nutzungsprotokoll"**: alle KI-Aufrufe der Instanz mit Tokens und Status auswerten.

![Die Segmente KI-Anbieter, KI-Funktionen, KI-Verarbeitungs-Pools und Nutzungsprotokoll markiert, rechts unten der Button KI-Anbieter hinzufügen](assets/admin_external_tools_ai_tab_config_v2_de.png){ class="shadow lightbox" title="Segment KI-Anbieter im KI-Modul · 2026.10.20" }

[Zum Seitenanfang ^](#ai)

---


### KI-Anbieter {: #ai_provider}

In OpenOlat bezieht sich der Begriff "KI-Anbieter" auf den Dienstleister, dessen KI-Modelle für die verschiedenen KI-Funktionen in der Plattform genutzt werden.

Aktivieren und konfigurieren Sie die KI-Anbieter, die Sie verwenden möchten, mit dem Button "KI-Anbieter hinzufügen" rechts unter den Hinweisen im Segment "KI-Anbieter".

Als Betreiberin der Plattform sind Sie verpflichtet, Ihre Benutzer:innen auf die Verwendung eines KI-Dienstes hinzuweisen.

Welche Daten Ihren Server verlassen, hängt vom gewählten KI-Anbieter ab. An ihn gehen die Inhalte, die eine Funktion verarbeitet: bei den Fragen-Generatoren der Lerntext, bei der Essay-Bewertung die Antwort der Person zusammen mit Musterlösung und Bewertungskriterien. Der Bildbeschreibungs-Generator überträgt jedes Bild an den Anbieter, den Sie für diese Funktion wählen: `Administration > Externe Werkzeuge > KI-Modul > Segment "KI-Funktionen"`. Ist eine Seite des Bildes länger als 1024 Pixel, verkleinert OpenOlat das Bild vorher. Betreiben Sie einen [generischen KI-Anbieter](#ai_provider_generic) mit einem Vision-Modell auf Ihrem eigenen Server, verlassen die Bilder Ihre Infrastruktur nicht.

!!! warning "Achtung"

    Das Segment "KI-Anbieter" weist darauf hin, dass sich die KI-Funktionalität in einer Versuchsphase befindet. Bei der Verwendung können Fehler auftreten.

Für jeden konfigurierten KI-Anbieter stehen folgende Aktionen zur Verfügung:

* **Schalter "Aktivieren"**: Der Anbieter kann vorübergehend deaktiviert und wieder aktiviert werden. Die Konfiguration bleibt dabei erhalten.
* **Button "API-Schlüssel prüfen"**: OpenOlat prüft den hinterlegten Schlüssel direkt beim Anbieter. Bei Erfolg zeigt OpenOlat die Anzahl der verfügbaren Modelle an, im Fehlerfall die Fehlermeldung des Anbieters. Beim generischen KI-Anbieter heisst der Button "Verbindung prüfen".
* **Button "Konfiguration löschen"**: Entfernt den Anbieter inklusive API-Schlüssel und aller Konfigurationen.

![Anbieter Anthropic Claude mit dem markierten Schalter Aktivieren und den markierten Buttons API-Schlüssel prüfen und Konfiguration löschen, so finden Sie die Aktionen je Anbieter](assets/admin_external_tools_ai_provider_config_v2_de.png){ class="shadow lightbox" title="Anbieter Anthropic Claude im Segment KI-Anbieter · 2026.10.20" }


#### Anthropic Claude {: #ai_provider_anthropic}

Wenn Sie die KI-Modelle von Anthropic Claude benutzen wollen, hinterlegen Sie hier Ihren API-Schlüssel. Bitte beachten Sie, dass die Verwendung des Anthropic Claude Dienstes Kosten in Ihrem Anthropic Konto verursachen kann.


#### OpenAI {: #ai_provider_openai}

Wenn Sie die KI-Modelle von OpenAI benutzen wollen, hinterlegen Sie hier Ihren API-Schlüssel. Bitte beachten Sie, dass die Verwendung des OpenAI Moduls Kosten in Ihrem OpenAI Konto verursachen kann.


#### Generischer KI-Anbieter {: #ai_provider_generic}

Im Segment "KI-Anbieter" konfigurieren Sie auch einen generischen OpenAI-kompatiblen KI-Anbieter, zum Beispiel vLLM, Ollama, LiteLLM oder NeuralMagic. Dafür stehen folgende Felder zur Verfügung:<br>
**"Anbietername"**: der Name, unter dem der Anbieter in den KI-Funktionen zur Auswahl steht.<br>
**"Basis-URL"**: die Adresse der OpenAI-kompatiblen Schnittstelle, zum Beispiel `https://mein-server:8000/v1/`.<br>
**"API-Schlüssel (optional)"**: nur nötig, wenn der Server eine Authentifizierung verlangt.<br>
**"Verfügbare Modelle"**: komma-getrennte Liste der Modellnamen auf diesem Server. OpenOlat fragt die Modelle zuerst beim Server ab und nimmt diese Liste, wenn der Server keine liefert.<br>
Nach dem Speichern testen Sie mit dem Button "Verbindung prüfen" die Erreichbarkeit des Servers.


#### ONNX-Einbettungsmodell [:octicons-tag-16:{ title="ab Release 21.0 (OO-9428)" }](https://track.frentix.com/issue/OO-9428){:target="_blank"} {: #onnx_embedding_model}

Soll die Taxonomie-Zuordnung (Embeddings) ohne externen KI-Anbieter laufen, setzen Sie ein ONNX Einbettungsmodell ein: OpenOlat lädt es aus einem Modellverzeichnis auf dem eigenen Server, braucht keinen API Schlüssel, und kein Text verlässt den Server.<br>
Sobald im Modellverzeichnis ein Modell liegt, zeigt die System-Administration unter `Administration > Externe Werkzeuge > KI-Modul` im Segment "KI-Anbieter" den Abschnitt "ONNX-Einbettungsmodell" mit den erkannten Modellen. Dort erkennt "Neu einlesen" neu abgelegte Modelle, und "Validieren" prüft, ob jedes Modell korrekt geladen wird. Im Segment "KI-Funktionen" wählen Sie danach bei der Taxonomie-Zuordnung (Embeddings) den Anbieter "Local ONNX" und das Einbettungsmodell, siehe [Modul Taxonomie: Automatische Zuordnung per KI](Modules_Taxonomy.de.md#ai_matching).

!!! info "frentix-Kund:innen"

    Das Modellverzeichnis und die Dateien darin sind Teil der Serverkonfiguration. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Änderung am Modellverzeichnis.

[Zum Seitenanfang ^](#ai)

---


### KI-Funktionen {: #ai_functions}

Sie konfigurieren jede KI-Funktion einzeln. Die verfügbaren Modelle lädt OpenOlat direkt beim gewählten Anbieter.

**Sie bestimmen**:

* ob KI verwendet werden soll (Schalter "Funktion aktivieren"),
* welcher KI-Anbieter (Feld "KI-Anbieter"),
* welches Modell verwendet werden soll (Feld "Sprachmodell"; beim Bildbeschreibungs-Generator "Vision-Modell", bei der Taxonomie-Zuordnung "Einbettungsmodell"),
* und ob die Funktion für Personen ohne eigene Wahl läuft (Schalter "Vorgabe für Personen", nur bei "Bildbeschreibungs-Generator" und "Essay-Bewertung", siehe [Vorgabe für Personen](#ai_user_default)).

**KI lässt sich in die folgenden Funktionen einbinden**:

* Taxonomie-Zuordnung (Embeddings): Zuordnung zur passenden Taxonomieebene per Einbettungsmodell, siehe [Modul Taxonomie: Automatische Zuordnung per KI >](Modules_Taxonomy.de.md#ai_matching) [:octicons-tag-16:{ title="ab Release 21.0 (OO-9428)" }](https://track.frentix.com/issue/OO-9428){:target="_blank"}
* MC Fragen Generator (Erstellung von MC-Fragen), genutzt im [Fragenpool: Fragen erstellen >](../../manual_user/area_modules/Question_Bank_Create_Questions.de.md#create_with_AI) und beim Import in eine Seite, siehe [Content Editor: Importieren >](../../manual_user/basic_concepts/Content_Editor/Editor_Import.de.md#import_ai_quiz)
* Bildbeschreibungs-Generator (Erstellung von Bildbeschreibungen, Alternativtexten, Schlüsselwörtern), genutzt im [Media Center: Informationen und Einstellungen zu Einzelmedien >](../../manual_user/basic_concepts/Media_Center_Items.de.md) [:octicons-tag-16:{ title="ab Release 20.3.0 (OO-9355)" }](https://track.frentix.com/issue/OO-9355){:target="_blank"}
* Essay Fragen Generator (Erstellung von Freitextfragen samt Bewertungskriterien), genutzt an denselben Orten wie der MC Fragen Generator: im Fragenpool und beim Import in eine Seite
* Essay Bewertung (formatives KI-Feedback zu Freitextantworten), genutzt im Fragenpool und im Quiz einer Seite, siehe [Content Editor: Quiz und KI-Feedback >](../../manual_user/basic_concepts/Content_Editor/Editor_Quiz.de.md#ai_feedback) [:octicons-tag-16:{ title="ab Release 21.0 (OO-9496)" }](https://track.frentix.com/issue/OO-9496){:target="_blank"}

Welchen Nutzen diese Funktionen für Autor:innen haben und an welchen Orten sie wirken, zeigt die Konzeptstudie [KI-Funktionen: Anwendungsmap >](../../manual_user/area_modules/AI_Features_Map.de.md).

![Taxonomie-Zuordnung und Bildbeschreibungs-Generator, markiert der Schalter Vorgabe für Personen, mit dem Sie festlegen, ob die Funktion für Personen ohne eigene Wahl läuft](assets/admin_external_tools_ai_functions_v3_de.png){ class="shadow lightbox" title="Segment KI-Funktionen im KI-Modul, oben · 2026.10.20" }

Den MC Fragen Generator nutzen Autor:innen im Fragenpool und beim Import in eine Seite. Sie geben ihm einen Lerntext (in OpenOlat "Quelltext") vor: den Text, den ihre Lernenden durcharbeiten, etwa ein Skript. OpenOlat erstellt daraus Multiple-Choice-Fragen mit Antwortmöglichkeiten und füllt eine Reihe von Metadaten der einzelnen Fragen vor (Schlagworte, Thema und Taxonomie).

Zu jeder Funktion ausser der Taxonomie-Zuordnung zeigt der Link "Test ausführen" ein KI-generiertes Muster. Der Link erscheint, sobald Anbieter und Modell gewählt sind.

Der Dialog "MC Fragen Generator Test" zeigt den "Eingabetext", einen festen Beispieltext über OpenOlat, und darunter die "Generierte Frage" mit "Titel", "Thema", "Schlüsselwörter" und "Frage" sowie die Listen "Richtige Antworten" und "Falsche Antworten". Unter jeder falschen Antwort erklärt die KI in einem Satz, warum sie falsch ist.

**Beispiel MC Fragen Generator:**<br>
![Zum Eingabetext erzeugt die KI Titel, Thema, Schlüsselwörter, Frage, richtige Antworten und falsche Antworten, jede falsche mit einer Begründung.](assets/admin_external_tools_ai_functions_MC_v2_de.png){ class="shadow lightbox" title="Dialog MC Fragen Generator Test · 2026.12.08" }

Der Dialog "Bildbeschreibungs-Generator Test" zeigt das "Eingabebild", ein festes Beispielbild, und darunter die "Generierte Beschreibung" mit "Titel", "Beschreibung", "Alternativtext", "Fachbereiche", "Orientierung", "Farben", "Kategorien" und "Schlüsselwörter".

**Beispiel Bildbeschreibungs-Generator:**<br>
![Zum Eingabebild erzeugt die KI Titel, Beschreibung, Alternativtext, Fachbereiche, Orientierung, Farben, Kategorien und Schlüsselwörter.](assets/admin_external_tools_ai_functions_image_description_v2_de.png){ class="shadow lightbox" title="Dialog Bildbeschreibungs-Generator Test · 2026.12.08" }


### Vorgabe für Personen [:octicons-tag-16:{ title="ab Release 21.1 (OO-9784)" }](https://track.frentix.com/issue/OO-9784){:target="_blank"} {: #ai_user_default}

Zwei KI-Funktionen arbeiten mit Inhalten einer Person, ohne dass die Person sie aufruft: der "Bildbeschreibungs-Generator" beschreibt jedes hochgeladene Bild, die "Essay-Bewertung" korrigiert Freitextantworten in einem Quiz. Für diese beiden Funktionen legen Sie im Segment "KI-Funktionen" mit dem Schalter "Vorgabe für Personen" fest, was für Personen gilt, die selbst nichts gewählt haben. Jede Person kann die Vorgabe in ihren persönlichen Einstellungen im Segment "KI-Einstellungen" überschreiben, siehe [Persönliche Konfiguration: Einstellungen](../../manual_user/personal_menu/Settings.de.md#tab_ai_settings). Die übrigen KI-Funktionen ruft eine Person selbst auf, sie brauchen keine Vorgabe.

* **"Ein"**: Die Funktion läuft für alle, die in ihren persönlichen Einstellungen nichts anderes gewählt haben. Bei der "Essay-Bewertung" fragt OpenOlat sie vorher im Dialog "KI-Korrektur", siehe unten.
* **"Aus"**: Der "Bildbeschreibungs-Generator" läuft nur für Personen, die ihn selbst eingeschaltet haben. Die "Essay-Bewertung" bleibt möglich: Der Dialog "KI-Korrektur" erscheint auch hier, und wer zustimmt, erhält das KI-Feedback.

Soll eine Funktion für niemanden laufen, schalten Sie "Funktion aktivieren" aus.

![Schalter Vorgabe für Personen bei der Essay Bewertung, markiert direkt unter Funktion aktivieren](assets/admin_external_tools_ai_functions_grading_v2_de.png){ class="shadow lightbox" title="Segment KI-Funktionen im KI-Modul, unten · 2026.10.20" }

Der Schalter lässt sich nur bedienen, solange "Funktion aktivieren" eingeschaltet ist. Bei der "Essay-Bewertung" fragt OpenOlat Personen ohne eigene Wahl zu Beginn eines Quiz im Dialog "KI-Korrektur", ob die KI ihre Antworten korrigieren darf. Die Vorgabe bestimmt dort, welche Schaltfläche hervorgehoben ist: bei "Ein" "Einmal erlauben", bei "Aus" "Jetzt nicht".

Eine geänderte Vorgabe gilt nur für Personen ohne gespeicherte Wahl. Eine Wahl speichert, wer im Dialog "KI-Korrektur" "Immer erlauben" klickt oder in den persönlichen Einstellungen "Ein" oder "Aus" wählt; "Einmal erlauben" und "Jetzt nicht" gelten nur für das laufende Quiz. Eine Wahl für eine Person setzen können Sie nicht, gespeicherte Wahlen aber an zwei Orten löschen. Danach gilt die Vorgabe, und der Dialog "KI-Korrektur" fragt wieder nach. Die beiden Orte:

* für eine Person in der Benutzerverwaltung im Tab "GUI-Einstellungen" ihres Benutzerkontos, siehe [Kontoeinstellungen verwalten](../usermanagement/Configure_User.de.md),
* für alle Personen in der System-Administration unter `Administration > Core-Konfiguration > GUI-Einstellungen`, mit "Zurücksetzen" in der Zeile der Klasse `org.olat.core.commons.services.ai.AiUserPreferenceService`, siehe [Core-Konfiguration](Core_functions/index.de.md).


### Limits pro Funktion [:octicons-tag-16:{ title="ab Release 21.0.2 (OO-9677)" }](https://track.frentix.com/issue/OO-9677){:target="_blank"} {: #ai_function_limits}

Pro KI-Funktion legen Sie zusätzlich fest, wie viel Text an das Modell gesendet wird, wie viel Text das Modell erzeugen darf und wie lange OpenOlat auf die Antwort wartet. Die Standardwerte sind auch auf Reasoning-Modelle ausgelegt, also auf Modelle, die vor der Antwort nachdenken.

* **"Maximale Anzahl Ausgabe-Tokens"**: begrenzt, wie viel Text das Modell erzeugen darf. Ein Reasoning-Modell verbraucht einen Teil davon, um vor der Antwort nachzudenken. Ist der Wert zu klein, bleibt für die Antwort nichts übrig und der Aufruf schlägt fehl.
* **"Timeout (Sekunden)"**: legt fest, wie lange OpenOlat auf die Antwort des KI-Anbieters wartet, bevor der Aufruf abgebrochen wird. Reasoning-Modelle und selbst gehostete Modelle brauchen deutlich länger als andere Modelle.
* **"Maximale Anzahl Eingabezeichen"**: begrenzt die Länge des Lerntexts ("Quelltext"), aus dem die KI Fragen erzeugt, also des Texts, den Autor:innen ihr als Grundlage geben. Ist der Lerntext länger, lehnt OpenOlat ihn mit einer Fehlermeldung ab, bevor es die KI aufruft.
* **"Maximale Anzahl Eingabewörter"**: begrenzt die Anzahl Wörter einer Freitextantwort, die zur Essay Bewertung angenommen wird. Längere Antworten lehnt OpenOlat mit einer Fehlermeldung ab, bevor es die KI aufruft. Die Meldung nennt den eingestellten Wert.

Die Standardwerte je Funktion:

| KI-Funktion | Maximale Anzahl Eingabezeichen / Eingabewörter | Maximale Anzahl Ausgabe-Tokens | Timeout (Sekunden) |
|---|---|---|---|
| MC Fragen Generator | 60000 Eingabezeichen | 16384 | 180 |
| Bildbeschreibungs-Generator | kein Feld | 8192 | 180 |
| Essay Fragen Generator | 60000 Eingabezeichen | 16384 | 180 |
| Essay Bewertung | 400 Eingabewörter | 16384 | 600 |

Im Fragenpool und beim Import in eine Seite erzeugen Autor:innen MC- und Freitextfragen aus demselben Lerntext. Sind beide Fragen Generatoren aktiviert und haben je einen aktiven KI-Anbieter und ein Sprachmodell, gilt für den Lerntext der kleinere ihrer beiden Werte "Maximale Anzahl Eingabezeichen". Erhöhen Sie deshalb beide Werte gemeinsam. Ist nur ein Generator so eingerichtet, gilt sein Wert.

Wie weit Sie einen Wert senken können, legt eine Untergrenze je Feld fest. Sie nennt den kleinsten Wert, den Sie in das Feld eintragen können:

* "Maximale Anzahl Ausgabe-Tokens": mindestens 1024 Tokens
* "Timeout (Sekunden)": mindestens 10 Sekunden
* "Maximale Anzahl Eingabezeichen": mindestens 1000 Zeichen
* "Maximale Anzahl Eingabewörter": mindestens 50 Wörter

Einen kleineren Wert nimmt OpenOlat beim Speichern nicht an und zeigt am Feld eine Fehlermeldung. Nach oben können Sie jeden Wert frei erhöhen.

![MC Fragen Generator und Essay Fragen Generator, je mit KI-Anbieter, Sprachmodell, Eingabezeichen, Ausgabe-Tokens und Timeout, so sehen Sie die Grenzwerte beider Generatoren auf einen Blick](assets/admin_external_tools_ai_functions_generators_v2_de.png){ class="shadow lightbox" title="Segment KI-Funktionen im KI-Modul, Mitte · 2026.10.20" }

Für ein Reasoning-Modell oder ein selbst gehostetes Modell belassen Sie die Standardwerte oder erhöhen sie. Reicht der Standard nicht, erhöhen Sie zuerst den Timeout und danach die Ausgabe-Tokens.

[Zum Seitenanfang ^](#ai)

---


### KI-Verarbeitungs-Pools {: #ai_pools}

Im Segment "KI-Verarbeitungs-Pools" legen Sie fest, wie viele KI-Aufrufe pro Serverknoten gleichzeitig ausgeführt werden. Die passende Grösse hängt von der Infrastruktur hinter dem KI-Anbieter ab: Cloud-Dienste vertragen viele parallele Aufrufe, ein selbst gehostetes Modell auf einer einzelnen GPU nur wenige.

* **Pool "Interaktiv" (Threads)**: für KI-Aufgaben, auf die Benutzer:innen aktiv warten, zum Beispiel die KI-Korrektur von Freitextantworten.
* **Pool "Batch" (Threads)**: für langlaufende Aufträge wie die Fragengenerierung aus Seiteninhalten; ein Auftrag kann mehrere Minuten dauern.

Standardmässig stehen 8 Threads für "Interaktiv" und 2 Threads für "Batch" zur Verfügung. Der Wert je Pool muss zwischen 1 und 64 liegen.

Unter den beiden Feldern zeigt die Auslastung je Pool, wie viele Aufrufe gerade laufen und wie viele warten. Der Button "Aktualisieren" liest diese Werte neu ein.

![Markiert die Felder Pool Interaktiv und Pool Batch mit der Auslastung darunter, so legen Sie die parallelen KI-Aufrufe fest und sehen, wie viele gerade laufen und warten](assets/admin_external_tools_ai_pools_v2_de.png){ class="shadow lightbox" title="Segment KI-Verarbeitungs-Pools im KI-Modul · 2026.12.07" }

[Zum Seitenanfang ^](#ai)

---


### Nutzungsprotokoll [:octicons-tag-16:{ title="ab Release 21.0 (OO-9393)" }](https://track.frentix.com/issue/OO-9393){:target="_blank"} {: #ai_usage_log}

Das "Nutzungsprotokoll" zeichnet jeden KI-Aufruf der Instanz auf und macht so nachvollziehbar, welche KI-Funktionen wie oft genutzt werden und wie viele Tokens dabei anfallen. Im Standard zeigt die Tabelle die Spalten "Datum", "KI-Funktion", "Dauer (ms)", "Status", "Anbieter", "Anfrage-Modell" und "Tokens Total". Weitere Spalten wie "Eingabe-Tokens", "Ausgabe-Tokens" und "Antwort-Modell" blenden Sie über das Zahnrad-Symbol der Tabelle ein. Einen generischen KI-Anbieter führt die Spalte "Anbieter" nicht mit seinem Anbieternamen, sondern als "Generic_" mit einer Nummer.

Zur Auswertung stehen zur Verfügung:

* **Zeitbereich**: "Dieser Monat" (Vorauswahl), "Letzter Monat", "Dieses Jahr", "Letztes Jahr" sowie "Individuell" für eine eigene Zeitspanne.
* **Filter** "KI-Funktion" und "Status". Sie klappen sie mit dem Pfeil über der Tabelle auf.
* **Download** der gefilterten Tabelle als Excel-Datei.

Das Widget "Tokens Total" über der Tabelle zeigt die Summe aller Tokens im gewählten Zeitbereich.

![Markiert das Widget Tokens Total und die Tabelle der KI-Aufrufe mit Datum, KI-Funktion, Dauer, Status, Anbieter, Anfrage-Modell und Tokens Total, so sehen Sie den Verbrauch im gewählten Zeitbereich](assets/admin_external_tools_ai_usagelog_v2_de.png){ class="shadow lightbox" title="Segment Nutzungsprotokoll im KI-Modul · 2026.12.07" }

[Zum Seitenanfang ^](#ai)

---


### Vorkonfiguration in der Serverkonfiguration [:octicons-tag-16:{ title="ab Release 20.3.4 (OO-9546)" }](https://track.frentix.com/issue/OO-9546){:target="_blank"} {: #ai_properties}

!!! info "frentix-Kund:innen"

    Die Vorbelegung ist Teil der Serverkonfiguration und gilt nach einer Änderung erst ab dem nächsten Neustart. Bei frentix-Kund:innen übernimmt die zuständige Kundenberatung bei frentix die Änderung.

Verwalten Sie Ihre Instanzen zentral (z.B. mit Ansible oder Docker-Images) und soll auf allen dieselbe KI-Konfiguration voreingestellt sein, belegen Sie das KI-Modul in der Serverkonfiguration vor. Vorbelegen lassen sich:

* die KI-Anbieter OpenAI und Anthropic Claude mit ihrem API-Schlüssel und ob sie aktiviert sind,
* ein generischer KI-Anbieter mit Anbietername, Basis-URL, API-Schlüssel und verfügbaren Modellen,
* pro KI-Funktion, ob sie aktiviert ist und welchen KI-Anbieter und welches Modell sie verwendet, beim "Bildbeschreibungs-Generator" und bei der "Essay-Bewertung" zusätzlich die [Vorgabe für Personen](#ai_user_default),
* die [Limits pro Funktion](#ai_function_limits),
* die Grösse der [KI-Verarbeitungs-Pools](#ai_pools),
* die Taxonomie-Zuordnung mit KI-Anbieter, Modell und der minimalen Übereinstimmung, ab der OpenOlat eine Taxonomieebene zuordnet, siehe [Modul Taxonomie: Automatische Zuordnung per KI](Modules_Taxonomy.de.md#ai_matching).

Dabei gilt folgendes Prioritätsprinzip: Die vorbelegten Werte wirken als Standardwerte. Sobald ein Wert im KI-Modul gespeichert wird, hat der gespeicherte Wert dauerhaft Vorrang. OpenOlat lädt die vorbelegten Werte unabhängig davon, ob Anbieter oder Funktion aktiviert sind; zur Nutzung genügt das Aktivieren im KI-Modul.

Ohne Vorbelegung ist die "Vorgabe für Personen" bei beiden Funktionen eingeschaltet. Eine bestehende Installation verhält sich nach dem Update deshalb wie bisher, bis jemand die Vorgabe oder die eigene Wahl ändert.

!!! info "Wichtig"

    Einen vorbelegten generischen KI-Anbieter zeigt OpenOlat im Segment "KI-Anbieter" an, dort lässt er sich aber nicht löschen. Weitere generische Anbieter legen Sie im selben Segment an.

[Zum Seitenanfang ^](#ai)

---


## Weiterführende Informationen {: #further_information}

**Auf dieser Seite erwähnt**<br>
[Externe Werkzeuge: Übersicht >](External_Tools_-_Administration/index.de.md)<br>
[Rollen zuweisen >](../usermanagement/Assign_roles.de.md)<br>
[Modul Taxonomie >](Modules_Taxonomy.de.md)<br>
[Fragenpool: Fragen erstellen >](../../manual_user/area_modules/Question_Bank_Create_Questions.de.md)<br>
[Content Editor: Importieren >](../../manual_user/basic_concepts/Content_Editor/Editor_Import.de.md)<br>
[Media Center: Informationen und Einstellungen zu Einzelmedien >](../../manual_user/basic_concepts/Media_Center_Items.de.md)<br>
[Content Editor: Quiz und KI-Feedback >](../../manual_user/basic_concepts/Content_Editor/Editor_Quiz.de.md)<br>
[KI-Funktionen: Anwendungsmap >](../../manual_user/area_modules/AI_Features_Map.de.md)<br>
[Persönliche Konfiguration: Einstellungen >](../../manual_user/personal_menu/Settings.de.md)<br>
[Kontoeinstellungen verwalten >](../usermanagement/Configure_User.de.md)<br>
[Core-Konfiguration: Übersicht >](Core_functions/index.de.md)

**Weiterführend**<br>
[Wie gebe ich Lernenden KI-Feedback auf Freitextantworten im Quiz? >](../../manual_how-to/ai_essay/ai_essay.de.md)<br>
[Modul Media Center >](Modules_Media_Center.de.md)

[Zum Seitenanfang ^](#ai)
