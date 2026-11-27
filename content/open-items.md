# Open Items

## Decisions waiting

- **Best case or practical pick.** Recommendation: practical pick. The motor no longer forces the choice. {{log#9}}
- **Course geometry.** It decides whether wing-borne cruise helps, what sizes the battery, and whether the pod work continues. {{log#9}} {{vf#recommendations}} {{!course}}
- **Control-margin requirement** (1.3× thrust assumed): needs a gust and attitude simulation. {{log#9}}
- **Open-rotor alternative** (32–40 in, about 22 N·m): re-check before committing to duct hardware. {{log#10}} {{vf#closure-scenarios}}

## Work to do

- **Motor bench gate:** single 20.5 in ducted rotor; measure hover torque at 70 lbf; 20 s, 3 min and 15 min runs; log phase current and coil temperature. {{motor#bench-decision-gate}} {{log#9}}
- **ESC:** choose a 12S part and redo ESC and wiring mass. {{log#9}}
- **Hub and blade-root retention** for about 450 lbf per top blade (more with overspeed), plus FEA of the actual layup. {{log#9}}
- **Re-run lane-course mission energy** with a speed-profile model. On the rough estimate: about 9 kWh with reserve, about 43 kg of battery against 7.9 kg budgeted. {{log#9}} {{!course}}
- **Bench tests** that would confirm the trade study: [list](#/rotor-trade/bench-tests-that-would-confirm-the-results). {{trade#bench-tests}}
- **Edit the Project description** on claude.ai: unloaded leg 2 nm, not 10 nm. {{log#9}}

## Not modelled yet

- Forward flight, transition, edgewise flow in turns, crosswind, ground effect, rotor spacing, unsteady blade passage. {{log#9}}
- Checks that need CFD: lower-rotor hub stall and radial flow, duct lip separation and real duct thrust share, rotor spacing, loop-to-duct flow for toroidal rotors, blade-passage thrust pulsation. {{trade#how-much-to-trust}}

## Not re-checked

- Transition power schedule and the climb / landing / unloaded energy columns of the diameter sweep (need the original mission model, which is not in the project).
- Duct structural mass, ESC and wiring mass.
- Blade shape study table (design log §6): its code is in the source backup zip, not rerun here.
- T-Motor published data (U13 II, U15 II, AT series, V200A) and the Cameron, Li, Eng and NASA source figures.
- "23 kW ideal hover in T1": ideal power at 275 lb comes to 25.3 kW (24 in) or 29.6 kW (20.5 in), so the T1 conditions are unknown.

Source: {{audit#not-re-checked}}

## Conflicts between documents

| # | Topic | One side | Other side | Where |
|---|---|---|---|---|
| 1 | Unloaded distance | 10 nm (project brief) | 2 nm (log, audit, motor study, findings) | [Mission](#/mission/the-two-legs) |
| 2 | Gross weight | 275 lb (verified findings) | 280 lb (pod studies) | [Mission](#/mission/design-load-and-gross-weight) |
| 3 | Weight cap | "less than 55 pounds" (rule 3.1) | "55 lbs. or less" (2028 preview) | [Mission](#/mission/rules-baseline) |
| 4 | Course | 1,000 ft corridor (brief) | straight course or 2026 lane (energy estimates) | [Mission](#/mission/course) |
| 5 | Pylon lift | pylons act as wings (brief) | separate 2 m² wing and tail (sizing) | [Vehicle](#/vehicle/layout) |
| 6 | Best-case thrust edge | 0.3% (trade study, log §3) | 0.6% (log §9) | [Baseline](#/pod-baseline/blade-shape) |
| 7 | Best-case blade stress | "lower top-rotor stress" (log §9) | higher in the log §6 tables | [Baseline](#/pod-baseline/blade-shape) |
| 8 | Flap bending | 42 / 73 MPa (log §5) | 39 / 64 MPa (log §6); 36 / 63 MPa (hand) | [Baseline](#/pod-baseline/blade-loads) |
| 9 | Rotor spacing | 0.20 D (baseline) | about 0.28 D (C8030 packaging) | [Baseline](#/pod-baseline/motor-and-esc) |
| 10 | Root chord and pitch | 59 mm, 56.8° (log §8) | 60.1 mm at hub (log §6, macro) | [Baseline](#/pod-baseline/cad-model) |
| 11 | Drivetrain efficiency | 0.88 (verified findings) | about 0.84 (motor data) | [Motor](#/motor/both-mission-legs) |
| 12 | U15 II winding | KV80 | KV100 | [Motor](#/motor/other-frames-checked) |
| 13 | U13 II KV65 full-load speed | 4,397 rpm | 4,654 rpm | [Motor](#/motor/other-frames-checked) |
| 14 | Toroidal spread | 4.2% (current) | 4.4% (as first reported) | [Rotor trade](#/rotor-trade/bottom-line) |

## Resolved

- ~~Motor and ESC selection~~: motor proposed Nov 24 (C8030-160KV, 12S), pending the bench gate; ESC still open. {{log#9}}
- ~~Unloaded-leg distance~~: resolved Nov 27 as 2 nm. {{log#9}}
