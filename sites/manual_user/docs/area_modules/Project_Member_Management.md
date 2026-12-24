# Projects: Member Management {: #member_management}

Project owners, project leaders and the project office add members to a project and manage them. Whoever creates a project for themselves is automatically its project owner.

You open the members management in the project via the 3-dot menu at the top right: `Projects > Segment "My projects" > Select project > 3-dot menu > "Members management"`.

![Path to the members management: segment My projects, the opened project and, in the 3-dot menu at the top right, the entry Members management](assets/project_member_management_open_v1_en.png){ class="shadow lightbox" title="3-dot menu of a project in the My projects segment · 2026.12.18" }

The members management shows all members with their role. Add further persons with the "Add members" button.

![Member list of a project with the role of each member and the button Add members, with which you take in further persons](assets/project_member_management_members_v1_en.png){ class="shadow lightbox" title="Members management page of a project · 2026.12.18" }

!!! info "Important"

    The segment "Administration" in the Projects area is visible to administrators and project managers.

[To the top of the page ^](#member_management)

---


## External members {: #external}

If people who are not registered as users in OpenOlat are also to work on the project, invite them as external members: in the members management, select the option "Invite external members" in the pulldown of the "Add members" button. The invited person receives an e-mail with a link. When they open the link, a wizard first guides them through the registration, after which they are logged in. By default, their account is valid for 180 days from the day of the invitation.

![Pulldown of the button Add members with the option Invite external members, with which you invite persons without an OpenOlat account](assets/project_member_management_invite_external_v1_en.png){ class="shadow lightbox" title="Add members button in the members management of a project · 2026.12.18" }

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
|**Project manager**                                        | create, edit, close, delete, segment "Administration" in the Projects area      | sees no content | create, edit, delete, can assign leadership role | create, edit, delete  |
|**Administrator**                                         | create, edit, close, delete, segment "Administration" in the Projects area      | only has insight into a project if also a member*       | create, edit, delete, can assign leadership role | create, edit, delete  |


*Administrators can make themselves members, but this is recorded. This way, abusive access is to be curbed.

[To the top of the page ^](#member_management)

---


## Further information {: #further_information}

[Projects: Overview >](Project_Overview/index.md)<br>
[Projects - Administration >](Project_Admin.md)<br>
[Module Projects >](../../manual_admin/administration/Modules_Projects.md)

[To the top of the page ^](#member_management)

