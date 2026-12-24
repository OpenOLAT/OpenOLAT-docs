# Module Projects {: #module_projects}

## Profile

Name | Projects
---------|----------
Available since | Release 18.0 (OO-6845)
Default setting | enabled
Controls | The "Projects" site in the main navigation: [Projects: Overview](../../manual_user/area_modules/Project_Overview/index.md)

## What is the "Projects" module for? {: #purpose}

In the "Projects" site, users document their projects, for example with appointments, files and to-dos. With this module, system administrators switch on the site and define in the section "Rights" who may create projects and project templates. You find it in the system administration under:<br>
`Administration > Modules > Projects`

![Path to the Projects module via the entries Modules and Projects, on the right the switch Module "Projects" and the rights with the roles that may create projects and templates](assets/projects_admin_v2_en.png){ class="shadow lightbox" title="Projects module in the system administration · 2026.12.22" }

## Settings (activation of the module) {: #settings}

System administrators switch on the module with the switch Module "Projects" in the section "Settings". Projects can then be created.

## Authorizations {: #authorization}

As a system administrator, you determine under "Create projects and templates allowed for" whether all registered OpenOlat users ("All") or only specific roles ("Role based") are allowed to create new projects and project templates. With "Role based", you select the authorized roles under "Roles": administrator, project manager or author.

## Roles {: #roles}

As a system administrator, you see here, besides the authors, only the two organisation roles project manager and administrator, because these are roles that can act across several projects.

The other roles and their rights are determined in the respective project.

## Roles, cross-project {: #roles_cross_project}

**Project manager**

* Project managers can see, update and manage all projects, including their members. The "content" of the projects (appointments, files, to-dos, etc.) is reserved for the project members.
* Like owners, leaders, the project office and administrators, they can assign the leader role to others.
* They have access to the segment "Administration" in the projects area.

**Administrator**

* This means the organisation role administrator; the system administration, by contrast, is opened by the system role system administrator. The role administrator has only limited access to projects. Administrators only have insight into a project if they are also a member of the project.
* Administrators can make themselves a member, but this is then logged. This is intended to curb abusive access.

## Roles, project-specific {: #roles_specific}

Within a project, various roles can be assigned that only apply to the respective project. The roles differ in their rights for the project itself, for the members and for the objects of the project: appointments, to-dos, decisions, files, notes and milestones.

![Members management of a project with the expanded area Roles and rights, which shows for each project role what it may do in the project, with the members and with the objects](assets/projects_membersmanagement_roles_v2_en.png){ class="shadow lightbox" title="Roles and rights in the members management of a project · 2026.12.18" }

**Owner (Project owner)**

* The owner is the person who creates a new project. The role can be assigned to further members.
* Owners have all rights in the project. They edit the project, manage the members, can create, edit and delete all objects and, as the only project role, can delete the entire project.

**Leader (Project leader)**

* Leaders have the same rights as the owners, except for deleting the entire project. They edit the project, manage the members and can create, edit and delete all objects.

**Project office**

* Members of the project office take on organizational tasks and have the same rights as the leaders. They edit the project, manage the members and can create, edit and delete all objects.

**Participant (Project team member)**

* Participants can create objects, edit all objects and delete the ones they created themselves. They can read the project and the members.
* The term "participant" shows the analogy to course participants.

**Business analyst / Supplier**

* Business analysts / suppliers have the same rights as the participants. They can create objects, edit all objects and delete the ones they created themselves. They can read the project and the members.

**Sponsor / Client**

* Sponsors / clients follow the project without working on it operationally. They can read the project, the members and all objects.

**Steering committee**

* Members of the steering committee have the same rights as the sponsors / clients. They can read the project, the members and all objects.
* The steering committee is also known as Steering Committee, Steering Board, Steuerungsausschuss, Lenkungskreis, Steuerungskreis, Control Board or decision-making body.

## Project members {: #project_members}

As a rule, the leaders add the project members, in the project's "Members management" with "Add members". They open the "Members management" in the opened project via the 3-dot menu at the top right. (As a rule, the project leadership lies with the person who creates the new project.) At the same time, they assign each member a role in the project.

![Path to the members management: segment My projects, the opened project and, in the 3-dot menu at the top right, the entry Members management](assets/projects_membersmanagement_open_v2_en.png){ class="shadow lightbox" title="3-dot menu of a project in the segment My projects · 2026.12.18" }

"Add members" opens a wizard. In its last step "E-mail notification" you decide whether the new project members receive an e-mail with the link to the project. External members receive a link with their invitation. After opening the link, a wizard guides them through the registration, see [External members](#external_members).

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
