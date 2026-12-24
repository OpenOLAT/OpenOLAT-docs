# How do participants start an online meeting with Microsoft Teams? {: #teams_participants_open}


??? abstract "Objectives and content of this instruction"

    With the help of these instructions, you set up an online meeting with Microsoft Teams so that a group starts it by itself without a coach. You learn when this is recommended, what the organisation provides for this, which settings you select and what changes for coaches when a participant starts.


??? abstract "Target group"

    [x] Owners [x] Coaches  [x] Participants

    [x] Beginners [x] Advanced users  [ ] Experts


??? abstract "Expected previous knowledge"

    * You are the owner or coach of a course with the [Course Element "Microsoft Teams" >](../../manual_user/learningresources/Course_Element_Microsoft_Teams.md)<br>
    * For participants, [step 5](#step_5) is sufficient


---

## Why let participants start? {: #why}

A study group wants to meet online in the evening, and the coach is not there. Without a special setting, the button on the page of the online meeting stays locked for the study group until an owner or coach starts the online meeting. For such a meeting, you can allow the participants to start it. The study group then meets independently.

[To the top of the page ^](#teams_participants_open)

---

## Step 1: Clarify the prerequisites {: #step_1}

So that participants can start an online meeting, three things must be in place:

* **Microsoft Teams is enabled:** The system administration has switched on the module "Microsoft Teams" and enabled it for the place where you create the online meeting, for example for the course element.
* **The participants have a Microsoft account of the organisation:** They log in to OpenOlat via "Microsoft Azure AD". The login with OpenOlat username and password is not sufficient for starting.
* **A Microsoft account for opening is stored:** The organisation stores one of its Microsoft accounts in the server configuration of OpenOlat. Only then does the setting appear with which you allow participants to start.

You see whether the account is stored in the form of the online meeting ([step 4](#step_4)): if the setting "Participants can open the meeting" is missing there, the account is missing.

!!! info "Contact"

    If one of the three prerequisites is missing, contact your organisation. What the system administration sets up is described under [Microsoft Teams module: Prerequisites](../../manual_admin/administration/Teams_module.md#prerequisites).

[To the top of the page ^](#teams_participants_open)

---

## Step 2: Decide whether participants may start {: #step_2}

Is a coach planned for the online meeting? The answer determines what you select under "Participants can open the meeting".

!!! tip "Recommendation: Only a group without a coach starts by itself"

    * **A coach is planned:** Select "Not allowed". The coach starts the online meeting and logs in via "Microsoft Azure AD" to do so.
    * **No coach is planned:** Select "Allowed". The group starts by itself.

| Scenario | Setting | Reason |
|---|---|---|
| Study group, exchange among participants | "Allowed" | The group begins without waiting for a coach |
| Teaching, consultation hour, exam preparation and any other online meeting with a coach | "Not allowed" | The coach becomes Organizer and keeps breakout rooms, recording and control in Microsoft Teams |

Whoever starts an online meeting first determines who becomes Organizer in Microsoft Teams. The Organizer has full control over the online meeting and is the only one who can create breakout rooms. These are separate rooms for small groups; in the setting, OpenOlat calls them "group rooms". The diagram shows what changes with the setting:

![If a participant starts with Allowed, there are no breakout rooms for coaches and no meeting recording](assets/teams_participants_open_organizer_v1_en.svg){ class="shadow lightbox" title="Who starts and who becomes Organizer · 2026.12.24" }

!!! warning "Breakout rooms only if coaches start"

    If a participant starts, no coach becomes Organizer. Coaches then cannot create breakout rooms in this online meeting, even if they join later. The Organizer role cannot be changed afterwards.

With "Allowed", what counts is who starts first: a coach only becomes Organizer if they are faster than all participants.

[To the top of the page ^](#teams_participants_open)

---

## Step 3: Create the online meeting {: #step_3}

You create the online meeting in the running course, not in the course editor. Open the course element and click "Add online-meeting" in the tab "Meeting management". A selection of variants opens:<br>
`Course element "Microsoft Teams" > Meeting management > Add online-meeting`

So that participants can start, select one of these two variants:

* **Add online-meeting:** for a meeting with a fixed date. Fill in the fields "Name", "Start" and "End".
* **Add permanent meeting room:** for a study group that meets again and again. The online meeting has no date and is open at any time. Fill in the field "Name". The variant appears if the system administration permits it.

!!! info "Important"

    An owner or coach must start daily or weekly recurring online meetings, even if "Allowed" is selected. If a participant tries to, the error message "Organizer is missing" appears. For regular meetings of a study group, therefore create individual online meetings or a permanent meeting room.

**In a group**, open the tool "Microsoft Teams" in the menu of the group instead of the course element. The steps are the same. There is one exception if all members may manage online meetings in the group: the login via "Microsoft Azure AD" is then sufficient for the members, and whoever starts first becomes Organizer themselves. More on this under [Group tools](../../manual_user/groups/Using_Group_Tools.md).

[To the top of the page ^](#teams_participants_open)

---

## Step 4: Allow participants to open the meeting {: #step_4}

If the group meets without a coach, allow the participants to start. In the form of the online meeting, proceed in this order:

1. Set "Meeting recording" to "Off" if the switch is available. When meeting recording is switched on, the next selection is fixed to "Not allowed".
2. Under "Participants can open the meeting", select the card "Allowed". This is also necessary if you have only just switched off meeting recording: "Not allowed" is then still selected.
3. Under "Presenters", select who may share their screen and manage content in Microsoft Teams (Presenter role). For a new online meeting, "Everyone" is already selected with "Allowed".
      * "Organisation": all persons with a Microsoft account of the organisation.
      * "Everyone": all participants.
4. Click "Save".

![This is how participants may start: meeting recording off, card Allowed selected, Presenters set to Everyone](assets/teams_participants_open_settings_v1_en.png){ class="shadow lightbox" title="Dialog Add online-meeting · 2026.12.24" }

Check the settings before the first start. As soon as someone has started the online meeting, the form only displays them. If different settings are to apply after that, create a new online meeting.

Then pass the link to [step 5](#step_5) on to the participants.

[To the top of the page ^](#teams_participants_open)

---

## Step 5: Start as a participant {: #step_5}

This step is for participants.

1. Log in to OpenOlat via "Microsoft Azure AD" with the Microsoft account of your organisation. If you are already logged in with OpenOlat username and password, log out first.
2. In the course, open the course element for Microsoft Teams; in the image it is called "Lerngruppe online" (study group online). In a group, open the tool "Microsoft Teams".
3. Click "Select" next to the online meeting.
4. Click "Start the online-meeting". Microsoft Teams opens in a new tab.

![The button Start the online-meeting shows that you can open the online meeting yourself as a participant](assets/teams_participants_open_start_v1_en.png){ class="shadow lightbox" title="Page of the online meeting for participants · 2026.12.24" }

**From when?** Participants can start from the time that is shown as the start of the online meeting. Depending on the setting, owners and coaches can start a few minutes earlier (prep time). You start a permanent meeting room at any time.

**Is the button called "Join the online-meeting" and can you click it?** Then someone has already started. Click it to join.

**Is the button locked (greyed out) or does an error message appear?** This table shows the reason:

| What you see | Reason | What helps |
|---|---|---|
| "Join the online-meeting" locked, above it the warning "You need to log in with a Microsoft Azure account to create new online meetings." | You are logged in without a Microsoft account | Log out and log in again via "Microsoft Azure AD", or wait until someone else has started |
| "Join the online-meeting" locked, without a warning | Participants may not open this online meeting | Wait until an owner or coach has started |
| "Start the online-meeting" locked | The online meeting has not begun yet | Open the page again from the start time on |
| Error message "Organizer is missing" after clicking "Start the online-meeting" | The online meeting is one of a series of daily or weekly recurring meetings | Wait until an owner or coach has started |

[To the top of the page ^](#teams_participants_open)

---

## Step 6: Know the roles in the online meeting {: #step_6}

If a participant has started, the roles in Microsoft Teams are assigned as follows:

* **Organizer** is not a coach. Coaches therefore cannot create breakout rooms in this online meeting.
* **Presenters** are the persons according to the setting "Presenters". They share their screen and manage content.
* **Coaches** join at any time via "Join the online-meeting".

If you do need breakout rooms as a coach, create a new online meeting with "Not allowed" and start it yourself. More on the roles under [Roles in MS Teams](../../manual_user/learningresources/Course_Element_Microsoft_Teams.md#teams_roles).

[To the top of the page ^](#teams_participants_open)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Course Element "Microsoft Teams" >](../../manual_user/learningresources/Course_Element_Microsoft_Teams.md)<br>
[Microsoft Teams module >](../../manual_admin/administration/Teams_module.md)<br>
[Group tools >](../../manual_user/groups/Using_Group_Tools.md)

**Further reading**<br>
[Virtual classrooms >](../../manual_user/basic_concepts/Virtual_classrooms.md)<br>
[How do I set up groups to suit their purpose? >](../purpose_of_groups/purpose_of_groups.md)

[To the top of the page ^](#teams_participants_open)
