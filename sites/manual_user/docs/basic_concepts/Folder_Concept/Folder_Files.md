# Files in folders {: #work_with_files}

Whether you provide documents, organise files or want to know when something new arrives: this page shows what you do with files in a folder. Which buttons and menu entries you see depends on your access in the folder. An overview of all buttons is given on the page [Folder concept](index.md).


## Upload and create files [:octicons-tag-16:{ title="from Release 19.0 (OO-7490)" }](https://track.frentix.com/issue/OO-7490){:target="_blank"} {: #upload_create}

You bring new files into the folder with the buttons on the right above the file list. The button "Upload files" uploads files from your device. The arrow next to it opens a menu with further ways:

- **Create folder** creates a subfolder.
- **Add files** takes over files from other storage locations, for example from the [File Hub](../../personal_menu/File_Hub.md).
- **Create document** creates a new document. The formats for which an editor is set up in OpenOlat are available.
- **Create Word, Create Excel, Create PowerPoint** create an empty document in the chosen format and open it in the editor. The entries appear if an editor is set up for the format.
- **Record video, Record audio** record with the camera or microphone of your device. The entries appear if recordings are switched on in OpenOlat.

You see the button and the menu in folders in which you may upload files (write access). Which editors are available and whether recordings are switched on is defined by system administrators in the system administration.


## Actions via menu

To move, copy, download, pack (zip) or delete files, open the menu under the three dots: in the table view at the end of a line, in the tile view to the right of the title below the preview image.


## Drag & Drop [:octicons-tag-16:{ title="from Release 19.0 (OO-7491)" }](https://track.frentix.com/issue/OO-7491){:target="_blank"}

You also drag files with the mouse onto a highlighted target field using Drag & Drop.


## Multi-file upload [:octicons-tag-16:{ title="from Release 19.0 (OO-7578)" }](https://track.frentix.com/issue/OO-7578){:target="_blank"}

You can also select several files and drag them together onto the target field.


## Mass actions {: #bulk_actions}

