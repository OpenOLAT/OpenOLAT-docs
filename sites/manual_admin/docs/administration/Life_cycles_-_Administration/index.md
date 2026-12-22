# Lifecycles: Overview {: #lifecycles}

## Profile

Name | Lifecycles
---------|----------
Available since | Release 16.1 (2021)

## What is the "Lifecycles" menu for? {: #purpose}

![The three entries Groups, Courses and User in the expanded Lifecycles menu of the system administration](../assets/admin_lifecycles_overview_v2_en.png){ width="207" class="shadow lightbox aside-left-lg" title="Lifecycles menu of the system administration · 2026.12.22" }

In the "Lifecycles" menu, system administrators define once after which periods groups, courses and accounts that are no longer needed are inactivated, finished or deleted. This keeps the instance tidy without anyone checking each object individually. You find the menu in the system administration under:<br>
`Administration > Lifecycles`

Here you set up three of the four lifecycles of OpenOlat. Each has its own trigger:

- **Group lifecycle:** the time without a visit
- **Course lifecycle:** the course end
- **Automatic user lifecycle:** the time without a login

The fourth, the implementation lifecycle, belongs to the Course Planner. It changes the status of implementations and does not delete anything. It is set up there: on the element type for all implementations of this type, or differently on the individual implementation. How to do this is described under [Configure automation](../../../manual_user/area_modules/Course_Planner_Implementations/Settings/Automation.md#tab_settings_automation). [:octicons-tag-16:{ title="from Release 21.0 (OO-9452)" }](https://track.frentix.com/issue/OO-9452)

---

## Menu items {: #menu_items}

If you are looking for a menu item, the overview tells you in one sentence what it is for, and the link takes you to its description. The table follows the order of the menu "Lifecycles".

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
