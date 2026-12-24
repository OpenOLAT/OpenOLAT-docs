# SharePoint / OneDrive {: #sharepoint_onedrive}

!!! info "frentix customers"

    For frentix customers, their customer advisor at frentix takes care of the activation.

With the integration, users get files from SharePoint and OneDrive into OpenOlat and store files from OpenOlat there. For getting files, the buttons "SharePoint" and "OneDrive" appear in the dialog "Add files", for example in folders in the File Hub, in the Media Center, in projects and in comments. For storing files, they appear when copying a file from OpenOlat, for SharePoint with the field "[Upload](#upload)" switched on.


## SharePoint [:octicons-tag-16:{ title="from Release 19.0.0 (OO-7510)" }](https://track.frentix.com/issue/OO-7510){:target="_blank"} {: #sharepoint}

SharePoint uses the app at Microsoft that is registered for the cloud login "Microsoft Azure Active Directory", see [Cloud login: Microsoft Azure Active Directory](Login_Cloud_Login.md#azure). The login with the Microsoft account (single sign-on, SSO) and Microsoft Teams run via the same app. On the login page of OpenOlat, this cloud login is called "Microsoft Azure AD". At Microsoft, you find the service under the name Microsoft Entra ID.


### Requirements

The prerequisite for SharePoint is the login via "Microsoft Azure AD": OpenOlat accesses the files with the Microsoft account of the logged-in person. SharePoint and OneDrive therefore only appear for persons who have logged in via "Microsoft Azure AD". Anyone who otherwise logs in with the user name and password of OpenOlat selects "Microsoft Azure AD" on the login page for this.

The administration of your tenant at Microsoft sets up the app at Microsoft, including the permissions for SharePoint and OneDrive. The tenant is the Microsoft 365 environment of your organisation.


### Configuration sequence

For the integration, you exchange four details with the administration of your tenant. From Microsoft you receive "Client ID", "Client secret" and "Directory (tenant) ID" and enter them in OpenOlat. From OpenOlat, the "Redirect URI" goes to Microsoft, the address to which Microsoft sends a person back after the login.

1. Have OpenOlat registered as an app at Microsoft. You then receive the "Client ID", the identifier of this app, and the "Directory (tenant) ID", the identifier of your tenant, see [Cloud login: Microsoft Azure Active Directory](Login_Cloud_Login.md#azure).
2. Pass on the "Redirect URI" so that it is entered in the app at Microsoft. OpenOlat shows it from the start in the system administration under `Administration > Login > Cloud login` in the section "Login via OAuth, cloud services and social providers". A click in the field selects the address for copying. Every installation of OpenOlat has its own redirect URI. If you connect a test and a production instance, pass on both addresses, see [Cloud login: Enter the redirect URI at Microsoft](Login_Cloud_Login.md#azure_redirect_uri).
3. Have the client secret for OpenOlat created at Microsoft. With it and the "Client ID", OpenOlat identifies itself at Microsoft. In OpenOlat, the field for it is called "Client secret", see [Cloud login: Create the client secret at Microsoft](Login_Cloud_Login.md#azure_client_secret).
4. In OpenOlat, add the entry "Microsoft Azure Active Directory" under `Administration > Login > Cloud login` via the menu "More actions", see [Cloud login: Add identity provider](Login_Cloud_Login.md#add_provider).
5. In the new section, enter the mandatory fields "Client ID" and "Client secret". Also enter the "Directory (tenant) ID" so that only persons of your tenant can log in. This field is optional: if it stays empty, the login is open to all persons with a Microsoft 365 account, see [Cloud login: Look up the tenant at Microsoft](Login_Cloud_Login.md#azure_tenant). Then click "Save".
6. Log in to OpenOlat yourself via "Microsoft Azure AD". The search for sites in the next step runs with this account. If the email address or login name matches, OpenOlat links the login to your existing account, and you keep your roles, see [Cloud login: First login and new accounts](Login_Cloud_Login.md#first_login).
7. Under `Administration > External tools > Microsoft SharePoint / OneDrive`, switch on the module and "SharePoint" and add the sites (at Microsoft "SharePoint sites") that persons are to see, see [Configuration of Microsoft SharePoint integration](#sharepoint_config).

If the module "Microsoft Teams" is switched on as well, permissions for Teams are added. OpenOlat requests them itself at the login via "Microsoft Azure AD", see [Microsoft Teams module: Prerequisites](Teams_module.md#prerequisites).

!!! tip "Tip"

    With "Office for the web", your users edit Word, Excel and PowerPoint files directly in the browser. It has its own configuration, independent of the app from the cloud login. You switch it on in the system administration under `Administration > External tools > Document editors > Segment "Office for the web"`, see [External tools: Document editors](External_Tools_Document_Editors.md).


### Configuration of Microsoft SharePoint integration {: #sharepoint_config}

In the configuration, you define who uses SharePoint and OneDrive in OpenOlat and which sites and files appear. You find it in the system administration under:<br>
`Administration > External tools > Microsoft SharePoint / OneDrive`

The fields appear step by step. If the module is switched on, "SharePoint", "OneDrive" and "List of excluded labels" appear. If "SharePoint" is switched on as well, "Upload", "Enable SharePoint for…", "List of allowed sites and drives" and "List of excluded sites and drives" appear. All changes take effect only when you click "Save".

![Module, SharePoint, Upload and OneDrive highlighted: here you switch on the module, SharePoint and OneDrive individually](assets/sharepoint_config_v2_en.png){ class="shadow lightbox" title="Microsoft SharePoint / OneDrive page in the system administration · 2026.12.23" }

#### Module "Microsoft SharePoint / OneDrive" {: #module_enabled}

Switches the connection to Microsoft on or off for the whole instance. If the module is switched off, OpenOlat shows neither the button "SharePoint" nor the button "OneDrive", and the other fields are hidden. If you save with the module switched off, OpenOlat also saves "SharePoint", "Upload" and "OneDrive" as switched off. After switching the module on again, you therefore switch these fields on again. The lists of sites and of exclusions are kept.

#### SharePoint {: #sharepoint_enabled}

Shows the button "SharePoint" in the dialog "Add files". It is visible to persons whose role is checked under "Enable SharePoint for…" and who have logged in via "Microsoft Azure AD". The login of the current session counts. Under "SharePoint", the sites and document libraries from the "List of allowed sites and drives" appear.

#### Upload [:octicons-tag-16:{ title="from Release 19.1.0 (OO-7855)" }](https://track.frentix.com/issue/OO-7855){:target="_blank"} {: #upload}

With the checkbox "Allow upload of files in SharePoint", OpenOlat also offers SharePoint as a target when a person copies a file from OpenOlat, for example in a folder with "Copy to...". Without the checkmark, SharePoint serves only as a source in the dialog "Add files". Whether saving to a site works depends on the permission of the person at Microsoft and only shows when they try.

#### OneDrive {: #onedrive_enabled}

Shows the button "OneDrive" with the personal OneDrive of the person. It is visible to all persons who have logged in via "Microsoft Azure AD". They get files from OneDrive and store files there, independently of the field "Upload".

#### Enable SharePoint for… {: #roles}

Defines which roles use SharePoint: "System administrator", "Administrator", "Learning resource manager", "Author" and "User". One of the checked roles is enough. By default, "Administrator", "Learning resource manager" and "Author" are checked. What counts are the roles of the person in OpenOlat, not their role in a course. If you check "Author", for example, and leave "User" unchecked, authors use SharePoint, while participants with the role "User" alone do not. A person with both roles uses SharePoint, because one checked role is enough. The selection applies to SharePoint; OneDrive is open to all logged-in persons.

#### List of allowed sites and drives {: #allowed_sites}

Defines which content persons see under "SharePoint". A site (at Microsoft "SharePoint site") contains one or more document libraries. A drive is such a document library. If a site is in the list without a drive, all its document libraries appear. If individual drives of a site are in the list, only these appear. Content appears under "SharePoint" only when the list has at least one entry.<br>
The list is a table with one row per site or drive. Two columns have the same heading "Site name": the first shows the display name of the site, the second its technical name at Microsoft. "Drive name" shows the name of the document library. If this cell is empty, the whole site with all its document libraries is in the list. The columns "Site ID" and "Drive ID" are hidden by default.<br>
You add new entries with the button "Add sites or drives", see [Add sites or drives](#add_sites_or_drives). With "Remove" in the row and a confirmation, you take a site or a drive out of the list again.

#### List of excluded sites and drives {: #excluded_sites}

Hides document libraries of the allowed sites by their name. Enter one name per line. In all allowed sites, OpenOlat hides every document library whose name matches an entry exactly. Upper and lower case do not matter. If several sites have a document library with the same name, it therefore disappears everywhere. If the exclusion is meant for one site only, add only the drives you want of this site to the "List of allowed sites and drives" instead.

#### List of excluded labels {: #excluded_labels}

Keeps confidential documents out of OpenOlat. Enter the displayed name of one Microsoft [sensitivity label](https://learn.microsoft.com/en-us/purview/sensitivity-labels) per line, for example "Highly Confidential". In SharePoint and OneDrive, OpenOlat hides files and folders that carry a sensitivity label with this name at Microsoft, provided the label applies protection settings, such as encryption.

### Add sites or drives {: #add_sites_or_drives}

With a search, you select the sites and document libraries ("drives") that persons see under "SharePoint". The search runs with the Microsoft account you are logged in with. Therefore log in via "Microsoft Azure AD" beforehand. If you are logged in with user name and password, log out and log in again on the login page via "Microsoft Azure AD". How this login is linked to your existing account is described under [Cloud login: First login and new accounts](Login_Cloud_Login.md#first_login).

Under `Administration > External tools > Microsoft SharePoint / OneDrive`, click "Add sites or drives" at "List of allowed sites and drives". In the dialog "Search sites and drives", enter a search term, for example the name of the site, and click the magnifying glass. The sites found appear as a tree, with their document libraries below each site. Select the sites or document libraries you want and click "Add sites or drives" in the dialog.

![Search for "Schulung": the site found is selected, its document library below can be selected individually](assets/sharepoint_search_sites_v1_en.png){ class="shadow lightbox" title="Search sites and drives dialog in the system administration · 2026.12.24" }

A selected site brings all its document libraries, a selected document library only itself. If the list contains a site and also individual document libraries of it, only these document libraries appear. Finally, click "Save" in the configuration so that the new entries take effect.

If you are logged in without "Microsoft Azure AD", OpenOlat shows the warning "You need to log in with Microsoft Azure to search through SharePoint's sites and drives." instead of the dialog. If the search fails at Microsoft, OpenOlat reports "SharePoint cannot process the search request." The cause is then in the log file of OpenOlat.

---

## OneDrive {: #onedrive}

You set up OneDrive in the same way as SharePoint: with the same app at Microsoft and the same login via "Microsoft Azure AD". In the module "Microsoft SharePoint / OneDrive", you switch on "OneDrive" for this, see [OneDrive](#onedrive_enabled).

Under "OneDrive", every person sees their own OneDrive. It is open to all persons who have logged in via "Microsoft Azure AD", without role selection and without a list of sites. They store files there independently of the field "Upload". The "List of excluded labels" also applies to OneDrive, see [List of excluded labels](#excluded_labels).

## Further information {: #further_information}

**Mentioned on this page**<br>
[Cloud login >](Login_Cloud_Login.md)<br>
[External tools: Document editors >](External_Tools_Document_Editors.md)<br>
[Microsoft Teams module >](Teams_module.md)<br>
[Microsoft: Learn about sensitivity labels >](https://learn.microsoft.com/en-us/purview/sensitivity-labels)

**Further reading**<br>
[User tools: File Hub >](../../manual_user/personal_menu/File_Hub.md)<br>
[User tools: Media Center >](../../manual_user/personal_menu/Media_Center.md)

[To the top of the page ^](#sharepoint_onedrive)
