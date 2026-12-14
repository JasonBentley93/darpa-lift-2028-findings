# Pod Propulsion Baseline

A **propulsion pod** is one of the aircraft's four lifting units: a 20.5 in duct with two counter-rotating rotors inside, each driven by its own electric motor.{{log#2}} This page describes the current baseline design of the pod, the reasons behind each choice and the loads it has to carry. The choices come mainly from a study of 108 rotor pairings and from follow-up work on motors, blades and the duct.{{log#3}}

## Geometry and loads

The duct has an inner diameter of 20.5 in (0.521 m), a size scaled from a NASA tilt-duct study so that each square foot of fan area carries about the same weight as NASA's design.{{log#2}}{{>vehicle#nasa-reference-and-scaling}} The rotor blades reach to within about 1.9 mm of the duct wall, 0.75% of their radius, because a tight gap stops air leaking around the tips and is one of the biggest single influences on efficiency.{{log#2}}{{>rotor-trade#bottom-line}} At the centre, a hub about 103 mm across houses the motors.{{log#2}}

The duct's inlet lip is rounded with a radius of 7% of the duct diameter, so that the air flowing in follows the curve and pulls the duct forward. The exit flares slightly, to 1.10 times the throat area, so that the air leaves a little more slowly and the pod gains thrust for the same power.{{log#2}} Simulation of a scale model showed that a much sharper lip lets the flow break away from the wall and costs about 16% more power, so 7% is treated as the minimum.{{log#13}}

