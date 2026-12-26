# Quad tilt-duct heavy-lift drone

```infobox
{
  "title": "Quad tilt-duct heavy-lift drone",
  "image": "assets/img/cfd/3d/D0_cutaway.png",
  "caption": "Cutaway of the 6 in sub-scale propulsion pod from the CFD simulation: flow speed on the cut, rotors coloured by surface pressure",
  "sections": [
    {"head": "General", "rows": [
      ["Role", "Heavy-lift eVTOL drone"],
      ["Competition", "DARPA Lift Challenge 2028"],
      ["Status", "Design and sub-scale testing"],
      ["Configuration", "Quad tilt-duct, four ducted coaxial pods"]
    ]},
    {"head": "Mission", "rows": [
      ["Payload", "225 lb (102 kg)"],
      ["Loaded leg", "8 nmi"],
      ["Unloaded leg", "2 nmi"],
      ["Aircraft weight limit", "55 lb (24.9 kg)"]
    ]},
    {"head": "Propulsion", "rows": [
      ["Duct", "20.5 in (0.521 m) inner diameter"],
      ["Rotors per pod", "4-blade top, 8-blade bottom, counter-rotating"],
      ["Motors", "8 × Hobbywing C8030-160KV, 12S"],
      ["Hover power", "43.2 kW electrical"],
      ["Blades", "Printed PPA-CF, metal root insert"]
    ]},
    {"head": "Estimates", "rows": [
      ["Aircraft weight", "About 85.5 lb (38.8 kg), circuit design CD-1"],
      ["Battery", "Silicon-anode Li-ion, 11.6 kg (3.38 kWh)"],
      ["Mission energy", "1.66–2.95 kWh with reserve on a circuit; about 10 kWh on the 2026 lane"]
    ]}
  ]
}
```

