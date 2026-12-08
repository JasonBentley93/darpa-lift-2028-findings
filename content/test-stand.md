# Sub-scale Test Stand

Dec 2–7, 2026. A 6 in static stand for **ratio comparisons** of rotor and duct geometries: A against B on the same stand. It does not give absolute full-size FM; the single 20.5 in ducted rotor bench still anchors that. {{log#13}}

## Scale and operating points {{!fm}}

- Duct no more than 6 in (team limit). Scale s = 6 / 20.5 = 0.2927; R = 75.6 mm; tip gap 0.75% R = 0.57 mm. {{log#13}}
- Mach scaling: same tip speed and disk loading as full size, so thrust and power ∝ s², rpm ∝ 1/s, torque ∝ s³, and blade stresses are the same as full size. {{log#13}}
- A static stand is the hover condition. The points below are thrust set points on the stand, not flight requirements. {{log#13}}

| Point (practical pick, torque balanced, hub 0.26 R) | Model | FM 0.80 sizing | Shaft power per rotor (model) | Re at 0.75 R, top / bottom |
|---|---|---|---|---|
| Loaded hover (70 lbf-equivalent, 26.7 N per nacelle) | 0.201 N·m @ 15,230 rpm | 0.242–0.265 N·m @ 15,230–16,680 rpm | 321 W | 83k / 55k |
| 10 kW-equivalent (858 W per nacelle) | 0.245 N·m @ 16,780 rpm | — | 429 W | 92k / 61k |
| 1.21× turn {{!course}} | 0.244 N·m @ 16,720 rpm | 0.292–0.320 N·m @ up to 18,310 rpm | 427 W | — |
| 1.3× control | 0.262 N·m @ 17,320 rpm | 0.314–0.344 N·m @ up to 18,960 rpm | 475 W | 95k / 63k |
| Unloaded hover (13.75 lbf-equivalent) | 0.040 N·m @ 6,800 rpm | 0.048–0.052 N·m @ up to 7,450 rpm | 28 W | 37k / 24k |

Source: {{log#13}} {{stand}}

- **Hub 0.26 R (39.3 mm) on the stand only.** A 0.20 R hub takes a motor of at most about 26 mm, and motors of that size reach only 0.18–0.20 N·m. Model cost of 0.26 R: +1.1% hover power, the same for every geometry, so ratios are unaffected. {{log#13}}

## Motor and controller

- **Hobbywing XRotor 2807 1300KV on both rotors, 6S.** Φ34 × 20.5 mm, 59 g; maximum 56.7 A / 1,361 W (full-load runs about 9–14 s); 190 W continuous. Estimated torque 0.0068 N·m/A, about 0.38 N·m maximum. About $25 each. {{log#13}}
- Headroom 1.45–1.59× at FM 0.80 and 1.90× at model FM (the flight motor has 1.06–1.16× / 1.39×). The flight motor's limit can be emulated with a current cap of about 41 A (0.276 N·m). {{log#13}} {{!fm}}
- Speed: 28,900 rpm no-load at 22.2 V; Hobbywing's own data reach 20,610 rpm at full throttle, which covers the 18,960 rpm control point. In hover the motors run about 15,200–16,700 rpm. {{log#13}}
- **Weak point: heat.** Hover shaft power (about 420 W at FM 0.80) is about 2.2× the continuous rating: run 10–20 s points with cool-downs and log motor temperature. {{log#13}}
- Controller: VESC-type FOC (for example Flipsky 75100; its 150,000 ERPM limit is 21,400 rpm with 7 pole pairs). About 1.2 kW per stand from a 24 V, 60 A supply or a 6S pack. {{log#13}}
- Analog of the C8030-160KV flight motor: same maker, outrunner, stock winding, 12N14P class, and motor-to-hub diameter ratio 0.865 (full size 0.862). {{log#13}}

## Load-cell assembly (COTS, about $130–150)

- Thrust: SparkFun TAL220 10 kg straight-bar cell, repeatability 0.049 N (0.18% of hover-equivalent thrust). {{log#13}}
- Torque: 2 × Phidgets CZL611CD 780 g cells at ±50 mm; net-torque repeatability about 0.27 mN·m. {{log#13}}
- Electronics: 3 × HX711 boards and an Arduino-class board; motor current, voltage and rpm from the VESC logs. {{log#13}}
- Calibration with hung weights and a 2 × 3 cross-talk matrix; tare every session. Thrust-axis mode about 120–145 Hz: tap-test and do not dwell near it. {{log#13}}
- Torque trim: the cells read Q_top − Q_bottom, so trim the rpm ratio to zero net torque. Per-rotor torque comes from shaft power and a single-motor torque-per-amp calibration. {{log#13}}
- One load path measures total thrust only; the duct's share needs a second build with the duct on its own load path. {{log#13}}

## Test matrix: 5 rotor designs, 25 pairs

| Design | Blades | θ75 | Chord (rectangular-equivalent) | Tapered root → tip | Tests |
|---|---|---|---|---|---|
| A | 4 | 25.5° | 12.7 mm | 17.6 → 10.5 mm | Practical-pick top rotor (baseline) |
| B | 8 | 22.5° | 8.5 mm | 11.7 → 7.0 mm | Practical-pick bottom rotor (baseline) |
| C | 6 | 24.0° | 10.6 mm | 14.7 → 8.8 mm | Trade-study "equal split" reference |
| D | 4 | 28.5° | 12.7 mm | 17.6 → 10.5 mm | High pitch / lower tip speed; bottom-rotor stall |
| E | 3 closed loops | 24.0° | 10.6 mm, constant | — | Toroidal rotor in a duct |

Source: {{log#13}} {{testplan}}

Model results at the loaded-hover and 10 kW equivalents:
- All 25 pairs trim inside the motor: top 13,900–16,100 rpm, torque 0.200–0.220 N·m (≤ 0.289 N·m at FM 0.80). {{log#13}} {{!fm}}
- **Trimmed bottom/top rpm ratio 0.81–1.09.** This 30% spread is directly measurable and is the main model check the stand can deliver. {{log#13}}
- Thrust at equal power for conventional pairs within ±1.1% of A/B; do not rank conventional pairs on thrust alone. {{log#13}} {{!res}}
- Toroidal E: −0.6% to −2.6% nominal, down to −15.6% for E/E: large enough to measure. {{log#13}}
- Per pair: trim at the unloaded-hover, loaded-hover and 10 kW equivalents (10–20 s each); repeat A/B after every 5 pairs and normalize to the bracketing A/B runs. {{log#13}}

## Rotors (CAD, v4 uniform hub)

- All 10 rotors (A–E, CCW top and CW bottom) are built by a FreeCAD macro; every part is one valid solid. {{log#13}} {{rotormacro}}
- **v4 (Dec 6): one hub for every design** (z −12.30 to +5.30 mm about the rotor plane, Φ39.3 mm, Φ35.3 × 9.0 mm motor pocket), so the rotor plane sits at the same place in the nacelle for every pair. Masses 20.3–22.4 g in solid PETG. {{log#13}}
- Tip radius 75.63 mm; blades trimmed by the tip cylinder so the tip follows the duct wall. Blunt trailing edge 3.5% of chord; designed for a 0.2 mm nozzle. {{log#13}}
- Printed on a Bambu Lab P1S in **PETG HF**, solid, with a PLA-based support interface. At full tip speed the blades see full-size stresses (about 18 MPa combined on the bottom blades at the 10 kW equivalent): shield the stand and proof-test every rotor at 1.2× its highest test rpm. {{log#13}}

## Nacelle and duct variants

- Two motors back to back in a split, modular duct: core halves with the motor plates and three elliptical struts, bolt-on lips and diffusers. Rotor planes at z = +27.80 and −20.80 mm: spacing 48.6 mm = 0.32 D (full size 0.28 D). Zero interference in the FreeCAD check. {{log#13}} {{nacellemacro}}
- 10 print parts, all inside the P1S's 256 mm, PETG, no supports. Printed bores will not hold ±0.05 mm: measure each core at both rotor planes and record the actual tip gap (about 1% power per 0.1 mm). {{log#13}}

| Duct | What changes | Hover power vs D0 (model) | Thrust at 858 W vs D0 (model) | Duct share (A/B; D0 0.481) |
|---|---|---|---|---|
| L1 | lip 0.03 D | +5.6% to +6.6% | −3.6% to −4.0% | 0.451 |
| L3 | lip 0.13 D | −3.3% to −3.5% | +2.3% to +2.7% | 0.500 |
| X0 | no diffusion (σ 1.00) | −0.4% to +1.2% | −0.8% to +0.3% | 0.460 |
| X2 | σ 1.25 | +0.1% to +1.5% | −1.0% to −0.1% | 0.506 |
| G2 | tip gap 2% R | +6.5% to +7.0% | −4.1% to −4.4% | 0.481 |

Source: {{log#13}} {{ductvar}}

- Lip and tip-gap effects (3–7%) are well above the stand's resolution; the diffuser effects are near the resolution of both the model and the stand, and are tested because the model's diffuser treatment is its crudest part. {{log#13}} {{!res}}
- **6 ducts × 25 rotor pairs = 150 configurations**, about 180 runs with the A/B repeats. {{log#13}}

## CFD of the nacelle (Dec 6–7)

Steady MRF (frozen rotor), k-ω SST, OpenFOAM 12 through FreeCAD's CfdOF add-on; rotors A over B at the model's loaded-hover-equivalent trim (15,230 / 15,016.8 rpm); 1.8–2.1 M cells; D0, G2 and L1 done. A model-to-model check, not a substitute for the bench. {{log#13}}

| Duct | Source | Total thrust | Top rotor | Bottom rotor | Duct | Duct share | Torque top / bottom | Shaft power | Power at D0 thrust vs D0 |
|---|---|---|---|---|---|---|---|---|---|
| D0 | CFD | 25.63 N | 7.66 N | 5.43 N | 12.56 N | 0.490 | 0.222 / 0.182 N·m | 640 W | — |
| D0 | BEMT | 26.66 N | 6.88 N | 6.95 N | 12.83 N | 0.481 | 0.201 / 0.201 N·m | 638 W | — |
| G2 (gap 2% R) | CFD | 25.09 N | 7.64 N | 6.00 N | 11.46 N | 0.457 | 0.218 / 0.191 N·m | 647 W | +4.4% |
| G2 | BEMT | 26.20 N | 6.64 N | 6.95 N | 12.61 N | 0.481 | 0.206 / 0.213 N·m | 664 W | +6.8% |
| L1 (lip 0.03 D) | CFD | 24.17 N | 8.14 N | 6.40 N | 9.63 N | 0.399 | 0.229 / 0.199 N·m | 678 W | **+15.8%** |
| L1 | BEMT | 26.14 N | 7.07 N | 7.29 N | 11.79 N | 0.451 | 0.205 / 0.208 N·m | 654 W | +5.6% |

Source: {{log#13}}

- For D0 and G2, total thrust agrees to about 4% (CFD lower) and shaft power to 0.3–2.5%; the D0 duct share agrees (0.490 against 0.481). No change to the FM 0.80 sizing rule. {{log#13}} {{!fm}}
- **The rotor split does not agree:** CFD gives the top rotor 11% more thrust and the bottom rotor 22% less than BEMT, and the top rotor 22% more torque at the model's trim. Torque balance on the stand will need a higher bottom/top rpm ratio than the model's 0.986, roughly 1.05–1.10. {{log#13}}
- **G2:** both methods rank it worse than D0 (CFD +4.4%, BEMT +6.8% power at equal thrust). In CFD the loss comes from the duct (share 0.490 → 0.457) while the bottom rotor gains; in the BEMT model the duct share does not change with the gap. The 0.57 mm D0 gap is only about two cells across, so treat the G2 penalty as about 4–7%. {{log#13}}
- **L1, the small lip, is far worse in CFD:** thrust −5.7% against D0 at fixed rpm and **+15.8% power at equal thrust** (BEMT +5.6%). Duct thrust falls 23% (BEMT 8%; share 0.490 → 0.399) while both rotors gain. Likely flow separation at the sharp lip, which the model's one-point lip correction does not capture. {{log#13}}
- **Design consequence:** keep the full-size lip at 0.07 D or larger and treat the model's lip sensitivity as a lower bound. With CFD, lip ≫ tip gap. L3 (0.13 D) is the next case worth running. On the stand, L1 against D0 should be one of the clearest results. {{log#13}}

> [conflict] **Rotor thrust split.** The BEMT model splits the rotor thrust about evenly (6.88 / 6.95 N) {{log#13}}; CFD gives 7.66 / 5.43 N at the same rpm {{log#13}}. The stand's measured trim ratio is the deciding test.

### CFD images (Dec 7)

Sections through the nacelle axis at iteration 1,000, D0 | G2 | L1 left to right. Flow enters at the top and leaves downward through the duct. Rendered in ParaView 5.11 by the scripts `compare.py` and `save2.py`.{{pvcompare}}{{pvsave}}

![Inlet lip close-up, axial velocity, D0 G2 L1](assets/img/cfd/lip_axial_velocity_D0_G2_L1.png)

Inlet lip close-up coloured by axial velocity (blue: down through the duct; red: flow going back up). L1's sharp 0.03 D lip has a strip of reversed flow down the inside wall from the lip to the top rotor's tips; D0 and G2 stay attached. This is the separation behind L1's 23% loss of duct thrust. {{log#13}}

![Whole duct, axial velocity, D0 G2 L1](assets/img/cfd/duct_axial_velocity_D0_G2_L1.png)

Whole duct, axial velocity. All three have a slow, recirculating wake behind the centre body. {{log#13}}

![Whole duct, velocity magnitude, D0 G2 L1](assets/img/cfd/duct_velocity_magnitude_D0_G2_L1.png)

Whole duct, speed. The rotor zones look uniformly fast because the solver's velocity there is absolute and includes swirl; the exit jet is about 40 m/s. {{log#13}}

### Running and viewing the CFD (practicalities)

- Pipeline: FreeCAD 1.1.4 with the CfdOF add-on writes the OpenFOAM case; OpenFOAM 12 (blueCFD-Core 2024-1, MS-MPI) meshes and solves on 12 cores, about 2–2.5 h per case. The scripts `cfd_geometry.py`, `cfd_case.py` and `cfd_solve.py` set up the geometry, the case, and the rotor zones, wall conditions and force output.{{cfdgeom}}{{cfdcase}}{{cfdsolve}} {{log#13}}
- Fields were written every 500 iterations, so the last saved fields are iteration 1,000 (forces come from every iteration). Next time set the write interval to the end time. {{log#13}}
- A laptop restart killed the first L1 run at iteration 60; nothing restarts a run automatically. {{log#13}}
- ParaView: open the case's `pv.foam`, set Case Type to **Decomposed Case** and click Apply before ticking arrays; the reader selects no arrays by default, so the list looks empty at first. With all three cases loaded ParaView needs about 13 GB of memory. `p` is pressure ÷ density (multiply by 1.225 for Pa). {{log#13}}

## What a 6 in stand costs in fidelity

- **Reynolds number** 83k / 55k against 285k / 187k at full size; model ranking Spearman 0.888 against full size. Section and thickness comparisons suffer most; add boundary-layer trips. {{log#13}}
- **Tip gap** 0.57 mm: about 1% power per 0.1 mm, more than the 1.4% spread between the 27 conventional rotor pairs. {{log#13}}
- **Unloaded leg** Re 37k / 24k: qualitative only. **Turns and transitions:** not tested by a static stand. {{log#13}} {{!course}}

## Superseded: revision 1 (0.561 scale)

{{superseded 2026-12-02}} An 11.5 in duct (s = 0.561) with T-Motor AT4130 Long Shaft KV300 motors at 12S, chosen to keep the bottom rotor's Reynolds number near 10⁵. Replaced when the duct was limited to 6 in. {{log#13}} {{subscale}} {{motorcmp}}
