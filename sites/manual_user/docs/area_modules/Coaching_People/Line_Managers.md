# Coaching - People: Line managers and education managers {: #line_managers}

If you are a line manager or education manager in your organisation, you support the people of your organisation unit in Coaching: you follow their learning progress, create accounts and activate pending accounts, book people into implementations and confirm pending memberships. This page describes what you need for this and how you proceed. What distinguishes the two roles is described in [Roles and Rights](../../basic_concepts/Roles/index.md). At the end of the page, two sections describe the scope buttons "As principal" and "As" with the name of an own role.<br>
`Coaching > People > Scope "As line manager"`<br>
`Coaching > People > Scope "As education manager"`

## Scope "As line manager" and "As education manager" [:octicons-tag-16:{ title="from Release 20.0.0 (OO-7839)" }](https://track.frentix.com/issue/OO-7839){:target="_blank"} {: #linemanager_educationmanager}

Line managers and education managers find an additional button under People in Coaching, under which they find all people they are responsible for in their role.

![Marked scope button As line manager next to Participants; for education managers, the button As education manager appears in the same place](../assets/coaching_people_line_manager1_v3_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.12.09" }

What the detail view of a person shows under this scope is described in [Coaching - People: Person detail view](Person_Detail_View.md).

[To the top of the page ^](#line_managers)

---

## Extended people view [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9168)" }](https://track.frentix.com/issue/OO-9168){:target="_blank"} {: #linemanager_educationmanager_extended_view}

In the people list under the scope "As line manager" or "As education manager", all users of the organisation are displayed, by default including its sub-organisations, regardless of their role. People with the role Guest or Invitee are excluded.

If a person has further roles besides the author role, an info message with an icon appears in the detail view: "Due to additional organisational roles, administration is restricted for this person." In this case:

* The tabs "Profile" and "Account" are read-only.
* The action "Reset password" is not available.

[To the top of the page ^](#line_managers)

---

## Requirements {: #linemanager_educationmanager_conditions}

You see the additional scope button "As line manager" or "As education manager" if requirements 1 and 2 are met. What you can see and do under the button is determined by requirement 3.

**Requirement 1:**
The module "Organisations" must be activated in the system administration.<br> `Administration > Modules > Organisations`

**Requirement 2:**
The role must be assigned to you yourself. Administrators do this in the user management:<br> `User management > Select person > Tab Roles`

**Requirement 3:**
System administrators grant your role the rights you need in the system administration. Without a right, the corresponding tab or button is missing. To confirm pending memberships, your role needs the right "View bookings" and the right "Pending course booking orders" indented below it. The second can only be set once the first is set:<br>
`Administration > Modules > Organisations > Tab Organisations structures > "Organisation unit (top level)" > Tab Line managers or Education managers > Options "View bookings" and "Pending course booking orders"`<br>
What each right does is described in [Module Organisations: The rights in detail](../../../manual_admin/administration/Modules_Organisations.md#rights_linemanager).

[To the top of the page ^](#line_managers)

---

## Create account for employees [:octicons-tag-16:{ title="from Release 20.0.1 (OO-8491)" }](https://track.frentix.com/issue/OO-8491){:target="_blank"} {: #linemanager_educationmanager_create_account}

As a line manager or education manager, you will find the button "Create account" at the top right in Coaching. It opens a form for entering the necessary details to add people not yet registered to OpenOlat.

Whether this button is available is defined in the system administration. The option "Create accounts" is indented below "Edit profile", which is indented below "View profile". It can only be set once both of these rights are set:<br>
`Administration > Modules > Organisations > Tab Organisations structures > "Organisation unit (top level)" > Tab Line managers or Education managers > Option "Create accounts"`

An account created by line managers or education managers automatically contains an assignment of the newly registered person to the organisation unit of the line manager or education manager.

![Marked button Create account at the top right; the scope As line manager is selected, with the filter tabs All, Relevant, Without courses and To be confirmed](../assets/coaching_people_line_manager2_v3_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.12.09" }

[To the top of the page ^](#line_managers)

---

## Activate pending accounts {: #linemanager_educationmanager_activate_accounts}

If a new person has registered themselves, OpenOlat creates their account with the status "Pending", depending on the setting of the [self-registration](../../../manual_admin/administration/Login_Self-Registration.md#account_status). With a pending account, the person cannot log in yet. As a line manager or education manager, you activate such accounts yourself in Coaching, without the user management.

For this, the button "Activate pending accounts" appears at the top right of the page "People", regardless of the selected scope button. It appears if your role has the right "Pending account activation" and at least one account in your organisations is pending. One click opens the list of the pending accounts. This is how you activate an account:

1. Tick the people in the first column.
2. Click "Change status" above the list.
3. In the dialog, select the new status under "Status", usually "Active".
4. Confirm in the dialog with "Modify status".

If the button is missing although there are pending accounts, ask your system administrators to grant your role the right "Pending account activation". The right is indented below "View profile" and can only be set once "View profile" is set:<br>
`Administration > Modules > Organisations > Tab Organisations structures > "Organisation unit (top level)" > Tab Line managers or Education managers > Option "Pending account activation"`<br>
What the right does is described in [Module Organisations: The rights in detail](../../../manual_admin/administration/Modules_Organisations.md#rights_linemanager).

[To the top of the page ^](#line_managers)

---

## Book participants on behalf of someone {: #linemanager_educationmanager_book_participants}

If you, as a line manager or education manager, want to book a person already registered in OpenOlat into an implementation, select the person in Coaching and click the button "Book on behalf of". There you select the implementation in which the person should participate. Only implementations are available for selection, no courses or other learning resources. Offers with PayPal or PayPal Checkout do not appear there.

Whether this button is available is defined in the system administration. The option "Create booking on behalf of" is indented below "View bookings" and can only be set once "View bookings" is set:<br>
`Administration > Modules > Organisations > Tab Organisations structures > "Organisation unit (top level)" > Tab Line managers or Education managers > Option "Create booking on behalf of"`

People with an [own role](../../basic_concepts/Assign_Roles.md#role_assignment_relations) also see the button if the same right is assigned to the role.

If the offer uses forms, OpenOlat guides you through the [booking wizard](../catalog2.0_angebote.md#offer_booking_wizard). You fill in the forms on behalf of the person. The answers belong to the booking order of the booked person, not to yours. [:octicons-tag-16:{ title="from Release 21.1 (OO-9742)" }](https://track.frentix.com/issue/OO-9742){:target="_blank"}

![Marked button Book on behalf of at the right above the tabs of the detail view of a coached person](../assets/coaching_people_line_manager3_v2_en.png){ class="shadow lightbox" title="Detail view of a person in Coaching · 2026.10.26" }


**Example 1:**<br>
A new employee is to complete several introductory courses next month.

**Example 2:**<br>
Your employees are required to take safety or compliance courses. As you are responsible as line manager or education manager, you book all persons yourself.

[To the top of the page ^](#line_managers)

---

## Confirm pending memberships [:octicons-tag-16:{ title="from Release 20.1.5 (OO-8892)" }](https://track.frentix.com/issue/OO-8892){:target="_blank"} {: #linemanager_educationmanager_confirm_membership}

Line managers and education managers often decide whether learners can participate in a training measure. With the necessary rights (see [Requirements](#linemanager_educationmanager_conditions)), they accept or decline pending memberships in Coaching.

To do this, select the relevant person in Coaching. If the person has a pending membership, their detail view shows a notice with the link "Go to confirmation". It opens the list "Pending memberships" in the tab "Bookings". A click on the plus symbol at the beginning of a row expands the details of the membership.

At the top right of the expanded details, you decide on the membership with the buttons "Accept" and "Decline".

Alternatively, use the link in the notification. If the Course Planner module and the offer type "Invoice" are switched on and you have the right "Pending course booking orders", the button "Pending memberships" in the group "Oversight" of the Coaching entry page additionally leads to a list of all open memberships; its search field knows the asterisk `*` as a wildcard.

![Path to the decision on a pending membership: link Go to confirmation in the notice, tab Bookings with the list Pending memberships and the buttons Accept and Decline in the expanded row, all marked](../assets/coaching_people_line_manager4_v2_en.png){ class="shadow lightbox" title="Tab Bookings of a person in Coaching · 2026.10.26" }

!!! info "How do pending memberships arise?"

    Coaching shows pending memberships in implementations that were booked via an offer for which the option "With confirmation" is selected under "Membership". The booking was made either by the person in the catalog, by you with "Book on behalf of", or by someone in the Course Planner who selected such an offer in the step "Booking order" when adding the person.

    If someone adds the person in the Course Planner with "Without booking order" and selects the option "With confirmation" in the step "Membership", the membership is pending. However, it appears in Coaching neither in the notice nor in the list, because there is no booking order for it.

    More about that: [Confirmation of the membership in the Course Planner >](../Course_Planner_Implementations.md#confirm_membership)

[To the top of the page ^](#line_managers)

---

## Observational tasks {: #linemanager_educationmanager_observe}

If you are a line manager or education manager, you can inform yourself about the learning progress within your organisation unit in Coaching at any time. Automatic notification about all certificates received is also possible.

As a line manager or education manager, you generally receive read access. In the courses, the coaches and course owners edit.

**Examples:**<br>

* You can see who is attending which courses, but you cannot access checklists, tasks etc. within the courses to view the entries of the participants.
* You can view received badges and other performance data, but you cannot award badges yourself.
* You can view absences, but you cannot record them yourself. The course owners and coaches do this. You do create absence reports yourself, provided your organisation has the right for it, see [Coaching - Reports](../Coaching_Reports/index.md#booking_absence_templates).
* You can view the credit point balance and the transactions of a person, but you cannot credit, remove or cancel credit points. This way you see, for example, whether someone has collected enough credit points for the recertification in a certification program. [:octicons-tag-16:{ title="from Release 21.1 (OO-9490)" }](https://track.frentix.com/issue/OO-9490){:target="_blank"}

In the detail view of a person, you find this information in separate tabs: the courses attended in the tab [Courses](Person_Detail_View.md#tab_courses), the badges received in the tab [Badges](Person_Detail_View.md#tab_badges), the absences in the tab [Events & Absences](Person_Detail_View.md#tab_lectures) and the credit points in the tab [Credit points](Person_Detail_View.md#tab_credit_points). Which tab belongs to which right is described in the [detail view of a person](Person_Detail_View.md#person_detail_view_tabs) for each tab.

If you, as a line manager or education manager, want certain rights, you can have them set up by system administrators. The screenshot below shows which options system administrators can set in the tab "Line manager" of an organisation. (The same options exist for education managers.)

![Rights of the role Line manager as a checkbox list, from View courses and CPL products to View "Reset password" action, all set](../assets/coaching_people_line_manager5_v2_en.png){ class="shadow lightbox" title="Tab Line manager of an organisation · 2026.10.26" }

What each of these rights does is described in the administration manual under [Module Organisations: Line managers](../../../manual_admin/administration/Modules_Organisations.md#edit_linemanager).

[To the top of the page ^](#line_managers)

---

## Scope "As principal" {: #scope_principal}

If you have the role Principal in an organisation, the scope button "As principal" shows you all users of the organisations in which you have this role. As in the [extended people view](#linemanager_educationmanager_extended_view), people with the role Guest or Invitee are missing. The list opens with the filter tab "All".

Principals see, but do not change anything, see [Roles and Rights](../../basic_concepts/Roles/index.md). System administrators set rights for Coaching only for line managers, education managers and own roles, not for principals. Under "As principal", the detail view of a person therefore shows no tabs.

[To the top of the page ^](#line_managers)

---

## Scope with an own role {: #scope_relation}

If people are assigned to you via an [own role](../../basic_concepts/Assign_Roles.md#role_assignment_relations), for example as mentor, a scope button "As" with the name of this role appears, for example As "Mentor". It shows the people assigned to you via this relation. Above the list is the filter tab "All" and, if the role holds the right "Pending course booking orders", the filter tab "To be confirmed".

What you see and may do under this scope is defined by system administrators on the role itself:<br>
`Administration > Modules > Role user to user`<br>
As under "As line manager", the detail view of a person shows the tabs for which your role has the right, see [Coaching - People: Person detail view](Person_Detail_View.md#person_detail_view_tabs).

[To the top of the page ^](#line_managers)

---

## Further information {: #further_information}

**Mentioned on this page**<br>
[Roles and Rights: Which roles are available? >](../../basic_concepts/Roles/index.md)<br>
[Coaching - People: Person detail view >](Person_Detail_View.md)<br>
[Module Organisations >](../../../manual_admin/administration/Modules_Organisations.md)<br>
[Self-registration >](../../../manual_admin/administration/Login_Self-Registration.md)<br>
[Roles and Rights: Assign roles >](../../basic_concepts/Assign_Roles.md)<br>
[Catalog 2.0 - Offers >](../catalog2.0_angebote.md)<br>
[Course Planner: Implementations >](../Course_Planner_Implementations.md)<br>
[Coaching: Reports >](../Coaching_Reports/index.md)

**Further reading**<br>
[Coaching - People >](index.md)<br>
[Coaching: Order management >](../Coaching_Order_Management.md)<br>
[Coaching: Educational products >](../Coaching_Educational_Products.md)

[To the top of the page ^](#line_managers)
