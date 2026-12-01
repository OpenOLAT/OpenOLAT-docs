# Multiple use of entries {: #multiple_use_of_entries}

Some entries belong in several binders: your curriculum vitae, the presentation of your hobbies or a binder for the coaches, in which learners compile their career and the essential reflections on their training and constantly add to it. You write such an entry once and include it in every binder where it is needed. Each binder then gets an entry of its own with its own metadata, and all these entries share the same content.

To include the same entry in several binders, there are three ways:

**a) Create a new binder from existing entries**

When creating a new binder under ["My binders"](../area_modules/My_portfolio_binders.md), select the option "Create binder from entries" in the dropdown menu "Create new binder". A wizard first asks for the metadata of the new binder, such as the title, and then shows the list of your entries, from which you filter and select the ones you want.

![Button Create new binder with opened menu and highlighted option Create binder from entries, in the area My binders](assets/Mappe%20aus%20Eintraegen%20EN.png){ class="shadow lightbox" title="Area My binders" }

**b) Import an entry into an existing binder**

If the binder already exists and entries from other binders or [floating entries](My_entries.md) (entries without a binder) are to be added there, open the target binder and click "Import entry" in the toolbar. In the tab "Entries", the button "Import entry" is also shown below every section in which you are allowed to create new entries. The wizard "Import entries" shows all your entries: you select one or more and determine the section they go into. The import creates a new entry there for each one, which shares its content with the original entry and takes over its categories and competences; the original entry stays where it is. When the toolbar shows "Import entry" is described under [The toolbar of a binder](My_portfolio_binders.md#binder_toolbar).

![Button Import entry highlighted, once in the toolbar and once below the section next to Create new entry](assets/Import%20Mappe%20EN.png){ class="shadow lightbox" title="Entries tab of a binder" }

**c) Link the content from another entry**

You take this way if you have already created a new entry, in a binder or as a floating entry, and its content is to come from an existing entry.

In the Portfolio Editor of the new entry, you select another entry via the button "Link content". The new entry then shows its content, and both share it: what you change in one entry also changes in the other. The button is only available as long as the content of the entry is not yet shared with any other entry.

![Highlighted button Link content in a new entry with status Draft](assets/Eintrag%20Inhalt%20referenzieren%20EN.png){ class="shadow lightbox" title="New entry with status Draft" }

With all three ways, OpenOlat shows the list of entries you can link or import. If entries carry competences or categories, you filter the list by them. With the search you narrow down the results further. Entries whose content is already shared with other entries carry a curved arrow in the column "Type".

![Dialog Import entries with the list of entries, annotated: the competence and category badges above the list serve as filters, and the curved arrow in the Type column marks already referenced entries](assets/Import%20Dialog%20EN.png){ class="shadow lightbox" title="Dialog Import entries" }

## Characteristics of referenced entries [:octicons-tag-16:{ title="from Release 15.5 (OO-5184)" }](https://track.frentix.com/issue/OO-5184)

Whether an entry shares its content with others is shown by the entry itself. As soon as you open it in the Portfolio Editor, OpenOlat reports "The content of this page is linked to other pages!", and above the editor it says "This page is referenced in other places. Changes take effect wherever the page is located." By "page", both messages mean the entry. Below the title, as the owner you see the note "Content shared with" and the number of the other entries. A click on the number opens the list of these entries, each with binder and section; from there you switch directly to one of them.

![Message about the referencing, note Content shared with 6 entries below the title and notice box above the editor highlighted](assets/Referenzierung_EN.png){ class="shadow lightbox" title="Referenced entry" }

!!! warning "Attention"

    Referenced entries always share the *same* content. If an entry is included in binder A and binder B, every change to the content in binder A automatically appears in binder B as well.

If one of the referenced entries is closed, the content can no longer be edited in any of the other entries either. In case of different statuses of the entries, the most restrictive one therefore applies, in this order: "closed" before "In revision", "published" and "Draft". The note below the title reports this with "At least one entry is already closed."

You can still edit the metadata of your own entry when its content is closed; entries for a task in a binder from a template are excluded. You open the dialog "Edit metadata" with the button of the same name in the entry next to the status; it applies only to this entry, not to the whole binder. There you select in the field "Edit mode" where the change applies: with "Local" only in this entry, for example for a specific context, with "Global" in the entries you tick in the field "Entries to update".

![Dialog Edit metadata with the field Edit mode and the options Local, only this entry will be edited, and Global, all selected entries will be edited](assets/Metadaten%20aendern%20Referenz%20EN.png){ class="shadow lightbox" title="Dialog Edit metadata" }

## Further information {: #further_information}

[My binders >](My_portfolio_binders.md)<br>
[My entries >](My_entries.md)<br>
[The Portfolio Editor >](The_portfolio_editor_17_1.md)<br>
[Competences tags >](Competences_tags.md)

[To the top of the page ^](#multiple_use_of_entries)
