# Pod Propulsion Design Log: ducted coaxial fan, rotor, blade, motor and structure decisions

> Public copy of the project document `claude/Pod Propulsion Design Log.md`, updated Dec 2, 2026; section 7 (flight-blade material) and open item 3 updated Dec 7, 2026. Sections on the sub-scale stand are not yet in this copy. Private links, local file paths and personal handles are removed.

Last updated Dec 2, 2026 (website verification, section 12: lane-course energy re-run, open item 8; reference website and repo added to section 1; project description now gives 2 nm unloaded, open item 7). Previous update Nov 27, 2026 (verification audit corrections, section 11). This summarizes the propulsion-pod work done so far so that new chats in this project can carry on from it. Detailed method, validation and the 108-case results are in **"Dual-Rotor Ducted Fan Trade Study (108 cases)"**; baseline sizing assumptions are in **"DARPA Lift 2028 Tilt-Duct Study Verified Findings"**; the motor work is in **"Pod Motor Selection Study"**; the Nov 27 re-check is in **"Trade Study Verification Audit (Nov 27 2026)"**.

## 1. Where things live

| Item | Location | Notes |
|---|---|---|
| Trade study summary (108 cases) | Project doc `claude/Dual-Rotor Ducted Fan Trade Study (108 cases).md` | Also exported as an 8-page PDF (Nov 19), held by the user. Reproduced in full Nov 27 |
| Motor selection study | Project doc `claude/Pod Motor Selection Study.md` | Nov 24. Requirements, torque-split runs, candidates, KV/voltage, decision gate. Corrected Nov 27 |
| Verification audit | Project doc `claude/Trade Study Verification Audit (Nov 27 2026).md` | Nov 27. What reproduced, 11 corrections, what was not re-checked |
| BEMT model (Python) | Project doc `claude/code/coax_duct_model.py` | Run `python3 coax_duct_model.py`; writes `coax_duct_cases.csv` |
| Motor requirement runs | Project doc `claude/code/motor_req.py` | Imports `coax_duct_model.py`; hover / control / unloaded points, torque-split sweep, hub-size sweep |
| Validation suite | Project doc `claude/code/validation.py` | `python3 coax_duct_model.py --validate` |
| Lane-course energy check | Project doc `claude/code/lane_energy.py` | Dec 2. `python3 lane_energy.py`. Quasi-steady speed-profile estimate of lane and corridor energy for both legs, sensitivity cases, turn thrust check |
| Reference website (findings by topic) | https://jasonbentley93.github.io/darpa-lift-2028-findings/ | Public, GitHub Pages, live since Nov 27. Home-page baseline, topic pages, assumptions panel, document conflicts (Open Items), decision history with superseded values, changelog. A commit appears on the site within minutes, no rebuild |
| Website repo | GitHub `JasonBentley93/darpa-lift-2028-findings` (public), https://github.com/JasonBentley93/darpa-lift-2028-findings | Findings in `content/*.md`, home-page numbers in `data/baseline.json`, public copies of the project docs and code in `sources/`. How to add a finding and the commit convention (`finding:` / `decision:` / `supersede:`): `UPDATING.md`. Edits to project docs do not reach the site until committed there. The public copies leave out the Pod Explorer link, local file paths and personal handles |
| Pod Explorer web app | claude.ai artifact (private link) | 3D pod, sliders, live outputs, sweeps, rank, export. Republished Nov 19 to match the user guide |
| Pod Explorer Windows app | `PodExplorer_1_0_0_portable` (rename to .exe), held by the user | Rebuilt Nov 19, unsigned |
| Pod Explorer User Guide | `PodExplorer_User_Guide.pdf`, 111 pages, held by the user | Quick start, 13 worked examples, parameter reference, physics and hand calculations, validation, design guidance, FAQ, appendices |
| FreeCAD propeller | `DuctedFan_Propeller_4blade_CCW.FCStd` on the user's laptop | Built by macro `DuctedFanPropeller` in FreeCAD 1.1.4's user macro folder; macro source also in project doc `claude/code/DuctedFanPropeller.FCMacro` |

PDFs and the exe cannot be stored as project docs; upload them to the project on claude.ai if they should be available to every chat.

## 2. Pod baseline (per pod, 4 pods)

- Duct inner diameter 20.5 in (0.521 m); rotor tip radius R = 258.4 mm (tip gap 0.75% R ≈ 1.9 mm); hub 0.20 R = 51.7 mm.
- Exit area ratio σ = 1.10 (diffuser effectiveness 0.85); inlet lip radius 0.07 D; friction K = 0.02.
- Loads: 225 lb payload + 55 lb aircraft = 280 lb → **70 lbf (311 N) per pod loaded hover**, 13.75 lbf (61 N) unloaded.
  - *Nov 27:* the verified-findings doc sizes at 275 lb (220 lb rule minimum + 55 lb). The pod studies use 280 lb (225 lb mission payload). At 280 lb, FM 0.80 hover is 43.2 kW electrical (38.0 kW shaft), not 42.1 kW (+2.7%).
