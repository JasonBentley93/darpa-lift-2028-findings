# Low-Cost 6 in Stand: Design and Bill of Materials (Dec 25, 2026)

The 6 in test stand was going to need custom metal parts: an adapter ring and yoke to hold the nacelle, and a machined or turned ring at the rotor planes. The team cannot afford those. This revision holds the same nacelle with printed brackets, stock aluminium extrusion and off-the-shelf load cells. Nothing is machined.

Units are mm, N, N·m, MPa and US dollars. Strength, stiffness and vibration figures are estimates from models. Nothing here has been built or load-tested. Have someone qualified check the design before the first powered run.

## What changed

| | Before (Dec 2) | Now (Dec 25) |
|---|---|---|
| Nacelle mount | adapter ring and yoke bolted to the joint flange, design open | two flat ears printed on each core half |
| Thrust | one 10 kg bar cell | two 5 kg bar cells, one each side; thrust is their sum |
| Net torque | two 780 g micro cells on 50 mm arms | two 2 kg bar cells, 108 mm each side of the axis; torque is from their difference |
| Tip-gap ring | machined or turned ring | none: measure each printed bore, then sand the rotor tips to fit it |
| Frame | extrusion, layout open | nine uncut 300 mm lengths of 2020, 20 corner brackets, plywood board |
| Burst shield | required, not designed | 6 mm polycarbonate on both sides and the top; ends open |

The old load path also had two faults. All of the thrust would have passed sideways through the small torque cells: 51 N ÷ 2 = 25.5 N each, against a rating of 780 g = 7.65 N. And at 50 mm from the axis those cells would have sat inside the duct, whose wall is at a radius of 76.2–80.2 mm.

## Load path

Each side carries half of the load through one chain:

1. **Ear.** 72 mm wide, 6 mm thick per core half, 12 mm as assembled, out to 118 mm from the axis. The ears sit at 90° and 270°, clear of the motor leads at 0° and 120°. Four 4 mm ribs per ear tie it to the duct wall. Two M4 bolts per ear, 108 mm from the axis and 28 mm either side of its centre line.
2. **Ear bracket**, printed.
3. **2 kg bar cell**, lying parallel to the duct axis beside the diffuser. It senses vertical force. Thrust runs along its length, which a bar cell resists well and barely senses.
4. **Corner block**, printed.
5. **5 kg bar cell**, standing upright. It senses thrust. Weight and torque run along its length.
6. **Post clamp**, printed, bolted to two faces of a rear post.

The duct axis is level, 200 mm above the board. An M4 stop bolt beside each cell is meant to limit its travel. Set each to a gap of about 0.5 mm.

## Loads and resolution

