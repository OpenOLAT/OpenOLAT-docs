# Module Course reminders {: #reminders}

## Profile

Name | Course reminders
---------|----------
Available since | Release 10.3 (OO-1494)
Default setting | enabled
Controls | The automatic sending of the [reminders](../../manual_user/learningresources/Course_Reminders.md) from courses and of the reminders for recertification
Specialty / Note | On instances operated by frentix, the default setting may differ.

## What is the "Course reminders" module for? {: #purpose}

In the Course reminders module, system administrators define whether and when OpenOlat sends the reminders created in the courses automatically. In addition to the reminders in courses, the [recertification](../../manual_user/learningresources/Course_Settings_Assessment_Certificate.md) also needs this sending. You find the settings in the system administration under:<br>
`Administration > Modules > Course reminders`

## Set up the sending {: #sending}

![Switch to activate the course reminders, interval, reference sending time with time zone and the dispatch times calculated from them](assets/modules_course_reminders_v1_en.png){ class="shadow lightbox" title="Course reminders page in the system administration" }

With the "Reference sending time" and the time zone you define the time of day on which the sending is based. The box "Dispatch times based on the selected reference time" shows at which times OpenOlat then sends the reminders.

In the field "Interval" you choose how often OpenOlat sends the reminders:

* Once a day
* Twice a day
* 3 times a day
* 4 times a day
* Every 4 hours
* Every 2 hours
* Every hour

![Seven intervals to choose from, from Once a day to Every hour](assets/modules_course_reminders_interval_v1_en.png){ class="shadow lightbox" title="Interval field in the Course reminders module" }

!!! note "Note"

    If "Activate course reminders" is switched off, OpenOlat does not send any reminders automatically, not even from the courses. A course cannot override this setting. The list of reminders in a course then shows the note "Course reminders are currently disabled on the system."

## Further information {: #further_information}

[Course Settings - Tab Assessment: Certificates and recertification >](../../manual_user/learningresources/Course_Settings_Assessment_Certificate.md)<br>
[Course Reminders >](../../manual_user/learningresources/Course_Reminders.md)<br>
[Modules: Overview >](Modules/index.md)

[To the top of the page ^](#reminders)
