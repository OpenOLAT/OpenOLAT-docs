# :o_icon_o_icon_search: General information on the search {: #search_general}

What a search finds depends on where you start it. Depending on the starting point

* OpenOlat only searches a specific area
* OpenOlat only searches for specific object types
* the search uses a different search method

:octicons-device-camera-video-24: **Video introduction (German)**: [Suchfunktion](<https://www.youtube.com/embed/GlUCyVl11ic>){:target="_blank"}

[Global search >](../Search_Global.md)

[Local search >](../Search_Local.md)

[Search other users >](../Search_Person.md)

[Search in a course >](../Search_in_Course.md)

[Search in the File Hub >](../Search_in_FileHub.md)

---

## Full-text search [:octicons-tag-16:{ title="from Release 20.1 (OO-8767)" }](https://track.frentix.com/issue/OO-8767) {: #full_text_search}

With the full-text search, you find a term anywhere in OpenOlat, including the text of documents. It searches the content of courses, groups and learning resources as well as the document pool and the library, for example forum posts, wiki pages and files from folders. You start the full-text search with the global search: click the magnifying glass icon at the top right of the main navigation, enter a search term and confirm with the Enter key. The hits appear in the dialog "Full-text search". The full-text search finds what OpenOlat has added to the search index and covers the file formats PDF, HTML, TXT, Word, PowerPoint and Excel. OpenOlat does not add personal data such as profiles, visiting cards or personal folders to the search index.

The magnifying glass icon appears when the search is switched on for your OpenOlat instance, see [Global search](../Search_Global.md#activation).

If a hit lies in a course, the line "in:" below its title names the course as the location. With "more details..." below a hit, you expand further information, such as author, last modification, type and description. Above the result list, the link "Without search terms" hides the text excerpts with the highlighted search terms, and the link "With search terms" shows them again. With a click on the title of a hit, you jump directly to the learning content that contains the search term.

![Result list in the dialog Full-text search for the search term Handbuch, marked is a hit whose line in: names the course as the location](../assets/search_general_full_text_results_v2_en.png){ class="shadow lightbox" title="Dialog Full-text search · 2026.11.30" }

!!! info "Important"

    Using the full-text search, you will only ever find the course content to which you have access.

To search only within one course, use the course search in the toolbar of the course, see [Search in a course](../Search_in_Course.md).

[To the top of the page ^](#search_general)

---

## Advanced search {: #advanced_search}

If the full-text search returns too many hits, refine it with the advanced search. You open it in the dialog "Full-text search" with the link "Advanced search" below the search field of the dialog.

![Search field in the dialog Full-text search and directly below it the link Advanced search, both marked](../assets/search_general_advanced_search_link_v2_en.png){ class="shadow lightbox" title="Dialog Full-text search · 2026.11.30" }

![Form of the advanced search with all fields from Full-text search to Meta data, with Full-text search and Title filled in](../assets/search_general_advanced_search_form_v1_en.png){ class="shadow lightbox" title="Advanced search in the dialog Full-text search · 2026.11.06" }

The advanced search offers the fields "Full-text search", "Author", "Title", "Description", "Creation date", "Last modification", "Document type", "License" and "Meta data". The field "License" appears when licenses are switched on in the system administration. In the field "Document type", you select one or more types, for example "PDF file" or "Forum". If it shows "all", the advanced search covers all types. In the field "Meta data", you first select which item of the [metadata](#metadata) is searched and enter the term in the input field below it. The items follow the Dublin Core standard, "DC.title" for example stands for the title. With "Search", you start the search.

The search fields are linked with the AND operator. If you fill in the fields "Title" and "Author", for example, the search only finds documents that contain both terms in the respective field. The field "Full-text search" does not search just one item, but title, description, text, author and the other items of a document at the same time.

With the link "Simple search" below the form, you switch back to the single search field.

[To the top of the page ^](#search_general)

---

## Bulk search [:octicons-tag-16:{ title="from Release 15.4 (OO-5233)" }](https://track.frentix.com/issue/OO-5233) {: #bulk_search}

If you are looking for many people at once, for example with a list of e-mail addresses from an Office document, switch to the bulk search. Some search forms offer the link "Bulk search" for this. Instead of the search form with individual input fields, a single large field then appears. Paste the values from the clipboard there, one per line, and click "Search". The link "Search form" takes you back.

![Marked link Bulk search next to the title User search: search form](../assets/search_general_bulk_search1_v2_en.png){ class="shadow lightbox" title="Account search in the user management · 2026.10.22" }

![Large input field with line numbers for several usernames, e-mail addresses or institution identifiers and the link Search form to switch back](../assets/search_general_bulk_search2_v2_en.png){ class="shadow lightbox" title="Bulk search in the user management · 2026.10.22" }

[To the top of the page ^](#search_general)

---

## Reset search [:octicons-tag-16:{ title="from Release 21.1 (OO-9627)" }](https://track.frentix.com/issue/OO-9627) {: #search_reset}

You remove a search term with one click, without clearing the field by hand. As soon as the search field contains something, a round button with a cross and the tooltip "Reset search" appears on the right in the field. A click on it clears the field.

What happens next depends on where the search field is:

* **In tables**, the table immediately shows the entries again without the restriction by the search term.
* **In the large search field on the entry pages of Coaching and Course Planner**, the click only clears the field. A new search only starts when you click "Search" again or press the Enter key.
* **In the large search field of the Catalog**, the click also only clears the field as long as no search has run yet. If search results are already shown below it, the Catalog immediately shows the offers again without the restriction by the search term.

[To the top of the page ^](#search_general)

---

## Search syntax {: #syntax}

With the following syntax, you narrow down your search query in the full-text search.

**Individual terms:** With _OpenOlat_, you find all documents that contain this word.

**Multiple terms** in the search field are always linked with the OR operator. With _exam date_, you find all documents that contain at least one of the two words.

**Search using wildcards:** To search for specific word fragments, use wildcards.

  * The question mark in a search term stands for any single letter. For example, by entering _te?t_ you will find all documents containing the words "test", "text" etc.
  * The asterisk in a search term stands for any number of letters. For example, if you enter the search term _Test*_, you will find all documents containing words beginning with "Test". The asterisk can also appear within a search term: _Te*t_

**Advanced search:** In the advanced search, the various search fields are linked with the AND operator.

[To the top of the page ^](#search_general)

---

## Metadata {: #metadata}

Metadata helps you recognize a document and find it in the search. Metadata or _meta information_ is data that contains information about the characteristics of other data, but not the data itself. It describes a file with additional information such as a title, the author or the publisher. This makes it easier to recognize what kind of document it is. This is particularly useful if the title of a document does not fit into the file name because it is too long or contains special characters.

You can add metadata to each file and also to complete learning resources. The metadata is optional and does not have to be filled in. It is based on the [Dublin Core Simple Standard](https://en.wikipedia.org/wiki/Dublin_Core). Some metadata cannot be changed: the name of the person who uploaded the document, the size of the document, the time at which the document was uploaded and the file type. You can enter information such as the original author, the title, a description, the source or the language manually. You open the metadata of a file in a folder in the 3-dot menu of the file with "Metadata".

The full-text search indexes the metadata. You therefore also find documents via the terms in their metadata.

**Lock file:** In the metadata of a file, select the option "Locked" in the field "Locked" so that other users can neither overwrite, delete nor move the file. Locked files show the label "Locked" with a lock in the column "File status" of the table view of the folder. The person who set the lock removes it again: they select the option "Unlocked" in the field "Locked". This option does not exist for folders.

![File list of a folder, for the locked file the label Locked with a lock is marked in the column File status](../assets/search_general_folder_locked_file_v1_en.png){ class="shadow lightbox" title="File list of a folder · 2026.11.03" }

The field "External link to this resource" in the metadata shows a link with which you can also link directly to the file from outside OpenOlat. You copy it or pass it on as a QR code, see [Copy links and pass them on as a QR code](../Navigation.md#url_field).

**Number of views:** The field "Number of views" shows how often a file was downloaded from a folder. Despite its name, OpenOlat counts downloads, not the display in the browser. The number goes up by 1 when someone saves the file with "Download", downloads it as a ZIP file together with other files or with the whole folder, opens or copies it via [WebDAV](../Using_WebDAV.md) on their own computer, or clicks the file name and the file is downloaded. If the file opens for viewing in the browser or in an editor on click instead, for example a PDF or a Word document, the number stays the same. Other actions in the folder, such as "Zip" or "Send e-mail", do not change the number either.

OpenOlat counts every access, not every person: if the same person downloads a file three times, the number goes up by three, and downloads by owners and coaches count too. The field does not show when or by whom a file was downloaded. Read the number as a rough indication, not as a usage evaluation. How often a course element was opened, for example a course element "Folder", is shown in the [course statistics](../../learningresources/Statistics_Course.md) as a total without names.

Everyone who can open the metadata of a file sees the field, including participants. Anyone who may only read in the folder sees the metadata in a read-only view.

![Four ways increase the number of views by 1: download, download as ZIP, access via WebDAV and a click on the file name that downloads. Opening in the browser or editor does not count.](../assets/folder_metadata_number_of_views_v1_en.svg){ class="shadow lightbox" title="What increases the number of views · 2026.11.03" }

!!! info "Important"

    Whether a click on the file name downloads the file depends on the file format and on the configuration of your OpenOlat instance. A click downloads the file if OpenOlat can neither display the format in the browser nor open it in an editor. Administrators define which editors are available in the system administration: `Administration > External tools > Document editors`. HTML, JavaScript and SVG files as well as files whose type OpenOlat does not recognise are also downloaded on click if the checkbox ["Force file download in folders"](../../../manual_admin/administration/Login_Security.md#files) is selected in the system administration.

[To the top of the page ^](#search_general)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Global search >](../Search_Global.md)<br>
[Local search >](../Search_Local.md)<br>
[Search other users >](../Search_Person.md)<br>
[Search in a course >](../Search_in_Course.md)<br>
[Search in the File Hub >](../Search_in_FileHub.md)<br>
[Dublin Core (Wikipedia) >](https://en.wikipedia.org/wiki/Dublin_Core)<br>
[Navigation >](../Navigation.md)<br>
[Using WebDAV >](../Using_WebDAV.md)<br>
[Course statistics >](../../learningresources/Statistics_Course.md)<br>
[Security >](../../../manual_admin/administration/Login_Security.md)

**Further reading**<br>
[Account search >](../../../manual_admin/usermanagement/Search_Users.md)<br>
[Coaching - People >](../../area_modules/Coaching_People.md)<br>
[Catalog 2.0: Overview >](../../area_modules/catalog2.0/index.md)<br>
[Course Planner: Overview >](../../area_modules/Course_Planner/index.md)<br>
[Course Element "Folder" >](../../learningresources/Course_Element_Folder.md)<br>
[Folder concept >](../Folder_Concept.md)

**youtube**<br>
[Suchfunktion](<https://www.youtube.com/embed/GlUCyVl11ic>)

[To the top of the page ^](#search_general)