| Quantity | Value | How |
|---|---|---|
| Nacelle weight, baseline duct D0 | 12.1 N | cores 302 + 284 g, lip 224 g, diffuser 185 g, motors 118 g, rotors 41 g, hardware about 80 g = 1.23 kg |
| Nacelle weight, large lip L3 | 16.6 N | lip 681 g instead of 224 g = 1.69 kg |
| Thrust per 5 kg cell | 25.5 N of 49 N | 51 N (motor limit at the model's efficiency) ÷ 2 |
| Torque force per side | 1.77 N | 0.383 N·m ÷ (2 × 0.108 m), one rotor alone |
| Peak on a 2 kg cell | 10.4 N of 19.6 N | (1.69 + 0.07 kg) × 9.81 ÷ 2 + 1.77 N |
| Thrust repeatability | 0.035 N | √2 × 0.05% × 49 N: 0.13% at loaded hover (26.7 N), 0.67% at unloaded hover (5.2 N) |
| Net-torque repeatability | 1.5 mN·m | √2 × 0.05% × 19.6 N × 0.108 m, against a target of 2.5 mN·m (1% of one rotor's torque) |

At 1.5 mN·m the balanced speed ratio k reads to about 0.3%, against the 6% gap between the rotor model and the CFD that the stand is meant to settle. Repeatability of 0.05% of full scale is typical of these cells. Check it on the ones bought.

Calibration now has four cells: hang known weights for thrust and from a lever for torque, and fit a 2 × 4 matrix. Tare every session.

## Stress tests

Finite-element estimates in PETG, printed solid, with 51 N of thrust, the nacelle's weight and 0.38 N·m, held for 20 hours at 40 °C. Creep and heat are included: 38% of strength and 55% of stiffness are left. The limits were set beforehand: a safety factor of at least 3 and at most 0.2 mm of movement.

| Part | Safety factor, typical print | Same, weak print | Movement | Result |
|---|---|---|---|---|
| Ear bracket | 5.9 | about 2.6 | 0.15 mm | estimated pass |
| Corner block | 4.6 | about 2.0 | 0.17 mm | estimated pass |
| Post clamp | 4.0 | about 1.8 | 0.09 mm | estimated pass |
| Duct ear, both halves bolted together | 5.1 | about 2.3 | 0.18 mm | estimated pass, 0.02 mm inside the limit |
| Duct ear, one half alone | 4.3 | about 1.9 | 0.39 mm | fails on movement |

"Weak print" takes the low end for printed PETG after creep, 17% of strength left instead of 38%. Every part then falls below the target of 3, though none falls below 1.8. So print quality matters: print these parts solid and dry, and load-test the assembled stand with hung weights before it carries a spinning rotor. The last row means the ears depend on the six joint screws being tight.

A first version failed on stiffness. The ear ribs, the thicker corner block and post clamp and the second row of clamp bolts came from that.

## Fit check

The FreeCAD parts from `DLC_6in_Nacelle.FCMacro` were placed against the brackets, cells, posts and ear bolts. All four core halves, three lips and three diffusers had zero overlap, and every ear bolt passed through its hole. The closest gap from a diffuser to a bracket is 6.0 mm, and from the large lip L3 to a front post about 24 mm. All ten duct parts build as single valid solids and fit a 256 mm bed; with ears a core half is 188 × 236 mm.

## Vibration

Hand estimates, taking 0.2–0.4 mm of cell deflection at rated load: 59–97 Hz along the thrust axis, 37–62 Hz vertically and 48–80 Hz in roll. Those are below the rotors' once-per-turn rate at unloaded hover (113 Hz) and well below loaded hover (254–278 Hz), so the stand passes through them during run-up. No vibration analysis of the whole stand has been done. Tap-test it once mounted, and pass its resonances quickly.

## Plastic for the cores

The core's motor supports were analysed in Bambu PETG HF, which the maker has discontinued. Its data sheet stiffness was 1,810 MPa. The new Bambu PETG Basic lists 2,780 MPa, and stiffness moves the motors' sideways vibration by its square root:

- PETG HF: 213–219 Hz, below the loaded-hover once-per-turn rate of 254–278 Hz.
- PETG Basic: × √(2,780 ÷ 1,810) = 1.24, so 264–271 Hz, inside that band.

The new sheet's bending figure, 1,950 MPa, would give only 221–227 Hz, so the true value is uncertain. Until a tap test settles it, print the four core halves in leftover PETG HF or another PETG of similar stiffness, about 1,500–1,800 MPa. Lips, diffusers and brackets can be PETG Basic.

PETG Basic is listed as stronger than PETG HF (51 against 34 MPa along the layers, 35 against 23 MPa between them), so it should also suit the v6 rotors. All ten should then be printed in it, so that comparisons between rotor designs do not mix two plastics.

## Bill of materials

Prices were seen on Dec 25, 2026, before shipping and tax. Rows marked "est." are guesses, not quotes.

### To buy

| Item | Need | Packs | Price | Total |
|---|---|---|---|---|
| Load cell, 5 kg bar, 80 mm, with HX711 board | 2 | 2 | $6.99 | $13.98 |
| Load cell, 2 kg bar, 80 mm, with HX711 board | 2 | 2 | $11.98 | $23.96 |
| Arduino-class board | 1 | 1 | $20.00 | $20.00 |
| 2020 extrusion, 300 mm | 9 | 1 × 10 | $31.99 | $31.99 |
| 90° corner brackets with M5 × 8 screws and T-nuts | 20 | 1 × 20 | $25.99 | $25.99 |
| M5 drop-in T-nuts | 26 | 1 × 50 | $5.99 | $5.99 |
| Polycarbonate, 305 × 305 × 6 mm | 3 | 3 | $8.99 | $26.97 |
| Plywood, 18 mm, cut to 400 × 500 mm | 1 | 1 | $13.98 | $13.98 |
| Bench bolts, M6 or 1/4 in | 4 | 1 | est. $6 | $6.00 |
| **Stand** | | | | **$168.86** |
| M4 screw kit with nuts and washers | — | 1 | est. $16 | $16.00 |
| M4 × 40 screws | 2 | 1 | est. $3 | $3.00 |
| M5 screw kit | — | 1 | est. $18 | $18.00 |
| Nylon lock nuts, 12 × M4 and 2 × M5 | 14 | 1 | est. $10 | $10.00 |
| M3 × 12 socket (12) and M3 × 8 countersunk (8) | 20 | 1 | est. $10 | $10.00 |
| M3 heat-set inserts | 36 | 1 × 100 | $10.99 | $10.99 |
| Dowel pins, 3 × 10 mm | 3 | 1 kit | $13.89 | $13.89 |
| Wood screws, about 4 × 16 mm | 4 | 1 | est. $2 | $2.00 |
| **Fasteners** | | | | **$83.88** |
| Hobbywing XRotor 2807 1300KV | 2 | 2 | $27.99 | $55.98 |
| Flipsky 75100 controller | 2 | 2 | $65.00 | $130.00 |
| 6S LiPo, 5,200 mAh, 50C (or a 24 V, 60 A supply) | 1 | 1 | $72.99 | $72.99 |
| Wire and XT90 splitter | 1 set | 1 | est. $15 | $15.00 |
| **Motors and power** | | | | **$273.97** |
| PETG Basic: lips, diffusers, brackets, v6 rotors | 2.2 kg | 3 × 1 kg | $16.99 | $50.97 |
| PETG for the cores (see above) | 1.1 kg | 2 × 1 kg | est. $30 | $60.00 |
| PAHT-CF | 0.1 kg | 1 × 0.5 kg | $49.99 | $49.99 |
| Support for PLA/PETG | 1 | 1 × 0.5 kg | $34.99 | $34.99 |
| Support for PA/PET | 1 | 1 × 0.5 kg | est. $35 | $35.00 |
| **Filament, full campaign, printed solid** | | | | **$230.95** |
| Fuse, about 100 A, and a DC cut-off switch rated 100 A or more | 1 set | 1 | est. $25 | $25.00 |
| Motor temperature sensors, 10 kΩ | 2 | 1 | est. $6 | $6.00 |
| Welded steel mesh, about 12 mm openings, for both ends | 2 | 1 | est. $25 | $25.00 |
| 6S LiPo charger and fire-resistant charging bag | 1 | 1 | est. $60 | $60.00 |
| **Safety parts** | | | | **$116.00** |
| **Everything** | | | | **$873.66** |

The stand and its fasteners come to $252.74. The $130–150 quoted on Dec 2 covered only the load-cell assembly.

**Load cells must be the 80 × 12.7 × 12.7 mm size**, with two M4 holes at one end, two M5 at the other and 15 mm between holes. Some sellers' 5 kg cells are 55 or 75 mm long and do not fit. The brackets have 2 mm slots because hole positions vary by seller. Buy and measure one cell of each size, and one motor, before printing.

### Fasteners by location

| Fastener | Count | Where |
|---|---|---|
| M4 × 30 | 6 | ears to ear brackets (4), stops on the 2 kg cells (2) |
| M4 × 20 | 10 | core joint (6), corner blocks to 2 kg cells (4) |
| M4 × 16 | 4 | corner blocks to 5 kg cells |
| M4 × 40 | 2 | stops on the 5 kg cells |
| M4 nut / lock nut / washer | 10 / 12 / 20 | stops / ears, core joint and stops / ears and core joint |
| M5 × 20 | 4 | ear brackets to 2 kg cells |
| M5 × 25 | 4 | post clamps to 5 kg cells |
| M5 × 16 | 8 | post clamps to posts |
| M5 × 12 | 18 | polycarbonate to frame |
| M5 T-nut | 26 + 36 | clamps and shield / corner brackets |
| M5 × 8 | 36 | corner brackets |
| Wood screw / bench bolt | 4 / 4 | rails to board / board to bench |
| M3 × 12 / M3 × 8 countersunk | 12 / 8 | lip and diffuser / motors |
| M3 insert / dowel 3 × 10 / M5 lock nut | 36 / 3 / 2 | lips and diffusers / core joint / rotors |

### Printed brackets

| Part | Count | Mass each | Print |
|---|---|---|---|
| Ear bracket | 2 | 34 g | on its side, 5 walls, solid |
| Corner block | 2 | 79 g | on its side, 5 walls, solid |
| Post clamp, right and left | 1 + 1 | 79 g | standing on its lower end, 5 walls, solid |

All in PETG without supports. The four core halves must be reprinted with ears; older cores do not fit this stand. With the ears they weigh 302, 284, 280 and 267 g solid (baseline top and bottom, wide-gap top and bottom).

## Safety review

A separate review of the design on Dec 25 raised five points. They are estimates, and a review like this can miss things. None is built into the design yet, apart from the parts added to the bill of materials.

1. **Open ends.** A released blade weighs about 1 g and carries roughly 4–6 J, and half a rotor roughly 10–15 J. The 4 mm duct wall should be assumed to break. The 6 mm polycarbonate probably stops a blade, less certainly half a rotor, and its mounts are unchecked. Pieces can still bounce out of the open ends. Close both with steel mesh, run the stand from behind a solid wall or another room, and unplug the battery before reaching in.
2. **Motor heat.** At hover torque each motor sheds roughly 40–95 W, so it could warm by very roughly 45–105 °C in 20 s. PETG softens near 80 °C, and a softened mount could let a rotor touch the duct. Fit a temperature sensor to each motor and have its controller cut power at about 60 °C.
3. **Battery wiring.** Use a fuse of about 100 A at the battery, wire to match and a DC-rated cut-off where the operator stands. Keep the battery and controllers outside the frame, clear of both ends.
4. **No speed limit.** At full throttle on a full battery the rotors could reach very roughly 23,500–25,600 rpm, above the highest planned proof speed of 21,060 rpm. Set speed and current limits in both controllers before every run, never above that rotor's proof speed.
5. **Run 4.5 sits on a resonance.** It holds the bottom rotor at 13,147 rpm, or 219 Hz, inside the 12,500–13,500 rpm band that should be passed quickly. Move or drop that run until a tap test shows where the real resonance is.

Also: pull the finished stand to about 75 N by hand before any powered run, above its 51 N maximum, and use a new lock nut each time a rotor is refitted.

## Not done

- **Shield.** Only rough estimates of what it stops (above). Nobody should be in front, behind or beside the rotors during a run.
- Vibration analysis of the whole stand; strength of the stop bolts, threads and T-nuts; layer bonding on a real print.
- The stand weighs about 7 kg with 51 N acting 200 mm above the board, so it has to be bolted or clamped to a bench.

No pod baseline value changes, and nothing here depends on the course assumption. Both mission legs are covered as before: loaded hover and unloaded hover are thrust set points on the stand.
