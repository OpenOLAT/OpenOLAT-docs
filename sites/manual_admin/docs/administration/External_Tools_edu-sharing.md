# External tools: edu-sharing {: #edusharing}

If authors are to embed learning content from the education cloud edu-sharing in their courses, you set up the connection once for all courses. edu-sharing connects learning platforms: learning content, metadata and tools become findable there and usable in all connected systems. System administrators switch on the module and enable the course element "edu-sharing", in the system administration under:<br>
`Administration > External tools > edu-sharing`

OpenOlat supports edu-sharing 8.x and 9.x as well as edu-sharing 10 from version 10.0.6. OpenOlat detects the connected version itself, see [Check the version and test the connection](#edusharing_version).

You set up the connection in four steps. With the key from step 2, OpenOlat identifies itself to edu-sharing; with the key from step 3, OpenOlat encrypts the identifier of the person who opens an item.

1. Switch on the module "edu-sharing" and, below it, the "Course element". Enter the URL of the edu-sharing server, the application ID under which edu-sharing lists your OpenOlat, and as host the IP address of your OpenOlat. Save.
2. Click "Generate keys" and save.
3. Click "Import" and save. OpenOlat fetches the public key of edu-sharing via the saved URL and enters it.
4. Connect OpenOlat as an application in edu-sharing. For this, edu-sharing needs the URL with the metadata of OpenOlat. Replace `your.openolat.domain` with the address of your OpenOlat:<br>
    `https://your.openolat.domain/olat/edusharing/metadata`

How authors embed the content in the course is described in the user manual: [Course Element "edu-sharing"](../../manual_user/learningresources/Course_Element_edu_Sharing.md)

[To the top of the page ^](#edusharing)


## Check the version and test the connection [:octicons-tag-16:{ title="from Release 21.2 (OO-9614)" }](https://track.frentix.com/issue/OO-9614){:target="_blank"} {: #edusharing_version}

After the setup and after every update of edu-sharing, you check here whether OpenOlat and edu-sharing work together. You see the detected version and test the connection with one click, under:<br>
`Administration > External tools > edu-sharing`

The version determines the signature with which OpenOlat identifies itself to edu-sharing. OpenOlat selects the matching algorithm itself: SHA512withRSA for edu-sharing 10, SHA1withRSA for edu-sharing 8.x and 9.x. edu-sharing accepts the requests only with the matching algorithm. Authors can then select content, and courses display it.

For OpenOlat to detect the version, the URL must be saved and the OpenOlat server must reach the edu-sharing server. The result is shown in the field "edu-sharing version" below the field "URL":

| Shown in the field | Meaning |
|---|---|
| Version number, "signature SHA512withRSA" | OpenOlat has detected edu-sharing 10. |
| Version number, "signature SHA1withRSA" | OpenOlat has detected edu-sharing 8.x or 9.x. If you are now running edu-sharing 10, click "Check version". |
| "Not detected, signature SHA1withRSA is used" | OpenOlat has received no version information from the edu-sharing server. Check whether the URL is correct and whether the OpenOlat server reaches the edu-sharing server. Then click "Check version". With edu-sharing 10, the connection works only once OpenOlat has detected the version. |

![Three cases after the request to the edu-sharing server: signature algorithms reported, only the version reported, no response](assets/admin_external_tools_edusharing_version_signature_v1_en.svg){ class="shadow lightbox" title="Version detection and signature with edu-sharing · 2026.12.22" }

Three buttons request the version again:

- **"Check version"** below the field requests the version from the saved URL.
- **"Save"** applies your settings and then checks the version. Click it if you have changed the URL.
- **"Test"** at the end of the form checks the version and then logs you in to edu-sharing with your OpenOlat account. If the connection works, "Login to edu-sharing successful." appears. If "Login to edu-sharing not successful." appears, first check the field "edu-sharing version" and then the four steps of the setup.

!!! warning "After the update to edu-sharing 10: check the version"

    After the update, click "Check version" and make sure that the field "edu-sharing version" shows the text "signature SHA512withRSA". OpenOlat remembers the detected version and keeps signing with SHA1withRSA until the next check or the next restart. Until then, courses show no edu-sharing content.

    If OpenOlat runs on several servers, each OpenOlat server detects the new version only after "Check version" on this server or after a restart.

!!! info "edu-sharing 10 needs the rendering service RS1"

    The classic rendering service of edu-sharing (RS1) is the service through which OpenOlat displays the content in the course. It must stay installed with edu-sharing 10 as well. Clarify this before the update with whoever operates your edu-sharing server, and also if courses show no content despite "signature SHA512withRSA".

[To the top of the page ^](#edusharing)


## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Element "edu-sharing" >](../../manual_user/learningresources/Course_Element_edu_Sharing.md)

**Further reading**<br>
[External Tools: Overview >](External_Tools_-_Administration/index.md)<br>
[Website edu-sharing >](https://edu-sharing.com/)

[To the top of the page ^](#edusharing)
