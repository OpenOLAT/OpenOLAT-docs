# Life cycles: Overview {: #lifecycles}

![The three entries Groups, Courses and User are listed under the Life cycles menu item: Life cycles menu in the system administration](../assets/admin_lifecycles_overview_v1_en.png){ width="207" class="shadow lightbox aside-left-lg" }

Groups, courses and accounts that nobody uses any more pile up over time. The life cycles clean them up after periods that you define once, instead of someone checking each object individually. Under `Administration > Life cycles`, you set up three of the four life cycles of OpenOlat in the system administration: the group life cycle, the course life cycle and the automatic user lifecycle. Each has its own trigger: for groups the time without a visit, for courses the course end, for accounts the time without a login. You see the menu with the role system administrator.

The fourth, the implementation life cycle, is not in this menu. It takes the implementations of the Course Planner through their status values and does not delete anything. The element type specifies its rules, and the individual implementation can override these rules, see [Configure automation](../../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.md#tab_settings_automation). [:octicons-tag-16:{ title="from Release 21.0 (OO-9452)" }](https://track.frentix.com/issue/OO-9452)

## Profile

Name | Life cycles
---------|----------
Available since | Release 16.1 (2021)

---

## Menu items {: #menu_items}

If you are looking for a menu item, the overview tells you in one sentence what it is for, and the link takes you to its description. The table follows the order of the menu "Life cycles".

| Menu item | Purpose |
|---|---|
| [Groups](../Automatic_Group_Lifecycle.md) | Inactivate, delete and permanently delete groups after a period without a visit. |
| [Courses](../Automatic_Course_Lifecycle.md) | Finish courses after the course end, move them to the trash and delete them permanently. |
| [User](Account_Lifecycle.md) | Automatically deactivate and delete accounts after a period without a login and define the notifications for the account expiration, i.e. for accounts with an expiry date. |

[To the top of the page ^](#lifecycles)

## Further information {: #further_information}

**Further reading**<br>
[User search >](../../usermanagement/Search_Users.md)<br>
[Create user >](../../usermanagement/Create_User.md)<br>
[How do I manage life cycles of groups, courses or user accounts? >](../../../manual_how-to/lifecycle/lifecycle.md)<br>
[Module Course Planner >](../Modules_Course_Planner.md)

[To the top of the page ^](#lifecycles)