- Equal-power comparison point: **10 kW shaft per pod**. ISA sea level, ρ = 1.225 kg/m³.
- Generic cambered airfoil (NACA 4412 / Clark-Y class); helical twist (constant geometric pitch).
- **Motor (proposed Nov 24, revision 2, pending bench gate, section 10):** Hobbywing C8030-160KV (Φ89.1 × 69.5 mm, 1,115 g, stock, 12S) on both rotors. Off-the-shelf only; no custom windings.
  - *Superseded:* T-Motor U13 II with a custom ≈ KV95 winding at 24S (custom windings ruled out).

## 3. Key findings from the trade study

All of these reproduced exactly on Nov 27 (code rerun).

- Splitting blade count, pitch and chord between the top and bottom rotor changes thrust very little: 1.4% spread across the 27 conventional cases, 4.2–4.4% across all 108 (mostly the toroidal penalty). Ranks 1–10 are within 0.3%; the model cannot separate them.
- What the split does change is the RPM ratio and torque balance (trimmed bottom/top RPM ratio 0.64–1.41), which decides whether both motors can be identical.
- Toroidal rotors do not pay off inside a duct (−1 to −2.5% nominal, up to −15% pessimistic for the worst toroidal/toroidal case; −13% for the best one).
- Duct geometry matters far more than the rotor split: lip radius 0.03D → 0.13D raises duct FM 0.67 → 0.73; tip gap 3% → 0.3% R raises it 0.63 → 0.74.
- Absolute power is uncertain (model over-predicted the one ducted-coaxial FM dataset by 34%). **Keep the FM 0.80 (open-rotor reference) sizing assumption until bench data exists.**
  - Like-for-like at 280 lb: model hover 28.9 kW shaft for four pods vs 38.0 kW shaft at FM 0.80 (model 24% lower). Electrical at 0.88 drivetrain: 32.9 vs 43.2 kW.
  - *Superseded (mixed basis):* "28.8 kW shaft for four pods vs 42.1 kW in the verified-findings doc." The 42.1 kW is electrical at 275 lb.

### Candidate rotor pairs

| | Best case (rank 1) | Practical pick (rank 12 combined, rank 13 on thrust) |
|---|---|---|
| Top rotor | 4 blades, 22.5°, 43.4 mm chord | 4 blades, 25.5°, 43.4 mm chord |
| Bottom rotor | 8 blades, 25.5°, 28.9 mm chord | 8 blades, 22.5°, 28.9 mm chord |
| Top / bottom RPM at 10 kW | 5,475 / 4,292 (ratio 0.78) | 4,904 / 4,839 (ratio 0.99) |
| Thrust at 10 kW, rectangular blades | 87.14 lbf | 86.87 lbf |
| Hover power at 70 lbf | 7.21 kW | 7.24 kW |
| Why choose it | Top-ranked thrust and efficiency (by 0.3%, inside model uncertainty) | Both rotors at nearly the same RPM with balanced torque → identical motors at the same operating point |

**Open decision:** carry forward the best case or the practical pick. With tapered blades (section 6) the best case is slightly ahead on thrust and stress; its cost is mismatched motor speeds (top rotor 28% faster, about 56% of the shaft power).
*Update Nov 24 (section 10):* both pairs are trimmed to equal torque, so both can use the same motor frame. The motor no longer forces the choice. Recommendation stays with the practical pick (one part number, 0.3% is below model resolution).
- *Superseded:* the best case needs two windings (top ≈ KV105, bottom ≈ KV82 at 24S).
- *Revision 2:* with the stock C8030-160KV at 12S, the best case's top rotor needs about 6,130 rpm at control peaks. That takes about 41.8 V (3.5 V per cell), so the best case has little speed margin late in the pack. This is another reason to stay with the practical pick.

## 4. How thrust and RPM work in the model and app

- Thrust is computed from angular velocity through blade-element theory: W² = v² + (Ωr ± u_θ)², dT = ½ρW²·B·c·(C_L cos φ − C_D sin φ) dr. At fixed pitch T ∝ Ω^2.03 and P ∝ Ω^3.03 (Reynolds effects make it slightly above 2 and 3).
- RPM is an output, not an input: the app fixes shaft power (P0) or thrust (70 / 13.75 lbf) and solves for RPM, then adjusts the bottom/top RPM ratio until the torques balance. Hand scaling at fixed pitch: T₂ ≈ T₁(RPM₂/RPM₁)², P₂ ≈ P₁(RPM₂/RPM₁)³.
- Offered but not built: a fixed-RPM mode in the app (enter RPM, read thrust and power).

## 5. Blade structural loads (hand estimates, ±30%, steady loads)

