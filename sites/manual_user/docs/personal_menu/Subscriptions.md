# User tools: Subscriptions {: #subscriptions}

![Entry Subscriptions, marked with a frame, in first place in the section Personal tools of the personal menu: entry point to the overview of changes in all subscribed elements](assets/pers_menu_subscriptions_v4_en.png){ class="aside-right lightbox" }

## Profile

Name | Subscriptions
---------|----------
Icon | :o_icon_o_icon_notification:
Available since | Release 7.1 or earlier
Functional group | User tools
Purpose | Follow changes in subscribed courses, groups, projects and binders
Specialty / Note | Also available to invited external persons

:octicons-device-camera-video-24: **Video introduction (German)**: [Subscriptions](<https://www.youtube.com/embed/h9gOqt7TR7Q>){:target="_blank"}


Subscribe to elements in courses, groups, projects and binders to find out quickly what has changed there.

The following elements can be subscribed to:

  * Forum
  * Folder
  * Wiki
  * Calendar
  * Task
  * File dialog
  * Binders (Portfolio 2.0)
  * Notifications
  * Participant folder
  * Blog
  * Podcast
  * Video
  * Projects [:octicons-tag-16:{ title="from Release 18.0 (OO-6980)" }](https://track.frentix.com/issue/OO-6980)

<br>

## Set up a subscription {: #activate_abo}

If you click the bell icon in the upper-right corner of a subscribable course element, you see an overview of the updates that have been made in that course element.

If you switch on "Subscribe" in this pop-up window, you automatically receive all notifications about updates in that course element. You then no longer have to check the bell icons of the individual course elements yourself.

![The framed bell icon opens the toggle Subscribe, the tabs Last 7 days, Last 4 weeks and Last 6 months, and the latest messages](assets/pers_menu_subscriptions_activate_v1_en.png){ class="shadow lightbox" title="Pop-up Subscriptions in the course element Forum · 2026.10.02" }

For a binder, whether your own or one shared with you, the bell icon is not in a course element but in the binder itself: open the binder, switch to the "History" tab and click the bell icon at the top right next to the heading. In the pop-up window, switch on "Subscribe". For more information, see [My binders](../area_modules/My_portfolio_binders.md).

[To the top of the page ^](#subscriptions)

---


## View notifications from subscriptions {: #view_notifications}

Under "Subscriptions" in the personal menu, you can view all your news in one place. If you have selected "Subscriptions" as a tool in the settings under [User tools](Settings.md#personal_tools), it appears as an icon in the main navigation instead.

On the overview page, in the **"News"** tab, you select the period under "Modifications since" and display the changes. With "Send news via e-mail" you also receive the list by e-mail.

![Framed date field Modifications since sets the period, below it the changes per subscription, on the right the button Send news via e-mail](assets/subscriptions_news_v2_en.png){ class="shadow lightbox" title="Tab News on the page Subscriptions · 2026.12.07" }

All your subscriptions are listed in the **"Subscriptions"** tab. With the toggle in the "Status" column you suspend a subscription temporarily, with the trash icon you delete it.

![List of all subscriptions with a filter by section; framed the Status column with the toggle ON or OFF and the trash icon per row to suspend or delete](assets/subscriptions_subscriptions_v2_en.png){ class="shadow lightbox" title="Tab Subscriptions on the page Subscriptions · 2026.12.07" }

You can also use **RSS** to keep informed about the changes (see below).

How often you receive change notifications by e-mail, or whether you do not want to receive them at all, is set under:<br>
`Personal menu > Settings > Tab "System" > General system settings > E-mail notification`

OpenOlat itself sends the e-mails according to a schedule that is set in the server configuration for the whole instance; by default, the sending runs every two hours. If your interval ends between two runs of the sending, the e-mail only arrives with the next run. If you have chosen "Never", you receive no e-mail, but you still see the news here in the "News" tab. More about this: [Settings: E-mail notification](Settings.md#notification_interval)

If the **Portal** is activated, the change notifications are also displayed there under "My notifications".

!!! note "Example: New test results"

    Persons with access to the assessment tool (e.g. coaches or course owners) can be notified when new test results have been received. User managers can be notified when new users have registered.

[To the top of the page ^](#subscriptions)

---


## Global subscriptions [:octicons-tag-16:{ title="from Release 17.2.4 (OO-6739)" }](https://track.frentix.com/issue/OO-6739) {: #global_subscriptions}

If the global subscription for learning resources is activated, the status changes of your learning resources are listed under the personal subscriptions in the "News" tab and are also included in the e-mail with the news from your subscriptions.

The function is activated by default and applies to owners of courses and learning resources. In the "Subscriptions" tab, owners switch the global subscription off or on again; it cannot be deleted.


!!! note "Example: Notification of status change of learning resources"

    Owners of courses and learning resources sometimes need to be informed when the status of their resources is changed by other authors or, when using the automatic course lifecycle, by the system. This can be important, for example, if several responsible persons administer a course together or if the course is explicitly set to the status "Finished" or "Deleted".

[To the top of the page ^](#subscriptions)

---


## Unsubscribe {: #unsubscribe}

If you no longer want the subscription, you can unsubscribe in the same place as "Subscribe" or delete it in the "Subscriptions" tab with the trash icon.

The subscription also expires if you are no longer a member of the corresponding course or group (direct member or member via group).

!!! note "Note"

    All subscriptions of a person are displayed in **User management**. User managers can also delete them there.

[To the top of the page ^](#subscriptions)

---


## News per RSS {: #rss}

**Why should I know what RSS is?**

Thanks to RSS, you are quickly and conveniently informed about changes in the forums and folders you have subscribed to. At a glance, you can see the headings of new posts and what has happened since your last visit. You also receive the corresponding links to jump directly to the "place of action" in OpenOlat. All you need for this service is the Internet address of the RSS file provided for you and a so-called RSS reader.

**Where can I find the address of the RSS file?**

Open the "RSS news Feed" tab and click the link with the icon ![Icon RSS](assets/icon_rss_small.png). A new browser window opens. Ignore the content of the page and copy the web address (URL) to the clipboard. Then paste the web address into your RSS reader.

![Tab RSS news Feed with the personal link OpenOlat news and the RSS icon, whose web address goes into the RSS reader](assets/subscriptions_rss_v2_en.png){ class="shadow lightbox" title="Tab RSS news Feed on the page Subscriptions · 2026.12.07" }


**How do I get an RSS reader?**

We recommend the following search terms: _RSS reader_, _RSS newsreader_, _feedreader_ to find a suitable RSS reader for you.

[To the top of the page ^](#subscriptions)

---


## Further information {: #further_information}

**Mentioned on this page**<br>
[My binders >](../area_modules/My_portfolio_binders.md)<br>
[Personal Configuration: Settings >](Settings.md)

**Further reading**<br>
[Course Element "Info messages" >](../learningresources/Course_Element_Notifications.md)<br>
[Landing pages >](../../manual_admin/administration/Landing_pages.md)<br>
[Core configuration: Overview >](../../manual_admin/administration/Core_functions/index.md)<br>
[Manage user settings >](../../manual_admin/usermanagement/Configure_User.md)<br>
[Wikipedia article on RSS >](http://en.wikipedia.org/wiki/Rss_feed)

**youtube**<br>
[Subscriptions (German)](<https://www.youtube.com/embed/h9gOqt7TR7Q>){:target="_blank"}

[To the top of the page ^](#subscriptions)
