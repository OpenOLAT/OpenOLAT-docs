# Global search {: #search_global}

With the global search, you find a term anywhere in OpenOlat, including the text of documents. You open it with the magnifying glass icon at the top right of the main navigation.

Click the magnifying glass icon, enter a search term in the expanded field and confirm with the Enter key or with a click on the magnifying glass on the right in the field. This starts the [full-text search](Search_General/index.md#full_text_search): the hits appear in the dialog "Full-text search".

![Expanded search field below the magnifying glass icon of the main navigation: here you enter the search term and start the search with the magnifying glass on the right in the field](assets/search_global_v1_en.png){ class="shadow lightbox" title="Main navigation at the top right · 2026.11.30" }


## Search results [:octicons-tag-16:{ title="from Release 20.1 (OO-8767)" }](https://track.frentix.com/issue/OO-8767) {: #search_results}

The search finds what OpenOlat has added to the search index. Of this, the search results only show content you are allowed to access:

* Content and documents from courses in which you are a member and to which you have access as a course member
* Content and documents from courses that are shared as follows under `Course > Administration > Settings > Share`: "Without booking" or "Freely available", see [Access configuration](../learningresources/Access_configuration.md)
* Content and documents from groups in which you are a member
* Documents from the document pool and the library to which you have access

OpenOlat does not add personal data such as profiles, visiting cards or personal folders to the search index, so it does not appear in the search results.


## Activation {: #activation}

!!! info "Contact"

    For a change, contact your organisation.

The magnifying glass icon appears when the search is switched on for your OpenOlat instance. The search is switched on in the server configuration of OpenOlat; a change only takes effect after the next restart. System administrators define how OpenOlat builds the search index in the system administration: `Administration > Core configuration > Full-text search`, see [Core configuration: Overview](../../manual_admin/administration/Core_functions/index.md).


## Further information {: #further_information}

[General information on the search >](Search_General/index.md)<br>
[Access configuration >](../learningresources/Access_configuration.md)<br>
[Core configuration: Overview >](../../manual_admin/administration/Core_functions/index.md)<br>
[Local search >](Search_Local.md)<br>
[Search other users >](Search_Person.md)<br>
[Search in a course >](Search_in_Course.md)<br>
[Search in the File Hub >](Search_in_FileHub.md)

[To the top of the page ^](#search_global)
