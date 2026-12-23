# External tools: PDF generator [:octicons-tag-16:{ title="from Release 13.2 (OO-3784)" }](https://track.frentix.com/issue/OO-3784){:target="_blank"} {: #pdf_generator}

So that users can receive their test results as a PDF, for example, you connect a PDF service here.

In OpenOlat PDFs can be created in various places, e.g. certificates from HTML templates, test results, member lists, [info pages of learning resources and implementations](../../manual_user/learningresources/General_Functions_Infopage/Download_PDF.md#print) or similar.
These functions are only available if the switch "PDF Service" is turned on and a service is configured under "Generator" in the system administration under `Administration > External tools > PDF generator`. If certificates from HTML templates are missing, check these two settings first. Without a PDF service, the button "Download as PDF" is missing on the info page. [:octicons-tag-16:{ title="from Release 21.1 (OO-9299)" }](https://track.frentix.com/issue/OO-9299){:target="_blank"}

[To the top of the page ^](#pdf_generator)


## Gotenberg (recommended) [:octicons-tag-16:{ title="from Release 17.2.4 (OO-6886)" }](https://track.frentix.com/issue/OO-6886){:target="_blank"} {: #gotenberg}

Gotenberg is a PDF generator based on Google Chrome or Chromium and Docker.

You find more information on Gotenberg at [Gotenberg](https://gotenberg.dev/docs/getting-started/introduction) and [GitHub](https://github.com/gotenberg/gotenberg).

To learn more about how to install and configure the PDF service Gotenberg, please visit the [installation manual](../installation/gotenbergPdf.md).

[To the top of the page ^](#pdf_generator)


## Athena PDF (outdated) {: #athena}

[AthenaPDF](https://www.athenapdf.com) is a PDF generator based on Electron and Docker. This implementation uses the
micro service variant.

More information on AthenaPDF can be found at
[GitHub](https://github.com/arachnys/athenapdf/tree/master/weaver).

To learn more about how to install and configure the PDF service AthenaPDF, please visit
the [installation manual](../installation/athenaPdf.md).

[To the top of the page ^](#pdf_generator)


## Further information {: #further_information}

**Mentioned on this page**<br>
[Info page: Download as PDF >](../../manual_user/learningresources/General_Functions_Infopage/Download_PDF.md)<br>
[Website Gotenberg >](https://gotenberg.dev/docs/getting-started/introduction)<br>
[GitHub: Gotenberg >](https://github.com/gotenberg/gotenberg)<br>
[Install Gotenberg PDF >](../installation/gotenbergPdf.md)<br>
[Website AthenaPDF >](https://www.athenapdf.com)<br>
[GitHub: AthenaPDF >](https://github.com/arachnys/athenapdf/tree/master/weaver)<br>
[Install AthenaPDF >](../installation/athenaPdf.md)

**Further reading**<br>
[External Tools: Overview >](External_Tools_-_Administration/index.md)<br>
[e-Assessment Administration: Certificates >](e-Assessment_Certificates.md)

[To the top of the page ^](#pdf_generator)