- Centrifugal (pull-out) root stress for a constant-section blade: σ_cf = ρ_mat·Ω²·(R² − r_hub²)/2. It depends only on material, RPM and radius (not chord or blade count), and scales with tip speed squared: σ ≈ ½ρV_tip²(1 − (r_hub/R)²).
- Practical pick at 10 kW, solid carbon/epoxy (1,550 kg/m³), rectangular 12%-thick blades:
  - Tip speed ≈ 133 m/s, tip acceleration ≈ 6,950 g.
  - Root pull-out force per blade: top 2,030 N (456 lbf), bottom 880–900 N (197–202 lbf). The top rotor's 4 blades pull ≈ 1,800 lbf on the hub: the root fitting, hub and bolts are where this sizes parts.
  - Pull-out stress ≈ 13 MPa (glass/epoxy 16, 7075-T6 24, printed carbon-filled nylon 10). At 20% overspeed, ×1.44.
  - Flap bending from thrust is the larger blade stress: top 42 MPa, **bottom 73 MPa** (thin 3.5 mm blades). Torque (lag) bending 2–4 MPa.
    - *Nov 27:* section 6 lists 39 / 64 MPa for the same rectangular blade, and an independent hand estimate gives about 36 / 63 MPa. All are inside ±30%. Use the higher 42 / 73 MPa for sizing until FEA.
- Fatigue likely governs: ≈ 300,000 cycles per hour at ~4,900 RPM, plus blade-passing pulses and once-per-rev loads in crosswind and turns. Size for the worst RPM the motor and ESC can reach.
- *Nov 24:* with the proposed motor, the worst RPM is set by the ESC limits: set an rpm limit near 6,000 rpm (pull-out ×1.50 vs 4,904 rpm) and proof-test blades at 7,200–9,000 rpm (section 10).
- Toroidal blades would need their own structural analysis.
- Offered but not built: a "Structural loads" output group in Pod Explorer (material picker, thickness, overspeed and safety factors).

## 6. Blade shape study (planform and thickness)

Same thrust-weighted solidity for every shape; ducted BEMT with chord varying along the span; solid carbon/epoxy. *Not rerun in the Nov 27 audit (code is in the source backup zip).*

| Practical pick, blade shape | Thrust at 10 kW | Hover power | Pull-out stress top / bottom (MPa) | Bending stress top / bottom (MPa) | Top blade mass |
|---|---|---|---|---|---|
| Rectangular, 12% thick | 86.87 lbf | 7.24 kW | 13.1 / 12.8 | 39 / 64 | 50 g |
| Taper 0.6, 12% thick | −0.2% | +0.3% | 7.6 / 7.3 | 15 / 24 | 62 g |
| Taper 0.4, 12% thick | −0.5% | +0.7% | 5.6 / 5.3 | 7.6 / 12 | 76 g |
| **Taper 0.6, thick root 16% → tip 9%** | −0.2% | +0.3% | 5.8 / 5.6 | 8.2 / 13 | 68 g |
| Rectangular, thick root 16% → 9% | 0% | 0% | 9.6 / 9.3 | 22 / 36 | 52 g |
| Rectangular, +3° pitch | +0.5% | −0.8% | 11.3 / 10.4 | 40 / 64 | 50 g |
| "Ideal" chord ∝ 1/r | −0.6% | +0.8% | 5.6 / 5.4 | 6.9 / 11 | 86 g |

| Best case, blade shape | Thrust at 10 kW | Hover power | Pull-out top / bottom (MPa) | Bending top / bottom (MPa) |
|---|---|---|---|---|
| Rectangular, 12% thick | 87.14 lbf | 7.208 kW | 16.3 / 10.0 | 44 / 57 |
| Taper 0.6, thick root 16% → 9% | 87.17 lbf | 7.202 kW | 7.3 / 4.4 | 9.2 / 11.7 |

Conclusions:
- In this duct, planform changes thrust by under 1% but cuts blade stress 3–8×. Taper and thickness taper are the stress levers; lower tip speed (more pitch, less RPM) is the only lever that added thrust, limited by bottom-rotor stall (8% of span at +3°).
- The open-rotor "ideal" shape does not help in the duct (the tight tip gap already removes most tip loss).
- **Recommended starting blade:** taper ≈ 0.6, 15–16% root thinning to 9–10% at the tip, optionally 1–2° more pitch.
- Watch hub crowding: at taper 0.4 the bottom rotor's 8 root chords (~50 mm each) exceed the hub circumference (325 mm). Stay near taper 0.6 with a filleted root. Thrust differences under ~1% are below model resolution; stress differences are reliable.
- Tapered blade dimensions (equal thrust-weighted solidity): top rotor root 60.1 mm → tip 36.0 mm; bottom rotor root 40.0 mm → tip 24.0 mm.

## 7. Manufacturing guidance

- *Superseded Dec 7 (user: the flight blades should be the best printable material, not the best material overall; resin printing excluded for now):* "Neither resin nor FDM printing is suitable for flight blades at this size and RPM." See the flight-blade entry below.
- Resin (SLA/MSLA): best airfoil accuracy and surface; brittle, creeps, poor fatigue. Use for fit checks, low-speed aero tests, duct lips, fixtures, and for **printing moulds or master patterns**.
- FDM: anisotropic (weak between layers). Print blades flat so filaments run root to tip. Continuous carbon-fibre printing is the strongest printed option; carbon-filled nylon is acceptable for expendable full-RPM spin tests.
- **Flight blades (Dec 7, current): Bambu PPA-CF (carbon-filled polyphthalamide), printed on the user's P1S, each blade with a metal root insert and a bonded carbon-rod spar.** Conditional on fatigue coupon tests and proof spins (below).
  - Constraint from the user: the best *printable* material, not the best overall; resin printing is not being explored for now.
  - Basis of the numbers: practical pick, recommended tapered thick-root blade (taper 0.6, 16% → 9%, section 6), 10 kW per pod (top / bottom ≈ 4,904 / 4,839 rpm, tip speed ≈ 133 m/s), solid section, printed flat with filaments root to tip. Spar and insert not included in the masses or stiffness. Untwist = centrifugal twisting (tennis-racket) moment against the section's torsional stiffness; tip growth = ∫N/(EA) dr. Strength ratios use the along-filament strength of each material.

