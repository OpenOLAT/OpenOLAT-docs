# Verify badge authenticity {: #verification}

Someone shows you a badge, for example in an application, and you want to be sure that it is genuine and has not been changed. OpenOlat checks a badge file and shows whether the badge was awarded legitimately.

System administrators carry out the check in OpenOlat in the system administration:

1. Open `Administration > e-Assessment > OpenBadges > Tab "Verification"`.
2. Upload the badge file or drag and drop it into the field. The badge file is the image file in PNG or SVG format that a person saved with "Download badge". It contains the details of the badge.
3. Click "Verify badge".

OpenOlat shows the result under "Verification report". The details are described in the administration manual under [e-Assessment Administration: OpenBadges](../../../manual_admin/administration/e-Assessment_openBadges.md#verification).

If you are not a system administrator, contact the administration of your OpenOlat instance with the badge file. Without a file, the public link of the badge helps: the public page shows the details of the badge, for a digitally signed badge with the label "Verified".

[To the top of the page ^](#verification)

---

## Digitally signed badges [:octicons-tag-16:{ title="from Release 20.1 (OO-8288)" }](https://track.frentix.com/issue/OO-8288) {: #signed}

The default is the host-based check: it fetches the badge details from the OpenOlat instance that awarded the badge. In addition, badges can be digitally signed. The signature proves that the badge comes from your OpenOlat instance and has not been changed. A digitally signed badge shows the label "Verified" under "My badges" and on its public page.

System administrators define in the system administration whether new badges are signed, under `Administration > e-Assessment > OpenBadges > Tab "Configuration"` at "Verification".

[To the top of the page ^](#verification)

---

## Further information {: #further_information}

[e-Assessment Administration: OpenBadges >](../../../manual_admin/administration/e-Assessment_openBadges.md)<br>
[Badges >](index.md)<br>
[View awarded badges >](View_Awarded_Badges.md)

[To the top of the page ^](#verification)
