# Coaching - People {: #people}

You see the people you coach in Coaching under the button "People" in one list: the people from all courses you own, coach or accompany as master coach, and from your responsibilities as line manager, education manager, principal or in an own role. You find "Coaching" in the main navigation. In the list you search for a person, write them an e-mail and open their detail view to see how far they have got in their courses. You open the list under:<br>
`Coaching > People`

If you have several of these roles, you select with scope buttons above the list in which role you see the list. What you do next with a person depends on this role:

| Topic | Purpose |
|---|---|
| [Participants](Participants.md) | As coach, owner or master coach, you open the detail view of a person, also directly from a course with "Open in Coaching", and jump into their courses. |
| [Line managers and education managers](Line_Managers.md) | As line manager or education manager, you create accounts, activate pending accounts, book people and confirm pending memberships; plus the scope buttons "As principal" and own roles. |
| [Person detail view](Person_Detail_View.md) | Under the scope buttons that begin with "As", except "As principal", you see the courses, events, evidence of achievement, bookings and further details of a person in tabs. |

![The button People in the group People and courses on the Coaching entry page leads to the list of all people you coach](../assets/coaching_people1_v3_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }


![Marked scope buttons Participants and As line manager above the people list with courses, visits, progress and success status; which scope buttons appear depends on your roles](../assets/coaching_people_who_v3_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.12.09" }


## Search for people {: #user_search}

If you are looking for a specific person you coach, you do not have to browse the list. The search field on the entry page of Coaching takes you directly to them and to their courses.

![Marked search field next to the title of the entry page with the placeholder Who do you want to coach?, the Search button and the Search form link](../assets/coaching_user_search1_v4_en.png){ class="shadow lightbox" title="Coaching entry page · 2026.12.09" }

Enter a name or a part of it and click "Search". OpenOlat opens the "People" list with the matches. Separate several search terms with a space or a comma; a person appears when all terms apply to them. The asterisk `*` stands for any number of characters, for example `Mei*` for all names beginning with "Mei". The asterisk behaves in the same way as in the course search in Coaching [:octicons-tag-16:{ title="from Release 20.3.7 (OO-9630)" }](https://track.frentix.com/issue/OO-9630){:target="_blank"}.

!!! tip "Tip"

    If you click "Search" without entering a name, you get the list of all people you coach. Above the list, you narrow it down with the filters "Organisations", "Not visited", "Last visit" and "Success status"; you add the filter "Certificates" with "More...". The filter "Organisations" only exists when your instance uses organisations.

![Complete list of the people you coach with the filters Organisations, Not visited, Last visit and Success status, after a search without input](../assets/coaching_user_search2_v2_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.10.22" }

### Search form {: #search_form}

Only administrators, learning resource managers and principals see the "Search form" link below the search field, and only if the search field appears. The search field only appears together with the "People" button, see [Who sees which button?](../Coaching/Who_Sees_What.md#visibility). Administrators and learning resource managers without a further coaching role therefore see neither the search field nor the link. [:octicons-tag-16:{ title="from Release 21.2.0 (OO-9652)" }](https://track.frentix.com/issue/OO-9652){:target="_blank"}<br>
The link opens the user search, where you search by username and further account details. In these fields, too, the asterisk `*` stands for any number of characters.

![Search form with fields from Username to Title, the checkbox Only active and the button Search](../assets/coaching_user_search3_v2_en.png){ class="shadow lightbox" title="User search in Coaching · 2026.10.22" }

[To the top of the page ^](#people)

---

## WHOM does the list show? [:octicons-tag-16:{ title="from Release 20.0.0 (OO-8374)" }](https://track.frentix.com/issue/OO-8374){:target="_blank"} {: #people_who}

The button "People" in Coaching shows the list of the people you coach. The section [Who sees which button?](../Coaching/Who_Sees_What.md#visibility) shows with which roles you see the button.

  * The list shows the participants from all coached courses. The [assessment tool](../../learningresources/Assessment_tool_overview/index.md) of a course, in contrast, only shows the participants of this course.
  * Coaches only see the participants they coach.
  * The people you coach are grouped by the roles you have in relation to the person. Depending on your roles, you call up presorted lists with the scope buttons, in this order [:octicons-tag-16:{ title="from Release 21.2 (OO-9946)" }](https://track.frentix.com/issue/OO-9946){:target="_blank"}:
    * "Participants": the participants of the courses in which you are coach, owner or master coach, see [Coaching - People: Participants](Participants.md)
    * "As principal", see [Scope "As principal"](Line_Managers.md#scope_principal)
    * "As line manager" and "As education manager", see [Coaching - People: Line managers and education managers](Line_Managers.md#linemanager_educationmanager). These scope buttons only appear if system administrators have switched on the module Organisations.
    * "As" with the name of each own role in which people are assigned to you, for example As "Mentor", see [Scope with an own role](Line_Managers.md#scope_relation)
  * If only one of these scope buttons applies to you, the scope buttons are absent and the list directly shows the people of this role. "Participants" counts as one scope button, even if you are a coach in one course and an owner in another.

[To the top of the page ^](#people)

---


## WHAT does the list show? [:octicons-tag-16:{ title="from Release 20.0.3 (OO-8591)" }](https://track.frentix.com/issue/OO-8591){:target="_blank"} {: #people_what}

You can define the displayed columns yourself by clicking on the gear icon at the top right above the list. The available columns may vary depending on the selected scope button.

With the search field above the list, you narrow down the people by name and further account details. Separate several search terms with a space or a comma; a person appears when all terms apply to them. The asterisk `*` stands for any number of characters, for example `Mei*` for all names beginning with "Mei". The wildcard behaves in the same way as in the [course search in Coaching](../Coaching_Courses.md#courses_search) [:octicons-tag-16:{ title="from Release 20.3.7 (OO-9630)" }](https://track.frentix.com/issue/OO-9630){:target="_blank"}.

* **Status**<br> Whether the person is online at the moment. The column only appears if system administrators have switched on the chat and the private chat.
* **Username**
* **Last name, First name**<br>Clicking on the username, last name or first name of a person opens their detail view. Under "Participants" it shows the courses of the person, see [What the detail view shows](Participants.md#person_detail_view_coach). Under the scope buttons that begin with "As", except "As principal", it shows tabs, see [Coaching - People: Person detail view](Person_Detail_View.md).
* **E-mail**
* **Gender**
* **Birth date**
* **Organisation**<br> Only if the module Organisations is activated: Which organisation unit does the person belong to? _(This information is particularly interesting for education managers.)_
* **Courses**<br> In how many courses is the person a participant? Under "Participants", only the courses in which you are coach, owner or master coach count. Under the other scope buttons, all courses of the person with the status "Access for coach", "Published" or "Finished" count, including courses of other organisations.
* **Not visited**<br> In how many of these courses is the person a participant but has never visited the course?
* **Last visit**<br> How many days ago did the person last visit one of these courses?
* **ø Progress**<br> Average across the same courses as in the column "Courses"
* **Success status**
    * "Passed"/"Not passed"/"Undefined" in graphic depiction
    * "Passed"/"Not passed"/"Undefined" in numbers
* **Certificates**<br> Number of certificates received / Number of possible certificates
* **Further actions** _(icon with 3 dots)_<br>
    * Contact (by e-mail)

!!! tip "Exact numbers for the success status"

    Hover the mouse over the graphic bar in the "Success status" column. A tooltip shows the exact numbers with their share in percent, for example "Passed: 12 (60%) | Not passed: 3 (15%) | Undefined: 5 (25%)" [:octicons-tag-16:{ title="from Release 20.3.0 (OO-9229)" }](https://track.frentix.com/issue/OO-9229){:target="_blank"}.

[To the top of the page ^](#people)

---


## Contacting coached people [:octicons-tag-16:{ title="from Release 20.0.3 (OO-8591)" }](https://track.frentix.com/issue/OO-8591){:target="_blank"} {: #contact}

To send an e-mail to a specific person, click on the 3 dots at the end of their row and select "Contact".

To write an e-mail to several people, select the relevant people in the first column. A "Contact" button then appears above the list.

![Marked: button Contact with the note 2 selected entries above the list; highlighted are the two checked people and the entry Contact in the row menu](../assets/coaching_people_contact_v3_en.png){ class="shadow lightbox" title="People list in Coaching · 2026.12.09" }

[To the top of the page ^](#people)

---


## Further information {: #further_information}

**Further reading**<br>
[Coaching - Overview >](../Coaching/index.md)<br>
[Coaching: Assessment orders >](../Coaching_Assessment_Orders.md)<br>
[Coaching: Groups >](../Coaching_Groups.md)<br>
[Coaching: Order management >](../Coaching_Order_Management.md)<br>
[Roles and Rights: Which roles are available? >](../../basic_concepts/Roles/index.md)

[To the top of the page ^](#people)
