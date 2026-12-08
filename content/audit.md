# Verification Audit

The **verification audit** was an independent re-check, on November 27, 2026, of the project's four main documents: the 108-case rotor trade study, the motor selection study, the verified findings and the design log.{{audit}} It reran the project's code, recomputed the sizing by hand and read the rules directly. It found eleven errors, none of which changed a design choice.{{audit#corrections}}{{log#11}} A second pass on December 2 extended the check to everything published on this site.{{log#12}}{{audit#re-check}}

## Method

The audit copied the rotor model, its validation suite and the motor requirement script from the project and ran them again, adding a few extra torque-split points.{{audit#method}} Due to the possibility that the code and the documents shared the same mistakes, the first-order sizing figures, such as hover power, disk loading and wing lift, were recomputed in a separate script from first principles at sea-level standard air.{{audit#method}} The rules were checked against DARPA's 2026 rules document and its Lift Challenge pages, and the motor figures against the maker's published data.{{audit#method}}

## Reproduced with no change

Every headline number of the trade study regenerated exactly, from the top case's 87.1 lbf at 7.21 kW to the last case's 83.5 lbf, along with the ranking, the confidence ratings and the share of thrust carried by the duct.{{audit#reproduced}} All eighteen rows of the validation table matched, including the calibration constants and the 34% over-prediction of ducted efficiency that led to the 80% sizing rule.{{audit#reproduced}}{{!fm}}

The motor runs, the published data for the Hobbywing C8030 and the first-order sizing (hover power at each duct size, the wing and cruise tables and the mass totals) all reproduced, as did the blade-load estimates and the rule and result figures from the 2026 challenge.{{audit#reproduced}}

## Corrections

The eleven corrections fall into three groups.{{audit#corrections}}

The first concerns the mission and rules. The unloaded leg had been recorded as 10 nm; DARPA's figure is 10 nm in total, 8 loaded and 2 unloaded, which cuts the unloaded energy to about a fifth.{{audit#corrections}} A lap of the 2026 course is out and back, so the lane means about 48 legs and turns rather than 24, roughly doubling the time spent near hover.{{audit#corrections}}{{>mission#course}} DARPA's holding of the waiver for aircraft above 55 lb was confirmed by rule 3.5, while the weight limit is worded differently in the 2026 rules ("less than 55 pounds") and the 2028 preview, so the exact limit is to be treated as unsettled.{{audit#corrections}}

The second concerns sizing. An open rotor needs to be only about 11% larger than the 20.5 in duct to match its hover power, not 40%, which strengthens the case for the open-rotor alternative.{{audit#corrections}} The model's power had been compared with an electrical figure at a different weight; on a like-for-like basis the model is still about 24% below the sizing assumption.{{audit#corrections}} The project also used two gross weights, 275 lb and 280 lb; the heavier raises hover power by about 3%.{{audit#corrections}}{{>mission#design-load-and-gross-weight}}

The third group concerns details. Motor current in hover had been quoted as battery current; because the current in the motor windings is higher, about 174–190 A, the thermal risk is sharper than stated.{{audit#corrections}}{{>motor#proposed-motor}} The toroidal rotor's worst-case penalty is about 15%, not 13%; the practical pick ranks 12th on combined score but 13th on thrust; and two different blade bending stresses appear in the design log, both within the stated uncertainty.{{audit#corrections}}

The audit also noted that DARPA describes 2028 as a new course design, so reuse of the 2026 lane is less certain than earlier documents assumed.{{audit#corrections}}{{!course}}

## Checked in the verified findings

Most of the verified findings' rule and arithmetic claims checked out: the weight limit, the minimum payloads for 2026 and 2028, the score formula, the rules on starts, climbs and payload attachment, the wing lift figures, the NASA disk loading and the scaled duct sizes.{{vf#corrections-log}} The figure of 23 kW ideal hover power in the first conversation could not be reproduced, since the ideal power at 275 lb comes to 25–30 kW depending on the duct size.{{vf#corrections-log}} The full list of corrections to the sizing conversations is summarised on the [decision history](#/history/corrections-to-the-sizing-conversations) page.

## Not re-checked

Some figures could not be rechecked, mainly because the code or data behind them is not in the project: the transition power schedule and the climb, landing and unloaded energy of the duct-size sweep; the duct, controller and wiring masses; T-Motor's published data; and the figures taken from the Cameron, Li, Eng and NASA sources.{{audit#not-re-checked}}

## Re-check (Dec 2)

The December 2 pass reproduced the trade study and validation files byte for byte, along with the motor runs, the sizing, the motor data and DARPA's figures.{{log#12}}{{audit#re-check}} It also checked items the first audit had left: the blade shape study, rerun from the source backup, matched in every row, and the Hobbywing C8025 data matched the maker's tables.{{audit#re-check}}

It corrected the energy for the 2026 lane. The unloaded leg had been given the loaded aircraft's average power; because the empty aircraft needs only about 2.5 kW, the leg uses about 0.2 kWh rather than 1.5 kWh. The loaded leg's average power on short legs turned out higher than assumed, about 32 kW, raising its energy to about 8 kWh.{{audit#re-check}}{{lane}}{{>mission#energy-for-both-legs}}

The pass also found three new issues that are not errors: lane turns need about 1.21 times hover thrust against the motors' 6–16% margin; DARPA's 2026 guide carries a 2.5 lb tracker on the unloaded leg; and the tapered blade pulls on its root with about 520 lbf rather than 450 lbf.{{audit#re-check}}{{>open-items#work-to-do}}
