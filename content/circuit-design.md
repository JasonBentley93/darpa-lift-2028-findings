# Circuit Course Design (DLC-2)

The **circuit course design**, called CD-1, is the version of the quad tilt-duct sized for the course DARPA described for the 2028 challenge (DLC-2) in November 2026: a closed loop flown with gentle turns rather than a narrow lane flown back and forth.{{log#14}}{{log#15}} It keeps the same architecture, rotors, ducts, nacelles and motors as before, because the team wants the most lift the pods can give, and it changes only what the new course calls for: the wing area, the flight speeds and the battery, which is the lightest one found that can fly the whole mission.{{log#15}} This page sets every figure of the earlier design against CD-1.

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
| Battery | High-power Li-ion, 210 Wh/kg, 6 kW/kg (assumed) | Same | Silicon-anode Li-ion, Amprius SA88 cells: 292 Wh/kg, 4.38 kW/kg for 30 s |
| Battery mass | 7.9 kg, set by power | About 46 kg, set by energy | 11.6 kg (3.38 kWh), 12 cells in series × 8 in parallel, set by power |
| Aircraft weight | About 74.6 lb | About 159 lb | 85.5 lb |
| Over the 55 lb limit by | About 19.6 lb | About 104 lb | 30.5 lb |

Sources: {{vf#diameter-sweep-power}}{{vf#course-geometry-check}}{{log#10}}{{log#12}}{{log#15}}{{circuit}}

The lane-course aircraft weight swaps the 7.9 kg battery for the 46.2 kg one: 74.6 lb + (46.2 − 7.9) kg ÷ 0.4536 = about 159 lb.{{log#12}}{{log#10}} Both earlier columns assume the 2.0 m² wing and the 6 kW/kg Li-ion pack of the verified findings.{{vf#diameter-sweep-mass-budget}}

The circuit removes the lane's three problems. Energy falls from about 8 kWh to 1.3–2.3 kWh for the loaded leg, because the aircraft climbs and lands once and spends most of the leg on its wing. The turns need almost no extra thrust, because a 15° bank adds only 3.5% to the load. The motors spend about half a minute near full torque instead of a quarter of an hour.{{log#15}}{{>motor}} What the circuit does not change is the weight problem. CD-1 is heavier than the straight-course estimate, mainly because its battery and wing must also cover a tight circuit, and because no battery on the market matches the 6 kW/kg assumed for the earlier estimate.{{log#15}}

## Mission on each turn radius

The shape of the circuit still matters a great deal. On turns of 250 m or more CD-1 flies almost the whole lap at its least-energy speed of about 55 mph, and the mission needs about 1.7 kWh with reserve. On a 150 m circuit the 15° bank holds the turns to 44 mph, the turns make up 61% of each lap, and the ducts carry part of the weight for most of the leg, so the same mission needs 2.95 kWh.{{log#15}}{{circuit}}{{!course}}

```chart
{"type":"line","title":"Mission energy with 20% reserve by turn radius","x":{"column":"Turn radius","label":"Turn radius (m)"},"y":{"label":"Energy with reserve (kWh)","unit":"kWh","min":0},"series":[{"column":"Earlier wing","name":"Earlier wing, 2.0 m²"},{"column":"CD-1 wing","name":"CD-1 wing, 2.75 m²"}],"ref":{"value":3.38,"label":"CD-1 pack, 3.38 kWh"},"table":"next"}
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

The battery has to do two things: deliver 47.5 kW, which is the 43.2 kW hover power plus a 10% margin, and store the mission energy with a 20% reserve, 2.95 kWh on a tight 150 m circuit and 1.69 kWh on turns of 250 m or more. The design takes the lightest battery that does both on any assumed circuit, using makers' published ratings.{{log#15}}{{battsel}}

Each candidate was sized both ways and the heavier figure kept. All are compared on one basis: pack-level weight, and power from the rated current at the cell's nominal voltage; a short pulse rating only counts where its stated duration covers one hover block, about 20 seconds.{{log#15}}{{battsel}}

| Battery | Type | Energy | Power used | Pack for CD-1 | Aircraft |
|---|---|---|---|---|---|
| **Amprius SiCore SA88** | Silicon-anode Li-ion | 292 Wh/kg | **4.38 kW/kg** for 30 s | **11.6 kg** (as built) | **85.5 lb** |
| Rincell RC50T | Li-ion, tabless 21700 | 227 Wh/kg | 4.37 kW/kg continuous | 13.0 kg | 88.6 lb |
| Generic high-power Li-ion (earlier assumption) | Not a product | 210 Wh/kg | 6.0 kW/kg | 14.0 kg | 90.9 lb |
| GEB-HL-24S40000-SS | Semi-solid ("solid-state") | 234 Wh/kg | 3.51 kW/kg | 13.6 kg | 89.9 lb |
| Tattu 6S 22 Ah 25C | LiPo | 192 Wh/kg | 4.80 kW/kg | 15.3 kg | 93.8 lb |
| Molicel P50B | Li-ion, 21700 | 218 Wh/kg | 2.62 kW/kg | 18.1 kg | 100.0 lb |
| Molicel P70X | Li-ion, 21700, announced, not yet available | 289 Wh/kg | 8.67 kW/kg | 10.2 kg | 82.5 lb |

Source: {{log#15}}{{battsel}}. Manufacturer data: [Amprius catalog](https://amprius.com/documents/Amprius_Product_Catalog.pdf), [Rincell RC50T](https://www.unmannedsystemstechnology.com/2026/09/high-power-21700-battery-cell-set-for-european-debut-at-dronex/), [Molicel P50B data sheet](https://www.fsaeonline.com/content/Molicel-TDS--INR-21700-P50B-80122.pdf), [Tattu 6S 22 Ah](https://www.getfpv.com/tattu-22000mah-6s-25c-lipo-battery-5340.html), [GEB heavy-lift packs](https://www.geblipo.com/heavy-lift-cargo-drone-battery-solutions/), [Molicel P70X](https://chargedevs.com/newswire/molicels-inr-21700-p70x-cell-is-designed-to-close-the-gap-between-li-ion-batteries-and-supercapacitors/).

On a tight circuit most batteries run out of energy before they run out of power, while the energy-dense ones cannot deliver enough power. Amprius's SA88 silicon-anode cell is the only one available that is strong in both, which is why it gives the lightest pack.{{log#15}} The pack is 96 cells, 12 in series and 8 in parallel: 11.6 kg, 3.38 kWh, and 50.7 kW for up to 30 seconds. Seven cells in parallel would give only 44.3 kW, short of the 47.5 kW needed.{{log#15}} Its continuous rating, 33.8 kW, is below the loaded hover power, so the loaded aircraft hovers on the 30-second rating: each loaded takeoff and landing has to stay under 30 seconds, with no hovering holds.{{log#15}}

Molicel's P70X would be lighter still, but Molicel has not said when it will be available.{{log#15}} The team first chose a semi-solid "solid-state" pack. It was dropped because semi-solid packs give less power per kilogram than the best Li-ion cells, which made the aircraft about 4.4 lb heavier.{{log#15}}{{>history#dlc-2-course-and-circuit-design-dec-13}}

## Why the wing grew

With the earlier 2.0 m² wing a 150 m circuit needs 4.22 kWh, so the SA88 pack would have to grow to about 14.5 kg to hold it. A 2.75 m² wing lets the aircraft be carried by its wing down to about 58 mph instead of 68 mph, which brings the 150 m case down to 2.95 kWh, inside the 3.38 kWh the power-sized pack already stores. The larger wing weighs 1.2 kg more and spans about 5.0 m instead of 4.2 m.{{log#15}}{{circuit}}{{battsel}}

## Lighter options

The baseline can be made lighter once more is known about the course or the batteries.{{log#15}}

| Option | Battery | Wing | Aircraft | Condition |
|---|---|---|---|---|
| **Baseline** | Amprius SA88, 11.6 kg | 2.75 m² | **85.5 lb** | Covers turns of 150–500 m with a 15% energy margin |
| Smaller wing | Amprius SA88, 11.6 kg | 2.50 m² | 84.7 lb | Only about 2% energy margin on a 150 m circuit |
| Wide turns | Amprius SA88, 11.6 kg | 1.50 m² | 81.1 lb | DARPA's turns are 250 m or more |
| Rincell pack | Rincell RC50T, 7.9 kg | 2.75 m² | 77.4 lb | Its 150 A pulse lasts 20–30 seconds, and the turns are 250 m or more |
| Rincell pack, any circuit | Rincell RC50T, 7.9 kg | 4.0 m² | 81.8 lb | Same pulse, and a 6 m wing |

Source: {{log#15}}{{battsel}}

The lightest pack available today is the Rincell one at 7.9 kg. It flies the whole mission only if Rincell confirms that its 150 A pulse rating lasts a full takeoff or landing, and only on a circuit whose turns are 250 m or more, or with a much larger wing.{{log#15}}

## Weight and motor loads

CD-1 is 30.5 lb over the 55 lb limit, and even the lightest option above is 22.4 lb over.{{log#15}} The power figures on this page assume a gross weight of 280 lb, the rule limit of a 55 lb aircraft plus the 225 lb payload.{{!gross}} At the estimated weight the aircraft would be heavier: at 85.5 lb the gross weight is 310.5 lb, so each pod has to lift 77.6 lbf instead of 70 lbf, hover power rises to about 50.5 kW, and each motor needs 10.5–11.5 N·m of torque to hover, at or beyond the 11.0 N·m the C8030-160KV can give.{{log#15}}{{>motor}} The pods and motors therefore work only if the aircraft comes close to 55 lb, so reducing weight remains the main task.{{log#15}}

## What did not change

The rotor pair, blades, hub, ducts, nacelles, motors and the sub-scale test stand are the same as before.{{log#15}}{{>pod-baseline}}{{>test-stand}} The stand's "1.21× turn" test point, which came from the lane course, is now optional.{{log#14}}
