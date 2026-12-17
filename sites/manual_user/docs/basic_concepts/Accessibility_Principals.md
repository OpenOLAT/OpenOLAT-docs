# Accessibility: Basic principles {: #principals}

The WCAG (Web Content Accessibility Guidelines) are an international standard for accessible web content. They define three conformance levels: A as the lowest, AA, and AAA as the highest. The development of OpenOlat aims at level AA of version WCAG 2.1. You find the text of the guideline at the W3C: [WCAG 2.1 (W3C)](https://www.w3.org/TR/WCAG21/)

In many countries, laws and specifications for public institutions mention or require the WCAG 2.1 AA standard.

How accessible a page you design in the [Content Editor](Content_Editor/index.md) is also depends on your content. When you upload an image, for example, you enter a description in the field "Alt text", which screen readers read aloud.

## Using the keyboard and a screen reader [:octicons-tag-16:{ title="from Release 21.2 (OO-9603)" }](https://track.frentix.com/issue/OO-9603){:target="_blank"} {: #keyboard_screenreader}

You can operate OpenOlat with the keyboard, and a screen reader tells you what a control is and what state it is in. Keyboard operation is switched on in all areas and for every role. The focus marks the element your next key acts on.

### Order with the Tab key {: #tab_order}

With the Tab key you move from element to element, in the order in which the elements are arranged on the screen. With Shift+Tab you go back. In the toolbar of a course, the tools on the left come first, for example "Administration" and "Status", then the tools in the middle, for example "Info page" and "Course search", and finally the tools on the right, for example "My course" and "Role".

In text fields with a toolbar for formatting, for example in the HTML editor of an HTML page, you move from the text into the toolbar with Alt+F10. On a Mac you press Option+F10, or fn+Option+F10 if the F keys control brightness and volume. The toolbar arranges its buttons in groups, for example for the font, for lists and for inserting images and links. With the Tab key you jump to the next group, with Shift+Tab to the previous one, with the arrow keys from button to button within a group. A screen reader announces the name of each button. The Enter key triggers the button, and with Escape you return to the text.

### Menus and dialogs {: #menus_dialogs}

You reach the 3-dot menu ("More actions") of a table row with the Tab key and open it with the Enter key or the Space bar. The focus jumps to the first menu item, and with Escape you close the menu again. After an action from the menu, for example an export, the focus is back on the button you used to open the menu, even if OpenOlat reloads the table in the process.

A dialog places the focus in the first input field when it opens. Another window that opens over the page, for example with the details of an entry, places it on the first element you can operate. When you close a dialog or such a window, the focus returns to the element that opened it. If a dialog reports an error when you save, the focus stays in the dialog so that you can correct your input. If you change "Status" or "Role" in the toolbar of a course, the focus then stays on this tool.

### Enter key in forms {: #enter_key}

If the focus is in an input field, the Enter key submits the form. If the focus is on a button in a form, the Enter key triggers this button, for example an icon you select in a form.

### What a screen reader announces {: #screenreader}

- **Bread-crumb navigation:** A screen reader announces the path display above the content as the navigation "Bread-crumb navigation" and the open page as the current page.
- **Column titles:** Sortable column titles are buttons. The column title the list is currently sorted by also announces the direction, "Ascending" or "Descending". How to sort via the column titles is described in [Working with tables](Table_Concept.md#sorting).
- **Sliders:** A slider states its label, the value range and the selected value. In a form or a survey with sliders, the screen reader announces the texts to the left and right of the slider as the label.
- **Time:** The fields for the hour and minute of a date carry the label of the date field plus "Hour" or "Minute", and for a period also "Begin" or "End".
- **Disabled buttons:** A disabled button is announced with its name and as disabled.

## Further information {: #further_information}

[WCAG 2.1 (W3C) >](https://www.w3.org/TR/WCAG21/)<br>
[Content Editor >](Content_Editor/index.md)<br>
[Working with tables >](Table_Concept.md)<br>
[Accessibility: Colors >](Accessibility_Colors.md)

[To the top of the page ^](#principals)
