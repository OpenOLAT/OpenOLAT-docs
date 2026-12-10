---
title: Roles
description: Accounts and organisation. Before you start, you clarify how your organisation is structured and who gets which role.
---

<!-- Generiert von bin/gen_authoring_path.py aus bin/admin_path_views.yaml. Nicht von Hand bearbeiten. -->

<nav class="oo-mh-trail" aria-label="Introduction for administrators" markdown="1">

1. [System](einrichten.md)
1. [Access](zugang.md)
1. [Roles](rollen.md){ aria-current="page" }
1. [Modules](module.md)
1. [Assess and connect](anbinden.md)

</nav>

# Roles {: #rollen}

<p class="oo-mh-sub">Accounts and organisation</p>

Before you start, you clarify how your organisation is structured and who gets which role. Every account belongs to an organisation. The system role System administrator configures the installation, the organisation role Administrator manages the organisation. The roles User manager and Roles manager share the work on accounts, authors build courses.

## Terms of this station {: #terms}

<div class="oo-mh-terms" markdown>

<div class="oo-mh-term" markdown>

<p class="oo-mh-kind">Role</p>

### System administrator {: #roles_role_sysadmin}

A system role. It opens the Administration area and thereby the system configuration.

??? note "System administrator in detail"

    A system role. It opens the Administration area and thereby the system configuration. It grants no rights on objects: without an additional organisation role a system administrator sees neither courses nor accounts.

    **German:** Systemadministrator:in

    [Read in the manual](../../manual_user/basic_concepts/Roles/index.md) · [Ask Sophia](?sophia=What%20is%20%22System%20administrator%22%20in%20OpenOlat%20and%20how%20do%20I%20set%20it%20up%3F)

</div>

<div class="oo-mh-term" markdown>

<p class="oo-mh-kind">Role</p>

### Administrator {: #roles_role_administrator}

An organisation role that unites all administrative roles of one organisation.

??? note "Administrator in detail"

    An organisation role that unites all administrative roles of one organisation. It is the superuser of that organisation. Its reach ends at its own organisation and its sub-organisations; it does not act system-wide and does not open the system configuration.

    **German:** Administrator:in

    [Read in the manual](../../manual_user/basic_concepts/Roles/index.md) · [Ask Sophia](?sophia=What%20is%20%22Administrator%22%20in%20OpenOlat%20and%20how%20do%20I%20set%20it%20up%3F)

</div>

<div class="oo-mh-term" markdown>

<p class="oo-mh-kind">Role</p>

### User manager {: #roles_role_usermanager}

An administrative organisation role. It manages the accounts of its own organisation: create, edit, import, block and delete.

??? note "User manager in detail"

    An administrative organisation role. It manages the accounts of its own organisation: create, edit, import, block and delete.

    **German:** Benutzerverwalter:in

    [Read in the manual](../../manual_user/basic_concepts/Roles/index.md) · [Ask Sophia](?sophia=What%20is%20%22User%20manager%22%20in%20OpenOlat%20and%20how%20do%20I%20set%20it%20up%3F)

</div>

<div class="oo-mh-term" markdown>

<p class="oo-mh-kind">Role</p>

### Role manager {: #roles_role_rolesmanager}

An administrative organisation role. It grants and withdraws roles on the accounts of its own organisation.

??? note "Role manager in detail"

    An administrative organisation role. It grants and withdraws roles on the accounts of its own organisation.

    **German:** Rollenverwalter:in

    [Read in the manual](../../manual_user/basic_concepts/Roles/index.md) · [Ask Sophia](?sophia=What%20is%20%22Role%20manager%22%20in%20OpenOlat%20and%20how%20do%20I%20set%20it%20up%3F)

</div>

<div class="oo-mh-term" markdown>

<p class="oo-mh-kind">Role</p>

### Author {: #roles_role_author}

An organisation role. It allows learning resources to be created in the authoring area.

??? note "Author in detail"

    An organisation role. It allows learning resources to be created in the authoring area. Authors manage their own resources, not those of the organisation.

    **German:** Autor:in

    [Read in the manual](../../manual_user/basic_concepts/Roles/index.md) · [Ask Sophia](?sophia=What%20is%20%22Author%22%20in%20OpenOlat%20and%20how%20do%20I%20set%20it%20up%3F)

</div>

<div class="oo-mh-term" markdown>

<p class="oo-mh-kind">Concept</p>

### Organisation {: #platform_organisation}

A unit in the structure of the platform, for example a school, an institute or a department.

??? note "Organisation in detail"

    A unit in the structure of the platform, for example a school, an institute or a department. Organisations are hierarchical, carry the roles of their members and limit what administrative roles can reach.

    **German:** Organisation

    [Read in the manual](../administration/Modules_Organisations.md) · [Ask Sophia](?sophia=What%20is%20%22Organisation%22%20in%20OpenOlat%20and%20how%20do%20I%20set%20it%20up%3F)

</div>

</div>

## Read up {: #two_doors}

<div class="oo-mh-doors" markdown>

<div class="oo-mh-door" markdown>

<p class="oo-mh-kicker">Read up</p>

[User management](../usermanagement/index.md)

After the installation, you create accounts and assign roles in user management. It is in the main navigation.

Your customer advisor at frentix supports you with the setup through support and coaching.

</div>

</div>

## Deepen once the installation is running {: #deepen}

The installation is running. Now the things that did not matter at the start pay off: the terms of this station have parts and settings that control the installation more precisely.

- **Organisation:** [Default organisation](../administration/Modules_Organisations.md).

## Further information {: #further_information}

[Roles and Rights: Which roles are available? >](../../manual_user/basic_concepts/Roles/index.md)<br>
[Module Organisations >](../administration/Modules_Organisations.md)<br>
[User management >](../usermanagement/index.md)<br>
[Create user >](../usermanagement/Create_User.md)<br>
[Assign roles >](../usermanagement/Assign_roles.md)<br>
[Roles and Rights: Overview >](../../manual_user/basic_concepts/Roles_Rights/index.md)<br>
[Glossary >](../../reference_glossary/glossary.md)

[To the top of the page ^](#rollen)
