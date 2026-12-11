# Implementations: Settings - Assessment [:octicons-tag-16:{ title="from Release 21.0 (OO-9499)" }](https://track.frentix.com/issue/OO-9499){:target="_blank"} {: #tab_settings_assessment}

The sub-tab "Assessment" requires certification programs to be switched on in the OpenOlat instance, which is the default. It then appears for implementations of type Single course and for every implementation that is already assigned to a certification program. Here you link the implementation directly to a certification program, without going through the program itself.

You find the sub-tab under:<br>
`Course Planner > Implementations > "your implementation" > Tab "Settings" > "Assessment"`

* Use the "Certification program" toggle to show the selection of a program. The link is only saved once you have selected a program; without a program, the toggle is back on "Off" the next time you open the sub-tab. If you switch it off while a program is linked, the same confirmation dialog appears as with "Remove".
* If no program is linked yet, use the "Select" button to choose a program. The "Select certification program" dialog shows title, reference, validity period, recertification and required credit points. It only lists programs whose "Administrative access" contains the organisation of the product. In addition, you must be a certification program owner of the program or have the role Administrator, Principal or Course planner in one of its organisations. If the list stays empty, check the Administrative access of the program first.
* If a program is linked, a panel shows the program title and, if set, the reference. Validity period and required credit points appear there provided they are configured on the program, the recertification only if it is switched on for the program. Use "Open" to open the program in a new tab, provided you have access to the program. Use "Remove" to remove the link; the confirmation dialog "Remove certification program" completes the step. Participants who have already received a certificate remain members of the program.

The toggle and the "Select" and "Remove" buttons can be used by administrators, course planners and product owners.

![The Certification program toggle and the Select button as long as no program is linked](../../assets/course_planner_implementations_tab_settings_assessment_v2_en.png){ class="shadow lightbox" title="Assessment sub-tab of the settings of an implementation · 2026.10.02" }

![The program list with title, reference, validity period, recertification and required credit points](../../assets/course_planner_implementations_tab_settings_assessment_select_v2_en.png){ class="shadow lightbox" title="Select certification program dialog · 2026.10.02" }

![The linked program with validity period, recertification and the actions Remove and Open, shown when the Certification program toggle is on](../../assets/course_planner_implementations_tab_settings_assessment_linked_v2_en.png){ class="shadow lightbox" title="Assessment sub-tab of the settings · 2026.10.02" }

You can also add an implementation directly in the [certification program](../../Course_Planner_Certification_Programs.md#config_tab_implementations).

When [copying an implementation](../Copy.md#copy), OpenOlat applies the link to the certification program, provided you have permission for the program. If the permission is missing, the wizard shows the warning "The certification program cannot be applied due to a lack of permissions." Copying creates an entry in the program's activity log.

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Planner: Certification programs >](../../Course_Planner_Certification_Programs.md)<br>
[Implementations: Copy element >](../Copy.md)

**Further reading**<br>
[Implementations: Settings >](index.md)<br>
[Course Planner: Implementations >](../index.md)

[To the top of the page ^](#tab_settings_assessment)
