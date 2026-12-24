# System {: #system}

![Menu System in the System Administration with ten areas, including Info messages, Errors, Caches and Scheduler, for system information, maintenance and diagnostics](assets/admin_system_overview_v1_de.png){ class="shadow lightbox aside-left-lg" }

In the "System" area of the system administration, system administrators receive general information about the running OpenOlat, for example about the memory used, the current click counts or the directories. You open the area under `Administration > System`.

The start page of the area shows, among other things, how many "Active users" have worked with OpenOlat in the last minute and in the last 5 minutes. The number also counts the sessions of the AI clients that work via the [MCP server](MCP_server.md). [:octicons-tag-16:{ title="from Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912)

The adjacent image shows the entries of the menu. Each entry has its own section on this page.

---

## Info messages {: #info_message}

With a message, system administrators inform all persons who call up OpenOlat, for example about maintenance work. Two messages are available:

- "Info message": appears on the login page next to the login area.
- "Maintenance message": appears on all OpenOlat pages.

You write both messages in the HTML editor of OpenOlat. You store further documents, for example a PDF file, in the "Static folder", which is on the same page below the messages, and link them in the message.

[To the top of the page ^](#system)



## Active sessions {: #active_sessions}

Here system administrators see who is currently logged in to OpenOlat and through which access. Above the view there are four buttons side by side, the segments "User sessions", "Configuration", "Details" and "MCP sessions". The active segment is highlighted, a click on another one switches the view below.

The segment "User sessions" lists the sessions of the persons logged in: `Administration > System > Active sessions > Segment "User sessions"`. The column "Mode" shows through which access a session was created: "web 2.0" for the web interface, "WebDAV" or "REST". This is why the same person can appear several times in the list, for example with a session in the web interface and a WebDAV session.

The list does not contain the separate sessions for content that OpenOlat delivers through the [content domain](../../manual_user/basic_concepts/Content_Domain.md) (separate address for content).

In the segment "Configuration", you limit the number of sessions, set their timeouts and block new logins if necessary.


### MCP sessions [:octicons-tag-16:{ title="from Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #active_sessions_mcp}

If persons work with an AI client via the [MCP server](MCP_server.md), system administrators see their sessions in the segment "MCP sessions":<br>
`Administration > System > Active sessions > Segment "MCP sessions"`

![The list shows per account and token the user, the client, the IP address, the first and the last request and Revoke token](assets/admin_system_sessions_mcp_v1_en.png){ class="shadow lightbox" title="Segment MCP sessions on the Active sessions page · 2026.12.16" }

The list has one row per account and token in use. If a person works with two clients and two tokens, they have two rows. The columns show the user portrait, "User", "Username", the "Label" of the token, under "Client" the identifier of the program the person works with (user agent), the "IP address", the "First request" and the "Last request". A click on the user or the username opens the account in the user management. With "Revoke token" you invalidate the token after a confirmation, the session ends, and every client with this token loses its access.

An MCP session ends when the client has sent no request for a while, by default 300 seconds. You set the duration on the MCP server page with "Session timeout (seconds)". If OpenOlat runs in a cluster on several servers, each of these servers is called a node. The list shows the sessions of the node on which you are logged in. "Update" reloads the list. The segment "MCP sessions" also appears when the MCP server is switched off.


### Sessions per channel [:octicons-tag-16:{ title="from Release 21.2 (OO-9912)" }](https://track.frentix.com/issue/OO-9912) {: #active_sessions_channels}

In the section "Sessions per channel", the segment "Details" shows through which way persons are currently working with OpenOlat:

* "Accounts online in the web interface (count in the footer)": the same number that the footer of OpenOlat shows.
* "Web interface sessions on this node"
* "REST sessions on this node"
* "WebDAV sessions on this node"
* "MCP sessions on this node (one per account and token)"

A person with a session in the web interface and an MCP client counts once in each of the two channels. Under "Active users" on the start page of "System", they count twice.

[To the top of the page ^](#system)



## Errors {: #errors}

!!! info "frentix customers"
    For frentix customers, their customer advisor at frentix takes care of the setting "Log levels".

In the segment "Errors", system administrators search for an error message by error number and date.

In the segment "Log levels", system administrators define for each logger how detailed OpenOlat logs: "Error", "Warn", "Info" or "Debug". A logger logs one area of the software. "Error" only logs errors, "Debug" logs in the most detail.

[To the top of the page ^](#system)



## Log files {: #log_files}

!!! info "frentix customers"
    For frentix customers, their customer advisor at frentix takes care of this configuration.

Here system administrators find the files in the log directory of the server, each with file name and size. A click on a file name downloads the file. The files "olat.log", "catalina.out" and "syncher.log" are at the top, the other files follow by the date of their last change, the newest first.

[To the top of the page ^](#system)



## Caches {: #caches}

!!! info "frentix customers"
    For frentix customers, their customer advisor at frentix takes care of this configuration.

Here system administrators see the cache settings and empty the OpenOlat caches.

[To the top of the page ^](#system)



## Locks {: #locks}

Here system administrators see the objects that users have locked.

[To the top of the page ^](#system)



## Database ORM {: #database}

!!! info "frentix customers"
    For frentix customers, their customer advisor at frentix takes care of this configuration.

The "Database ORM" page provides statistical information and lists JPA queries and JPA entities.

[To the top of the page ^](#system)



## Java VM Infos {: #java}

Here, system administrators can find information about Java memory, threads, and environment variables and can start the Java Garbage Collection.

[To the top of the page ^](#system)



## Scheduler {: #scheduler}

System administrators can find an overview of scheduler jobs here.

[To the top of the page ^](#system)



## Configuration overview {: #system_config}

!!! info "frentix customers"
    For frentix customers, their customer advisor at frentix takes care of this configuration.

Here system administrators can find a list of all keys for the standard variables and the module configurations.

[To the top of the page ^](#system)


## Further information {: #further_information}

[Content domain >](../../manual_user/basic_concepts/Content_Domain.md)<br>
[WebDAV >](WebDAV.md)<br>
[REST API >](REST_API.md)<br>
[MCP server >](MCP_server.md)

[To the top of the page ^](#system)
