# Module Role user to user {: #role_user_to_user}

## Profile

Name | Role user to user
---------|----------
Available since | Release 13.2 (OO-3305)
Default setting | enabled
Controls | Roles that link two people: [Self-defined roles and relations](../../manual_user/basic_concepts/Roles/index.md#relations)

## What is the "Role user to user" module for? {: #purpose}

If you want to link two persons in a fixed relationship, for example line manager and employee, you define the roles for it here. As a system administrator, you find the settings in the system administration under:<br>
`Administration > Modules > Role user to user`

![Path to the module via the entries Modules and Role user to user, on the right the selected checkbox, the button Add new role and the list of the created roles with their contra-roles](assets/modules_role_user_to_user_settings_v1_en.png){ class="shadow lightbox" title="Role user to user module in the system administration · 2026.12.22" }

If the checkbox "Role user to user" is selected, you create your own roles with "Add new role", each with a contra-role, for example line manager and employee or teacher and student. With "Rights" you define what the person in this role may see and do for the linked person. You then link two accounts in the user management in the tab "Relations" with one of these roles. The one person thereby receives these rights for the other, for example in coaching.

If the checkbox is not selected, the user management shows neither the tab "Relations" nor the menu [User roles](../usermanagement/Search_Users.md#user_roles).

## Further information {: #further_information}

**Mentioned on this page**<br>
[Roles and Rights: Which roles are available? >](../../manual_user/basic_concepts/Roles/index.md)<br>
[User search >](../usermanagement/Search_Users.md)

**Further reading**<br>
[Roles and Rights: Assign roles >](../../manual_user/basic_concepts/Assign_Roles.md)<br>
[Manage user settings >](../usermanagement/Configure_User.md)<br>
[Modules: Overview >](Modules/index.md)

[To the top of the page ^](#role_user_to_user)
