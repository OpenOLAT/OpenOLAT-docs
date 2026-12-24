# How can I transfer files using WebDAV? {: #webdav}

## What is WebDAV?

WebDAV means "Web-based Distributed Authoring and Versioning"; it is an open
standard to transfer files online. OpenOlat supports this protocol and thus
helps you to easily transfer files from your computer to OpenOlat folders.

!!! info "Advantages of WebDAV"

    Without WebDAV it is only possible to upload files in OpenOlat by means of
    ordinary upload forms. You can either select each single file separately or
    several zipped files at once.

    With WebDAV, however, you can conveniently copy several files or complete folder structures from your computer into OpenOlat folders, e.g. into the storage folder of a course.

## Which OpenOlat folders can be accessed with WebDAV?

Not all folders and files of an OpenOlat installation can be accessed from outside with WebDAV. Only the folders listed below are WebDAV-compatible folders.

For every course, group and folder you create in OpenOlat, OpenOlat automatically provides the matching WebDAV folder. You can access the following OpenOlat folders:

  * [Personal files](../../manual_user/personal_menu/File_Hub.md#personal_files) (all users)
  * [Folders of groups](../../manual_user/groups/Using_Group_Tools.md) (group members)
  * [Storage folders of courses](../../manual_user/learningresources/Storage_folder.md) (course owners only)
  * [Course element "Folder"](../../manual_user/learningresources/Course_Element_Folder.md) (course members)
  * [Resource folders](../../manual_user/learningresources/Course_Settings_Options.md) (owners and coaches of the learning resource, participants read-only)

Who is allowed to upload files via WebDAV in the respective folders depends on the rights in the respective folder, for example on whether participants may upload files in the course element "Folder".

## What conditions do I have to create?

Microsoft Windows, macOS, iOS, Android and Linux usually support WebDAV for
drag&drop file transfer. In addition, several software packages have WebDAV
implemented directly into the software (e.g. Microsoft Office).

In order to get access to a folder in OpenOlat via WebDAV you need:

  * WebDAV link: You find this link under `Personal menu > Settings > Segment "WebDAV"` or in a folder in the menu with the three dots under "WebDAV link"
  * Your OpenOlat username, alternatively the stored email address
  * Your OpenOlat password or, if you do not have one, a WebDAV password of its own (see note below).

!!! info "Note to Shibboleth and Cloud login"

    If you access OpenOlat via Shibboleth or a Cloud login, set up your WebDAV password in the settings in the personal menu:<br>
    `Personal menu > Settings > Segment "WebDAV" > Button "Set password"`<br>
    If you already have an OpenOlat password, use it for the WebDAV access.


## WebDAV Connection Setup

??? abstract "Windows 10 (also 7 + 8)"

    1. Start the Windows Explorer.
    2. Right-click on "This PC".
    3. Select "Map network drive".
    4. Choose a letter for the drive.
    5. At the very bottom, select the option "Connect to a website that you can use to store your documents and pictures".
    6. Click on "Next".
    7. Select "Choose a custom network location".
    8. Click on "Next".
    9. Enter the WebDAV link.
    10. Click on "Next".
    11. Now enter your OpenOlat username or the stored email address and your password.
    12. Click on "Finish".

??? abstract "Windows Vista"

    1. Click on "Computer" in the start menu.
    2. Click on "Assign network drive" in the menu bar (via "Further commands").
    3. Select at the bottom the option "Connecting to website."
    4. Click on "Next."
    5. Check the option "Select user defined network source."
    6. Click on "Next."
    7. Indicate your WebDAV link as internet or network address.
    8. Click on "Next."
    9. Indicate your OpenOlat username or the stored email address and password.
    10. You can then insert a name for your WebDAV connection.
    11. Click on "Finish."

??? abstract "Mac"

    1. Open the menu "Go to" in the Finder and then "Connecting to server..." Indicate your WebDAV link.
    2. Provide your OpenOlat username or the stored email address and password.
    3. Click on "OK."

??? abstract "Linux"

    There are three possibilities for Linux users:

    1. KDE Plasma: in Dolphin insert in the path webdavs:// + WebDAV-link. You will be asked for username and password. If the path is not shown, it can be activated with F6 any time. Example: <webdavs://www.olat.uzh.ch/olat/webdav/>.
    2. Gnome: `davs:// + username or email address + @` \+ WebDAV link. Example: `davs://jdoe@www.olat.uzh.ch/olat/webdav/`.
    3. FUSE: WebDAV directories can be mounted directly into the file system (also compatible to OSX; for more information please go to the [FUSE website](http://fuse.sourceforge.net "FUSE website")).

??? abstract "Alternative"

    Beside the described methods in "WebDAV Connection Setup" a WebDAV client can
    be used alternatively. Depending on the setting, especially for Windows in
    connection to Citrix, such a client can work more stably than the direct
    WebDAV connection. In the following some examples for WebDAV clients:

    * Windows: Cyberduck, WinSCP
    * Mac: Cyberduck, Commander One


## Now you have access to these folders

If you have setup the connection successfully a directory will be opened on
your computer containing the following sub-directories:

  *  **coursefolders**: storage folders and course elements "Folder" of all courses you own or are a member of. Only its owners see the storage folder of a course. All other members find the course elements "Folder" of the course here.

    * `_other`: This folder only appears if system administrators have switched on the option "Group courses by semester terms" or "Group courses by CPL elements" in the system administration: `Administration > Core configuration > WebDAV`. Semester terms are the [time periods](../../manual_admin/administration/Modules_Time_Period.md) a course can carry as its execution period. CPL elements are the elements of the [Course Planner](../../manual_user/area_modules/Course_Planner/index.md). In this folder all courses which are not assigned to a semester term or to a CPL element can be found.

    * `_finished`: This folder only appears if neither of these two options is switched on. In this folder you find all courses with the status "Finished", whether a person set the status or the [course life cycle](../../manual_admin/administration/Automatic_Course_Lifecycle.md) did. These are the courses that appear in the menu Courses in the tab "Finished".

    ![Marked option Group courses by semester terms, here switched off](assets/webdav_group_courses_by_semester_terms_v1_en.png){ class="shadow lightbox" title="Page WebDAV access in the Core configuration" }

  *  **groupfolders**: all groups you are enrolled in and whose folders you have access to.
  *  **home**: your Personal files with the sub-folders "private" and "public". Other persons see the content of "public" read-only on your visiting card under "Folder".
  *  **sharedfolders**: all resource folders you own or may access as a participant. Owners and coaches get read and write rights, participants only read rights.


!!! info "To consider"

    * Depending on the operating system (especially Windows), documents larger than 50 MB cannot be opened via WebDAV.
    * Every folder has a quota, i.e. a maximum storage space. It also applies when you upload via WebDAV.
    * File names are limited to 100 characters.
    * File names must not contain several spaces in a row.
    * If an error message appears, check the points above and whether the quota has been exceeded, especially if you uploaded several files together.

## Further information {: #further_information}

**Mentioned on this page**<br>
[User tools: File Hub >](../../manual_user/personal_menu/File_Hub.md)<br>
[Group tools >](../../manual_user/groups/Using_Group_Tools.md)<br>
[Storage folder >](../../manual_user/learningresources/Storage_folder.md)<br>
[Course Element "Folder" >](../../manual_user/learningresources/Course_Element_Folder.md)<br>
[Course Settings - Tab Options >](../../manual_user/learningresources/Course_Settings_Options.md)<br>
[FUSE website >](http://fuse.sourceforge.net)<br>
[Module Time periods >](../../manual_admin/administration/Modules_Time_Period.md)<br>
[Course Planner: Overview >](../../manual_user/area_modules/Course_Planner/index.md)<br>
[Automatic Course Life Cycle >](../../manual_admin/administration/Automatic_Course_Lifecycle.md)

**Further reading**<br>
[Using WebDAV >](../../manual_user/basic_concepts/Using_WebDAV.md)<br>
[Personal Configuration: Settings >](../../manual_user/personal_menu/Settings.md)<br>
[WebDAV >](../../manual_admin/administration/WebDAV.md)

[To the top of the page ^](#webdav)
