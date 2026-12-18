# Module Projects {: #module_projects}

In the system administration under `Administration > Modules > Projects`, system administrators can

* switch on the "Projects" module
* define in the section "Rights" who may create projects and project templates

![Switch Module "Projects" turned on, rights with All or Role based and the roles administrator, project manager and author, below it the roles and rights](assets/projects_admin_v1_de.png){ class="shadow lightbox" title="Projects module in the system administration" }

## Profile

Name | Projects
---------|----------
Available since | Release 18.0 (OO-6845)
Default setting | enabled
Controls | The "Projects" site in the main navigation: [Projects: Overview](../../manual_user/area_modules/Project_Overview/index.md)
Specialty / Note | On instances operated by frentix, the default setting may differ.

## Settings (activation of the module) {: #settings}

System administrators switch on the module with the switch Module "Projects" in the section "Settings". Projects can then be created.

## Authorizations {: #authorization}

As a system administrator, you determine under "Create projects and templates allowed for" whether all registered OpenOlat users ("All") or only specific roles ("Role based") are allowed to create new projects and project templates. With "Role based", you select the authorized roles under "Roles": administrator, project manager or author.

## Roles {: #roles}

As a system administrator, you see here, besides the authors, only the two organisation roles project manager and administrator, because these are roles that can act across several projects.

The other roles and their rights are determined in the respective project.

## Roles, cross-project {: #roles_cross_project}

**Project manager**

* Project managers can see, update and manage all projects, including their members.
* However, they do not see the "content" of the projects (appointments, files, to-dos, etc.).
* Besides the owners and the administrators, they are the people who can assign the leader role to others.
* They have access to the "Administration" tab in the projects area.

**Administrator**

* This means the organisation role administrator, not the system role system administrator, which opens the system administration. The role administrator has only limited access to projects. Administrators only have insight into a project if they are also a member of the project.
* Administrators can make themselves a member, but this is then logged. This is intended to curb abusive access.

## Roles, project-specific {: #roles_specific}

Within a project, various roles can be assigned that only apply to the respective project.

![Members management of a project with the expanded area Roles and rights, which shows for each project role what it may do in the project, with the members and with the objects](assets/projects_membersmanagement_roles_v2_en.png){ class="shadow lightbox" title="Roles and rights in the members management of a project · 2026.12.18" }

**Owner (Project owner)**

* The owner is the person who creates a new project.
* They have all write and read rights in the project, including the right to delete it.

**Leader (Project leader)**

* Like the owners, leaders have full write, read and delete rights within the project. Unlike the owners, however, they may not delete the entire project.

**Project office**

* Members of the project office are entrusted with organizational tasks and therefore have extensive write and delete rights, except for the project itself.
* This is a task/role in project management, however, the right to delete the entire project does not exist.


**Participant (Project team member)**

* The term "participant" shows the analogy to course participants.
* Participants can create appointments, to-dos, files, etc. (all object types in a project).
* For the members and for the entire project, however, they only have read rights.

**Business analyst / Supplier**

* Business analyst / Supplier is a role in project management that has permission to read, write, and delete objects. For the project itself and its members, only read access is granted.

**Sponsor / Client**

* Sponsor / Client is a role in project management.
* Sponsors are not operationally active and therefore only have read rights in OpenOlat.

**Steering committee**

* The steering committee is also known as Steering Committee, Steering Board, Steuerungsausschuss, Lenkungskreis, Steuerungskreis, Control Board or decision-making body.
* It is a role in project management.
* Members of the steering committee are not operationally active and therefore only have read rights in OpenOlat.

## Project members {: #project_members}

As a rule, the leaders add the project members, in the project's "Members management" with "Add members". (As a rule, the project leadership lies with the person who creates the new project.) At the same time, they assign each member a role in the project.

"Add members" opens a wizard. In its last step "E-mail notification" you decide whether the new project members receive an e-mail with the link to the project. External members receive a link with their invitation. After opening the link, a wizard guides them through the registration, see [External members](#external_members).

![Path to the members management: tab My projects, the opened project and, in the 3-dot menu at the top right, the entry Members management](assets/projects_membersmanagement_open_v2_en.png){ class="shadow lightbox" title="3-dot menu of a project in the My projects tab · 2026.12.18" }

![Member list of a project with the role of each member and the button Add members, with which the leaders take in further persons](assets/projects_membersmanagements_members_v2_en.png){ class="shadow lightbox" title="Members management of a project · 2026.12.18" }

## External members {: #external_members}

If people who are not registered as users in OpenOlat are also to work on the project, they can be invited as external members. By default, their usage period is limited to 180 days, see [External users](Guest_and_invitation.md#externals).

![Pulldown of the button Add members with the option Invite external members, with which persons without an OpenOlat account are invited](assets/projects_membersmanagement_add_external_v2_en.png){ class="shadow lightbox" title="Add members button in the members management of a project · 2026.12.18" }

!!! info "Important"

    "External member" is not a role. An external member can have every role in the project except owner. Only owners may delete the entire project, and this right stays reserved for registered OpenOlat users.


## Further information {: #further_information}

**Further reading**<br>
[Projects: Overview >](../../manual_user/area_modules/Project_Overview/index.md)<br>
[Projects - Administration >](../../manual_user/area_modules/Project_Admin.md)<br>
[Modules: Overview >](Modules/index.md)

[To the top of the page ^](#module_projects)