| Printable option | Where | Untwist top / bottom | Tip growth | Combined root stress / strength at 10 kW | At 9,000 rpm proof spin | Blades per aircraft (48) |
|---|---|---|---|---|---|---|
| **PPA-CF** | P1S (in-house) | **0.21° / 0.19°** | 0.06 mm | 0.08 / 0.11 | 0.26 / 0.37 | 1.76 kg |
| PET-CF | P1S | 0.55° / 0.49° | 0.15 mm | 0.18 / 0.24 | 0.60 / 0.84 | 1.82 kg |
| PETG HF (reference) | P1S | 1.42° / 1.27° | 0.40 mm | 0.39 / 0.53 | 1.31 / 1.82 (fails) | 1.80 kg |
| Continuous carbon in Onyx | Markforged (outside service) | 0.41° / 0.37° | 0.02 mm | 0.02 / 0.03 | 0.07 / 0.09 | 1.97 kg |
| Windform XT 2.0 (SLS CF-polyamide) | Service bureau | 0.25° / 0.22° | 0.07 mm | 0.15 / 0.21 | 0.50 / 0.71 | 1.55 kg |
| AlSi10Mg (laser powder bed) | Service bureau | 0.08° / 0.07° | 0.02 mm | 0.06 / 0.08 | 0.21 / 0.27 | 3.76 kg |
| Ti-6Al-4V (laser powder bed) | Service bureau | 0.07° / 0.07° | 0.02 mm | 0.03 / 0.03 | 0.10 / 0.12 | 6.24 kg |
| *Moulded carbon/epoxy, UD spar + ±45° skins (superseded choice, for comparison)* | Moulded | 0.07° / 0.06° | 0.01 mm | — | — | 2.18 kg |

  - Why PPA-CF: it is the stiffest non-metal printable option (lowest untwist and tip growth: 0.06 mm is about 3% of the 1.9 mm full-size tip gap), it has comfortable strength margins at the operating point and at the proof spin, it is the lightest blade set except Windform (1.76 kg per aircraft, against 2.18 kg for moulded carbon/epoxy blades of the same shape), and it prints in-house on the P1S. The metal powder-bed blades are stiffer but 2–3.5× heavier; continuous carbon has the largest strength margin but twice the untwist and needs an outside printer.
  - Root pull-out with PPA-CF: about 2,190 N (490 lbf) per top blade and 950 N per bottom blade at 10 kW (pull-out stress 4.9 / 4.8 MPa). The 520 lbf design value for the root retention (open item 3) still covers it.
  - Why the insert, spar and tests are conditions, not options: the strength ratios use the along-filament strength; interlayer strength and the fatigue life of printed PPA-CF at about 300,000 cycles per hour (section 5) are not known. The root, where pull-out and flap bending peak, carries load through a metal insert (bonded and mechanically keyed into the blade) rather than through printed threads or bolt holes; a bonded carbon rod runs from the insert toward the tip as a spar. Before flight: fatigue coupons of the printed material and of the root joint, then proof-spin every blade set at 7,200–9,000 rpm (1.5–1.8× the 10 kW speed; section 5) and inspect.
  - Printing on the P1S: hardened steel nozzle and hotend required (carbon-filled); the filament does not go through the AMS (external spool); no 0.2 mm nozzle (use 0.4 mm hardened), so trailing edges print about 0.35–0.4 mm wide; print flat with filaments root to tip.
  - Not yet done: FEA of the actual printed blade with insert and spar; the blade-to-hub joint design (open item 3).
- *Superseded Dec 7:* **Flight blades: moulded carbon/epoxy**, using resin-printed moulds. Remains the fallback if the PPA-CF blades fail the fatigue tests.
- *Dec 2:* the user prints on a **Bambu Lab P1S with a 4-slot AMS** (FDM, 256 mm cube, 300 °C hotend, 100 °C bed, enclosed; stock 0.4 mm stainless nozzle, 0.2 mm optional; carbon/glass-filled filaments need the hardened hotend and extruder gear and cannot use the 0.2 mm nozzle; TPU does not feed through the AMS). Every part designed for the project must print on it.
- Spin-test safety: shielded, nobody in the rotor plane, proof-test every blade set at 1.2–1.5× the highest RPM it will see, check duct clearance after each run (1.9 mm tip gap).
- A 3-inch toothpick prop at 40,000 RPM sees about the same pull-out stress (15 MPa) as this rotor at 4,900 RPM, but small printed props do not test bending, fatigue or the size effect of flaws at this scale. (*Nov 27:* 15 MPa holds for carbon-filled nylon, ~1,200 kg/m³; carbon/epoxy at 1,550 kg/m³ gives about 20 MPa.)
- *Dec 2:* sub-scale blades run at full-size tip speed see the same pull-out and bending stresses as full-size blades (all stresses are unchanged under Mach scaling). Printed rectangular blades are not safe at full tip speed on the stand.

