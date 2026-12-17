# Accessibility: Colors {: #colors}

## Background colors [:octicons-tag-16:{ title="from Release 19.1 (OO-8090)" }](https://track.frentix.com/issue/OO-8090){:target="_blank"} {: #background_colors}

One aspect of the [WCAG 2.1 AA guideline](https://www.w3.org/TR/WCAG21/) are specifications regarding the contrast ratio of fonts to the respective background. In OpenOlat, link elements with colors that are too light are therefore automatically darkened so that they meet the minimum contrast according to WCAG 2.1. On a grey background, this can lead to visible differences in the font color compared to the white background.

As a rule, this is only the case if the selected standard color already has a very low contrast value. This can be checked with the following tool, for example:<br>
[https://webaim.org/resources/contrastchecker/](https://webaim.org/resources/contrastchecker/)

## Recommendations {: #recommendations}

A) If the "corporate color" has a low contrast value, it should only be present in layout elements such as the logo or as a background color in the top navigation and should not be used as a link color. The following could be used as a link color:

- a high-contrast variant of the main color
- a complementary color that harmonizes with the main color
- a secondary "corporate color"

B) If no alternative color is possible for the links, the automatic contrast adjustment can be deactivated and the low-contrast main color can be used again. We would like to point out that WCAG AA conformity cannot be achieved in this way.

## Examples {: #examples}

OpenOlat chooses its colors so that text on them is easy to read. One example is the color chooser ("Color" field).

### Color chooser [:octicons-tag-16:{ title="from Release 21.2 (OO-9993)" }](https://track.frentix.com/issue/OO-9993){:target="_blank"} {: #color_chooser}

Wherever you choose a color in OpenOlat, for example for an appointment in the [calendar](../personal_menu/Calendar.md#create_entry), the "Color" field opens a color chooser. So that a color has the same name and the same look everywhere, every color chooser offers at least the same 14 colors in the same order: Red, Orange, Yellow, Lime, Green, Teal, Cyan, Blue, Violet, Magenta, Pink, Brown, Slate and Gray. They are followed by the "Theme colors" group with the colors of the theme, that is the look of your OpenOlat instance. If the list is longer than the space on the screen, scroll to Gray and to the theme colors.

![14 colors from Red to Gray and four theme colors, each with its name and a legible letter A on the color swatch](assets/accessability_color_chooser_v2_en.png){ class="shadow lightbox" title="Color field in the Event details dialog · 2026.12.17" }

Which theme colors appear is determined by the theme that system administrators choose in the "System layout" list (see [Customizing: Layout](../../manual_admin/administration/Customizing_Layout.md)). If the theme brings one theme color, the entry is called "Theme"; if it brings several, "Theme 1", "Theme 2" and so on. The theme "light" brings one theme color, the theme "openolat" four. Your own theme defines your own colors for the color chooser as theme colors. The operator of your instance sets up your own theme on the server.

Text on a color swatch stands out with a contrast ratio of at least 4.5:1, as WCAG 2.1 AA requires. On light colors such as Yellow the text is therefore dark, on dark colors white. The same minimum contrast applies to the theme colors of the themes "light" and "openolat". With your own theme, the contrast depends on its settings.

You can operate the color chooser with the keyboard: the Down arrow key opens it, the arrow keys change the color, the Enter key or the Space bar applies it, and Escape closes the chooser. A screen reader announces the name of the color. More on this under [Using the keyboard and a screen reader](Accessibility_Principals.md#keyboard_screenreader).

In some places the color chooser shows more colors. The [color categories](../../manual_admin/administration/Modules_Course.md#color_categories) and the color of a curriculum offer each color in a grid with five levels, from "very light" to "dark". Badges additionally offer Gold, Silver and Bronze. The text color and the background color in the HTML editor additionally offer six neutral tones from "White" to "Black".

OpenOlat shows a color that was saved before Release 21.2, for example the color of a calendar, in the closest color of the color chooser.

## Further information {: #further_information}

[WCAG 2.1 (W3C) >](https://www.w3.org/TR/WCAG21/)<br>
[WebAIM Contrast Checker >](https://webaim.org/resources/contrastchecker/)<br>
[User tools: Calendar >](../personal_menu/Calendar.md)<br>
[Customizing: Layout >](../../manual_admin/administration/Customizing_Layout.md)<br>
[Accessibility: Basic principles >](Accessibility_Principals.md)<br>
[Module Course >](../../manual_admin/administration/Modules_Course.md)<br>
[Learning resource: Video >](../learningresources/Learning_resource_Video.md)

[To the top of the page ^](#colors)
