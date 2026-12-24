# Course Element "JupyterHub" {: #jupyterhub}


## Profile

Name | JupyterHub
---------|----------
Icon | ![JupyterHub Icon](assets/course_element_jupyterhub_icon.png){ class=size24 }
Available since | Release 18
Functional group | [Knowledge transfer](Course_Elements/Knowledge_Transfer/index.md)
Purpose | Provision of Jupyter images
Assessable | no
Specialty / Note | Beta version


With this course element, participants start a Jupyter environment directly from the course. In it, they work in the browser on notebooks, that is documents that combine text and executable program code. Course owners define which Jupyter image, that is which prepared environment, starts and do not have to distribute the environment to the participants themselves.

If the server on which the environment runs (hub) requires consent, participants see, when they open the course element for the first time, which of their data goes to the external server: first name, last name, e-mail address and username. With "I accept the data transfer" they give their consent. The button "Run Jupyter Hub" then appears and opens the Jupyter environment in a new window. On later visits this button is available right away. Who sets the consent is described under [Consent to the data transmission](#data_transmission).

![Before the first start, participants see which of their data goes to the external server and accept the transfer](assets/course_element_jupyterhub_view_v1_en.png){ class="shadow lightbox" title="Course element JupyterHub as seen by participants · 2026.12.24" }

The prerequisite is that the course element is switched on and at least one hub is set up in the system administration under `Administration > External tools > JupyterHub`, see [External tools: JupyterHub](../../manual_admin/administration/External_Tools_JupyterHub.md). For more information on JupyterHub see [jupyter.org](https://jupyter.org/hub).

## Configuring the course element [:octicons-tag-16:{ title="from Release 18.0.0 (OO-6901)" }](https://track.frentix.com/issue/OO-6901){:target="_blank"}

You define which Jupyter environment the participants start in the course editor in the "JupyterHub configuration" tab. In the "Hub" field you choose one of the hubs that are set up in the system administration. Only active hubs are available for selection [:octicons-tag-16:{ title="from Release 21.0 (OO-9565)" }](https://track.frentix.com/issue/OO-9565){:target="_blank"}.

![Hub field in the JupyterHub configuration tab: the selected hub determines the CPU and RAM values shown, below it the Image field](assets/course_element_jupyterhub_config_v1_en.png){ class="shadow lightbox" title="JupyterHub configuration tab in the course editor · 2026.10.20" }

Below the hub, the tab shows the values "CPU (guarantee)", "CPU (limit)", "RAM (guarantee)" and "RAM (limit)", if they are defined for the hub in the system administration. They apply to each started environment and cannot be changed here.

In the mandatory field "Image" you enter the name of the Jupyter image that the hub starts, for example `jupyter/scipy-notebook`. If you choose a different hub, OpenOlat clears the "Image" field. The people who operate the hub can tell you which images are available.

Depending on how the hub is set up, the tab also shows an "Info text" and the button "Check image". With the button you check whether the entered image is available.

If a hub is set to inactive later, the field "Hub" shows the warning "This JupyterHub has been inactivated and will no longer work." Participants then see the message "Jupyter hub inactive" instead of the Jupyter environment. In this case, choose a different hub.

### Consent to the data transmission {: #data_transmission}

System administrators define for each hub whether participants consent to the transmission of their data before the first start. If they leave the decision to the course owners, the tab "JupyterHub configuration" shows an option to suppress the agreement. If you tick it, OpenOlat transmits the data at the start without asking for consent, and participants see the button "Run Jupyter Hub" from the beginning.

## Further information {: #further_information}

[Knowledge transfer >](Course_Elements/Knowledge_Transfer/index.md)<br>
[External tools: JupyterHub >](../../manual_admin/administration/External_Tools_JupyterHub.md)<br>
[Jupyter.org >](https://jupyter.org/hub)<br>
[Course elements at a glance >](Course_Elements/index.md)<br>
[Course Element "LTI page" >](../learningresources/Course_Element_LTI_Page.md)

[To the top of the page ^](#jupyterhub)
