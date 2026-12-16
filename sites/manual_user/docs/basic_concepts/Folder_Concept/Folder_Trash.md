# Trash {: #paper_basket}

If you have deleted a file by mistake, you get it back from the trash. Whatever you delete in a folder, OpenOlat first moves to the trash of this folder. When you delete, a message confirms that the file or folder goes to the trash and can be restored from there. [:octicons-tag-16:{ title="from Release 19.0 (OO-7541)" }](https://track.frentix.com/issue/OO-7541){:target="_blank"}


## Open the trash {: #open_trash}

You open the trash with the button "Trash" on the left above the file list or with the entry of the same name in the [3-dot menu on the right above the file list](Folder_Files.md#more_menu). Both ways are open to everyone who may delete files in the folder on its top level, that is where the bread-crumb navigation begins. Access rights are assigned by whoever sets up the folder, in the course element "Folder" for example under ["User rights"](../../learningresources/Course_Element_Folder.md#user_rights).

The trash shows all deleted files and folders of this folder, including those deleted by other persons. Who deleted what and when is shown in the table view in the columns "Deleted by" and "Deleted on". The tile view only shows for each entry when and by whom it was last changed. If the two columns are missing in the table view, show them using the gear in the window "Displayed columns", or choose "Reset" there.


## Restore deleted items {: #restore}

In the trash, select "Restore" in the 3-dot menu of an entry. To restore several entries at once in the table view, select the checkboxes at the beginning of the lines and choose "Restore" above the list.

In the following window, you choose the folder the files return to and confirm with "Restore". If you restore a single line, the original folder is preselected if it still exists.

You must be allowed to upload files in the chosen folder. If the folder is full because the permitted storage space (quota) is reached, OpenOlat cannot restore all files and reports this.


## Delete permanently {: #delete_permanently}

With "Delete permanently" you remove entries from the trash immediately, in the 3-dot menu of a line or for selected entries above the list. After that, they can no longer be restored. You may permanently delete entries that you uploaded or created yourself. Depending on the folder, other persons may do this for all entries, in the course element "Folder" for example the owners of the course.


## How long deleted files stay in the trash {: #retention}

In the trash, a note above the list states after how many days OpenOlat permanently deletes the files and folders. After that, they can no longer be restored. System administrators define the number of days in the system administration: `Administration > Core configuration > Files and folders`, see [Files and folders](../../../manual_admin/administration/Files_and_Folders.md#files_and_folders_configuration_trash). The default is 30 days. If the note is missing, OpenOlat does not delete the entries in the trash automatically.


## Further information {: #further_information}

**Mentioned on this page**<br>
[Files in folders >](Folder_Files.md)<br>
[Course Element "Folder" >](../../learningresources/Course_Element_Folder.md)<br>
[Files and folders >](../../../manual_admin/administration/Files_and_Folders.md)

**Further reading**<br>
[Folder concept >](index.md)<br>
[View folders >](Folder_View.md)

[To the top of the page ^](#paper_basket)
