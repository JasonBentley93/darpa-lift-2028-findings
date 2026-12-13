# Circuit Course Design (DLC-2)

The **circuit course design**, called CD-1, is the version of the quad tilt-duct sized for the course DARPA described for the 2028 challenge (DLC-2) in November 2026: a closed loop flown with gentle turns rather than a narrow lane flown back and forth.{{log#14}}{{log#15}} It keeps the same architecture, rotors, ducts, nacelles and motors as before, because the team wants the most lift the pods can give, and it changes only what the new course and a solid-state battery call for: the wing area, the flight speeds and the battery.{{log#15}} This page sets every figure of the earlier design against CD-1.

## The course as known

DARPA has said that the 2028 course will be a circuit that starts and finishes at the same place, with curves gentle enough to be flown at no more than about 15° of bank, left and right. The 10 nautical miles stay split into 8 loaded and 2 unloaded, with the payload deposited in between.{{log#14}} The layout, the radius of the turns and the lap length are not yet published, because they depend on a venue that has not been chosen; DARPA expects to say more later in 2027.{{log#14}} DARPA's page also gives the weight limit as "under 55 lbs.", so the design plans on an aircraft of less than 55 lb.{{log#14}}

For the analysis the circuit is taken as a racetrack: two straights of 300 m joined by two half-circles of radius 150, 250, 365 or 500 m.{{log#15}}{{!course}} A 15° bank limits the speed in a turn of radius R to √(g R tan 15°), which is 44 mph on a 150 m turn, 57 mph on 250 m, 69 mph on 365 m and 81 mph on 500 m.{{log#15}}{{circuit}} This is the figure that matters most, because a loaded aircraft that has to slow below the speed at which its wing can carry it must put part of its weight back on the ducts, and that costs energy.{{log#15}}

## Figures compared

The earlier design was sized for a straight course, with the 2026 lane as its worst case.{{vf#diameter-sweep-mass-budget}}{{log#12}} CD-1 is sized so that one aircraft covers every assumed turn radius.{{log#15}}{{!fm}}{{!gross}}

| Figure | Earlier design, straight course | Earlier design, 2026 lane reused | CD-1, circuit |
|---|---|---|---|
| Course | One climb, 8 nmi straight, one landing | 100 × 1,100 ft lane: about 48 loaded and 12 unloaded legs | Closed circuit, turns at up to 15° of bank, radius 150–500 m assumed |
| Pods, rotors, ducts, nacelles, motors | 20.5 in, practical-pick rotors, 8 × C8030-160KV | Same | Same |
| Wing (lifting pylons) | 2.0 m² | 2.0 m² | 2.75 m² |
| Cruise speed | 80 mph | Peaks of 72 mph between turns | 55 mph for least energy |
| Turns | None | 180° at 15 m radius, 25 mph | 44–55 mph at up to 15° of bank |
| Thrust needed in turns | — | 1.21 × weight | At most 1.02 × weight |
| Time near hover torque, loaded leg | About 40 s | About 14 min | About 32 s |
| Loaded leg (225 lb, 8 nmi) | About 1.2 kWh | About 7.9 kWh, 14.4 min | 1.26–2.34 kWh, 10.6–12.2 min |
| Unloaded leg (0 lb, 2 nmi) | 0.13 kWh | About 0.2 kWh | 0.11–0.12 kWh |
| Mission energy with 20% reserve | 1.65 kWh | About 9.7 kWh | 1.66–2.95 kWh |
| Peak power for battery sizing | 47.5 kW | 47.5 kW | 47.5 kW |
| Battery | High-power Li-ion, 210 Wh/kg, 6 kW/kg | Same | Semi-solid ("solid-state"), 234 Wh/kg, 3.51 kW/kg |
| Battery mass | 7.9 kg, set by power | About 46 kg, set by energy | 13.6 kg (3.17 kWh), set by power |
| Aircraft weight | About 74.6 lb | About 159 lb | 89.9 lb |
| Over the 55 lb limit by | About 19.6 lb | About 104 lb | 34.9 lb |

Sources: {{vf#diameter-sweep-power}}{{vf#course-geometry-check}}{{log#10}}{{log#12}}{{log#15}}{{circuit}}

The lane-course aircraft weight swaps the 7.9 kg battery for the 46.2 kg one: 74.6 lb + (46.2 − 7.9) kg ÷ 0.4536 = about 159 lb.{{log#12}}{{log#10}} Both earlier columns assume the 2.0 m² wing and the 6 kW/kg Li-ion pack of the verified findings.{{vf#diameter-sweep-mass-budget}}

The circuit removes the lane's three problems. Energy falls from about 8 kWh to 1.3–2.3 kWh for the loaded leg, because the aircraft climbs and lands once and spends most of the leg on its wing. The turns need almost no extra thrust, because a 15° bank adds only 3.5% to the load. The motors spend about half a minute near full torque instead of a quarter of an hour.{{log#15}}{{>motor}} What the circuit does not change is the weight problem: the aircraft is heavier than before, mainly because of the battery.{{log#15}}

## Mission on each turn radius

The shape of the circuit still matters a great deal. On turns of 250 m or more CD-1 flies almost the whole lap at its least-energy speed of about 55 mph, and the mission needs about 1.7 kWh with reserve. On a 150 m circuit the 15° bank holds the turns to 44 mph, the turns make up 61% of each lap, and the ducts carry part of the weight for most of the leg, so the same mission needs 2.95 kWh.{{log#15}}{{circuit}}{{!course}}

```chart
{"type":"line","title":"Mission energy with 20% reserve by turn radius","x":{"column":"Turn radius","label":"Turn radius (m)"},"y":{"label":"Energy with reserve (kWh)","unit":"kWh","min":0},"series":[{"column":"Earlier wing","name":"Earlier wing, 2.0 m²"},{"column":"CD-1 wing","name":"CD-1 wing, 2.75 m²"}],"ref":{"value":3.17,"label":"CD-1 pack, 3.17 kWh"},"table":"next"}
```

| Turn radius (m) | Turn speed at 15° | Earlier wing, 2.0 m² | CD-1 wing, 2.75 m² | CD-1 loaded leg | CD-1 unloaded leg |
|---|---|---|---|---|---|
| 150 | 44.4 mph | 4.22 kWh | 2.95 kWh | 2.34 kWh, 12.2 min | 0.11 kWh, 3.9 min |
| 250 | 57.3 mph | 2.19 kWh | 1.69 kWh | 1.29 kWh, 10.6 min | 0.12 kWh, 3.5 min |
| 365 | 69.3 mph | 1.81 kWh | 1.67 kWh | 1.27 kWh, 10.6 min | 0.12 kWh, 3.5 min |
| 500 | 81.1 mph | 1.80 kWh | 1.66 kWh | 1.26 kWh, 10.6 min | 0.12 kWh, 3.5 min |

Source: {{log#15}}{{circuit}}

The unloaded leg is small on every circuit, about 0.1 kWh, because the empty 55 lb aircraft is carried by its wing above about 30 mph and can hold a 15° turn as tight as about 70 m.{{log#14}}{{log#15}} On circuits of 250 m or more the energy hardly changes between 55 and 75 mph, so the spare energy in the battery can be spent on flying faster for the time tie-break.{{log#15}}

## Battery

The battery has to do two things: deliver 47.5 kW, which is the 43.2 kW hover power plus a 10% margin, and store the mission energy with a 20% reserve, 1.66–2.95 kWh for CD-1. The power is about 16 to 29 times the energy per hour, a rate few batteries can give, so the battery is sized by power rather than energy, just as it was on the straight course.{{log#15}}{{vf#diameter-sweep-mass-budget}}

The team has chosen a solid-state battery. The "solid-state" drone batteries on sale in 2026 are semi-solid: their electrolyte is a gel or solid with a small liquid share, which makes them safer and lets them store more energy, but most give less power per kilogram than the high-power Li-ion cells assumed so far.{{log#15}} The all-solid-state cells now being made publish no discharge rate, so they cannot yet be sized for a hover.{{log#15}}

| Option | Type | Energy | Power used for sizing | Pack for 47.5 kW |
|---|---|---|---|---|
| High-power Li-ion (earlier assumption) | Liquid Li-ion | 210 Wh/kg | 6.0 kW/kg | 7.9 kg |
| **GEB-HL-24S40000-SS** | Semi-solid pack | 234 Wh/kg | **3.51 kW/kg** (15C) | **13.6 kg** |
| Same, at its listed 25C burst | Semi-solid pack | 234 Wh/kg | 5.84 kW/kg | 8.1 kg |
| XINGTO 14S 36 Ah | Semi-solid pack | 330 Wh/kg | 3.30 kW/kg (10C) | 14.4 kg |
| Grepow 10C cell GRP9067124 | Semi-solid cell | 274 Wh/kg as a pack | 2.74 kW/kg for 15 s | 17.3 kg |
| Tattu 380 Wh/kg 8S 15 Ah | Semi-solid pack | 380 Wh/kg | 1.90 kW/kg for 15 s | 25.0 kg |
| Amprius SiCore SA88 | Silicon-anode Li-ion, not solid-state (for reference) | 292 Wh/kg as a pack | 4.38 kW/kg for 30 s | 10.9 kg |
| ProLogium Gen 3.5 | All-solid-state | 381 Wh/kg cell | Not published | — |
| Ganfeng 500 Wh/kg class | Solid-state lithium metal | About 500 Wh/kg cell | Not published | — |
| Enpower Sky Series | Solid-state, for drones | 403 Wh/kg cell | Not published | — |

Source: {{log#15}}{{circuit}}. Manufacturer data: [GEB heavy-lift packs](https://www.geblipo.com/heavy-lift-cargo-drone-battery-solutions/), [Grepow 10C semi-solid cells](https://www.grepow.com/nmc811-battery/10c-semi-solid-state-high-energy-density-battery.html), [Tattu 380 Wh/kg 8S](https://www.tattuworld.com/products/tattu-380wh-kg-15000mah-8s1p-29-6v-10c-semi-solid-state-uav-lipo-battery.html), [Amprius catalog](https://amprius.com/documents/Amprius_Product_Catalog.pdf), [ProLogium Gen 3.5](https://prologium.com/prologium-begins-mass-production-of-high-energy-density-all-solid-state-battery-reaching-381-wh-kg-and-903-wh-l/), [XINGTO figures (third-party article)](https://coremax-tech.com/the-complete-guide-to-drone-battery-configurations-6s-8s-12s-custom-packs-2026-edition/), [Ganfeng and Enpower (industry news)](https://news.metal.com/newscontent/103929985-solid-state-battery-monthly-may-2026-semi-solid-evs-launch-all-solid-targets-015wh).

The packs that store the most energy deliver the least power, so for this aircraft a battery has to be chosen on power per kilogram over 20–30 seconds, not on energy per kilogram.{{log#15}} The best fit among semi-solid packs is a high-rate pack of at least 15C, such as GEB's heavy-lift semi-solid series, built for the 12-cell motors: 13.6 kg, 3.17 kWh and 47.7 kW. If GEB's listed 25C burst holds for about 20 seconds, the same chemistry would need only 8.1 kg, as light as the Li-ion pack. Its listed 600 A peak corresponds to only 15C, so that has to be confirmed with the maker.{{log#15}} Short pulse ratings do not suit this aircraft: the loaded leg needs near-hover power for about 32 seconds in two blocks, longer than the 15-second pulses quoted for the Grepow and Tattu packs.{{log#15}} At 12 cells the pack has to carry about 1,070–1,190 A, 134–149 A per motor.{{log#15}}{{>motor}}

## Why the wing grew

The power-sized 13.6 kg pack stores 3.17 kWh. With the earlier 2.0 m² wing a 150 m circuit needs 4.22 kWh, so the pack would have to grow to 18.0 kg and the aircraft to 97.1 lb. A 2.75 m² wing lets the aircraft be carried by its wing down to about 58 mph instead of 68 mph, which brings the 150 m case down to 2.95 kWh, inside the pack. The larger wing weighs 1.2 kg more and spans about 5.0 m instead of 4.2 m.{{log#15}}{{circuit}}

## Variants

If DARPA publishes a larger turn radius, or the 25C burst is confirmed, CD-1 can be made lighter.{{log#15}}

| Variant | Battery | Wing | Aircraft | Turn radii covered |
|---|---|---|---|---|
| **CD-1** | Semi-solid 15C, 13.6 kg | 2.75 m² | **89.9 lb** | 150–500 m |
| Radius 250 m or more | Semi-solid 15C, 13.6 kg | 1.5 m² | 85.5 lb | 250–500 m |
| 25C burst confirmed | Semi-solid, 12.6 kg | 2.75 m² | 87.8 lb | 150–500 m |
| 25C burst confirmed, radius 250 m or more | Semi-solid, 8.1 kg | 2.75 m² | 78.0 lb | 250–500 m |
| Li-ion instead | 210 Wh/kg, 14.0 kg | 2.75 m² | 90.9 lb | 150–500 m |
| Li-ion instead, radius 250 m or more | 210 Wh/kg, 8.1 kg | 2.75 m² | 77.8 lb | 250–500 m |

Source: {{log#15}}{{circuit}}

The comparison shows what the solid-state choice costs. On circuits of 250 m or more, where power sets the battery, the semi-solid design is 85.5 lb against 77.8 lb with Li-ion, 7.7 lb heavier. On a tight 150 m circuit, where energy grows, the two come out about equal. Solid-state would only pay on this aircraft if its power per kilogram reached about 6 kW/kg for 20–30 seconds.{{log#15}}

## Weight and motor loads

CD-1 is 34.9 lb over the 55 lb limit, and even the lightest variant is 22.8 lb over.{{log#15}} The power figures on this page assume a gross weight of 280 lb, the rule limit of a 55 lb aircraft plus the 225 lb payload.{{!gross}} At the estimated weight the aircraft would be heavier: at 89.9 lb the gross weight is 314.9 lb, so each pod has to lift 78.7 lbf instead of 70 lbf, hover power rises to 51.5 kW, and each motor needs 10.7–11.7 N·m of torque to hover, at or beyond the 11.0 N·m the C8030-160KV can give.{{log#15}}{{>motor}} The pods and motors therefore work only if the aircraft comes close to 55 lb, so reducing weight comes before choosing a battery.{{log#15}}

## What did not change

The rotor pair, blades, hub, ducts, nacelles, motors and the sub-scale test stand are the same as before.{{log#15}}{{>pod-baseline}}{{>test-stand}} The stand's "1.21× turn" test point, which came from the lane course, is now optional.{{log#14}}
