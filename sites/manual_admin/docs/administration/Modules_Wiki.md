# Module Wiki {: #wiki}

## Profile

Name | Wiki
---------|----------
Available since | Release 12.5.5 (2018)
Default setting | enabled
Controls | The learning resource [Wiki](../../manual_user/learningresources/Wiki.md), the [course element "Wiki"](../../manual_user/learningresources/Course_Element_Wiki.md) and the wiki as a [group tool](../../manual_user/groups/Using_Group_Tools.md)
Specialty / Note | On instances operated by frentix, the default setting may differ.

## What is the "Wiki" module for? {: #purpose}

With the "Wiki" module, you define whether wikis are available as a learning resource, in the course and in groups, and whether a scanner protects them against injected malicious code. System administrators find the settings in the system administration under:<br>
`Administration > Modules > Wiki`

## Settings {: #settings}

With "Enable wiki resource" you switch the learning resource "Wiki" on or off system-wide. The switch also applies to the course element "Wiki" and to the wiki as a group tool. The wiki is currently still vulnerable to cross-site scripting (XSS). Therefore the "XSS scanner" is switched on in the default setting. It can affect individual functions of the wiki in OpenOlat. If you switch the XSS scanner off, you use the wiki with the risk of such an attack. The wiki versions every change automatically, so every change remains traceable.

## Further information {: #further_information}

[Wiki >](../../manual_user/learningresources/Wiki.md)<br>
[Course Element "Wiki" >](../../manual_user/learningresources/Course_Element_Wiki.md)<br>
[Group tools >](../../manual_user/groups/Using_Group_Tools.md)<br>
[Modules: Overview >](Modules/index.md)

[To the top of the page ^](#wiki)
