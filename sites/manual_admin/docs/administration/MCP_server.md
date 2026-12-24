# MCP server {: #mcp_server}

Anyone who works with an AI client such as Claude Code wants to ask it about their own courses, the events of the week or the open to-dos without copying lists out of OpenOlat. Through the MCP server, the AI client accesses OpenOlat on behalf of a person. MCP stands for Model Context Protocol, an open protocol through which AI clients call functions of other systems. These functions are called tools. The client reads what the person may see in OpenOlat, and in projects and to-dos it changes what the person may change there. The organisation keeps control: it determines who gets which tools, limits the requests and revokes access if needed.

An AI client logs in to the MCP server with a personal MCP token, a secret key. Persons create their token themselves in the [settings of the personal menu](../../manual_user/personal_menu/Settings.md#tab_mcp). Which tools the client calls with it is determined by the active profiles that apply to the person. Registered accounts get access. Guests and invited persons work in the web interface. A request fails if the token has been revoked or has expired, if the MCP server is switched off or if no active profile applies to the person. If an account makes too many requests, the server rejects them temporarily, see [Request limit](#configuration_rate_limit). The client gets the tools of a module as soon as the module is switched on.

![Chain from the AI client with MCP token via the MCP server and matching active profiles to the tools and the rights of the person, below it the three cases in which a request fails](assets/admin_core_config_mcp_access_chain_v1_en.svg){ class="shadow lightbox" title="From the AI client to the rights in OpenOlat · 2026.12.16" }

System administrators set up the MCP server in the system administration, under:<br>
`Administration > Core configuration > MCP server`

Four buttons appear side by side at the top of the page: the segments. The active segment is highlighted, and a click on another one switches the view below. You work in these segments:

* "Configuration": switch on the MCP server, which is off by default, and define the values for tokens, limits and the audit log, see [Configuration](#configuration).
* "Profiles": define which persons get which tools, see [Profiles](#profiles).
* "Tokens": view and revoke all MCP tokens of all persons, see [Tokens](#tokens).
* "Audit log": evaluate the recorded calls of the MCP server, see [Audit log](#audit_log).

[To the top of the page ^](#mcp_server)

---


## Configuration [:octicons-tag-16:{ title="from Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #configuration}

In the segment "Configuration" you switch the MCP server on and define how long tokens are valid, how many requests an account may make and what the audit log records. The sections "Tokens", "Request limit (rate limiting)" and "Audit log" appear after you switch it on. You apply your changes with "Save".


### Switch on the MCP server {: #configuration_server}

With the switch "MCP server" you make the server reachable for AI clients. When it is switched on, the section shows the "Endpoint URL", the address a client connects to, and in the field "Claude Code" the command that connects Claude Code to OpenOlat. The person runs it in the terminal of their device and replaces the placeholder `<token>` with their personal token.

Only when the server is switched on does OpenOlat accept requests and show the segment "MCP" in the settings of the persons and the tab "MCP" in the user management.


### Tokens {: #configuration_tokens}

The section "Tokens" defines who creates tokens and how long they are valid:

* "Self-service" with the option "Users may create tokens": persons to whom an active profile applies create their tokens themselves in the settings. Switched on by default. Administrators, user managers and system administrators create tokens independently of this option in the [tab "MCP" of the user management](../usermanagement/Configure_User.md#mcp) and hand them over to the person. There, a token is also created for a person to whom no active profile applies yet. Their client calls tools with it as soon as a profile applies.
* "Maximum number of tokens per account": by default 5, 0 for no limit. The limit applies to both ways, to the self-service and to the user management.
* "Token validity (days)": by default 365, 0 for no expiry. OpenOlat rejects expired tokens and deletes them every night.
* "Session timeout (seconds)": by default 300. An MCP session is the running connection of a client with its token. After this many seconds without a request, it ends. The next request starts a new session. You see the running sessions under [Active sessions](System.md#active_sessions_mcp) in the segment "MCP sessions".


### Request limit {: #configuration_rate_limit}

The section "Request limit (rate limiting)" protects OpenOlat from clients that make too many requests. The switch "Request limit" is on by default. It shows four values:

* "Requests per minute per account": by default 120. If needed, a profile defines a value of its own for its persons, see [Create and edit a profile](#profile_edit).
* "Maximum parallel requests per account": by default 2.
* "Maximum parallel requests per node": by default 32, for all accounts together on one server. If OpenOlat runs in a cluster on several servers, each of these servers is called a node. The value keeps server and database free for the work in the web interface. 0 switches this limitation off.
* "Requests per minute per IP address (unauthenticated)": by default 30. The value applies to requests without a valid token and to requests with a token whose person has no active profile.

The server rejects a request above the limit with the HTTP status 429 (too many requests). In the header Retry-After, the response tells the client when it can try again. OpenOlat counts the requests per node. In a cluster, the effective limit is therefore the configured value multiplied by the number of nodes, that is 240 with 120 requests per minute and two nodes.


### Audit log {: #configuration_audit_log}

The section "Audit log" defines which requests to the MCP server OpenOlat records. With the switch "Audit log" you switch the recording on; by default, it is switched on. When it is switched on, it records every call of a tool that changes data and every rejected or failed request. In addition, two options appear:

* "Record read calls": additionally records the calls of reading tools and the requests with which a client establishes the connection and retrieves the list of its tools, one row per request. Switched off by default. When it is switched on, the audit log grows quickly. Therefore switch the option on only to analyse a client with many requests, and switch it off again afterwards.
* "Store tool arguments": stores the values that the client passes to a tool. Switched on by default. OpenOlat masks the values of secret fields such as passwords or tokens. With "Maximum size of the arguments (bytes)" you limit the stored amount, by default 16384 bytes.

The section shows after how many days OpenOlat deletes the entries. You define the value on the REST API page with "Retention (days, 0 = unlimited)". The field appears there when "Access REST API" and the audit log of the REST API are switched on. The value applies to the entries of the REST API and of the MCP server. Without the REST API, the last saved value applies, by default 365 days. More about it under [REST API: Retention](REST_API.md#audit_log_retention).

[To the top of the page ^](#mcp_server)

---


## Profiles [:octicons-tag-16:{ title="from Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #profiles}

A profile defines which tools a group of persons gets. A person has MCP access if at least one active profile applies to them. If several active profiles apply, the person gets the tools of all these profiles together. The tools work with the rights of the person.

The segment "Profiles" lists all profiles with the columns "Name", "Identifier", "Type", "Organisations", "Active", "Tools", "Members" with the number of members, "Requests per minute" and "Member list". With "Create profile" you create a new profile. A click on the name or on "Edit" opens an existing profile.


### Role profile and person profile {: #profile_types}

A profile applies in one of two ways:

* "Role profile": applies to all persons with one of the selected roles, for example to all authors. Suitable when a whole group of persons is to get the same tools.
* "Person profile": applies to the persons you add as members. Suitable for a pilot with individual persons or for tools that change data.

Both types apply only in the organisations that you select in the profile, and in all organisations below them. A role profile takes effect if the person has one of the roles in one of these organisations. A person profile takes effect if the person is a member and has the role user in one of these organisations.


### Create and edit a profile {: #profile_edit}

The dialog "Create profile" has two sections. The section "General" contains these fields:

* "Identifier": 3 to 64 lowercase letters, digits and hyphens. By the identifier you recognise the profile in the list and under "Check access of a user". You define it only when you create the profile.
* "Name" and "Description": tell the system administrators and the user management what the profile is for.
* "Active": only active profiles give tools. A new profile is switched off at first. This way you put it together at your own pace and switch it on when it is ready.
* "Type": "Role profile" or "Person profile", see [Role profile and person profile](#profile_types). You define the type only when you create the profile.
* "Organisations": the organisations in which the profile applies. The field appears when the module Organisations is switched on. For a new profile, the [default organisation](Modules_Organisations.md#edit_metadata) is preselected. If the module is switched off, a new profile applies in the default organisation.
* "Roles": only for the role profile, the roles for which the profile applies.
* "Requests per minute": replaces the default value from the segment "Configuration" for the persons of this profile, from 1 to 100000. If the field remains empty, the default value applies. If several profiles with a value apply to a person, the highest one applies.

In the section "Tools" you select the tools of the profile, see [Select tools](#profile_tools). With "Save" you apply the profile.


### Select tools {: #profile_tools}

The section "Tools" shows the tools as a tree. Each tool group, for example "Courses" or "Projects", forms a branch. Below it, the column "Object" has one row for each type of data the tools work with, for example "My courses" or "Notes". The column "Read" contains the tool that reads this data, the column "Modify" the tool that creates, changes or deletes it. Each tool has a checkbox with its technical name, for example `course_query`. Next to each tool group, "Select reading tools only" selects the reading tools of the group and deselects the modifying ones. "Select all tools" selects all tools of the group. For a profile that only reads, click "Select reading tools only" for each tool group.

![In the section Tools, tick the reading tools in the column Read and the modifying ones in the column Modify for each tool group, next to each group Select reading tools only and Select all tools](assets/admin_core_config_mcp_profile_tools_v1_en.png){ class="shadow lightbox" title="Section Tools in the dialog Create profile under Administration > Core configuration > MCP server · 2026.12.16" }

If a tool belongs to a module that is switched off, "not available: the module is switched off" appears next to it. OpenOlat offers such a tool to the clients as soon as the module is switched on. What each tool does and which module it needs is described under [Tool groups](#tool_groups).

If an update adds new tools, select them in the profile if the persons are to get them.


### Members of a person profile {: #profile_members}

For a person profile, "Edit members" in the column "Member list" opens the list of members. With "Add users" you add persons, with "Remove" you remove a person. The profile takes effect for members who have the role user in one of its organisations. A removed person keeps MCP access if another active profile applies to them.

Administrators and user managers also add persons of their organisations to a person profile in the [tab "MCP" of the user management](../usermanagement/Configure_User.md#mcp) with the switch "Member".


### Delete a profile {: #profile_delete}

With "Delete" you remove a profile permanently. In the dialog "Delete profile" you confirm with the checkbox "I understand that the profile is deleted permanently." and the button "Delete profile". Persons who have MCP access only through this profile lose it at once. If you only want to shut down a profile temporarily, switch "Active" off instead.


### Check the access of a person {: #access_check}

If a person asks why their client does not call a tool, click the button "Check access of a user" in the segment "Profiles". You search for the person and see their MCP access:

* "Matching profiles": the identifiers of the active profiles that apply to the person.
* "Requests per minute": the value that applies to the person, with a note whether it comes from the segment "Configuration" or from a profile.
* "MCP tokens of this user": the number of their tokens.
* "Activated tools": the tools of all matching profiles, arranged by tool groups. Tools that change data carry the note "changes data".

If no active profile applies, the check reports "No MCP access: no active profile applies to this account." If the MCP server is switched off, the check says that the result applies as soon as the server is switched on. With "Check another user" you check the next person.

[To the top of the page ^](#mcp_server)

---


## Default profiles [:octicons-tag-16:{ title="from Release 21.2 (OO-9911)" }](https://track.frentix.com/issue/OO-9911) {: #default_profiles}

At the first start after the installation or after the update to Release 21.2, OpenOlat creates four profiles, provided that no profile exists yet. They show typical assignments and serve as a starting point for profiles of your own. All four are switched off and linked to the default organisation. They take effect as soon as the MCP server is switched on and you activate them. The person profile "Project pilot" also needs members for this, see [Members of a person profile](#profile_members). Their names also appear in English in the German user interface.

![For each default profile at a glance, which of the six tool groups it only reads and which it reads and modifies](assets/admin_core_config_mcp_default_profiles_v1_en.svg){ class="shadow lightbox" title="Default profiles and their tool groups · 2026.12.16" }

| Profile | Applies to | Tools |
|--------|----------|-------|
| Learner | Role profile for users | "General", "Courses", "Events / Absences", "Subscriptions" and "To-dos", each reading |
| Lecture manager | Role profile for absence managers | like Learner |
| Author | Role profile for authors | like Learner, plus the seven reading tools of "Projects" |
| Project pilot | Person profile for its members | "General" and "Subscriptions" reading, all 13 tools of "Projects" and both tools of "To-dos", reading and modifying |

In the column "Identifier" of the segment "Profiles" and under "Matching profiles" in "Check access of a user", they appear with their identifiers `default-learner`, `default-lecturemanager`, `default-author` and `default-project-pilot`.

You edit, activate and delete the default profiles like any other profile. If you need a deleted default profile again, create it with these settings as a profile of your own.

[To the top of the page ^](#mcp_server)

---


## Tool groups {: #tool_groups}

In the profile editor, the 19 tools of the MCP server are arranged in six groups. Each tool works like the corresponding view of the user interface and with the rights of the person. Tools whose names end in `_query` read data. Tools whose names end in `_modify` change data. If a tool belongs to a module that is switched off, OpenOlat offers it to the clients only once the module is switched on.


### General [:octicons-tag-16:{ title="from Release 21.2 (OO-9911)" }](https://track.frentix.com/issue/OO-9911) {: #tool_group_general}

The tool `openolat_whoami` (object "Account") tells the client for whom it acts: account, roles, matching profiles and the tools the person gets. It is always available.


### Courses [:octicons-tag-16:{ title="from Release 21.2 (OO-9913)" }](https://track.frentix.com/issue/OO-9913) {: #tool_group_courses}

The tool `course_query` (object "My courses") reads the courses that the person sees under "My courses": as participant, coach or owner, directly, through a group or through a curriculum element. The client filters by running, upcoming and finished courses. For a course, the tool delivers description, status, execution period and the own progress, as far as OpenOlat shows it to the person. The tool is always available.


### Events / Absences [:octicons-tag-16:{ title="from Release 21.2 (OO-9914)" }](https://track.frentix.com/issue/OO-9914) {: #tool_group_lectures}

The tool `lecture_query` (object "Events") reads the own events as participant or as teacher in a time window, by default 14 days from today, at most 366 days. For each event, it delivers course, location, teachers and the status of the absence recording. Teachers also use it to ask for the finished events whose absences they still have to record. Anyone who teaches explicitly asks the client for the events as teacher. The tool needs the [Module Events and absences](Modules_Events_and_Absences.md).


### Subscriptions [:octicons-tag-16:{ title="from Release 21.2 (OO-9921)" }](https://track.frentix.com/issue/OO-9921) {: #tool_group_subscriptions}

The tool `news_query` (object "News") reads the news from the subscriptions of the person, the same news the person receives in the personal menu under "Subscriptions" and in the e-mail notification. Without further details, the tool reads the news since 00:00 today server time, on request up to 30 days back. The client filters by the type of source, for example forum, folder or calendar, or by a course, a group or a project. A person calls the tool at most 10 times per minute. The tool needs the user tool "Subscriptions" in the list "Available tools" of the [User tools](Core_functions/index.md#personal_tools).


### Projects [:octicons-tag-16:{ title="from Release 21.2 (OO-9915)" }](https://track.frentix.com/issue/OO-9915) {: #tool_group_projects}

The group "Projects" has 13 tools for the objects projects, notes, files, appointments, milestones, decisions and timeline. Seven tools read, six change:

* Read: projects, notes, files, appointments, milestones, decisions and the timeline of a project.
* Change: create projects, empty or as a copy of a template, edit them, complete them and add or remove members with their project roles. Create, change and delete notes, files, appointments, including recurring ones, milestones and decisions.

The project roles and rights of the user interface apply. Changes made through the tools appear in the timeline of the project. Persons edit templates, organisations and images of a project themselves in OpenOlat. The tools need the [Module Projects](Modules_Projects.md) and the site "Projects" in the main navigation, which you enable under [Customizing: Sites](Customizing_Sites.md).


### To-dos [:octicons-tag-16:{ title="from Release 21.2 (OO-9916)" }](https://track.frentix.com/issue/OO-9916) {: #tool_group_todos}

The tool `todo_query` reads the own to-dos from all areas. With `todo_modify` the client creates and edits personal to-dos and to-dos in projects. It sets to-dos from courses, curricula and quality management to another status or deletes them, as far as the person may do so in the user interface. The tools are always available.

[To the top of the page ^](#mcp_server)

---


## Tokens [:octicons-tag-16:{ title="from Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #tokens}

The segment "Tokens" lists all MCP tokens of all persons with the columns "User", "Username", "Label", "Token ID", "Created", "Expires", "Audited requests" and "Last audited use". The person chose the label when creating the token; it usually names the client and the device. The token ID identifies the token; the secret value appears only once, when it is created.

"Audited requests" and "Last audited use" count the entries of the audit log. These are the calls of tools that change data as well as the rejected and failed requests, see [Audit log](#configuration_audit_log). Calls of reading tools count only if "Record read calls" is switched on. A token without audited requests may therefore still be in use.

With "Revoke" you invalidate a token, for example if a device was lost. Within one minute, OpenOlat rejects the token on all servers. A token can also be revoked by:

* the person themselves in their settings
* administrators and user managers in the user management
* system administrators under [Active sessions](System.md#active_sessions)

[To the top of the page ^](#mcp_server)

---


## Audit log [:octicons-tag-16:{ title="from Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #audit_log}

The REST API and the MCP server share one audit log. The segment "Audit log" shows the requests to the MCP server from it; the filter "Channel" is set to "MCP" for this. The entries, filters and details are described under [REST API: Audit log](REST_API.md#audit-log). You define what the audit log records in the segment "Configuration", see [Audit log](#configuration_audit_log).

[To the top of the page ^](#mcp_server)

---


## Fair use [:octicons-tag-16:{ title="from Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #fair_use}

In the segment "MCP" of their settings, persons with MCP access see the note "Fair use". It states that access through an MCP client belongs to the personal account and is treated the same as a personal login to OpenOlat. Automated mass queries, continuous polling in the background and passing a token to other persons or systems are prohibited. The terms of use of the organisation apply. By creating a token, the person accepts these rules. If system administrators notice an account with many requests in the segment "Audit log", they refer to this note.

[To the top of the page ^](#mcp_server)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[Personal Configuration: Settings >](../../manual_user/personal_menu/Settings.md)<br>
[Manage user settings >](../usermanagement/Configure_User.md)<br>
[System >](System.md)<br>
[REST API >](REST_API.md)<br>
[Module Organisations >](Modules_Organisations.md)<br>
[Module Events and absences >](Modules_Events_and_Absences.md)<br>
[Module Projects >](Modules_Projects.md)<br>
[Customizing: Sites >](Customizing_Sites.md)<br>
[Core configuration: Overview >](Core_functions/index.md)

**Further reading**<br>
[External tools: AI module >](External_Tools_AI.md)

[To the top of the page ^](#mcp_server)
