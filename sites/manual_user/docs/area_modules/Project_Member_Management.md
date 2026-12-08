# Projects: Member Management {: #member_management}

The project members are usually made project members by the project owner. (As a rule, project management lies with the person who creates the new project.)

You open the members management in the project via the 3-dot menu at the top right: `Projects > Tab "My projects" > Select project > 3-dot menu > "Members management"`.

![Entry Members management in the 3-dot menu at the top right of the cockpit of a project](assets/projekte_mitgliederverwaltung_aufrufen_v1_de.png){ class="shadow lightbox" title="3-dot menu in the cockpit of a project" }

![Member list with roles and the button Add members on the Members management page of a project](assets/projekte_mitgliederverwaltung_v1_de.png){ class="shadow lightbox" title="Members management page of a project" }

!!! info "Important"

    Only administrators and project managers can see the "Administration" tab in the Projects area. Project owners do not see it.

[To the top of the page ^](#member_management)

---


## External members {: #external}

If people who are not registered as users in OpenOlat are also to work on the project, invite them as external members: in the members management, select the option "Invite external members" in the pulldown of the "Add members" button. The invited person receives an e-mail with a link. When they open the link, a wizard first guides them through the registration, after which they are logged in. Their account is valid for a maximum of 180 days from the day of the invitation.

![Option Invite external members in the pulldown of the button Add members on the Members management page](assets/projekte_mitgliederverwaltung_externe_einladen_v1_de.png){ class="shadow lightbox" title="Add members button in the members management" }

!!! info "Important"

    "External member" is not an OpenOlat role. An external member can have all roles except owner (role that can be used to delete the whole project).

[To the top of the page ^](#member_management)

---


## Roles {: #roles}

|    | Project| Objects in project | Manage members | Manage external members |
| ------------------------------------------------------------- | :--------------: | :--------------: | :--------------: | :--------------: |
|                                                                                       |
|**Owner (project owner)** | create, edit, close, delete | create, edit, delete | create, edit, delete, can assign leadership role | create, edit, delete |
|**Leader (project leader)**| edit, close | create, edit, close, delete | create, edit, delete, can assign leadership role | create, edit, delete |
|**Project office** | edit, close | create, edit, delete | create, edit, delete, can assign leadership role | create, edit, delete |
|**Participant (project collaborator)**              | read only | create, edit, delete own            | :material-cancel: |     :material-cancel:    |
|**Business analyst / Supplier**         | read only           | create, edit, delete own | :material-cancel:| :material-cancel: |
|**Sponsor / Client**          | read only           | read only | :material-cancel: | :material-cancel: |
|**Steering committee**         | read only          | read only | :material-cancel:| :material-cancel: |
| Roles that can act across multiple projects:                                                                                                   |
|**Project manager**                                        | create, edit, close, delete, tab "Administration" in the Projects area      | sees no content | create, edit, delete, can assign leadership role | create, edit, delete  |
|**Administrator**                                         | create, edit, close, delete, tab "Administration" in the Projects area      | only has insight into a project if also a member*       | create, edit, delete, can assign leadership role | create, edit, delete  |


*Administrators can make themselves members, but this is recorded. This way, abusive access is to be curbed.

[To the top of the page ^](#member_management)

---


## Further information {: #further_information}

[Projects: Overview >](Project_Overview/index.md)<br>
[Projects - Administration >](Project_Admin.md)<br>
[Module Projects >](../../manual_admin/administration/Modules_Projects.md)

[To the top of the page ^](#member_management)

