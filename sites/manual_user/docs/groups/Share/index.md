# Share a group {: #share}

You coach a group and do not want to add every person yourself. In the tab "Share" of the group administration you define how people get into the group without your intervention:<br>
`Groups > My groups > "Group name" > Administration > Tab "Share"`

| Topic | Purpose |
|---|---|
| [Offers](#booking) | Interested people sign up themselves as participants, freely, with a code or against payment. |
| [LTI](../LTI_Share_groups.md) | People from another learning management system, for example from Moodle, open the group via a link in their system. |

You see the tab if system administrators have switched on the access control for OpenOlat.

[To the top of the page ^](#share)


## Offers {: #booking}

Groups with an offer are particularly suitable if:

* you offer projects or course-independent training,
* you collect people you want to assign to a course later,
* the number of places is limited and people on the waiting list should move up automatically.

With "Add offer" you create an offer and choose the offer type. For groups, these offer types are available:

* :material-key-variant: **Access code**: Only people who know the code can book the group. You define the code yourself and pass it on. The person enters it before opening the group for the first time. You limit an offer with access code to a period if required.
* :material-gift: **Freely available**: All users can book the group without a code and thus become participants. You also limit the free access to a period if required.
* :o_icon_o_ac_paypal_icon: **PayPal Checkout**: The booking costs an amount that the person pays with a PayPal account or a credit card (Visa/Mastercard).

Three requirements apply to "PayPal Checkout":

* System administrators have switched on PayPal Checkout.
* You have the role author, learning resource manager or administrator.
* The waiting list in the tab "Description" is switched off. Conversely, you switch on the waiting list only when the group no longer has an offer with payment.

You can also set up several offers that apply side by side. An example: "Freely available" during the first two days, then only with access code or against payment. If two offers overlap in time, interested people choose one of them. You can change an existing offer at any time.

As soon as an offer exists, the group appears in the tab "[Published groups](../Group_Membership.md)" under `Groups > Published groups`, where others find and book it. A group can be booked as long as it has the status "Active", see [tab "Group Life Cycle"](../Group_Administration/index.md#life_cycle) [:octicons-tag-16:{ title="from Release 20.0.0 (OO-7272)" }](https://track.frentix.com/issue/OO-7272). For a group without an offer, coaches add the members in the [tab "Members"](../Group_Administration/index.md#members).

Whoever has booked a group is on the list of participants. From then on, only this list decides about access to the group, also after the offer has expired.

If you remove a person from the group, they can book the group again via an offer that is still valid. To prevent a new booking, change or remove the offer.

!!! tip "Tip"

    Delete offers you no longer need, or limit them in time.

[To the top of the page ^](#share)


## LTI 1.3 access configuration [:octicons-tag-16:{ title="from Release 15.5 (OO-5206)" }](https://track.frentix.com/issue/OO-5206) {: #lti_access_configuration}

Below the offers, the tab shows the area "LTI 1.3 access configuration". With it, you bring people from another learning management system, for example from Moodle, directly into the group: [Configure LTI access to a group](../LTI_Share_groups.md)

As a coach, you see the area if you also have the role author and the LTI release is allowed for your group. It is allowed either for all groups of the instance or for this one group in the tab "Options". Administrators and group managers see the area if the LTI configuration of the system administration allows their role.

[To the top of the page ^](#share)


## Further information {: #further_information}

[Group Administration >](../Group_Administration/index.md)<br>
[Offer concepts >](../../basic_concepts/Offer_Concepts/index.md)<br>
[Offer types >](../../learningresources/Offer_Types.md)<br>
[Become a group member >](../Group_Membership.md)<br>
[Configure LTI access to a group >](../LTI_Share_groups.md)

[To the top of the page ^](#share)