## 8. FreeCAD model (built Nov 24)

- Practical-pick **top rotor**: 4 blades, R 258.4 mm (diameter 516.8 mm), chord 59 → 36 mm, t/c 16% → 9%, pitch 25.5° at 75% R (56.8° root, 30.1° mid-span, 19.7° tip), NACA 4-digit sections (4% camber at 40%), stacked at quarter chord, CCW viewed from above, thrust toward +Z.
- One valid solid, 58.9 mm tall; exposed blade 68.8 g each in carbon/epoxy (matches the 68 g estimate).
- Hub is a placeholder: solid 51.7 mm radius × 58.9 mm cylinder with a 10 mm bore (≈ 770 g if solid carbon). It needs the motor's bolt pattern and shaft, and hollowing. *Nov 24, revision 2:* proposed motor is the Hobbywing C8030-160KV (Φ89.1 mm, 10 mm shaft; prop mount 4×M3 @ D20 + 8×M5 @ D30; motor mount 4×M5 @ D45; confirmed against Hobbywing's page Nov 27). It leaves about 7 mm of radial room inside the 103.4 mm hub. *Superseded:* U13 II (Φ100 mm, 15 mm shaft, 1.7 mm clearance).
- The macro builds a fixed solid: edit the parameters at its top and re-run.
  - Best-case top rotor: `THETA75 = 22.5`.
  - Practical-pick bottom rotor: `N_BLADES = 8`, `ROOT_CHORD = 40.0`, `TIP_CHORD = 24.0`, `THETA75 = 22.5`, `ROTATION = "CW"`.
  - Best-case bottom rotor: same but `THETA75 = 25.5`.

## 9. Open items and next steps

1. Choose best case vs practical pick (motor matching vs 0.6% thrust and lower top-rotor stress). *Nov 24: motor no longer forces this; recommendation is the practical pick.*
2. ~~Motor and ESC selection: torque ≈ 9.2–10.0 N·m per rotor at 10 kW, ~4,300–5,500 RPM; motor mass scales with torque (verified-findings doc).~~ *Motor proposed Nov 24 (section 10, revision 2: C8030-160KV, 12S), pending the bench gate. ESC still open:* 12S (14S-rated part), ≈ 150 A DC for minutes, ≈ 170–200 A DC for seconds, rpm and current limiting, CAN telemetry. *Nov 27:* size the ESC on phase current too (about 174–190 A at hover torque, section 10). Hobbywing recommends its XRotor Pro H200A 14S. The ESC and wiring mass budget needs redoing at 12S currents. *Superseded:* 24S ESC at ≈ 70 A continuous.
3. Hub and blade-root retention design for ~450 lbf per top blade (more with overspeed), plus FEA of the actual layup. *Dec 2:* about 520 lbf per top blade with the recommended tapered blade (section 12). *Dec 7:* the flight blades are now printed PPA-CF (section 7): about 490 lbf (2,190 N) pull-out per top blade at 10 kW, inside 520 lbf. The root carries it through a metal insert bonded and keyed into the printed blade, plus a bonded carbon-rod spar; the insert-to-hub retention, its FEA and fatigue coupons of the printed material and root joint are open.
4. Bench tests in the trade study doc, especially a single 20.5 in ducted rotor to anchor absolute FM and duct thrust share. This test is now also the motor decision gate (section 10).
5. Not modelled yet: forward flight, transition, edgewise flow in turns, crosswind, ground effect, rotor spacing, unsteady blade passage. The course geometry is still an assumption; DARPA calls the 2028 course "a new course design", so reuse of the 2026 lane is less certain.
6. *New Nov 24:* the control-margin requirement (1.3× thrust assumed) needs a gust and attitude simulation.
7. ~~*New Nov 24:* unloaded-leg distance conflict: the project description says 10 nm unloaded; the verified-findings rules table reads 2028 as 8 nm loaded + 2 nm unloaded.~~ *Resolved Nov 27:* DARPA's 2028 preview gives 10 nm in total, **8 nm loaded + 2 nm unloaded**. The verified-findings doc is right; the project description (10 nm unloaded, about 61 unloaded legs) needs editing on claude.ai. With 2 nm unloaded and the assumed 1,000 ft corridor that is about 12 unloaded legs. *Done Dec 2:* the project description and instructions now give 2 nm unloaded (about 12,150 ft = 2 × 6,076 ft) and about 12 unloaded legs (12,152 ft ÷ 1,000 ft); the reference website records the conflict as resolved.
8. *New Nov 27:* **re-run the lane-course mission energy** with a proper speed-profile model (section 11, item 2). *Dec 2 (section 12):* a rough quasi-steady speed-profile check is done: about 8 kWh for both legs, about 10 kWh with reserve, about 46 kg of battery at 210 Wh/kg against 7.9 kg budgeted. A full mission simulation (tilt and transition dynamics, edgewise duct losses) is still open. If the estimate holds, no ducted tilt-duct closes on a reused lane, and the course question decides whether the pod work continues.
   - *Superseded Dec 2:* "about 9 kWh with reserve, about 43 kg of battery", which carried 1.5 kWh for the unloaded leg.