Each pod has to lift a quarter of the 280 lb gross weight, about 70 lbf (311 N), when the aircraft is loaded, and about 13.75 lbf (61 N) when it flies empty.{{log#2}}{{!gross}} To compare designs fairly, the studies also run every pod at the same shaft power of 10 kW and see how much thrust each one produces.{{log#2}}

## Rotor pair

The two rotors in each pod were chosen from 108 combinations of blade count, blade pitch and blade width. Two of them stood out:{{log#3}}

| | Best case | Practical pick (chosen) |
|---|---|---|
| Top rotor | 4 blades at 22.5° | 4 blades at 25.5° |
| Bottom rotor | 8 blades at 25.5° | 8 blades at 22.5° |
| Speed, top / bottom | 5,475 / 4,292 rpm | 4,904 / 4,839 rpm |
| Thrust at 10 kW | 87.14 lbf | 86.87 lbf |

Source: {{log#3}}

The best case gives about 0.3% more thrust, a difference too small for the model to resolve.{{log#3}}{{!res}} The practical pick was chosen instead because its two rotors turn at almost the same speed with the same torque. That lets both rotors use the same motor at the same operating point, which keeps the parts list short and leaves both motors with the same margin.{{log#3}} The best case would run its top rotor about 28% faster than the bottom one, and with the chosen motors it would have little speed left in reserve as the battery drains.{{log#3}}

Simulation of a scale model suggests that, at these speeds, the top rotor actually carries more of the load than the model predicts, so the real balance point may need the bottom rotor turning a little faster. A bench measurement of the speed ratio will settle it.{{log#13}}{{>test-stand#cfd-of-the-nacelle-dec-6-7}}

## Operating points, practical pick

The table shows what each rotor has to do at the main flight conditions. Speeds and torques are given as ranges where the sizing assumes the fans reach 80% of ideal efficiency, because the extra power can show up either as more torque or as more speed.{{log#3}}{{>motor#requirement-per-rotor}}{{!fm}}

| Condition | Thrust per pod | Rotor speed | Torque per rotor | Shaft power |
|---|---|---|---|---|
| Loaded hover | 70 lbf | 4,410–4,830 rpm | 9.5–10.4 N·m | 9.5 kW per pod |
| Short manoeuvring peak (1.3 × hover) | 91 lbf | up to 5,500 rpm | 12.3–13.5 N·m | 7.1 kW per rotor |
| Unloaded hover | 13.75 lbf | 1,970–2,160 rpm | 1.9–2.0 N·m | 0.42 kW per rotor |

Source: {{log#3}}{{motor#per-rotor-requirements}}

For all four pods, loaded hover takes about 38.0 kW at the shafts and 43.2 kW from the battery, once losses in the motors, controllers and wiring are added. The rotor model alone would predict about 28.9 kW at the shafts, but it is not used for sizing because it overestimated the efficiency of the one comparable published test by 34%.{{log#3}}{{>rotor-trade#validation}}{{!fm}}

## What drives performance

The rotor study's most useful result is about what does *not* matter. Splitting blades, pitch and blade width differently between the top and bottom rotor changes thrust by at most 1.4% among conventional rotors, because inside a duct both rotors are forced to pass the same flow of air and act like two stages of one fan.{{log#3}}{{>rotor-trade#bottom-line}} What the split does change is how fast each rotor must spin to balance the other's torque, which decides whether the two motors can be identical.{{log#3}}

Looped, or toroidal, rotors were also tested in the model and lost 1–2.5% of thrust. Their main benefit, removing the vortex at each blade tip, is something the tight duct already provides, so they bring extra drag without much gain.{{log#3}}

The duct's shape matters far more. Over the range studied, rounding the lip raises efficiency by about 9% and closing the tip gap by about 19%, several times any effect of the rotors.{{log#3}} Simulation later found the lip effect to be about three times larger still, which is why its radius is kept generous.{{log#13}}

## Thrust and RPM

The rotor model works out thrust from the speed of the blades through the air, element by element along each blade, combining the rotation of the blade with the swirl left by the rotor upstream.{{log#4}} For fixed blades, thrust grows roughly with the square of rotor speed and power with its cube, so a 10% increase in speed gives about 21% more thrust for about 33% more power.{{log#4}} In the model and in the Pod Explorer app, speed is the result rather than the input: the program sets the thrust or power wanted, then finds the speed of each rotor that delivers it with the two torques balanced.{{log#4}}

## Blade loads

Spinning at about 4,900 rpm, the tips move at about 133 m/s and feel an acceleration of nearly 7,000 g, so the outward pull on each blade is large. For a solid carbon-fibre blade of constant width, each top blade pulls on the hub with about 2,000 N (456 lbf), and the four top blades together pull about 1,800 lbf. That load, rather than the blade itself, is what sizes the root fitting, hub and bolts.{{log#5}}

The stress from that pull is modest, about 13 MPa, because it depends only on the material and the tip speed. Bending from the thrust is larger, up to about 73 MPa on the thin bottom blades.{{log#5}} Over time, fatigue is likely to be the real limit: each blade goes through about 300,000 load cycles an hour, plus extra pulses in crosswinds and turns. The blades are therefore sized for the highest speed the motors and controllers can reach, limited to about 6,000 rpm, and each set is test-spun at 7,200–9,000 rpm before use.{{log#5}}

## Blade shape

A study of blade shapes, all with the same overall blade area, found that the planform hardly affects thrust but has a large effect on stress. Narrowing the blades toward the tip moves material inward, where it carries less outward pull, and making them thicker at the root, where the bending is greatest, makes them much stiffer there.{{log#6}}

| Blade shape | Thrust change | Root pull stress, top / bottom | Bending stress, top / bottom |
|---|---|---|---|
| Constant width, 12% thick | — | 13.1 / 12.8 MPa | 39 / 64 MPa |
| Tapered to 60%, 16% thinning to 9% (chosen) | −0.2% | 5.8 / 5.6 MPa | 8.2 / 13 MPa |
| Width inversely proportional to radius | −0.6% | 5.6 / 5.4 MPa | 6.9 / 11 MPa |

Source: {{log#6}}

The chosen blade tapers to 60% of its root width and thins from 16% to 9% of its width. It gives up only 0.2% of thrust while cutting stress by a factor of three to eight.{{log#6}}{{!res}} A more extreme taper would crowd the eight wide bottom-blade roots around the hub, which is why the design stays near 60%.{{log#6}} The "ideal" shape for an open propeller offers no advantage here, because the duct already removes most of the loss at the tips.{{log#6}} The chosen top blade measures 60.1 mm at the root and 36.0 mm at the tip; the bottom blade, 40.0 and 24.0 mm.{{log#6}}

Because the tapered blade puts more material near the root, it pulls slightly harder on the hub than a constant-width blade, about 2,300 N (518 lbf) per top blade, so the root retention is designed for about 520 lbf.{{log#12}}

## Motor and ESC

Each rotor is turned by a Hobbywing C8030-160KV motor on a 12-cell bus. It was chosen as the strongest standard motor that fits inside the hub, with a maximum torque of 11.0 N·m.{{log#10}} At the assumed hover efficiency that leaves 6–16% of extra thrust for control, enough to hover but less than the 30% the team would like for manoeuvring.{{log#10}}{{!fm}} The [motor selection](#/motor) page explains the choice. The speed controllers are still to be chosen; they will have to carry about 150 A continuously for several minutes and up to about 200 A in short bursts.{{log#9}}

Mounting the two motors back to back puts the rotors about 0.28 duct diameters apart, a little more than the 0.20 assumed in the rotor study, which does not model spacing.{{log#10}}

## Manufacturing

The flight blades are 3D-printed in PPA-CF, a carbon-fibre-filled engineering plastic, on the team's own printers.{{log#7}} The team wanted the best material it could print itself, and PPA-CF is the stiffest of those options, which matters because a spinning blade tends to untwist and stretch. A PPA-CF blade untwists by only about 0.2° and grows by about 0.06 mm at the tip, a small fraction of the 1.9 mm tip gap.{{log#7}}

| Printable material | Untwist, top blade | Tip growth | Weight of 48 blades |
|---|---|---|---|
| **PPA-CF (chosen)** | 0.21° | 0.06 mm | 1.76 kg |
| PET-CF | 0.55° | 0.15 mm | 1.82 kg |
| Printed aluminium | 0.08° | 0.02 mm | 3.76 kg |
| Moulded carbon/epoxy (for comparison) | 0.07° | 0.01 mm | 2.18 kg |

Source: {{log#7}}

At the 10 kW operating point the root stress is only about 8–11% of the material's strength, and about a quarter to a third of it during the 9,000 rpm proof spin.{{log#7}} Printed parts are weaker between their layers than along them, so each blade is printed lying flat with its fibres running from root to tip, has a metal insert at the root to carry the pull into the hub, and has a carbon rod bonded along its length as a spar.{{log#7}} Metal-printed blades would be stiffer but two to three-and-a-half times heavier, and moulded carbon blades, the earlier plan, would be about 0.4 kg heavier across the aircraft; they remain the fallback.{{log#7}}

Printing also leaves a surface of small steps, one for each layer. A simulation of a full-size blade section printed flat with 0.08 mm layers gives it about 60–70% more drag than the smooth design, almost all of it pressure on the faces of the steps; in the rotor model that costs about 4.3% of hover power and 2.7% of thrust at the same power. The flight blades are therefore to be finished smooth, by sanding or a thin coat, and the specimens for the proof spins and fatigue tests are to carry the same finish.{{log#7}}{{>test-stand#the-printed-surface-in-cfd}} Because a blade printed flat has its thickness in the build direction, its trailing edge can be as thin as about one layer, 0.08–0.16 mm, rather than the width of a printed bead.{{log#7}}

The team prints on a Bambu Lab P1S and, since December 2026, a Bambu Lab H3C, a toolchanger whose actively heated chamber suits carbon-filled nylons such as PPA-CF better than the P1S's passively warmed one.{{log#7}} Resin printing is used only for fit checks, low-speed tests, fixtures and moulds, because resin parts are brittle and creep under load.{{log#7}}

## CAD model

A FreeCAD macro builds the practical-pick top rotor as a single solid: four blades of 258.4 mm radius, tapered and thinned as above, twisted from 56.8° near the root to 19.7° at the tip so that each section meets the air at a similar angle, and set at 25.5° at three-quarters of the radius.{{log#8}}{{macro}} Each exposed blade weighs about 69 g in carbon fibre, matching the blade-shape study.{{log#8}} The hub in the model is a placeholder that will be reshaped around the chosen motor's 10 mm shaft and bolt pattern, which leaves about 7 mm of room inside the hub.{{log#8}} Changing a few parameters at the top of the macro produces the bottom rotor or the best-case rotors.{{log#8}}
