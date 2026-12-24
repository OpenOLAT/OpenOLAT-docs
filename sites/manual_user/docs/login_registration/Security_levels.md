# Security Levels {: #security_levels}


## Which security levels are available? [:octicons-tag-16:{ title="from Release 18.1 (OO-7180)" }](https://track.frentix.com/issue/OO-7180) {: #levels}

[Passkey](Passkey.md) is part of a three-level security concept in OpenOlat:

**Level 1 - Password**: login with password only<br>
**Level 2 - Passkey**: login with passkey only<br>
**Level 3 - Password & Passkey (2FA)**: login with password and passkey (2-factor authentication)

In addition, system administrators can activate the [One Time Code](One_Time_Code.md). Users without a stored passkey then confirm their login with a confirmation code sent by e-mail. [:octicons-tag-16:{ title="from Release 21.0 (OO-9509)" }](https://track.frentix.com/issue/OO-9509)


## Security levels set by system administrators {: #admin_levels}

For some roles a higher security level makes sense, e.g. for user managers or administrators. In OpenOlat, a minimum required security level can therefore be set separately for each role. System administrators set the level per role in the system administration under:<br>
`Administration > Login > Password and authentication > Segment "Authentication"`

With the button "Set all roles at level…" one level is applied to all roles at once.

![Highlighted the table with the minimum level 1 to 3 per role and the button "Set all roles at level…"](assets/security_levels_v2_en.png){ class="shadow lightbox" title="Segment Authentication in the Password and authentication menu · 2026.10.31" }


## Change of a security level {: #change_level}

With the option "Increase security level independently", system administrators can allow users to set their security level themselves.

The change is made with the button "Change security level" under:<br>
`Personal menu > Password`

![Highlighted the button "Change security level" next to the current level and the levels the account can switch to](assets/security_levels_user_settings_v2_en.png){ class="shadow lightbox" title="Password page in the personal menu · 2026.10.31" }

If a passkey is required for upgrading, users can generate the passkey themselves, also under `Personal menu > Password`.

If users are allowed to change their security level themselves, upgrading and downgrading are possible in principle. Whether a downgrade is possible, however, depends on the default set by the system administrators.

The minimum level is set by system administrators. If, for example, level 2 is specified for the role of user manager, a user manager cannot downgrade to level 1 (password only), but can only choose between level 2 (passkey only) and level 3 (2-factor authentication).


## Further information {: #further_information}

[Passkey >](Passkey.md)<br>
[One Time Code >](One_Time_Code.md)

[To the top of the page ^](#security_levels)
