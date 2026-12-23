# Gruppe freigeben {: #share}

Sie betreuen eine Gruppe und möchten nicht jede Person selbst eintragen. Im Tab "Freigabe" der Gruppenadministration legen Sie fest, wie Personen ohne Ihr Zutun in die Gruppe kommen:<br>
`Gruppen > Meine Gruppen > "Gruppenname" > Administration > Tab "Freigabe"`

| Thema | Wozu |
|---|---|
| [Angebote](#booking) | Interessierte tragen sich selbst als Teilnehmer:innen ein, frei, mit einem Code oder gegen Bezahlung. |
| [LTI](../LTI_Share_groups.de.md) | Personen aus einem anderen Lernmanagementsystem, zum Beispiel aus Moodle, öffnen die Gruppe über einen Link in ihrem System. |

Den Tab sehen Sie, wenn Systemadministrator:innen die Zugangskontrolle für OpenOlat eingeschaltet haben.

[Zum Seitenanfang ^](#share)


## Angebote {: #booking}

Gruppen mit Angebot eignen sich vor allem, wenn:

* Sie Projekte oder kursunabhängige Schulungen anbieten,
* Sie Personen sammeln, die Sie später einem Kurs zuordnen,
* die Anzahl Plätze begrenzt ist und Personen von der Warteliste automatisch nachrücken sollen.

Mit "Angebot hinzufügen" legen Sie ein Angebot an und wählen die Angebotsart. Für Gruppen stehen diese Angebotsarten zur Wahl:

* :material-key-variant: **Zugangscode**: Nur wer den Code kennt, kann die Gruppe buchen. Sie legen den Code selbst fest und geben ihn weiter. Die Person gibt ihn vor dem ersten Öffnen der Gruppe ein. Ein Angebot mit Zugangscode begrenzen Sie bei Bedarf auf einen Zeitraum.
* :material-gift: **Frei verfügbar**: Alle Benutzer:innen können die Gruppe ohne Code buchen und werden damit Teilnehmer:innen. Auch den freien Zugang begrenzen Sie bei Bedarf auf einen Zeitraum.
* :o_icon_o_ac_paypal_icon: **PayPal Checkout**: Die Buchung kostet einen Betrag, den die Person mit einem PayPal-Konto oder einer Kreditkarte (Visa/Mastercard) bezahlt.

Für "PayPal Checkout" gelten drei Voraussetzungen:

* Systemadministrator:innen haben PayPal Checkout eingeschaltet.
* Sie haben die Rolle Autor:in, Lernressourcenverwalter:in oder Administrator:in.
* Die Warteliste im Tab "Beschreibung" ist ausgeschaltet. Umgekehrt schalten Sie die Warteliste erst ein, wenn die Gruppe kein Angebot mit Bezahlung mehr hat.

Sie können auch mehrere Angebote einrichten, die nebeneinander gelten. Ein Beispiel: in den ersten zwei Tagen "Frei verfügbar", danach nur mit Zugangscode oder gegen Bezahlung. Überschneiden sich zwei Angebote zeitlich, wählen Interessierte eines davon. Ein bestehendes Angebot ändern Sie jederzeit.

Sobald ein Angebot besteht, erscheint die Gruppe im Tab "[Veröffentlichte Gruppen](../Group_Membership.de.md)" unter `Gruppen > Veröffentlichte Gruppen`, wo andere sie finden und buchen. Buchen lässt sich eine Gruppe, solange sie den Status "Aktiv" hat, siehe [Tab "Gruppen-Lebenszyklus"](../Group_Administration/index.de.md#life_cycle) [:octicons-tag-16:{ title="ab Release 20.0.0 (OO-7272)" }](https://track.frentix.com/issue/OO-7272). Bei einer Gruppe ohne Angebot fügen Betreuer:innen die Mitglieder im [Tab "Mitglieder"](../Group_Administration/index.de.md#members) hinzu.

Wer eine Gruppe gebucht hat, steht in der Liste der Teilnehmer:innen. Ab dann entscheidet allein diese Liste über den Zugang zur Gruppe, auch nach dem Ablauf des Angebots.

Entfernen Sie eine Person aus der Gruppe, kann sie die Gruppe über ein noch gültiges Angebot erneut buchen. Um eine erneute Buchung zu verhindern, ändern oder entfernen Sie das Angebot.

!!! tip "Tipp"

    Löschen Sie Angebote, die Sie nicht mehr brauchen, oder begrenzen Sie sie zeitlich.

[Zum Seitenanfang ^](#share)


## LTI 1.3 Zugangskonfiguration [:octicons-tag-16:{ title="ab Release 15.5 (OO-5206)" }](https://track.frentix.com/issue/OO-5206) {: #lti_access_configuration}

Unter den Angeboten zeigt der Tab den Bereich "LTI 1.3 Zugangskonfiguration". Damit holen Sie Personen aus einem anderen Lernmanagementsystem, zum Beispiel aus Moodle, direkt in die Gruppe: [LTI-Zugang zu einer Gruppe konfigurieren](../LTI_Share_groups.de.md)

Als Betreuer:in sehen Sie den Bereich, wenn Sie auch die Rolle Autor:in haben und die LTI-Freigabe für Ihre Gruppe erlaubt ist. Erlaubt ist sie entweder für alle Gruppen der Instanz oder für diese eine Gruppe im Tab "Optionen". Administrator:innen und Gruppenverwalter:innen sehen den Bereich, wenn die LTI-Konfiguration der System-Administration ihre Rolle zulässt.

[Zum Seitenanfang ^](#share)


## Weiterführende Informationen {: #further_information}

[Gruppenadministration >](../Group_Administration/index.de.md)<br>
[Angebotskonzepte >](../../basic_concepts/Offer_Concepts/index.de.md)<br>
[Angebotsarten >](../../learningresources/Offer_Types.de.md)<br>
[Gruppenmitglied werden >](../Group_Membership.de.md)<br>
[LTI-Zugang zu einer Gruppe konfigurieren >](../LTI_Share_groups.de.md)

[Zum Seitenanfang ^](#share)
