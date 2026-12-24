# Coaching - Pending memberships {: #pending_memberships}

Line managers, education managers or mentors often decide whether a person takes part in a training measure. If the person books an implementation via an offer that requires a confirmation, their membership waits for this decision. Under "Pending memberships" you see all waiting memberships of the people you are responsible for in one list. You accept or decline each one directly there, without opening the people one by one.<br>
`Coaching > Pending memberships`

The button "Pending memberships" is on the Coaching entry page in the group "Oversight", between "Assessment orders" and "Reports". When it appears is described in the section [Requirements](#pending_memberships_conditions); the conditions of all buttons are shown in [Who sees which button?](Coaching/Who_Sees_What.md#visibility).

[To the top of the page ^](#pending_memberships)

---

## Requirements {: #pending_memberships_conditions}

You see the button "Pending memberships" as a line manager, as an education manager or with a role from a user relation, for example as a mentor. Two conditions must be met for this:

1. In the system administration, the Course Planner module and the offer type "Invoice" are switched on.
2. Your role holds the right "Pending course booking orders". This right unlocks the button "Pending memberships".

If the button is missing for you, contact your system administration. The following paths are intended for system administrators.

For line managers and education managers, system administrators set the right at the organisation. It is indented below "View bookings" and can only be set once "View bookings" is set:<br>
`Administration > Modules > Organisations > Segment "Organisations structures" > "Organisation unit (top level)" > Segment "Line managers" or "Education managers" > Option "Pending course booking orders"`<br>
What each right does is described in [Module Organisations: The rights in detail](../../manual_admin/administration/Modules_Organisations.md#rights_linemanager).

For a role from a user relation, system administrators set the right at the role itself:<br>
`Administration > Modules > Role user to user`<br>
More about that: [Module Role user to user](../../manual_admin/administration/Modules_Role_User_To_User.md).

[To the top of the page ^](#pending_memberships)

---

## Confirm pending memberships [:octicons-tag-16:{ title="from Release 20.1.5 (OO-8892)" }](https://track.frentix.com/issue/OO-8892){:target="_blank"} {: #linemanager_educationmanager_confirm_membership}

You decide on a pending membership in two ways: for all your people in one list via the button "Pending memberships", or for a single person in their detail view.

!!! info "How do pending memberships arise?"

    Coaching shows pending memberships in implementations that were booked via an offer for which the option "With confirmation" is selected under "Membership". The booking was made either by the person in the catalog, by you with "Book on behalf of", or by someone in the Course Planner who selected such an offer in the step "Booking order" when adding the person.

    If someone adds the person in the Course Planner with "Without booking order" and selects the option "With confirmation" in the step "Membership", the membership is pending. However, it appears in Coaching neither in the notice nor in the list, because there is no booking order for it.

    More about that: [Confirmation of the membership in the Course Planner >](Course_Planner_Implementations/Members.md#confirm_membership)

### All people: via the button "Pending memberships" [:octicons-tag-16:{ title="from Release 20.2 (OO-8894)" }](https://track.frentix.com/issue/OO-8894){:target="_blank"} {: #pending_memberships_list}

If you decide for several people, you work through the open memberships fastest in one list. On the Coaching entry page, click the button "Pending memberships". OpenOlat shows one row per pending membership with the "First name" and "Last name" of the person, the "Title" and the "Reference" of the implementation, "Begin", "End", "Type" and "Confirmation until". People who may see administrative user properties also see the column "Username". The list is sorted by "Confirmation until", the earliest deadline is at the top.

Which people the list shows depends on your role:

* **Line managers and education managers** see the people of the organisations in which they have this role with the right "Pending course booking orders".
* **Roles from a user relation** see the people assigned to them via this relation, if the role holds the right.

The search field above the list finds entries by title, reference and name of the person, also with a part of the word. The asterisk `*` stands as a wildcard for any characters.

[To the top of the page ^](#pending_memberships)

### A single person: via their detail view {: #pending_memberships_person}

If you are looking at a single person, you decide directly with them. To do this, select the relevant person in Coaching. If the person has a pending membership, their detail view shows a notice at the top with the number of pending memberships and the link "Go to confirmation". It opens the list "Pending memberships" in the tab "Bookings". You reach the same list via the tab "Bookings" and the switch "Pending memberships", see [Person detail view: Bookings](Coaching_People/Person_Detail_View.md#tab_bookings).

![Path to the decision on a pending membership: link Go to confirmation in the notice, tab Bookings with the list Pending memberships and the buttons Accept and Decline in the expanded row, all marked](assets/coaching_people_line_manager4_v2_en.png){ class="shadow lightbox" title="Tab Bookings of a person in Coaching · 2026.10.26" }

[To the top of the page ^](#pending_memberships)

### Accept or decline {: #pending_memberships_decide}

In both lists you decide per row in three ways:

* **Symbols in the row**: The columns "Accept" and "Decline" each carry a thumb symbol. You hide these columns via the table settings.
* **Menu "More actions"**: The symbol with the three dots at the end of the row offers "Accept" and "Decline".
* **Details of the membership**: A click on the plus symbol at the beginning of the row or on the title expands the details. At the top right of the details are the buttons "Accept" and "Decline".

OpenOlat then opens a dialog that summarizes your decision. Via the symbols and the menu it is called "Accept membership" or "Decline membership". In the field "Administrative comment" you record a comment on the decision if required. With one of the following buttons you confirm the decision, whether accept or decline:

* "Apply" saves the decision and notifies the person by e-mail.
* "Apply without notification" is a button of its own and saves the decision without an e-mail.
* "Apply with customized notification" is in the menu next to "Apply". With it you adapt the text of the e-mail before it is sent.

After the decision, the row disappears from the list, and OpenOlat confirms it with the message "The pending membership has been accepted." or "The pending membership has been declined."

[To the top of the page ^](#pending_memberships)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Coaching - Who sees what? >](Coaching/Who_Sees_What.md)<br>
[Module Organisations >](../../manual_admin/administration/Modules_Organisations.md)<br>
[Module Role user to user >](../../manual_admin/administration/Modules_Role_User_To_User.md)<br>
[Course Planner: Implementations >](Course_Planner_Implementations/index.md)<br>
[Coaching - People: Person detail view >](Coaching_People/Person_Detail_View.md)

**Further reading**<br>
[Coaching: Overview >](Coaching/index.md)<br>
[Coaching: Line managers and education managers >](Coaching_People/Line_Managers.md)<br>
[Coaching: Order management >](Coaching_Order_Management.md)<br>
[Catalog 2.0 - Offers >](catalog2.0_angebote.md)<br>
[Roles >](../basic_concepts/Roles/index.md)

[To the top of the page ^](#pending_memberships)
