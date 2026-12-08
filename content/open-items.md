# Open Items

## Decisions waiting

- **Best case or practical pick.** Recommendation: practical pick. The motor no longer forces the choice. {{log#9}}
- **Course geometry.** It decides whether wing-borne cruise helps, what sizes the battery, and whether the pod work continues. {{log#9}} {{vf#recommendations}} {{!course}}
- **Control-margin requirement** (1.3× thrust assumed): needs a gust and attitude simulation. {{log#9}}
- **Open-rotor alternative** (32–40 in, about 22 N·m): re-check before committing to duct hardware. {{log#10}} {{vf#closure-scenarios}}

## Work to do

- **Motor bench gate:** single 20.5 in ducted rotor; measure hover torque at 70 lbf; 20 s, 3 min and 15 min runs; log phase current and coil temperature. {{motor#bench-decision-gate}} {{log#9}}
- **ESC:** choose a 12S part and redo ESC and wiring mass. {{log#9}}
- **Hub and blade-root retention** for about 450 lbf per top blade with rectangular blades, about 520 lbf with the recommended tapered blade (more with overspeed), plus FEA of the actual layup. {{log#9}} {{log#12}} With printed PPA-CF blades (Dec 7): about 490 lbf (2,190 N) per top blade at 10 kW, carried through a metal insert bonded and keyed into the blade plus a carbon-rod spar; the insert-to-hub joint, its FEA, and fatigue coupons of the printed material and root joint are open. {{log#7}}
- **Lane-course mission simulation.** A rough speed-profile check is done (Dec 2): about 8 kWh for both legs, about 10 kWh with reserve, about 46 kg of battery against 7.9 kg budgeted {{log#12}}. Still open: a full simulation with tilt and transition dynamics and edgewise duct losses. {{log#9}} {{!course}}
- **Turn thrust on the lane course:** 25 mph turns of 15 m radius need about 1.21× hover thrust; slower turns or more headroom. Feeds the control-margin requirement. {{log#9}} {{!course}} {{!fm}}
- **Tracker:** check whether the 2028 rules keep the 2.5 lb tracker on the unloaded leg (57.5 lb, not 55 lb). {{log#9}}
- **Sub-scale stand build** (6 in, [details](#/test-stand)): measure a real XRotor 2807, print the nacelle parts and the v4 rotors, fit inserts, measure each core's bore and tip gap, design the stand frame and bracket, buy the motors and VESC controllers, calibrate the load cells and a single-motor torque bench, add boundary-layer trips. Optional second build with the duct on its own load path. {{log#9}} {{log#13}}
- **CFD of the nacelle (optional next cases):** L3 (0.13 D lip), X0 and X2; a refined mesh across D0's tip gap; an unsteady check of L1's lip separation. {{log#13}}
- **Bench tests** that would confirm the trade study: [list](#/rotor-trade/bench-tests-that-would-confirm-the-results). {{trade#bench-tests}}

## Not modelled yet

- Forward flight, transition, edgewise flow in turns, crosswind, ground effect, rotor spacing, unsteady blade passage. {{log#9}}
- Checks that need CFD: lower-rotor hub stall and radial flow, duct lip separation and real duct thrust share, rotor spacing, loop-to-duct flow for toroidal rotors, blade-passage thrust pulsation. {{trade#how-much-to-trust}} *Dec 7:* lip separation and duct thrust share are covered at 6 in scale with steady RANS (three ducts, practical pick only); the rest is open. {{log#13}}

## Not re-checked

- Transition power schedule and the climb / landing / unloaded energy columns of the diameter sweep (need the original mission model, which is not in the project).
- Duct structural mass, ESC and wiring mass.
- Blade shape study table (design log §6): its code is in the source backup zip, not rerun here. *Rerun Dec 2: every practical-pick row matches* {{log#12}}.
- T-Motor published data (U13 II, U15 II, AT series, V200A) and the Cameron, Li, Eng and NASA source figures.
- "23 kW ideal hover in T1": ideal power at 275 lb comes to 25.3 kW (24 in) or 29.6 kW (20.5 in), so the T1 conditions are unknown.

Source: {{audit#not-re-checked}}

## Conflicts between documents

| # | Topic | One side | Other side | Where |
|---|---|---|---|---|
| 1 | Gross weight | 275 lb (verified findings) | 280 lb (pod studies) | [Mission](#/mission/design-load-and-gross-weight) |
| 2 | Weight cap | "less than 55 pounds" (rule 3.1) | "55 lbs. or less" (2028 preview) | [Mission](#/mission/rules-baseline) |
| 3 | Course | 1,000 ft corridor (brief) | straight course or 2026 lane (energy estimates); corridor is about 2% above the lane | [Mission](#/mission/course) |
| 4 | Pylon lift | pylons act as wings (brief) | separate 2 m² wing and tail (sizing) | [Vehicle](#/vehicle/layout) |
| 5 | Best-case thrust edge | 0.3% (trade study, log §3) | 0.6% (log §9) | [Baseline](#/pod-baseline/blade-shape) |
| 6 | Best-case blade stress | "lower top-rotor stress" (log §9) | higher in the log §6 tables | [Baseline](#/pod-baseline/blade-shape) |
| 7 | Flap bending | 42 / 73 MPa (log §5) | 39 / 64 MPa (log §6); 36 / 63 MPa (hand) | [Baseline](#/pod-baseline/blade-loads) |
| 8 | Rotor spacing | 0.20 D (baseline) | about 0.28 D (C8030 packaging) | [Baseline](#/pod-baseline/motor-and-esc) |
| 9 | Root chord and pitch | 59 mm, 56.8° (log §8) | 60.1 mm at hub (log §6, macro) | [Baseline](#/pod-baseline/cad-model) |
| 10 | Drivetrain efficiency | 0.88 (verified findings) | about 0.84 (motor data) | [Motor](#/motor/both-mission-legs) |
| 11 | U15 II winding | KV80 | KV100 | [Motor](#/motor/other-frames-checked) |
| 12 | U13 II KV65 full-load speed | 4,397 rpm | 4,654 rpm | [Motor](#/motor/other-frames-checked) |
| 13 | Toroidal spread | 4.2% (current) | 4.4% (as first reported) | [Rotor trade](#/rotor-trade/bottom-line) |
| 14 | Turn thrust | about 1.21× hover thrust (25 mph, 15 m lane turn) | 1.06–1.16× motor headroom at FM 0.80 | [Mission](#/mission/reused-2026-lane) |
| 15 | Rotor thrust split on the stand | about even, 6.88 / 6.95 N (BEMT) | 7.66 / 5.43 N (CFD) at the same rpm | [Test stand](#/test-stand/cfd-of-the-nacelle-dec-6-7) |
| 16 | Penalty of a 0.03 D inlet lip | +5.6% power at equal thrust (BEMT, one-point lip calibration) | +15.8% (CFD, flow separates inside the lip) | [Test stand](#/test-stand/cfd-of-the-nacelle-dec-6-7) |

## Resolved

- ~~Motor and ESC selection~~: motor proposed Nov 24 (C8030-160KV, 12S), pending the bench gate; ESC still open. {{log#9}}
- ~~Unloaded-leg distance~~: resolved Nov 27 as 2 nm {{log#9}}; Project description updated to match on Dec 2. {{brief#mission-requirements}}