9. *New Dec 2:* **turn thrust on the lane course.** A 25 mph turn of 15 m radius needs about 1.21× hover thrust; the proposed motor gives 1.06–1.16× at FM 0.80 (section 10). Either slower turns (about 16–21 mph) or more thrust headroom. Feeds the control-margin requirement (item 6).
10. *New Dec 2:* DARPA's 2026 competitor guide has a 2.5 lb government tracker that counts as payload and stays on for the unloaded leg. If 2028 keeps it, unloaded gross is 57.5 lb, not 55 lb (14.4 lbf per pod, +4.5% thrust, about +7% hover power). Not yet in the pod numbers; check the 2028 rules.

## 10. Motor selection (Nov 24, 2026; corrected Nov 27)

Full detail in "Pod Motor Selection Study". Model runs in `claude/code/motor_req.py`.

### Revision 2 (current): off-the-shelf only

**Constraint from the user:** motors must be off the shelf; no custom windings.

**Proposed motor:** Hobbywing C8030-160KV on both rotors, 12S.
- Φ89.1 × 69.5 mm, 1,115 g.
- Highest published torque: 11.0 N·m at 7,032 rpm, 48 V, 201 A (25 °C lab, no duration given).
- Full-load speed is 0.916 × KV × V, so 5,500 rpm needs only 37.5 V (3.13 V per cell).
- Efficiency 0.84–0.86 from published data.

**Why not the others:**
- Stock U13 II KV130 needs 4.09 V per cell at 14S to reach 5,500 rpm, so it works near full charge only. KV65 at 24S is slower still.
- C8025-160KV (8.75 N·m), AT8030 KV160 (7.9 N·m) and AT7224 (5.3 N·m) are short on torque.
- U15 II KV100 at 24S has the torque, but costs +7.3 kg and needs a 0.29 R hub.

**Control margin is the weak point:**

| Hover torque | Thrust headroom with C8030-160KV |
|---|---|
| FM 0.80 sizing | 1.06–1.16× (11.0 / 9.5–10.4 N·m) |
| Model FM | 1.39× |

No stock motor of about 1 kg gives 1.3× at FM 0.80.

**Mass:** 8 × 1.115 kg = 8.92 kg, against the 6.6 kg budget: +2.3 kg (+5.1 lb). The aircraft goes to about 74.6 lb, 19.6 lb over the cap.

**Current at 12S:**
- DC bus: 123–147 A per motor in hover and about 168 A at maximum torque.
- *Nov 27, phase current:* the published points give about 0.055 N·m per amp, so 9.5–10.4 N·m hover torque needs about 174–190 A in the windings. That is 86–95% of the 201 A maximum point, which has no duration rating. The thermal risk is larger than the DC figures suggest.
- ESC and wiring mass need redoing.

**Top versus bottom:**
- With the user's allowance for different motors, the natural pair is C8030-160KV on top and C8025-160KV (966 g) on the bottom, at k ≈ 0.93.
- At model FM: headroom 1.26× top and 1.25× bottom, saving 0.6 kg.
- At FM 0.80: 0.95–1.05×, not enough.

**Bench gate** (measured hover torque per rotor at 70 lbf, balanced):

| Bench result | Motors |
|---|---|
| ≤ 7.6 N·m | C8030 top + C8025 bottom, mirrored pods (≥ 1.3×, +1.7 kg) |
| 7.6–8.5 N·m | C8030 both (≥ 1.3×) |
| 8.5–10.4 N·m | C8030 both at 1.06–1.3×; the control-margin requirement decides |
| > 11 N·m | No stock motor of about 1 kg works |

**Thermal:** 40 s per loaded sortie on a straight course is probably fine. On the lane course (assumed) the motors spend about 14 minutes near hover torque loaded plus about 3.5 minutes unloaded. That is unproven, because Hobbywing gives no duration and its continuous rating (1,430 W) is a cruise rating.
- *Superseded Nov 27:* "minutes near hover torque" / "about 7 minutes", which counted 24 legs instead of about 48.
- *Dec 2:* the speed-profile check gives about 32 kW average electrical on the loaded lane legs against 43.2 kW in hover, so mean torque is about 0.8× hover torque, with peaks of about 1.2× in 25 mph turns. The 1.2× peak is above the 1.06–1.16× headroom (open item 9).

**Packaging:** back-to-back motors put rotor spacing near 0.28 D.

**Mass context:** ducted plus stock motors is about 19.6 lb over the cap. Re-check the verified-findings open-rotor alternative (32–40 in, about 22 N·m, U15 II / MN1118 class) before committing to duct hardware. *Nov 27:* at equal FM assumptions an open rotor of only about 23 in matches the duct's hover power, so the open-rotor case is stronger than the verified-findings doc stated.

