# e-Assessment Administration: Certificates {: #certificates}

System administrators define here who may upload external certificates, which certificate templates are available for selection and how broken certificates are repaired. You find the settings in the system administration under:<br>
`Administration > e-Assessment > Certificates`

Above the view there are three buttons side by side, the segments "Certificates configuration", "Templates for certificates" and "Maintenance". The active segment is highlighted, a click on another one switches the view below.

## Certificates configuration {: #tab_config}

Certificates that persons have obtained outside OpenOlat can be uploaded. In the segment "Certificates configuration", you define whether users and user managers may upload such external certificates. If line managers or coaches are to upload external certificates for other persons, they need the right "Upload external certificates". You grant it to line managers in the organisation, see [Module Organisations](Modules_Organisations.md#rights_linemanager). You grant it to coaches under `Administration > Modules > Role user to user`.

In the same segment, you set up that OpenOlat sends a copy to line managers or to another email address, for example to the HR department, when a certificate is issued. Coaches receive a copy through the right "Copy of certificates per E-Mail", also under "Role user to user".


[To the top of the page ^](#certificates)

---


## Templates for certificates {: #tab_templates}

In the segment "Templates for certificates", you define which certificate templates course owners can choose from for their course. They select the template under `Course > Administration > Settings > Tab "Assessment"` in the "Certificate" section.

The same selection of certificate templates is also available in certificate programs.

The default template supplied is HTML-based. HTML templates are the recommended option. PDF forms still work. Use them only if the [PDF service](External_Tools_PDF_Generator.md) Gotenberg is not installed. [:octicons-tag-16:{ title="from Release 21.0 (OO-9585)" }](https://track.frentix.com/issue/OO-9585)

With "Upload template" you add your own templates: HTML templates as a ZIP file with the file "index.html" in the main directory, PDF forms as a PDF file. The list only contains these templates. The default template belongs to the installation and is available in the template selection as the entry "Default".


[To the top of the page ^](#certificates)

---


## Maintenance [:octicons-tag-16:{ title="from Release 20.3.7 (OO-9659)" }](https://track.frentix.com/issue/OO-9659) {: #tab_maintenance}

!!! info "frentix customers"
    The interval and the number of attempts with which OpenOlat generates the PDF files are part of the server configuration. For frentix customers, their customer advisor at frentix takes care of the change.

When a person reports that their certificate cannot be downloaded or arrived as an empty PDF file, system administrators find all affected certificates in the segment "Maintenance" and regenerate the PDF files.

OpenOlat issues a certificate immediately and then generates the PDF file in the background. Until the file is available, the certificate has the status "Pending". If the PDF service does not respond, the certificate changes to "Error", and OpenOlat repeats the generation automatically. Only when all attempts have failed does it remain in the status "Error" for good and require the segment "Maintenance". The person receives the notification after the first attempt, even if the PDF file is still missing. If a later attempt succeeds, a second email with the certificate follows. [:octicons-tag-16:{ title="from Release 21.1 (OO-9128)" }](https://track.frentix.com/issue/OO-9128)

In the default configuration of the server, OpenOlat checks every five minutes whether PDF files need to be generated, and repeats a failed generation after one hour, at most ten times. If three certificates fail in a row, OpenOlat stops the run and starts again at the next scheduled time. These values can only be changed in the server configuration, a change takes effect after the next restart.

The regeneration only replaces the PDF file. The serial number, the issue date and the validity remain unchanged. In a recertification, the regenerated certificate also remains the current certificate of the person.

Before you regenerate certificates, make sure that the [PDF service](External_Tools_PDF_Generator.md) is available. Otherwise the regeneration fails as well.

![Result with one broken certificate highlighted, below it the checkbox and the button to regenerate](assets/e-assessment_certificates_tab_maintenance_v1_en.png){ class="shadow lightbox" title="Segment Maintenance on the Certificates page" }

### Search for broken certificates {: #search_broken_certificates}

1. In the "Search range" field, limit the period in which the PDF service was unavailable. If you leave both date fields empty, OpenOlat checks all certificates.
2. Click "Search". The "Result" reports "No broken certificates found in the selected range" or the number of certificates found.

The search finds certificates whose PDF file is missing or empty, as well as all certificates in the status "Error". If a person has several certificates from the same course or certification program, OpenOlat only checks the current one.

### Regenerate PDF files {: #regenerate_certificates}

If the search finds broken certificates, the checkbox "Resend email to recipient" and the button "Regenerate certificates" appear.

1. Decide whether the persons are notified again. Without the checkmark, OpenOlat only replaces the PDF file and nobody receives an email. With the checkmark, OpenOlat sends the notification with the certificate to the person again. For certificates from single courses, OpenOlat also sends the copies configured in the segment "Certificates configuration". For certificates from certification programs, only the person receives the email.
2. Click "Regenerate certificates". The dialog states the number of certificates and, if selected, of emails. Confirm with "Regenerate" or "Regenerate and send".
3. OpenOlat creates the PDF files in the background. Repeat the search to check the result: successfully regenerated certificates no longer appear in the result.

[To the top of the page ^](#certificates)

---


## Further information {: #further_information}

[Module Organisations >](Modules_Organisations.md)<br>
[External tools: PDF generator >](External_Tools_PDF_Generator.md)<br>
[Personal achievements/successes: Certificates >](../../manual_user/personal_menu/Certificates.md)<br>
[Course Settings - Tab Assessment: Certificates and recertification >](../../manual_user/learningresources/Course_Settings_Assessment_Certificate.md)<br>
[Course Planner: Certification programs >](../../manual_user/area_modules/Course_Planner_Certification_Programs.md)<br>
[Coaching - Reports: Certificates >](../../manual_user/area_modules/Reports_Certficates.md)

[To the top of the page ^](#certificates)