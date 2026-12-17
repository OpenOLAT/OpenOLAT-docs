# Barrierefreiheit: Farben {: #colors}

## Hintergrundfarben [:octicons-tag-16:{ title="ab Release 19.1 (OO-8090)" }](https://track.frentix.com/issue/OO-8090){:target="_blank"} {: #background_colors}

Ein Aspekt der [WCAG-2.1-AA-Richtlinie](https://www.w3.org/TR/WCAG21/) sind Vorgaben in Bezug auf das Kontrastverhältnis von Schriften zum jeweiligen Hintergrund. In OpenOlat werden Linkelemente mit zu hellen Farben daher automatisch abgedunkelt, sodass sie den Mindestkontrast gemäss WCAG 2.1 erfüllen. Auf grauem Hintergrund kann dies zu sichtbaren Unterschieden der Schriftfarbe gegenüber dem weissen Hintergrund führen.

In der Regel ist dies nur der Fall, wenn die gewählte Standardfarbe bereits einen sehr tiefen Kontrastwert hat. Dies kann z.B. mit folgendem Tool überprüft werden:<br>
[https://webaim.org/resources/contrastchecker/](https://webaim.org/resources/contrastchecker/)

## Empfehlungen {: #recommendations}

A) Wenn die "Corporate Color" über einen tiefen Kontrastwert verfügt, so sollte diese nur in Layoutelementen wie dem Logo oder als Hintergrundfarbe in der Topnavigation präsent sein und nicht als Linkfarbe verwendet werden. Als Linkfarbe könnte verwendet werden:

- eine kontrastreiche Variante der Hauptfarbe
- eine Komplementärfarbe, welche mit der Hauptfarbe harmoniert
- eine sekundäre "Corporate Color"

B) Ist keine alternative Farbe für die Links möglich, so kann die automatische Kontrastanpassung deaktiviert und wieder die kontrastschwache Hauptfarbe verwendet werden. Wir weisen darauf hin, dass damit keine WCAG-AA-Konformität erreicht werden kann.

## Beispiele {: #examples}

OpenOlat wählt seine Farben so, dass Schrift auf ihnen gut lesbar ist. Ein Beispiel ist die Farbauswahl (Feld "Farbe").

### Farbauswahl [:octicons-tag-16:{ title="ab Release 21.2 (OO-9993)" }](https://track.frentix.com/issue/OO-9993){:target="_blank"} {: #color_chooser}

Wo Sie in OpenOlat eine Farbe wählen, etwa für einen Termin im [Kalender](../personal_menu/Calendar.de.md#create_entry), öffnet das Feld "Farbe" eine Farbauswahl. Damit eine Farbe überall gleich heisst und gleich aussieht, bietet jede Farbauswahl mindestens dieselben 14 Farben in derselben Reihenfolge an: Rot, Orange, Gelb, Leuchtgrün, Grün, Petrol, Türkis, Blau, Violett, Magenta, Rosa, Braun, Schiefergrau und Grau. Danach folgt die Gruppe "Themefarben" mit den Farben des Themes, also des Erscheinungsbilds Ihrer OpenOlat-Instanz. Ist die Liste länger als der Platz am Bildschirm, scrollen Sie zu Grau und zu den Themefarben.

![14 Farben von Rot bis Grau und vier Themefarben, jede mit dem Namen und einem lesbaren Buchstaben A auf dem Farbfeld](assets/accessability_color_chooser_v2_de.png){ class="shadow lightbox" title="Feld Farbe im Dialog Termindetails · 2026.12.17" }

Welche Themefarben erscheinen, bestimmt das Theme, das Systemadministrator:innen in der Liste "Systemlayout" wählen (siehe [Customizing: Darstellung](../../manual_admin/administration/Customizing_Layout.de.md)). Bringt das Theme eine Themefarbe mit, heisst der Eintrag "Theme", bei mehreren "Theme 1", "Theme 2" und so weiter. Das Theme "light" bringt eine Themefarbe mit, das Theme "openolat" vier. Eigene Farben für die Farbauswahl legt ein eigenes Theme als Themefarben fest. Ein eigenes Theme richtet der Betrieb Ihrer Instanz auf dem Server ein.

Schrift auf einem Farbfeld hebt sich mit einem Kontrastverhältnis von mindestens 4.5:1 ab, wie es WCAG 2.1 AA verlangt. Auf hellen Farben wie Gelb ist die Schrift deshalb dunkel, auf dunklen Farben weiss. Für die Themefarben der Themes "light" und "openolat" gilt derselbe Mindestkontrast. Bei einem eigenen Theme hängt der Kontrast von dessen Einstellungen ab.

Die Farbauswahl lässt sich mit der Tastatur bedienen: Pfeil nach unten öffnet sie, die Pfeiltasten wechseln die Farbe, Enter oder Leertaste übernimmt sie, und Escape schliesst die Auswahl. Ein Screenreader sagt den Namen der Farbe an. Mehr dazu steht unter [Bedienung mit Tastatur und Screenreader](Accessibility_Principals.de.md#keyboard_screenreader).

An einigen Stellen zeigt die Farbauswahl mehr Farben. Die [Farbkategorien](../../manual_admin/administration/Modules_Course.de.md#color_categories) und die Farbe eines Curriculums bieten jede Farbe in einem Raster mit fünf Stufen an, von "sehr hell" bis "dunkel". Badges bieten zusätzlich Gold, Silber und Bronze an. Die Schrift- und die Hintergrundfarbe im HTML-Editor bieten zusätzlich sechs neutrale Töne von "Weiss" bis "Schwarz" an.

Eine Farbe, die vor Release 21.2 gespeichert wurde, etwa die Farbe eines Kalenders, zeigt OpenOlat in der nächstliegenden Farbe der Farbauswahl.

## Weiterführende Informationen {: #further_information}

[WCAG 2.1 (W3C) >](https://www.w3.org/TR/WCAG21/)<br>
[WebAIM Contrast Checker >](https://webaim.org/resources/contrastchecker/)<br>
[Persönliche Werkzeuge: Kalender >](../personal_menu/Calendar.de.md)<br>
[Customizing: Darstellung >](../../manual_admin/administration/Customizing_Layout.de.md)<br>
[Barrierefreiheit: Grundsätze >](Accessibility_Principals.de.md)<br>
[Modul Kurs >](../../manual_admin/administration/Modules_Course.de.md)<br>
[Lernressource: Video >](../learningresources/Learning_resource_Video.de.md)

[Zum Seitenanfang ^](#colors)
