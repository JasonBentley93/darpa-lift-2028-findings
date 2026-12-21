# Mission & Requirements

The **mission** of the DARPA Lift Challenge 2028 is to carry as much payload as possible for the aircraft's own weight over a fixed course. For this entry it is defined by two flights: a loaded leg that carries a 225 lb payload for 8 nautical miles, and an unloaded leg that flies 2 nautical miles empty.{{brief#mission-requirements}} The loaded leg sets the size of the rotors, motors and structure, while the unloaded leg is a very different, light flight condition that has to be covered by the same aircraft.{{brief#mission-requirements}}

## The two legs

Both legs are single flights without landing, and the aircraft has to complete both to score.{{brief#mission-requirements}}

| Leg | Payload | Distance |
|---|---|---|
| Loaded | 225 lb | 8 nmi (about 48,600 ft) |
| Unloaded | none | 2 nmi (about 12,150 ft) |

The split of 8 loaded and 2 unloaded nautical miles comes from DARPA's preview of the 2028 event, which gives 10 nautical miles in total.{{audit#corrections}} An earlier version of the project brief gave the unloaded leg as 10 nautical miles; it was corrected once the DARPA preview was checked.{{log#9}}

## Rules baseline

DARPA has not yet published the full 2028 rules, so the design follows the 2026 rules (known as DLC-1) wherever DARPA's announcements for 2028 do not say otherwise.{{vf#rules-baseline}} DARPA plans to release draft rules on a rolling basis from January 2027.{{log#dlc-2-announcement}} The most important of them for the design are the weight cap and the scoring, because together they decide how much every component is worth.

| Rule | 2026 (DLC-1) | 2028 (announced) | What it means for the design |
|---|---|---|---|
| Aircraft weight | under 55 lb, including batteries | under 55 lb, excluding only the authorized payload | A hard cap on everything except the payload plates |
| Minimum payload | 110 lb | 220 lb; payload-to-weight must exceed 4:1 | At least 4:1 payload to aircraft weight (the requirement); DARPA says up to about 6:1 may be possible |
| Payload plates | cast-iron plates of 2.5–45 lb | only Barbell Standard cast-iron Olympic plates, provided by DARPA | The payload mount is designed around Olympic plates |
| Score | Payload ÷ aircraft weight | Assumed the same | Weight matters far more than speed |
| Course | 4 nmi loaded, 1 nmi unloaded, in a 100 × 1,100 ft lane | A continuous 10 nmi circuit: 8 nmi loaded, payload deposited, 2 nmi unloaded; turns of no more than about 15° of bank | Gentle turns favour cruising on the wing; the turn radius is not yet published |
| Takeoff and landing | Vertical, no rolling starts | Assumed the same | The aircraft must hover at full weight |
| Altitude | 150 ft ± 50 ft | Assumed the same | — |
| Dropping parts in flight | spent batteries may be dropped, slowly and marked | prohibited, for components and spent power sources alike | One battery is carried for both legs, as already planned |
| Prizes | — | $13 million in all | — |

Source: {{vf#rules-baseline}}{{rules}}{{log#14}}{{log#dlc-2-announcement}}

Because the payload plates must be carried at one point and cannot be used as structure, any fairing or mount around them counts toward the aircraft's 55 lb.{{vf#rules-baseline}}

## DARPA's December 17 announcement

On December 17, 2026, DARPA announced $13 million in prizes for the 2028 challenge, twice the prize pool of 2026, and restated the main requirements in more detail.{{log#dlc-2-announcement}} The aircraft must weigh under 55 lb counting everything except the payload itself, so the payload mount and any fairing around the plates count toward the limit, as the design already assumed.{{log#dlc-2-announcement}} The requirement is a ratio of payload to aircraft weight above 4 to 1. DARPA adds that ratios up to about 6 to 1 may be possible, judging by what the 2026 aircraft showed, but that is not a requirement. At the 225 lb design payload a 6 to 1 aircraft would weigh only 37.5 lb, which makes the design's weight problem more pressing rather than less.{{log#dlc-2-announcement}}

The payload is now specified as Barbell Standard cast-iron Olympic plates provided by DARPA, so the mount can be designed around a known plate with a 2 in centre hole.{{log#dlc-2-announcement}} Dropping components or spent batteries in flight is prohibited, which the 2026 rules had allowed for spent batteries; the design was never planned around it, since one battery flies both legs.{{log#dlc-2-announcement}}{{vf#corrections-log}} The course is still described as a continuous loop of 10 nautical miles, 8 loaded and 2 unloaded, with no layout or turn radius yet, and team applications open in 2027.{{log#dlc-2-announcement}}{{!course}}

## Lessons from the 2026 teams

In December 2026 DARPA also published a collection of lessons from the 2026 teams, which gives their own views rather than DARPA's.{{log#dlc-2-announcement}} Several of them bear on this design. Teams found autopilot and altitude hold essentially mandatory, because flying by hand could not keep an aircraft inside the course, and they found compasses unreliable, suggesting satellite navigation for heading instead; with about 1,100 A flowing to the motors at hover power, this aircraft is likely to disturb a compass too.{{log#dlc-2-announcement}} Light aircraft were hardest to control when empty. That points to the unloaded leg: without the payload, the pods run at about a fifth of their loaded thrust and the wing carries about a fifth of its loaded weight per square metre, so the same gust moves the empty aircraft about five times as hard.{{log#dlc-2-announcement}} Teams also warned that high-end battery cells, Amprius by name, can sell out months before an event, which matters because the baseline battery uses Amprius cells.{{log#dlc-2-announcement}}{{>circuit-design#battery}}

## Design load and gross weight

The team designs for a 225 lb payload, 5 lb above the rule minimum, which gives some margin for heavier plate combinations.{{audit#corrections}} With a 55 lb aircraft the gross weight is 280 lb, so each of the four pods has to produce about 70 lbf (311 N) of thrust to hover when loaded. When the aircraft flies empty the same pods need only about 13.75 lbf (61 N) each, about a fifth of the loaded thrust.{{log#2}}{{!gross}}

DARPA's 2026 competitor guide also required a 2.5 lb tracker that counts as payload and stays on for the unloaded leg. If the 2028 event keeps it, the empty aircraft will be slightly heavier, needing about 7% more hover power on that leg.{{log#12}}

## Course

In November 2026 DARPA described the 2028 course as a circuit: a closed loop that starts and finishes at the same place, with curves gentle enough to be flown at no more than about 15° of bank in either direction. Its layout, turn radius and lap length depend on a venue that has not been chosen, and DARPA expects to give details later in 2027.{{log#14}} The design therefore works from an assumed racetrack of two 300 m straights joined by half-circles of 150–500 m radius; the [circuit course design](#/circuit-design) page sets out what that means for the aircraft.{{log#15}}{{!course}}

Before that announcement the design used a corridor about 1,000 ft long, 150 ft high and 100 ft wide, flown back and forth, which meant about 49 one-way legs when loaded and about 12 when empty, each ending in a turnaround.{{brief#course}} That assumption came from the 2026 event, which used a lane 100 ft wide and 1,100 ft long. Teams flew 12 laps out and back with the payload, dropped it, and flew 3 more laps empty, all within a 30-minute window.{{vf#rules-baseline}} The lane figures below are kept as a worst case until DARPA publishes the layout.{{log#14}}

## Energy for both legs

The course shape has more effect on the energy the aircraft needs than any other factor, because it decides how much of the flight is spent cruising on the wing and how much is spent hovering, accelerating and turning.{{vf#course-geometry-check}}

On a long straight course the aircraft climbs once, cruises on its wing for most of the distance and lands once. Cruising takes little power, so the whole mission needs only about 1.37 kWh, or 1.65 kWh with a 20% reserve.{{vf#diameter-sweep-power}}{{!fm}}

If the 2026 lane is reused, the loaded leg becomes about 48 short runs of about 1,000 ft. On each run the aircraft accelerates, reaches about 72 mph, slows down and turns, so it never settles into efficient cruise. Averaged over the leg it draws about 32 kW, roughly three-quarters of its hover power, and the loaded leg needs about 8 kWh. The empty aircraft is light enough to fly on its wing above about 30 mph, so the unloaded leg adds only about 0.2 kWh.{{log#12}}{{lane}}{{!course}}

| | Straight course | 2026 lane reused |
|---|---|---|
| Loaded leg | about 1.2 kWh | about 8 kWh |
| Unloaded leg | 0.13 kWh | about 0.2 kWh |
| Total with 20% reserve | 1.65 kWh | about 10 kWh |
| Battery at 210 Wh/kg | 7.9 kg | about 46 kg |

Source: {{vf#course-geometry-check}}{{log#12}}

On the circuit DARPA has described, the energy is close to the straight-course figure as long as the turns are wide. With a 2.75 m² wing the whole mission needs 1.66–1.69 kWh with reserve on turns of 250–500 m radius. On a tight 150 m circuit it needs 2.95 kWh, because a 15° bank holds the turns to 44 mph, below the speed at which the wing can carry the loaded aircraft, so the ducts take part of the weight for much of each lap. The unloaded leg needs only about 0.1 kWh on any circuit.{{log#15}}{{circuit}}{{!course}}

On the lane the battery would weigh about 46 kg, almost twice the whole aircraft's weight limit, so a reused lane would make the current design impossible.{{log#12}} The turns are also demanding: rounding a 15 m radius at 25 mph pulls about 0.85 g sideways and needs about 1.21 times hover thrust for a few seconds, more than the proposed motors can comfortably deliver.{{log#12}}{{>motor#top-versus-bottom-motor}} A wing-borne aircraft at 80 mph would need a turn radius of about 75 m, far wider than the lane, which is why a narrow course favours slow, efficient hovering over fast cruise.{{vf#course-geometry-check}}

## 2026 results

The 2026 event gives the clearest picture of what works. It was won by a conventional electric helicopter, Avidrone Aerospace's Katana, which carried 112.4 lb on a 29.3 lb aircraft, a ratio of 3.84 to 1.{{vf#2026-benchmark-results}}

| Place | Team | Payload ratio | Aircraft |
|---|---|---|---|
| 1 | Avidrone Aerospace | 3.84:1 | Conventional electric helicopter |
| 2 | MTech Operations | 3.64:1 | — |
| 3 | Xtreme Aerial Concepts | 3.45:1 | — |

Source: {{vf#2026-benchmark-results}}

Single-rotor aircraft took two of the three podium places. Their large rotors spread the weight over a big disk, which needs less power to hover than several small fans, and that advantage outweighed compactness.{{vf#summary}} No team reached 4 to 1, the ratio a 55 lb aircraft needs in 2028, even though the 2026 course was only half as long.{{vf#2026-benchmark-results}}

## Scoring and other DLC-1 rules

Each aircraft is scored on the largest payload it carries divided by its own weight, including its batteries; ties go to the fastest time.{{rules#5}} DARPA has not yet given a scoring formula for 2028 beyond the payload-to-weight ratio.{{log#dlc-2-announcement}} The payload is made of standard cast-iron weight plates from 2.5 to 45 lb, held together at one point.{{rules#4}} For 2028 DARPA will supply Barbell Standard Olympic plates.{{log#dlc-2-announcement}} Teams get two 90-minute flight windows with unlimited attempts, so a design can be flown conservatively and retried.{{rules#5}}

The aircraft must be flown by a pilot with an FAA Part 107 certificate, carry Remote ID and a kill switch, and be registered with the FAA.{{rules#2}}{{rules#3}}{{rules#6}} Because the loaded aircraft weighs far more than 55 lb, it needs a waiver to fly; DARPA holds that waiver and extends it to the selected teams.{{rules#3}}

The full rules are on the [DLC-1 rules page](#/source/rules) and in the [original PDF](sources/darpa-dlc-1-rules.pdf).