### Revision 1 (superseded Nov 24: needed a custom winding)

**Per-rotor requirement, practical pick, FM 0.80 sizing.** The model's 7.24 kW hover is scaled ×1.314 to 9.51 kW per pod. Torque goes up ×1.20–1.31 and rpm ×1.00–1.095:

| Point | Torque | Speed | Shaft power |
|---|---|---|---|
| Loaded hover, 70 lbf per pod | 9.5–10.4 N·m | 4,410–4,830 rpm | 4.8 kW |
| Control peak, 1.3× thrust, seconds (assumed margin) | 12.3–13.5 N·m | 5,020–5,500 rpm | 7.1 kW |
| Unloaded hover | 1.9–2.0 N·m | 1,970–2,160 rpm | 0.42 kW |

At 24S and 0.86 motor-plus-ESC efficiency: 63–70 A per motor in hover and 93–104 A at peak. At 14S: 107–178 A.

**Proposed motor:** T-Motor U13 II (Φ100 × 60 mm, 975–990 g).
- Published points: 10.0 N·m at 4,609 rpm (KV130, 48 V, 5.66 kW, 118 A for 180 s); 11.4 N·m at about 99 V (KV65, 6.7 kW, 115 °C surface after 10 min).
- It is the only catalogue motor found that fits the 103 mm hub and reaches the hover torque.
- Rejected:
  - U12 II (7.9 N·m) and P80 III (6.3 N·m): too weak.
  - U15 II (147.5 mm, 1.74 kg), MN1118 (120.5 mm), MAD AM30 / M40C30 and Hobbywing X-series: too wide or too heavy. Hub growth itself is cheap: 0.25 R costs +0.9% and 0.29 R +2.1% hover power.
- Winding: stock KV130 at 14S reaches only about 4,440 rpm at full load at end of pack. Stock KV65 at 24S reaches about 3,810 rpm. **Flight winding ≈ KV95 at 24S** (custom). Stock KV130 on a 58.8 V supply is fine for the bench.

**Top versus bottom motor (the user allowed different motors).** Fixed-RPM-ratio runs at 70 lbf:
- With bottom/top torque at 0.71, power changes by +0.1%. At 0.43 it changes by +0.7%. Both are below model resolution.
- Bottom stall goes from 3% to 0%, and bottom-blade thrust falls from 10.2 to 8.1 N.
- The sum of the two torques falls only 0.5–2.6%, so a weaker bottom motor saves mass only through catalogue sizes.
- Each pod then has a net reaction torque, so the pods must be mirrored in pairs.
- Decision for now: **same motor top and bottom, equal torque.**

**Mass:** 8 × 0.98 kg = 7.9 kg, against 6.6 kg in the verified-findings budget: +1.3 kg (+2.9 lb). The aircraft goes from about 69.5 lb to about 72.4 lb.

**Bench decision gate** (single 20.5 in ducted rotor, measured hover torque at 70 lbf, balanced):
- ≤ 8.6 N·m: U13 II top + U12 II bottom at k ≈ 0.90, mirrored pods. Saves 0.85 kg.
- 8.6–10.4 N·m: U13 II on both rotors.
- Above about 10.4 N·m: no control margin; needs a custom longer-stack motor within the hub diameter.

**Thermal:** on a straight course, hover torque lasts about 40 s per loaded sortie, inside the 180 s rating. On the lane course (assumed), near-hover torque lasts about 7 minutes (*corrected Nov 27 to about 14 minutes*). Plausible from T-Motor's 10-minute run, but it has to be confirmed inside a centre body with duct-air cooling.

**Other effects:**
- Drivetrain efficiency from U13 II data is about 0.84 (vs 0.88 assumed), which adds about 4–5% to energy and peak power.
- Back-to-back 60 mm motors set rotor spacing near 0.25 D (vs 0.20 D baseline).
- ESC rpm limit near 6,000 rpm; blade proof test at 7,200–9,000 rpm.

## 11. Verification audit (Nov 27, 2026)

Full detail in "Trade Study Verification Audit (Nov 27 2026)". The 108-case study, the validation table, the motor runs and the first-order sizing all reproduced; no baseline choice changes. Corrections that affect the record:

1. **Unloaded leg is 2 nm** (8 nm loaded + 2 nm unloaded, 10 nm total), per DARPA. Closes open item 7.
2. **Lane course has about 48 loaded legs and turns, not 24.** A 2026 lap (4 nm / 12) is about 2,025 ft, i.e. out and back. Rough kinematics: about 13.7 min loaded and 3.4 min unloaded (was 7.4 min). Energy revised Dec 2 (section 12): about 8 kWh loaded and about 0.2 kWh unloaded, about 10 kWh with 20% reserve, about 46 kg of battery at 210 Wh/kg against 7.9 kg budgeted. A full mission simulation is still open (open item 8).
   - *Superseded Dec 2:* "about 6 kWh loaded plus 1.5 kWh unloaded at the verified-findings doc's 26 kW average power (was 7.4 min and 3.25 kWh). With 20% reserve that is about 9 kWh, or about 43 kg of battery."
