# Test Plan

The **test plan** is the schedule of runs for the first campaign on the [sub-scale test stand](#/test-stand), the 6 in model of one propulsion pod. It was adopted on December 14, 2026.{{log#16}} The plan has 13 configurations in 23 runs. The stand was originally designed for a much larger matrix: 5 rotor designs in 25 top-and-bottom pairs, each in 6 duct shapes, 150 configurations and about 180 runs.{{log#16}}{{>test-stand#test-matrix}} The plan concentrates on the few effects that are large enough for the stand to measure and that would change a decision about the full-size pod.

## Why a reduced plan

The rotor model expects most of the 150 configurations to differ very little. Every conventional rotor pair comes within about 1.1% of the reference pair in thrust at equal power, and within −1.3% to +1.8% in hover power. That is below what the model can rank, and probably below what the stand can measure.{{log#16}}{{!res}} Running all of them would mean about 540 trim points of 10–20 s, each followed by a cool-down, and most of the comparisons would be lost in the noise.

Five effects are much larger, and each feeds a full-size decision:{{log#16}}
- **Torque split:** how the two rotors share the torque, measured as the speed ratio that balances it.
- **Printed surface:** what the printed layer steps cost.
- **Trailing edge:** how thick the blade's trailing edge is.
- **Inlet lip:** the size of the lip at the top of the duct.
- **Tip gap:** the gap between the blade tips and the duct wall.

The campaign is built around these.

## Rotors and finish

Two families of rotors are used.{{log#16}}
- **v7 pair A and B:** printed in carbon-fibre-filled nylon (PAHT-CF) with the thin trailing edge. Used for the finish, speed-ratio and duct runs.{{>test-stand#rotors-v7-dec-13}}
- **Ten v6 rotors, A to E in both directions:** printed in PETG HF. All have the older trailing edge, 3.5% of the chord. Used for the comparisons between rotor designs.

Keeping each comparison inside one family matters because the CFD showed that the trailing edge alone changes power by 1.6–3.5%, more than the differences between designs.{{log#13}}{{>test-stand#3d-cfd-of-the-v7-and-v6-rotors-dec-14}}

Every rotor is sanded the same way before it runs: 400 then 800 grit along the chord, until the printed steps are just gone. The one exception is the v7 pair, which first runs as printed to measure what the steps cost.{{log#16}} The model puts the cost of unsanded steps at about 4% of power, with a shift of about 0.02 in the balanced speed ratio. Either is as large as the differences being measured.{{v7study#rotor-level}}{{!res}}

## Before the first run

**Motor check.** Before the duct cores are printed, a real Hobbywing XRotor 2807 motor is measured: its height, base, lead exit and screw depth. The cores were drawn around the catalogue dimensions.{{log#16}}

**Stand calibration.**{{log#16}}
- **Strength:** the finished stand pulled to about 75 N, above its 51 N maximum, before any rotor spins on it.{{standdoc#safety-review}}
- **Load cells:** all four calibrated together with hanging weights and a lever.{{standdoc#loads-and-resolution}}
- **Motors:** each motor's torque per amp calibrated on a separate bench.
- **Frame:** tap-tested so that test points stay away from its natural frequencies.
- **Rotors:** each one balanced to about 0.1 g·mm.{{log#13}}
- **Ducts:** each core's bore measured, so the real tip gap is known for every run, and the rotor tips sanded to fit.

**Proof spins.** Every rotor is proof-spun behind a shield at 1.2 times the highest speed it will run. The model puts those speeds at 14,528–17,546 rpm, so the proof speeds are 17,430–21,060 rpm.{{log#16}} If the hover efficiency is as low as the sizing assumption, real speeds may be up to about 9.5% higher. Each proof speed is therefore reset after the first measured runs.{{log#16}}{{!fm}}

**Protection.** Both open ends of the stand are closed with steel mesh, each motor has a temperature sensor that cuts power at about 60 °C, and both controllers have a speed limit no higher than the rotor's proof speed. The stand is run from behind a solid wall or from another room.{{standdoc#safety-review}}

## Every run

Each run is trimmed at three points: the unloaded-hover equivalent (5.2 N), the loaded-hover equivalent (26.7 N) and the 10 kW equivalent (858 W of shaft power). At each point the two rotors' speeds are adjusted until the net torque on the stand is zero.{{log#16}}{{>test-stand#scale-and-operating-points}} Points last 10–20 s, with cool-downs between them, because the small motors are run well above their continuous rating.{{>test-stand#motor-and-controller}} Runs marked "sweep" also step the speed ratio by ±10% at loaded hover, so that the balance point can be read precisely.{{log#16}}

The set points are for sea-level air. At altitude the stand keeps the same rotor speeds and measures about 14% less thrust at 5,000 ft. The run sheet can be regenerated for any air density.{{log#16}}{{testplan}}

## Run sheet

Run 4.5 is on hold. It keeps the bottom rotor at 13,147 rpm, close to the 213–219 Hz at which the motor supports are expected to vibrate, so it is to be moved or dropped once a tap test shows the real frequency.{{standdoc#safety-review}}

| Run | Pair | Rotors | Duct | Sweep | Loaded-hover rpm, top / bottom | Model expects | CFD expects |
|---|---|---|---|---|---|---|---|
| 1.1 | A/B | v6 | D0 | ±10% | 15,230 / 15,021 | ratio 0.981 | ratio about 1.063 |
| 1.2 | A/B | v6 | D0 | | 15,230 / 15,021 | repeat, after cool-down | |
| 1.3 | A/B | v6 | D0 | | 15,230 / 15,021 | repeat, rotors refitted | |
| 2.1 | A/B | v7 unsanded | D0 | ±10% | 15,230 / 15,021 | power +4.0% vs sanded; ratio 0.964 | |
| 2.2 | A/B | v7 unsanded | D0 | | 15,230 / 15,021 | repeat | |
| 2.3 | A/B | v7 sanded | D0 | ±10% | 15,230 / 15,021 | ratio 0.983; power −1.6% vs v6 | ratio about 1.045; power −3.5% vs v6 |
| 2.4 | A/B | v7 sanded | D0 | | 15,230 / 15,021 | repeat | |
| 2.5 | A/B | v6 | D0 | | 15,230 / 15,021 | bracket | |
| 3.1 | A/B | v7 | lip L1 | | 15,413 / 15,131 | power +5.6% | power +15.8% |
| 3.2 | A/B | v7 | lip L3 | | 15,118 / 14,954 | power −3.4% | not run |
| 3.3 | A/B | v7 | D0 | | 15,230 / 15,021 | bracket | |
| 3.4 | A/B | v7 | diffuser X0 | | 15,018 / 14,660 | power −0.4% | not run |
| 3.5 | A/B | v7 | diffuser X2 | | 15,581 / 15,567 | power +1.3% | not run |
| 3.6 | A/B | v7 | D0 | | 15,230 / 15,021 | bracket | |
| 3.7 | A/B | v7 | G2 core | ±10% | 15,432 / 15,076 | power +6.8% | power +4.4% |
| 3.8 | A/B | v7 | D0 | | 15,230 / 15,021 | bracket | |
| 4.1 | B/A | v6 | D0 | ±10% | 15,930 / 14,377 | power +0.2%; ratio 0.903 | |
| 4.2 | C/C | v6 | D0 | ±10% | 15,321 / 14,411 | power +0.0%; ratio 0.941 | |
| 4.3 | D/B | v6 | D0 | ±10% | 13,895 / 15,111 | power −0.4%; ratio 1.088 | |
| 4.4 | A/B | v6 | D0 | | 15,230 / 15,021 | bracket | |
| 4.5 | A/D | v6 | D0 | ±10% | 15,500 / 13,147 | power −1.1%; ratio 0.848; 22% of span stalled | |
| 4.6 | E/E | v6 | D0 | ±10% | 15,928 / 14,971 | power +4.1%; ratio 0.940 | |
| 4.7 | A/B | v6 | D0 | | 15,230 / 15,021 | bracket | |

Source: {{log#16}}{{testplan}}{{!res}}

D0 is the baseline duct: the baseline core, the 0.07 D lip and the 1.10 diffuser. "Ratio" is the speed ratio, bottom over top, at which the rotors' torques balance. Power changes are at equal thrust: against the v6 pair in phases 2 and 4, against the baseline duct in phase 3.{{log#16}}{{>test-stand#nacelle-and-duct-variants}}

The "bracket" runs repeat the reference pair between other runs. Each measurement is compared with the brackets on either side of it, which removes slow drift in the stand.{{log#16}}

## Reading the results

**Resolution.** The spread of runs 1.1–1.3 and of the brackets is the stand's real resolution. Smaller differences are treated as unresolved, however the model ranks them.{{log#16}}{{!res}}

**Printed surface.** Runs 2.1 and 2.3 use the same two rotors, before and after sanding. Printing two pairs, sanding one and comparing them would mix the finish with the differences between two prints, and this comparison avoids that.{{log#16}}

**Speed ratio.** For the sanded v7 pair the model expects about 0.98 and the CFD about 1.045. That 6% gap is large enough to settle which one is right. It matters because it decides whether one motor type suits both rotors, and so feeds the full-size motor decision.{{log#16}}{{>motor#bench-decision-gate}}

**Trailing edge.** Comparing the sanded v7 pair with the v6 pair also compares two materials. Spinning makes the PETG blades grow about 0.09 mm more at the tip than the nylon ones, which narrows their tip gap and is worth about 0.9% of power. Expect the v7 pair to need about 0.7% (model) to 2.6% (CFD) less power than v6, rather than the 1.6–3.5% the trailing edge alone would give.{{log#16}}{{v7study#suggested}}

**Ducts.** The small lip is the clearest test, because the CFD put its cost at about three times the model's.{{>test-stand#cfd-of-the-nacelle-dec-6-7}} The large lip decides whether a larger lip is worth its extra weight on the full-size duct. The wide-gap core sets how tightly the full-size tip gap must be held. The two diffusers are near the limit of resolution.{{log#16}}

**Rotor designs.** The speed ratio is read first: the model spreads it from 0.85 to 1.09 across the six pairs, which the stand can measure easily. Power is compared only where a difference beats the repeat spread. Pair A/D tests the predicted stall on the bottom rotor; pair E/E tests the toroidal rotor.{{log#16}}

## What the stand cannot answer

The stand compares designs. It does not replace a test of one full-size ducted rotor, which is still needed for four things:{{log#16}}{{log#9}}
- the real hover efficiency, which replaces the assumed figure of merit of 0.80;{{!fm}}
- the full-size motor torque in hover;
- how hot the motors get over a mission;
- the flight conditions a static stand cannot produce: tilting, transition and edgewise flow.

The unloaded-hover point is run every time, but at the stand's small size its blades work at a Reynolds number of only 24,000–37,000, so its results are qualitative.{{log#16}}{{>test-stand#what-a-6-in-stand-costs-in-fidelity}} The 1.21-times turn point of the original plan is dropped: it came from the back-and-forth lane course, and a circuit flown at 15° of bank needs only 1.035 times the weight.{{log#16}}{{!course}}

## Printing the stand

The 22 rotor and duct parts for the campaign are collected in one print package:{{log#16}}
- **2 v7 rotors**, printed twice each so that there is a spare;
- **10 v6 rotors**;
- **10 duct parts:** two pairs of core halves, three inlet lips and three exit diffusers.

They are sorted into folders by printer setup, each with its settings and after-print checks.{{log#16}}

| Group | Material and printer | Parts |
|---|---|---|
| v7 rotors | PAHT-CF, 0.4 mm hardened nozzle, heated chamber | A top, B bottom (2 each) |
| v6 rotors | PETG HF, 0.2 mm nozzle | A–E, top and bottom of each |
| Duct | PETG, 0.4 mm nozzle, no supports | baseline and wide-gap cores, lips D0, L1, L3, diffusers D0, X0, X2 |
| Stand brackets | PETG, 0.4 mm nozzle, solid, no supports | 2 ear brackets, 2 corner blocks, right and left post clamps |

Source: {{log#16}}

They are printed in the order of the test phases:{{log#16}}
1. the stand brackets and the baseline duct;
2. the v6 reference pair;
3. the v7 pair;
4. the other lips, diffusers and the wide-gap core;
5. the remaining v6 rotors.

The six stand brackets and the four duct cores were designed or changed after the package was made, so they replace or join its files.{{log#16}}{{>test-stand#low-cost-stand-dec-25}} Their print files are in the repository, for [the brackets](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/cad/stand) and as the [nacelle macro](#/source/nacellemacro) for the cores. The full shopping list is in the [stand document](#/source/standdoc).{{standdoc#bill-of-materials}}

## See also

- [Sub-scale test stand](#/test-stand)
- [Rotor trade study](#/rotor-trade)
- [Motor selection](#/motor)
- [Open items](#/open-items)
