# External tools: JupyterHub [:octicons-tag-16:{ title="from Release 18.0.0 (OO-6901)" }](https://track.frentix.com/issue/OO-6901){:target="_blank"} {: #jupyter}

If learners are to work with Jupyter notebooks in the course, you connect one or more hubs here. Course owners then only have to select the hub in the course element and enter the image, that is the name of the prepared Jupyter environment, for example `jupyter/scipy-notebook`. You find the settings in the system administration under:<br>
`Administration > External tools > JupyterHub`

With JupyterHub, learners start a Jupyter environment from within the course. The course element sets which image the hub starts. OpenOlat connects the hub via LTI 1.3. The module "LTI 1.3" must therefore be enabled in the system administration, see [LTI 1.3 Integrations](LTI_Integrations/index.md):<br>
`Administration > External tools > LTI > Configuration`

You set up a hub in the system administration: `Administration > External tools > JupyterHub > Add hub configuration`. The button appears once "JupyterHub course element" is switched on. In the "JupyterHub URL" field you enter the address of the hub. From this address OpenOlat builds the redirection URI and the other LTI addresses itself:

| Item | Address |
|---|---|
| Redirection URI(s) (Redirect URL) | `<JupyterHub URL>/hub/lti13/oauth_callback` |
| Initiate login URL | `<JupyterHub URL>/hub/lti13/oauth_login` |
| Public Key URL (JWKS URL) | `<JupyterHub URL>/hub/lti13/jwks` |

When you change a hub configuration, OpenOlat sets these addresses again on saving. OpenOlat also generates the "Client ID" itself and shows it in the form.

How course owners set up the course element is described in the user manual: [Course Element "JupyterHub"](../../manual_user/learningresources/Course_Element_JupyterHub.md)

[To the top of the page ^](#jupyter)


## Hub configurations {: #jupyter_hub_configurations}

If a hub is no longer offered, for example after the end of the semester, deactivate it instead of deleting it. The configuration is kept, the hub can no longer be selected in the course editor, and the course elements that still use it point this out.

You find the list "Hub configurations" in the system administration under `Administration > External tools > JupyterHub`. It shows each hub with status, client ID, CPU and RAM. The list opens in the "Active" tab; the "All" tab also shows the inactive hubs, and the "Status" filter limits the list to active or inactive hubs [:octicons-tag-16:{ title="from Release 21.0 (OO-9565)" }](https://track.frentix.com/issue/OO-9565){:target="_blank"}. The column "Applications / Participants" counts the course elements that use the hub. A click on the number lists them with course and number of participants.

![List of hub configurations with the All and Active tabs; the More actions menu of an active hub contains Deactivate](assets/admin_external_tools_jupyterhub_hub_list_v1_en.png){ class="shadow lightbox" title="Hub configurations list in the system administration · 2026.10.20" }

The "More actions" menu (three-dot icon) at the end of each row offers these actions:

* **Deactivate**: The hub becomes inactive immediately, without being deleted. It can no longer be selected in the course editor. Course elements that use it show a warning in the "JupyterHub configuration" tab, and instead of the Jupyter environment participants see the message "Jupyter hub inactive".
* **Activate**: Appears for an inactive hub and makes it selectable and startable again.
* **Edit**: Opens the hub configuration, like the "Edit" column.
* **Copy**: Creates a new hub configuration with the same details and its own client ID. Its name carries the suffix "(copy)".
* **Delete**: Is only possible as long as no course element uses the hub. Otherwise OpenOlat reports "Hub configuration in use"; in this case, deactivate the hub.

[To the top of the page ^](#jupyter)


## Further information {: #further_information}

**Mentioned on this page**<br>
[LTI 1.3 Integrations >](LTI_Integrations/index.md)<br>
[Course Element "JupyterHub" >](../../manual_user/learningresources/Course_Element_JupyterHub.md)

**Further reading**<br>
[External Tools: Overview >](External_Tools_-_Administration/index.md)

[To the top of the page ^](#jupyter)
