# Decision History

The **decision history** traces how the design reached its present state, from the first sizing conversations in mid-November 2026 to the circuit-course design, the redesigned stand rotors of December 13, the first stand test plan of December 14, DARPA's prize announcement of December 17 and the low-cost test stand of December 25. Values that later work replaced are kept at the end of the page, alongside the reason they changed.

## Early sizing (Nov 15–19)

The project began with a series of sizing conversations, later collected and checked as the verified findings. Their main conclusion was uncomfortable: as configured, the ducted aircraft came out well over the 55 lb weight limit, while four open tilting rotors of 32–40 in closed the budget on paper. Due to this, the findings recommended settling the 2028 course geometry before committing to either design.{{vf#summary}}{{vf#recommendations}}

Work on the ducted pod went ahead in parallel. On November 18 a study of 108 combinations of top and bottom rotors found that the way the two rotors share the load barely changes the pod's thrust, all designs falling within about 4%. It picked out a "practical pick" pair that performs almost as well as the best while being simpler to make.{{trade#bottom-line}}{{>rotor-trade#bottom-line}} An interactive explorer of the study and its user guide followed on November 19.{{log#1}}

## Off-the-shelf motors (Nov 24)

The first motor study proposed a T-Motor U13 II frame with a custom winding. On November 24 the team ruled that the motors must be standard catalogue parts, so the study was redone with stock windings only, and the Hobbywing C8030-160KV on a 12-cell battery was proposed for both rotors, to be confirmed by a bench test.{{motor#revision-2}}{{log#10}}{{>motor#proposed-motor}} Since both rotor pairs are trimmed to equal torque and can use the same motor, the motor no longer forced the choice of rotor pair, and the team stayed with the practical pick.{{log#10}} The top rotor of that pair was modelled in FreeCAD the same day.{{log#8}}

## Verification (Nov 27 – Dec 2)

On November 27 an independent audit reran the project's code and recomputed its sizing by hand. Every headline number of the trade study regenerated exactly; the audit made eleven corrections, none of which changed a design choice.{{audit#corrections}}{{log#11}}{{>audit#corrections}} The biggest concerned the course: a lap of the 2026 course turned out to be out and back, which doubles the number of turns and roughly doubles the time spent near hover on a reused lane. The same day DARPA's preview confirmed the 2028 mission as 8 nm loaded and 2 nm unloaded, and the unloaded leg was fixed at 2 nm.{{log#9}}{{brief#mission-requirements}}

A second check on December 2 went over everything published on this site. It reproduced the code, the blade study, the motor data and DARPA's figures, and it redid the lane-course energy with a simple speed profile. Because the original estimate had applied the loaded aircraft's power to the light, empty one, the unloaded leg fell from about 1.5 kWh to about 0.2 kWh, while the loaded leg rose to about 8 kWh, since short legs leave less time at efficient speed.{{log#12}}{{audit#re-check}}{{lane}}

## Sub-scale stand (Dec 2–6)

The team then designed a small test stand for comparing rotors and ducts. A first version on December 2 used an 11.5 in duct; it was redrawn the same day around a 6 in duct, the size limit the team set, with small Hobbywing motors and a load-cell assembly built from standard parts for about $140.{{log#13}}{{>test-stand}} A test matrix of five rotor designs in 25 pairs was laid out, and on December 6 all ten rotors were given one common hub and the nacelle was built in FreeCAD with interchangeable lips and exit sections, giving 150 possible configurations.{{log#13}}

## CFD and flight blades (Dec 7)

On December 7 three of the stand's ducts were simulated in OpenFOAM. The baseline duct agreed with the rotor model to within about 4% on thrust, but the small-lip duct cost 16% more power rather than the model's 6% because the flow separated inside the lip. As a result the full-size lip is to be kept at 7% of the diameter or larger, and the model's lip predictions are treated as a lower limit.{{log#2}}{{log#13}}{{trade#cfd-check}}{{>test-stand#cfd-of-the-nacelle-dec-6-7}} The simulation also suggested that the top rotor carries more of the load than the model expects, which the stand is to settle.{{log#13}}

The same day the requirement for the flight blades changed from moulded carbon fibre to the best material the team can print. That led to carbon-filled PPA printed on the P1S, with a metal insert at the root and a bonded carbon rod as a spar, pending fatigue tests and proof spins; moulded carbon fibre remains the fallback.{{log#7}}{{>pod-baseline#manufacturing}}

## Stand rotor root fillets (Dec 8)

On December 8 the stand rotors were redesigned in response to the structural analysis of the day before. Each conventional blade was given a fillet that widens it smoothly into the hub, which roughly halved the peak stress at the blade root and lifted the speed limit on the bottom rotor.{{log#13}}{{>test-stand#rotor-root-fillets-dec-8}} The first filleted version, v5, folded its surface at the trailing-edge root of the four-blade rotors, so the same day it was replaced by v6, which removes the fold at the cost of about 10% more stress on the bottom rotor than v5.{{log#13}}

## DLC-2 course and circuit design (Dec 13)

On December 13 DARPA's first release for the 2028 challenge was read. It describes the course as a closed circuit with turns of no more than about 15° of bank, rather than a lane, and gives the weight limit as "under 55 lbs."{{log#14}} The lane became the worst case instead of the expected one, which removes the energy, turn-thrust and motor-heat problems the lane had raised, as long as the circuit's turns are wide enough to fly on the wing.{{log#14}}{{>mission#course}}

The same day the team chose a solid-state battery and asked for a design for the new course that keeps the same pods, rotors, nacelles and motors. The resulting circuit design, CD-1, takes a semi-solid pack of 13.6 kg, sized by the hover power it has to deliver, and grows the wing from 2.0 to 2.75 m² so that the pack also covers a tight 150 m circuit. It came to about 89.9 lb, heavier than before, because semi-solid packs give less power per kilogram than the Li-ion cells assumed earlier.{{log#15}}

Later the same day the team dropped the solid-state requirement and asked for the lightest battery that can fly the whole circuit mission. That is a pack of Amprius SA88 silicon-anode cells, 96 cells in all, weighing 11.6 kg. It is the only cell on the market strong in both power and energy, and it brings the aircraft to about 85.5 lb. A lighter 7.9 kg pack of Rincell cells would work if their pulse rating proves long enough and the course's turns are wide.{{log#15}}{{>circuit-design#battery}}

## Stand rotors in carbon-fibre nylon (Dec 13)

Later on December 13 the team asked for the stand's reference rotors, A and B, to be redesigned for PAHT-CF, a carbon-fibre-filled nylon, printed through a 0.4 mm hardened nozzle, without changing anything that would make them a different design from the flight blades. A Bambu Lab H3C, whose heated chamber suits such materials, had become available alongside the P1S.{{log#13}}{{log#7}} A first attempt gave the trailing edge a flat 0.40 mm, one bead across, but section CFD put its cost at 28–45% more drag. Since the rotor prints flat with its blade sections slanting across the layers, a much thinner edge still prints as one bead, and v7 uses that.{{log#13}}{{>test-stand#rotors-v7-dec-13}}

The same work simulated the printed surface itself. The layer steps would move the stand's balanced speed ratio about as far as the differences the stand is meant to measure, so the reference rotors are to be printed with 0.08 mm layers and sanded. Full-size flight blades printed flat would lose about 4% of hover power to the same steps, so a surface finish was added to the flight-blade plan.{{log#13}}{{log#7}}{{>test-stand#what-it-means-for-the-stand}} The v7 macro was run in FreeCAD that evening and produced valid parts.{{log#13}}

## Stand rotor CFD and test plan (Dec 14)

On December 14 the v7 and v6 stand rotor pairs were run in three-dimensional CFD in the stand's baseline duct.{{log#13}} The thinner v7 trailing edge saved about 3.5% of power, against 1.6% in the rotor model. The v6 root fillets cost nothing measurable. With the v7 rotors the bottom rotor would need to run about 4.5% faster than the top to balance their torques.{{>test-stand#3d-cfd-of-the-v7-and-v6-rotors-dec-14}}

Because the trailing edge alone moves power by more than the differences between rotor designs, mixing the v7 reference pair with the older C and D rotors would have blurred the comparisons between designs.{{log#13}} The team then adopted a first test campaign of 13 configurations in 23 runs in place of the 150-configuration matrix. Comparisons between rotor designs are made among the PETG v6 rotors, which share one trailing edge, and the v7 pair is kept for the speed-ratio, finish and duct runs.{{log#16}}{{>test-plan}} All the parts for the campaign were collected into one print package.{{log#16}}

## DLC-2 prizes and the 2026 teams' lessons (Dec 20)

On December 20 DARPA's announcement of December 17 was read. It puts $13 million in prizes on the 2028 challenge, asks for a payload-to-weight ratio above 4 to 1 and suggests the best aircraft may reach about 6 to 1.{{log#dlc-2-announcement}} It also settles some details that had been assumed from the 2026 rules: the payload will be Barbell Standard Olympic plates supplied by DARPA, and, unlike in 2026, nothing may be dropped in flight, spent batteries included. Since the design already carries one battery for both legs, nothing in it changed.{{log#dlc-2-announcement}}{{vf#corrections-log}} Draft rules are to follow from January 2027.{{log#dlc-2-announcement}}

DARPA also published lessons from the 2026 teams. The ones that apply here concern control rather than size: fly on autopilot, take heading from satellite navigation rather than a compass, expect the empty aircraft to be the harder one to control in gusts, and order battery cells early. They were added to the open items on control, battery and the payload mount.{{log#dlc-2-announcement}}{{>mission#lessons-from-the-2026-teams}}

## Motor supports (Dec 20)

The same day the arms that hold the stand's motors inside the duct were analysed at full throttle. They were strong enough but moved almost a millimetre, because a window for the motor wires had cut one arm in each half free at its root. The window was moved into a thicker block around the root and the arms were made deeper, which cut the movement to about a seventh along the axis and a small fraction of that sideways.{{log#13}}{{>test-stand#motor-supports-dec-20}}

## Low-cost stand (Dec 25)

On December 25 the team ruled out a test fixture made mostly of metal, and custom-milled parts above all, because of their cost.{{log#13}} The duct cores were given printed ears, and the adapter ring, the yoke and the machined ring at the rotors were dropped in favour of printed brackets, standard load cells and uncut aluminium extrusion. The redesign also removed a fault in the first layout, whose torque cells would have carried the full thrust sideways, beyond their rating.{{standdoc#what-changed}}{{>test-stand#low-cost-stand-dec-25}} While the parts were being priced, the PETG HF chosen for the cores was found to be discontinued, which leaves their plastic open.{{log#9}}

## First motor recommendation

{{superseded 2026-11-24}} The first motor study recommended the T-Motor U13 II frame on both rotors with a custom winding of about KV95 for a 24-cell battery. It was the only catalogue frame found that fit the 103 mm hub and reached hover torque, but none of its stock windings could reach the required control speed late in the battery's discharge, so a custom winding was essential.{{motor#superseded-first-recommendation}} Eight of them would have weighed 7.9 kg, 1.3 kg over budget, and the bench plan called for a 7-minute hover run, later corrected to 15 minutes. The recommendation lapsed when custom windings were ruled out.{{log#10}}{{>motor#proposed-motor}}

## Corrections to the sizing conversations

The verified findings log 26 corrections to the original sizing conversations, made in three rounds on November 15 and 27 and December 2.{{vf#corrections-log}} The first round fixed mostly arithmetic and physics: hover power had been overstated by about a quarter, the gain from coaxial rotors overstated, the benefit of translational lift at low speed greatly overstated, and the wing turned out too small to carry the aircraft at cruise without stalling.{{vf#corrections-log}}

The later rounds corrected the course and the rules. A 2026 lap is out and back, so the lane means about 48 legs and turns rather than 24; an open rotor needs to be only about 11% larger than the duct, not 40%, to match its hover power; and the 2026 and 2028 rules word the weight limit differently, so planning on exactly 55.0 lb is unsafe until the 2028 rules are out.{{vf#corrections-log}}{{audit#corrections}} The final two corrections redid the lane energy as described above.{{vf#corrections-log}}{{log#12}}

## Superseded values

| Date | Item | Earlier value | Current value | Why it changed |
|---|---|---|---|---|
| Dec 25 | Stand nacelle mount | adapter ring and yoke on the joint flange (not designed) | two ears printed on each core half | custom metal parts too expensive {{log#13}} |
| Dec 25 | Stand load cells | one 10 kg bar cell and two 780 g cells at ±50 mm | two 5 kg and two 2 kg bar cells, at ±108 mm | the small cells would have carried the thrust sideways beyond their rating {{log#13}} |
| Dec 25 | Ring at the rotor planes | machined or turned, to hold the tip gap to ±0.05 mm | none; bore measured and rotor tips sanded to fit | cost {{log#13}} |
| Dec 25 | Stand cost | about $130–150, load cells and electronics only | about $253 for the whole stand and its fasteners | full bill of materials {{standdoc#bill-of-materials}} |
| Dec 25 | Baseline core halves | 254 / 237 g, Φ188 mm | 302 / 284 g, 188 × 236 mm | stiffer motor supports (Dec 20) and mounting ears {{log#16}} |
| Dec 20 | Stand motor supports | 22 mm struts, one per half cut by the wire window; 0.98 mm axial movement at full throttle | 26 mm struts with root blocks; 0.14 mm | too flexible for the 0.57 mm tip gap {{log#13}} |
| Dec 20 | Dropping spent batteries in flight (2028) | allowed, as in 2026 (assumed) | prohibited | DARPA's December 17 announcement {{log#dlc-2-announcement}} |
| Dec 20 | 2028 payload plates | cast-iron plates of 2.5–45 lb, as in 2026 (assumed) | Barbell Standard Olympic plates supplied by DARPA | DARPA's December 17 announcement {{log#dlc-2-announcement}} |
| Dec 20 | Release of the 2028 rules | "over the coming weeks" (November 2026) | draft rules on a rolling basis from January 2027 | DARPA's December 17 announcement {{log#dlc-2-announcement}} |
| Dec 14 | First stand campaign | 6 ducts × 25 rotor pairs = 150 configurations, about 180 runs | 13 configurations in 23 runs | most pair differences are below what the stand resolves {{log#16}} |
| Dec 14 | First printed-surface test | one sanded and one unsanded v7 pair | the same v7 pair run as printed, then sanded | leaves out differences between two prints {{log#16}} |
| Dec 14 | Balanced speed ratio expected from CFD | about 1.05–1.10 (v4 rotors) | about 1.045 (v7 rotors) | thin trailing edge moves torque off the top rotor {{log#13}} |
| Dec 14 | Stand rotors C and D | to be compared with the v7 A/B pair | compared within the v6 PETG family, with a v6 A/B reference | the trailing edge alone changes power by 1.6–3.5% {{log#16}} |
| Dec 13 | Stand rotors A and B | v6 in PETG HF for a 0.2 mm nozzle; 22.4 / 21.6 g | v7 in PAHT-CF through a 0.4 mm hardened nozzle, sanded; 18.3 / 17.6 g | stiffer, stronger material; blade shape unchanged {{log#13}} |
| Dec 13 | Stand rotor trailing edge (A and B) | 3.5% of chord, 0.25–0.61 mm | one bead per layer, 1.15 × 0.34 mm × sin(pitch): 0.12–0.32 mm | thinnest edge a 0.4 mm nozzle prints; sanded, within 0.2% of the design's hover power {{log#13}} |
| Dec 13 | First v7 trailing edge | 0.40 mm, one bead across the edge | one bead per layer (above) | 0.40 mm cost 28% (A) and 45% (B) more section drag and 2.7% more hover power {{log#13}} |
| Dec 13 | Rotor A print orientation | motor pocket facing up | suction side up, pocket face on the bed | no support material on a suction surface {{log#13}} |
| Dec 13 | Stand rotor tip growth at hover | 0.13–0.14 mm (PETG HF) | 0.05 mm (PAHT-CF) | stiffer material {{log#13}} |
| Dec 13 | Printers | every part must print on the P1S | the P1S or the H3C | H3C available {{log#7}} |
| Dec 13 | Course assumption | 1,000 ft corridor or the 2026 lane, flown back and forth | closed circuit, turns at up to 15° of bank; racetrack of 150–500 m radius assumed | DARPA's DLC-2 course update {{log#14}} |
| Dec 13 | 2028 weight limit wording | "55 lbs. or less" | "under 55 lbs." | DARPA's DLC-2 page {{log#14}} |
| Dec 13 | Battery | semi-solid, 234 Wh/kg, 15C, 13.6 kg | Amprius SA88 silicon-anode Li-ion, 12S8P, 11.6 kg | solid-state dropped; lightest pack that flies the whole circuit mission {{log#15}} |
| Dec 13 | Aircraft estimate | about 89.9 lb | about 85.5 lb | lighter battery {{log#15}} |
| Dec 13 | Battery | high-power Li-ion, 210 Wh/kg, 7.9 kg | semi-solid, 234 Wh/kg, 15C, 13.6 kg | solid-state battery chosen; the pack is sized by power {{log#15}} |
| Dec 13 | Wing area | 2.0 m² | 2.75 m² | lets the power-sized pack cover a 150 m circuit {{log#15}} |
| Dec 13 | Aircraft estimate | about 74.6 lb | about 89.9 lb | battery and wing {{log#15}} |
| Dec 13 | Expected loaded-leg energy | about 8 kWh (lane) | 1.26–2.34 kWh (circuit) | circuit course {{log#15}} |
| Dec 13 | Thrust in turns | about 1.21 × weight (lane) | at most 1.02 × weight (circuit) | 15° bank limit {{log#15}} |
| Dec 8 | Stand rotor fillets | v5: trailing edge also lengthened along the chord near the hub | v6: no lengthening; flare kept clear of the hub's solid end face | the v5 surface folded at the trailing-edge root of the four-blade rotors {{log#13}} |
| Dec 8 | Stand rotor blade roots | sharp corner at the hub (v4) | 1.5–2.5 mm root fillets (v6) | root/hub corner near the material strength on the bottom rotor {{log#13}} |
| Dec 8 | Bottom-rotor root stress | 31.4 MPa at hover, 37.9 MPa at 10 kW (v4) | 14.3 MPa and 17.3 MPa (v6) | root fillets {{log#13}} |
| Dec 8 | Bottom stand rotor speed limit | no faster than the loaded-hover speed | whole test range; proof spin at 1.2 × the highest speed run | the fillets halved the root stress {{log#13}} |
| Dec 7 | Stand rotor stress | about 18 MPa combined on the bottom blades (hand estimate) | blades 8–16 MPa; blade-root/hub corner up to 31 MPa at hover and 38 MPa at 10 kW on the bottom rotor (FEA) | the hand estimate left out the hub junction {{log#13}} |
| Dec 7 | Stand proof spin | 1.2 × the 1.3× control speed, about 22,750 rpm | 1.2 × the highest speed actually run | 22,750 rpm exceeds PETG HF strength on both rotors {{log#13}} |
| Dec 7 | Flight blades | moulded carbon/epoxy | printed PPA-CF with root insert and spar | requirement changed to the best printable material {{log#7}} |
| Dec 6 | Stand rotor spacing | about 0.28–0.30 D | 0.32 D | rotor hubs must clear the motors {{log#13}} |
| Dec 6 | Stand rotor hubs | one per design | one common hub | rotor plane must sit at the same height {{log#13}} |
| Dec 2 | Stand load cells | commercial stand, about $1,075 | standard parts, about $140 | cost {{log#13}} |
| Dec 2 | Stand scale | 11.5 in duct | 6 in duct | duct capped at 6 in {{log#13}} |
| Dec 2 | Lane energy, unloaded | about 1.5 kWh | about 0.2 kWh | loaded power had been applied to the empty aircraft {{log#12}} |
| Dec 2 | Lane energy, loaded | about 6 kWh | about 8 kWh | short legs average more power {{log#12}} |
| Dec 2 | Lane total with reserve | about 9 kWh, 43 kg battery | about 10 kWh, 46 kg | sum of the above {{log#12}} |
| Dec 2 | Lane, no wing | not run | about 12 kWh | speed-profile check {{vf#course-geometry-check}} |
| Nov 27 | Unloaded leg | 10 nm | 2 nm | DARPA's 2028 preview {{log#9}} |
| Nov 27 | Model vs sizing power | 28.8 vs 42.1 kW | 28.9 vs 38.0 kW shaft | like-for-like basis {{log#3}} |
| Nov 27 | Toroidal worst-case penalty | up to 13% | up to about 15% | 13% was the best case {{audit#corrections}} |
| Nov 27 | Thrust spread, 108 cases | 4.4% | 4.2% | re-run {{trade#bottom-line}} |
| Nov 27 | Lane legs and time | 24 turns, 7.4 min | 48 legs, 13.7 min | a lap is out and back {{vf#corrections-log}} |
| Nov 27 | Bench thermal run | 7 min | 15 min | same leg count {{log#10}} |
| Nov 27 | Open rotor matching the duct | about 29 in | about 23 in | 1.4× applies only to an ideal duct {{audit#corrections}} |
| Nov 27 | DARPA waiver above 55 lb | unverified | verified, rule 3.5 | rules read {{vf#corrections-log}} |
| Nov 24 | Motor | U13 II, custom KV95, 24S | C8030-160KV, 12S | custom windings ruled out {{log#10}} |
| Nov 24 | Motor mass | 7.9 kg; aircraft 72.4 lb | 8.92 kg; 74.6 lb | motor change {{log#10}} |
| Nov 24 | Rotor spacing from packaging | about 0.25 D | about 0.28 D | motor change {{log#10}} |
| Nov 24 | Speed controllers | 24S, about 70 A | 12S, about 150 A | voltage change {{log#9}} |