To edit several entries at once, use the [table view](Folder_View.md#display), because only there is a checkbox for selecting at the beginning of each line. The tile view shows no checkboxes. As soon as at least one checkbox is selected, buttons with available options (download, move, etc.) appear above the list.

If you select the checkbox in the header, all list entries are selected and highlighted. This allows you to quickly edit several entries at the same time.

Which buttons appear depends on the view and on your access in the folder:

- **Move to..., Copy to...** appear in the [folder view](Folder_View.md#view) if you may upload files in the folder. In the files view, first switch to the folder view with the button "Folder".
- **Zip** appears if you may upload files in the folder.
- **Delete** appears if you may delete in the folder.
- **Download** and **Send e-mail** appear in every view except the trash, "Send e-mail" in folders that offer sending.


## Opening HTML files [:octicons-tag-16:{ title="from Release 21.0 (OO-7554)" }](https://track.frentix.com/issue/OO-7554){:target="_blank"} {: #open_html}

!!! info "Contact"
    The preview of an HTML file in a lightbox, a window above the current page, requires a content domain (separate address for content). The content domain is part of the server configuration. For a change, contact your organisation.

When you click an HTML file in a folder, OpenOlat opens it for editing or for viewing only, depending on your access in the folder. You have write access if the folder shows the button "Upload files".

- **With write access**, the file opens in the HTML editor in a new browser window.
- **With read-only access**, a preview of the file opens in a lightbox above the current page.

The preview in the lightbox delivers the file through the [content domain](../Content_Domain.md). HTML code and scripts from the file therefore have no access to your OpenOlat session.

Without a content domain, an HTML file opens in a new browser window even with read-only access.

Editor, preview and new browser window are available as long as the checkbox ["Force file download in folders"](../../../manual_admin/administration/Login_Security.md#files) is not selected in the system administration. If it is selected, a click on the file name downloads the HTML file, with write access as well as with read-only access. With write access, you then open the file in the HTML editor in the 3-dot menu with "Edit".


## Subscribe to a folder {: #subscribe}

If you want to know when new files arrive in a folder, subscribe to the folder instead of checking again and again. Above the file list, click the bell icon to the right of the search field (on hover "Subscribe") and switch on "Subscribe" in the pop-up window. OpenOlat then notifies you of new files under [Subscriptions](../../personal_menu/Subscriptions.md) in the personal menu and, depending on your [settings](../../personal_menu/Settings.md) in the personal menu, by e-mail. The pop-up window also shows the changes of the last 7 days, 4 weeks or 6 months.

The bell icon appears in folders that offer a subscription, for example in the [course element "Folder"](../../learningresources/Course_Element_Folder.md).


## Menu at the top right {: #more_menu}

Commands for the whole folder are in the 3-dot menu on the right above the file list. Depending on your access and the setup of the folder, it contains:

- **WebDAV link** shows the address with which you connect the folder via [WebDAV](../Using_WebDAV.md) on your computer. The entry appears if WebDAV is switched on in OpenOlat.
- **Edit quota** defines how much storage space the folder may use. The entry is shown to anyone who may change the quota of this folder, for example administrators.
- **Update metadata** aligns the [metadata](#metadata) with the files that are in the folder.
- **Trash** opens the [trash](Folder_Trash.md), like the button of the same name on the left above the list.


## Metadata {: #metadata}

With the metadata you describe a file in more detail, lock it for others or see how often it was downloaded. You open the metadata in the 3-dot menu at the end of the line of a file with "Metadata". Anyone who may upload and edit files in the folder can edit them. Anyone who may only read in the folder sees them in a read-only view. What metadata is in general and how the search uses it is described under [General information on the search](../Search_General/index.md#metadata).

OpenOlat fills in some fields itself, and they cannot be changed, for example "Created by", "Size" and "Type". What the document contains, you describe in the fields "Title" and "Description". Further details about the document go into "Author" (the person who originally wrote the document), "Publisher", "Source", "Location", "Date of publication", "Pages" and "Language". If these fields are still empty, show them with "Insert additional metadata". If license management is switched on, you store the license of the document in the field "License".

**Lock file:** In the metadata of a file, select the option "Locked" in the field "Locked" so that other users can neither overwrite, delete nor move the file. Locked files show the label "Locked" with a lock in the column "File status" of the table view of the folder, see [File status](Folder_View.md#status). The person who set the lock removes it again: they select the option "Unlocked" in the field "Locked". This option does not exist for folders.

![File list of a folder, for the locked file the label Locked with a lock is marked in the column File status](../assets/search_general_folder_locked_file_v1_en.png){ class="shadow lightbox" title="File list of a folder · 2026.11.03" }

The field "External link to this resource" in the metadata shows a link with which you can also link directly to the file from outside OpenOlat. You copy it or pass it on as a QR code, see [Copy links and pass them on as a QR code](../Navigation.md#url_field).

**Number of views:** The field "Number of views" shows how often a file was downloaded from a folder. Despite its name, OpenOlat counts downloads, not the display in the browser. The number goes up by 1 when someone saves the file with "Download", downloads it as a ZIP file together with other files or with the whole folder, opens or copies it via [WebDAV](../Using_WebDAV.md) on their own computer, or clicks the file name and the file is downloaded. If the file opens for viewing in the browser or in an editor on click instead, for example a PDF or a Word document, the number stays the same. Other actions in the folder, such as "Zip" or "Send e-mail", do not change the number either.

OpenOlat counts every access, not every person: if the same person downloads a file three times, the number goes up by three, and downloads by owners and coaches count too. The field does not show when or by whom a file was downloaded. Read the number as a rough indication, not as a usage evaluation. How often a course element was opened, for example a course element "Folder", is shown in the [course statistics](../../learningresources/Statistics_Course.md) as a total without names.

Everyone who can open the metadata of a file sees the field, including participants. Anyone who may only read in the folder sees the metadata in a read-only view.

![Four ways increase the number of views by 1: download, download as ZIP, access via WebDAV and a click on the file name that downloads. Opening in the browser or editor does not count.](../assets/folder_metadata_number_of_views_v1_en.svg){ class="shadow lightbox" title="What increases the number of views · 2026.11.03" }

!!! info "Important"

    Whether a click on the file name downloads the file depends on the file format and on the configuration of your OpenOlat instance. A click downloads the file if OpenOlat can neither display the format in the browser nor open it in an editor. System administrators define which editors are available in the system administration: `Administration > External tools > Document editors`. HTML, JavaScript and SVG files as well as files whose type OpenOlat does not recognise are also downloaded on click if the checkbox ["Force file download in folders"](../../../manual_admin/administration/Login_Security.md#files) is selected in the system administration.


## Further information {: #further_information}

**Mentioned on this page**<br>
[Folder concept >](index.md)<br>
[User tools: File Hub >](../../personal_menu/File_Hub.md)<br>
[View folders >](Folder_View.md)<br>
[Content domain >](../Content_Domain.md)<br>
[Security >](../../../manual_admin/administration/Login_Security.md)<br>
[User tools: Subscriptions >](../../personal_menu/Subscriptions.md)<br>
[Personal Configuration: Settings >](../../personal_menu/Settings.md)<br>
[Course Element "Folder" >](../../learningresources/Course_Element_Folder.md)<br>
[Using WebDAV >](../Using_WebDAV.md)<br>
[Trash >](Folder_Trash.md)<br>
[General information on the search >](../Search_General/index.md)<br>
[Navigation >](../Navigation.md)<br>
[Course statistics >](../../learningresources/Statistics_Course.md)

**Further reading**<br>
[Folder types >](Folder_Types.md)<br>
[User tools: Media Center >](../../personal_menu/Media_Center.md)<br>
[External tools: Document editors >](../../../manual_admin/administration/External_Tools_Document_Editors.md)

[To the top of the page ^](#work_with_files)