3. **Motor phase current at hover torque is about 174–190 A** (section 10).
4. **Open rotor matching the duct's hover power is about 23 in, not 29 in** (verified-findings doc).
5. Like-for-like model vs FM 0.80 hover power stated in section 3; 275 vs 280 lb basis noted in section 2.
6. Minor: worst toroidal pessimistic case −15%; practical pick is rank 13 on thrust alone; two flap-bending values in sections 5 and 6; DARPA holds the >55 lb FAA waiver (DLC-1 rule 3.5); 2026 rule is "less than 55 pounds", 2028 preview says "55 lbs. or less".

## 12. Website verification (Dec 2, 2026)

Re-check of everything on the reference website against the code, the source backup and outside sources. No baseline choice changes (rotor pair, motor, hub, blade shape and sizing all stand).

**Reproduced:**
- `coax_duct_model.py` rerun: the 108-case CSV and the 18-row validation CSV are byte-identical to the published files. `motor_req.py` rerun: every motor-run figure in section 10 matches.
- Blade shape study (section 6) rerun from the source backup (`blade_study/study.js`) for the first time: every practical-pick row matches (taper 0.4 hover power comes out +0.6%, listed as +0.7%). The best-case rows are not produced by that script and were not rerun.
- Hand recomputation of hover power, disk loading, wing and cruise figures, blade loads, voltages, currents, bench-gate thresholds and battery masses: all match.
- Outside sources: Hobbywing's C8030-160KV and C8025-160KV pages (every figure used matches); DARPA's Lift pages (2028: "55 lbs. or less", 220 lb minimum, 10 nm with 8 loaded and 2 unloaded, "a new course design"; 2026 lane, zones and results).

**Corrected:**

1. **Unloaded leg on the lane course: about 0.2 kWh, not 1.5 kWh.** The 1.5 kWh applied the loaded leg's 26 kW average to the unloaded aircraft. At 55 lb it hovers on 3.8 kW electrical (FM 0.80) and is wing-borne above about 30 mph with the 2 m² wing.
2. **Loaded leg on the lane course: about 8 kWh (7–10 kWh), not 6 kWh.** The 26 kW average came from the earlier 2,025 ft-leg estimate. On 1,013 ft legs the aircraft spends more of each leg at low speed, and the average is about 32 kW.
3. **Totals:** about 8 kWh, about 10 kWh with 20% reserve, about 46 kg of battery at 210 Wh/kg (was 7.5 kWh, 9 kWh, 43 kg). The two changes nearly cancel in the total, so the conclusion in open item 8 is unchanged.

Calculation (`claude/code/lane_energy.py`; quasi-steady point mass; 280 lb loaded, 55 lb unloaded; 2.0 m² wing at usable CL 1.1; FM 0.80 on induced power, cruise propulsive efficiency 0.65, drivetrain 0.88; 1,013 ft legs, 0.33 g, 72 mph peak, 25 mph turns of 15 m radius):

| | Loaded, 8 nm | Unloaded, 2 nm |
|---|---|---|
| Legs × time per leg | 48 × 18.1 s = 14.4 min | 12 × 18.1 s = 3.6 min |
| Average electrical power | 32.0 kW | 2.5 kW |
| Leg energy | 7.70 kWh | 0.15 kWh |
| Takeoff and landing at hover power | 18.5 s × 43.2 kW = 0.22 kWh | 45 s × 3.8 kW = 0.05 kWh |
| Leg total | 7.9 kWh | 0.2 kWh |

- Total 8.1 kWh; × 1.2 reserve = 9.7 kWh; ÷ 210 Wh/kg = 46 kg.
- Sensitivity, loaded: 7.0–10.4 kWh across 0.2–0.5 g, 40–72 mph peaks and 15–25 mph turns. With no wing: about 12 kWh.
- The 1,000 ft corridor of the project description (49 loaded legs) comes out about 2% above the lane: 7.85 kWh before takeoff and landing.
- Model checks: hover 42.1 kW at 275 lb and 43.2 kW at 280 lb; 80 mph cruise 8.3 kW (verified findings: 8.1 kW).
- Not modelled: tilt and transition dynamics, edgewise duct losses, wind. Depends on the assumed course.

**New, not corrections:**
- **Turn thrust.** A 25 mph turn of 15 m radius is 0.85 g of lateral acceleration: about 1.21× hover thrust and 55 kW for about 4 s. Headroom of 1.06–1.16× (section 10) limits a 15 m turn to about 16–21 mph, which adds about 1–2 min to the loaded leg (open item 9).
- **Tracker.** 2.5 lb, counts as payload, stays on for the unloaded leg in DARPA's 2026 guide (open item 10).
- **Root retention with the tapered blade.** The recommended taper 0.6, 16% → 9% blade has lower stress but a higher root pull-out force than the rectangular blade: 2,305 N (518 lbf) per top blade at 10 kW against 2,030 N (456 lbf). Use about 520 lbf, not 450 lbf, for the retention design in open item 3.

**Not re-checked:** T-Motor published data, the Cameron / Li / Eng / NASA source figures, the transition schedule, the climb and landing columns of the diameter sweep, and duct, ESC and wiring masses.