The **quad tilt-duct heavy-lift drone** is a design for an entry in the DARPA Lift Challenge 2028. The competition rewards whichever aircraft can carry the most payload for its own weight, so every part of the design is judged on how much it adds to the empty aircraft.{{>mission#scoring-and-other-dlc-1-rules}} To score at all, the aircraft has to carry a 225 lb payload for 8 nautical miles and then fly another 2 nautical miles empty, while itself weighing no more than 55 lb, which means lifting about four times its own weight.{{>mission#the-two-legs}}

The concept combines the hovering ability of a quadcopter with the efficiency of a fixed-wing aircraft. It takes off on four ducted fans pointing upward, then tilts them forward so that its wing-shaped pylons can carry the weight in cruise.{{>vehicle#layout}} The design is currently at the analysis and sub-scale testing stage. In its current form, the circuit design for the course DARPA described in November 2026, it comes out at about 85.5 lb, roughly 30 lb over the limit, mainly because the ducts, motors and battery needed to hover at 280 lb add up to more than the weight allowance.{{>circuit-design#figures-compared}} How much energy it needs depends on how tight the circuit's turns are, which DARPA has not yet published.{{>mission#course}}

## Background

DARPA's Lift Challenge scores each aircraft on its payload divided by its own weight, which pushes teams toward very light airframes rather than fast ones.{{>mission#scoring-and-other-dlc-1-rules}} In the 2026 event the winner was a conventional electric helicopter that carried 112.4 lb on a 29.3 lb airframe, a ratio of 3.84 to 1. No team reached 4 to 1, the ratio that a 55 lb aircraft now needs.{{>mission#2026-results}} The 2028 event raises the bar further: it doubles the minimum payload to 220 lb and stretches the course to 10 nautical miles, 8 of them loaded.{{>mission#rules-baseline}} DARPA has put $13 million in prizes on it; the requirement stays at more than 4 to 1, though DARPA says ratios up to about 6 to 1 may be possible.{{>mission#darpa-s-december-17-announcement}}

The team sizes the aircraft for a 225 lb payload, slightly above the minimum. Together with the 55 lb aircraft that gives a gross weight of 280 lb, so each of the four pods has to produce about 70 lbf (311 N) of thrust to hover.{{>mission#design-load-and-gross-weight}}{{!gross}}

## Design

### Layout

The aircraft uses four propulsion pods arranged like a quadcopter. During takeoff and landing they point straight up, and the aircraft is controlled by varying the thrust of each pod. Once it is moving, the pods rotate forward by 90° so that their thrust drives the aircraft ahead, and the pylons that hold them, shaped as airfoils, start to carry the weight like a wing.{{>vehicle#layout}} Because a wing that is too small would stall before reaching cruising speed, the analysis calls for about 2.0–2.5 m² of lifting area, which lets the aircraft cruise efficiently at 75–80 mph.{{>vehicle#wing-and-cruise}}

### Propulsion pods

Each pod is a 20.5 in duct holding two rotors that spin in opposite directions. The duct does more than protect the blades: its rounded inlet lip acts like a ring-shaped wing, and the air accelerating over it produces roughly half of the pod's thrust. To work well the lip has to be smoothly rounded, the exit slightly flared, and the gap between the blade tips and the duct wall kept very small, here about 1.9 mm, so that little air leaks around the tips.{{>pod-baseline#geometry-and-loads}}

Choosing the rotors involved a study of 108 different pairings, varying the number of blades, their pitch and their width on each rotor. Because the duct forces both rotors to pass the same air, the pairings ended up within 1.4% of each other in thrust, too close to choose between on performance.{{>rotor-trade#bottom-line}} The team therefore picked the pair that makes the hardware simplest: a 4-blade top rotor at 25.5° and an 8-blade bottom rotor at 22.5°. It gives up only 0.3% of thrust against the best pairing, but both rotors turn at almost the same speed and torque, so both can use the same motor.{{>pod-baseline#rotor-pair}} Looped, or toroidal, rotors were also studied and rejected. Their main advantage is removing the vortex at each blade tip, but inside a tight duct that vortex is already mostly suppressed, so they would add drag without much benefit.{{>rotor-trade#bottom-line}}

The study's clearest finding is that the shape of the duct matters far more than the choice of rotors. Over the range studied, tightening the tip gap improves efficiency by about 19% and rounding the inlet lip by about 9%, far more than any change of rotors.{{>pod-baseline#what-drives-performance}} A computer simulation of a scale model later showed the lip to be even more important than expected: with a sharp lip, the air separates from the inside wall instead of following it, and the pod needs about 16% more power for the same thrust. For that reason the lip radius is kept at 7% of the duct diameter or more.{{>test-stand#cfd-of-the-nacelle-dec-6-7}}

### Motors

Each rotor is driven by its own Hobbywing C8030-160KV motor, running on a 12-cell battery.{{>motor#proposed-motor}} The motor has to fit inside the small body at the centre of the duct, which limits its diameter, and within that size it is the strongest standard motor available. It can deliver up to 11.0 N·m of torque, while hovering at full load needs about 9.5–10.4 N·m per rotor. That leaves enough margin for steady hover, but only a little for manoeuvring.{{>motor#requirement-per-rotor}}{{!fm}} The extra strength comes at a cost in weight: eight of these motors weigh 8.9 kg, about 2.3 kg more than the original weight budget allowed for.{{>motor#packaging-and-mass}}

### Blades

The blades narrow from root to tip, ending at 60% of their root width, and they become thinner toward the tip, from 16% to 9% of their width. Making the blades this way barely changes the thrust, but because most of the bending and pulling force is concentrated near the root, it cuts the stress in the blade by a factor of three to eight.{{>pod-baseline#blade-shape}} The flight blades are 3D-printed in a carbon-fibre-filled nylon-type plastic (PPA-CF), chosen because it is the stiffest material the team can print. Each blade has a metal insert at the root and a bonded carbon rod running along its length to carry the high spinning loads into the hub, and the full set of 48 blades weighs 1.76 kg.{{>pod-baseline#manufacturing}} A simulation of the printed surface showed that the small step left by each printed layer would cost about 4% of hover power, so the blades are to be sanded or coated smooth.{{>pod-baseline#manufacturing}}

## Performance

### Hover power

Hovering is the most power-hungry part of the flight, and the power it takes depends on how much air the fans can move and how efficiently they move it. Momentum theory gives the minimum possible power for holding up a given weight with a given fan area; real fans need more because of drag on the blades and other losses. The design assumes the pods achieve 80% of that ideal, close to the 76% assumed in a NASA study of a much larger ducted-fan aircraft.{{>vehicle#nasa-reference-and-scaling}}{{!fm}} On that basis, hovering at 280 lb takes about 38.0 kW at the rotor shafts. Some energy is also lost as heat in the motors, speed controllers and wiring, so the battery has to supply about 43.2 kW.{{>pod-baseline#operating-points-practical-pick}}

The team's rotor model predicts that about a quarter less power would be needed.{{>rotor-trade#bottom-line}} It is not used for sizing, because when it was checked against the one published test of a similar ducted fan it overestimated that fan's efficiency by 34%, probably because small blades suffer more drag than the model allows for.{{>rotor-trade#validation}}

### Energy and course

How much energy the mission needs depends almost entirely on the shape of the course. On a long straight course the aircraft spends most of its time cruising on its wing, which takes little power, so the whole mission needs only about 1.37 kWh, or 1.65 kWh with a reserve.{{>vehicle#duct-diameter-power-and-energy}} If DARPA reuses the narrow 2026 lane, the picture changes completely. The loaded leg then becomes about 48 short runs, each ending in a tight turn, so the aircraft rarely reaches cruising speed and spends much of its time hovering or accelerating. That raises the energy need to about 8 kWh and the battery to about 46 kg, far more than the weight limit allows.{{>mission#energy-for-both-legs}}{{!course}} The turns themselves are also demanding: banking around a 15 m radius at 25 mph needs about 1.21 times the thrust of a hover.{{>mission#energy-for-both-legs}}

In November 2026 DARPA said the 2028 course will be a closed circuit with turns of no more than about 15° of bank, which makes the lane the worst case rather than the expected one.{{>mission#course}} On such a circuit the aircraft climbs and lands once per leg and spends most of the time on its wing, and its turns need almost no extra thrust. The circuit design needs 1.66–2.95 kWh with reserve, the higher figure for a tight circuit of 150 m radius, where the bank limit holds the turns below the speed at which the wing can carry the loaded aircraft.{{>circuit-design#mission-on-each-turn-radius}}{{!course}}

### Weight

Adding up the ducts, motors, battery and about 7.5 kg for the rest of the aircraft, such as the wing, frame and electronics, gives a total of about 74.6 lb with 20.5 in ducts, about 19.6 lb over the limit. The original budget gave 69.5 lb, but the motors chosen since then weigh 2.3 kg more than it allowed.{{>vehicle#does-it-close-under-55-lb}}{{>motor#packaging-and-mass}} Changing the duct size does not solve the problem. Smaller ducts need more power and therefore a heavier battery, while larger ducts weigh more themselves, so the total barely changes between 17 and 20 in.{{>vehicle#duct-diameter-mass-budget}} By comparison, four open tilting rotors of 32–40 in, without ducts, would come to about 54 lb, just under the limit, because they avoid the weight of the ducts and need less power for their larger area.{{>vehicle#does-it-close-under-55-lb}}

No battery on the market matches the 6 kW per kilogram assumed in that budget. The lightest pack that can fly the whole circuit mission uses Amprius SA88 silicon-anode cells and weighs 11.6 kg; a semi-solid "solid-state" pack, tried first, would have weighed 13.6 kg. With a larger 2.75 m² wing for tight circuits, the circuit design comes to about 85.5 lb.{{>circuit-design#battery}}{{>circuit-design#figures-compared}}

## Testing

### Sub-scale stand

Because building and testing a full-size pod is expensive, the team designed a 6 in model of one pod, about 0.29 times full size, to compare designs against each other on a bench. The model spins its blades at the same tip speed as the full-size pod, so the airflow and blade stresses are similar, and it sits on a load-cell stand that measures its thrust and torque without flying.{{>test-stand#scale-and-operating-points}} The pod is built from interchangeable parts, so 5 rotor designs can be tried in 25 top-and-bottom pairings, each with 6 different duct shapes, 150 combinations in all.{{>test-stand#nacelle-and-duct-variants}} The first test campaign runs 13 of them, chosen for the effects the stand can resolve and that matter at full size: how the two rotors share torque, the printed blade surface, the inlet lip and the tip gap.{{>test-plan}} It uses two small Hobbywing XRotor 2807 motors, chosen as scaled-down counterparts of the flight motors, and its rotors and ducts are 3D-printed.{{>test-stand#motor-and-controller}} The stand itself is built from printed brackets, common load cells and standard aluminium extrusion, with nothing machined, for about $253.{{>test-stand#low-cost-stand-dec-25}}

Because the printed rotors spin at full-size tip speed, they were checked with a structural analysis before printing. The blades are lightly loaded, but the corner where each blade root met the hub was close to the strength of the printed plastic on the bottom rotor, whose blade roots sit on a thin motor-pocket wall.{{>test-stand#structural-analysis-dec-7}} The roots were therefore given fillets that widen each blade smoothly into the hub; they halve the peak stress, so the rotors can run the whole test range.{{>test-stand#rotor-root-fillets-dec-8}}

In December the reference pair of test rotors was redesigned in a stiffer carbon-fibre-filled nylon, keeping the blade shape of the flight blades. A two-dimensional simulation of the printed blade surface showed that the step left by each layer would cost about 4% of power and shift the balance between the two rotors by about as much as the differences the stand is meant to measure, so these rotors are sanded smooth before testing.{{>test-stand#rotors-v7-dec-13}}

![The v7 stand rotors in FreeCAD](assets/img/v7/rotor_renders.png)

The redesigned stand rotors, the 4-blade top rotor and the 8-blade bottom rotor, with close-ups of a blade root and of a blade tip; the trailing edge at the tip is about 0.13 mm thick.{{>test-stand#rotors-v7-dec-13}}

A three-dimensional simulation of the redesigned rotors in the stand's duct found that their thinner trailing edge saves about 3.5% of power, against 1.6% predicted, while the root fillets cost nothing measurable. It also found that with these rotors the bottom rotor would have to spin about 4.5% faster than the top to balance their torques, where the rotor model expects it slightly slower, a difference the stand can measure directly.{{>test-stand#3d-cfd-of-the-v7-and-v6-rotors-dec-14}}{{>test-plan#reading-the-results}}

### Simulation

Before printing the test parts, the team simulated the airflow through the 6 in pod using computational fluid dynamics (CFD). For the baseline duct the simulation agreed with the rotor model's total thrust to within 4%, which suggests the model handles the overall balance of forces well.{{>test-stand#cfd-of-the-nacelle-dec-6-7}} It also revealed two things the model misses. A sharp inlet lip costs about three times as much as the model predicts, 15.8% more power against 5.6%, because of the flow separation described above. And the top rotor carries a larger share of the load than the model expects, which will affect how the two motors are balanced.{{>rotor-trade#cfd-check-dec-7}}

![Streamlines through the baseline pod](assets/img/cfd/3d/D0_streamlines.png)

Paths of the air through the baseline pod, coloured by speed, with the duct drawn see-through. The air speeds up as it is drawn in over the lip, passes through both rotors and leaves as a fast jet below the duct.{{>test-stand#cfd-in-3d-dec-7}}

The simulation results were also drawn in three dimensions, which shows the separation at a sharp lip more clearly than a flat section does. Along the inside wall of the baseline duct the air runs straight down into the top rotor. Below the sharp lip, many of the flow paths slow down, wander sideways and turn back up toward the lip, and the share of the pod's thrust carried by the duct falls from 49% to 40%.{{>test-stand#cfd-in-3d-dec-7}}{{>test-stand#cfd-of-the-nacelle-dec-6-7}} An interactive version of the baseline scene can be [turned and zoomed in a web browser](assets/cfd3d/index.html).

![Near-wall flow below the inlet lip, baseline and sharp lip](assets/img/cfd/3d/lip_closeup_D0_L1.png)

Flow along the inside of the duct just below the inlet lip, for the baseline lip (left) and the sharp lip (right), coloured by vertical speed. Blue paths run down into the duct; the red ones below the sharp lip are turning back up, where the flow has separated from the wall.{{>test-stand#cfd-in-3d-dec-7}}

## Open questions

- **The 2028 course.** DARPA has said it will be a circuit with gentle turns, but not how tight they are; the turn radius decides the wing area and the battery.{{>open-items#decisions-waiting}}{{>circuit-design}}
- **Battery.** If Rincell's high-power cell can hold its pulse rating for a full takeoff and the course's turns are wide, the battery could drop from 11.6 to 7.9 kg.{{>circuit-design#lighter-options}}
- **Full-size efficiency.** A bench test of one full-size ducted rotor would measure the real hover efficiency and motor torque, and replace the assumed 80%.{{>motor#bench-decision-gate}}
- **Thrust margin.** The aircraft needs spare thrust to handle gusts and turns, and how much is still to be worked out from a flight simulation, which is also to cover the lightly loaded empty aircraft that 2026 teams found hardest to control.{{>open-items#decisions-waiting}}{{>mission#lessons-from-the-2026-teams}}
- **The 2028 rules.** DARPA will release draft rules from January 2027; until then the design follows the 2026 rules where DARPA has said nothing else.{{>mission#rules-baseline}}
- **Ducts or open rotors.** Because open rotors come in under the weight limit on paper, the team still has to decide whether to keep the ducts.{{>open-items#decisions-waiting}}

## See also

- [Mission and requirements](#/mission)
- [Vehicle concept](#/vehicle)
- [Circuit course design](#/circuit-design)
- [Pod propulsion baseline](#/pod-baseline)
- [Test plan](#/test-plan)
- [Rotor trade study](#/rotor-trade)
- [Motor selection](#/motor)
- [Sub-scale test stand](#/test-stand)
- [Decision history](#/history)
- [Open items](#/open-items)
