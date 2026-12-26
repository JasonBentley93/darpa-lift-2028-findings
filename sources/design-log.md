# Pod Propulsion Design Log: ducted coaxial fan, rotor, blade, motor and structure decisions

> Public copy of the project document `claude/Pod Propulsion Design Log.md`, as of Dec 25, 2026. Private links, local file paths and personal handles are removed. Public copies of the CFD scripts are in `sources/code/cfd/`, of the stand-rotor and strut FEA scripts in `sources/code/fea/`, of the low-cost stand document in `sources/stand-low-cost.md` with its bracket files in `sources/cad/stand/`, and of the v7 stand-rotor code in `sources/code/v7/`.

Last updated Dec 25, 2026 (**low-cost 6 in stand: no machined or custom metal parts. Two flat ears on every core half replace the adapter ring and yoke; each side runs ear → printed bracket → 2 kg bar cell → printed corner block → 5 kg bar cell → printed clamp → 2020 post; the machined tip-gap ring is dropped; brackets pass their stress tests (estimates); bill of materials about $253 for the stand and fasteners, $874 with motors, power, filament and safety parts; Bambu PETG HF is discontinued and its stiffer replacement may put the core's motor supports in the loaded-hover vibration band; section 13, "Low-cost stand (Dec 25)"; notes in sections 1 and 16 and open item 11; no pod baseline value changes**). Earlier, Dec 20, latest (**6 in stand nacelle struts: FEA in PETG HF at full throttle found the motor arms strong enough but far too flexible, because the lead window cut one strut per core half free at its root; redesigned with a root boss around every strut and 26 mm deep struts (was 22): 0.14 mm axial (was 0.95–0.98), 0.009–0.015 mm sideways (was 0.45–0.68); balance rotors to about 0.1 g·mm; section 13, "Strut FEA and redesign (Dec 20)"**). Earlier Dec 20 (**DARPA's Dec 17 DLC-2 announcement and the DLC-1 competitor lessons PDF read: $13 million in prizes; aircraft "under 55 lbs, excluding only the authorized payload"; payload-to-weight must exceed 4:1, "potentially as high as 6:1"; payload of DARPA-provided Barbell Standard cast-iron Olympic plates; jettisoning components or depleted power prohibited (DLC-1 allowed dropping spent packs); draft rules from January 2027 on a rolling basis; DLC-1 teams found autopilot essentially mandatory, compasses unreliable, empty aircraft gust-sensitive, and Amprius cells can sell out months ahead; no pod baseline value changes; section 14, "DLC-2 announcement of Dec 17 and DLC-1 lessons"; notes in sections 1 and 2 and open items 6, 10, 13 and 14, new open item 15; reference website updated**). Earlier, Dec 14, latest (**stand test plan adopted for the first 6 in campaign: 13 configurations in 23 runs instead of the 150-configuration matrix; v7 A/B in PAHT-CF for the finish, speed-ratio and duct runs, the ten v6 PETG HF rotors for the rotor-design runs, which settles the C/D trailing-edge question for this campaign; every rotor sanded the same way; run sheet from `testplan_6in.py --runsheet`; print package of all 22 stand parts on the laptop; section 16, notes in sections 1 and 13 and open items 4 and 11**). Earlier Dec 14 (**3D CFD of the stand rotors in the D0 nacelle, V7 and V6, run on the laptop: the v7 pair needs 3.5% less shaft power at equal thrust than v6 (model: 1.6%); the root fillets cost nothing measurable (v6 against v4: +0.5%, below resolution); CFD's balanced speed ratio for the v7 pair is about 1.045 (model 0.983); C and D keep the v6 trailing edge, which puts a 1.6-3.5% power difference into the test matrix (decision open); section 13, "3D CFD of the v7 and v6 rotors"; notes in sections 1, 3, 10 and open item 11**). Earlier Dec 14 (**reference website and its public source copies brought up to date through the v7 stand rotors**: test stand page section "Rotors v7 (Dec 13)" with the 2D section CFD flow pictures, surface pressure and wake profiles and the FreeCAD renders; main article, pod baseline (flight-blade surface finish, H3C), open items, decision history, code list, disclaimers and baseline data; public copies of this log, the verified findings, the motor study, the v7 study and the v7 code; section 1 website row). Earlier, Dec 13, after the v7 redesign: v7 macro built in FreeCAD on the laptop (both single valid solids, 18.3 g A and 17.6 g B), 2D section CFD flow-field pictures (design, sanded, unsanded at 0.08 and 0.16 mm layers) and FreeCAD renders made (`render_v7.py`); section 1 v7 row, section 13 "Not done", open item 11. Earlier, Dec 13, latest (**6 in stand rotors A and B redesigned as v7 for Bambu PAHT-CF on a 0.4 mm hardened nozzle (H3C or P1S): same aerodynamic design as v6 and the flight blades; bead-limited trailing edge 0.12-0.32 mm (v6: 3.5% c, 0.25-0.61 mm), suction side up for both, 0.025 mm sanding allowance; the 0.08 mm layer steps must be sanded off (unsanded: +4.2% hover power and k -0.022 in the section CFD + BEMT model; sanded: +0.2%, k -0.003); PAHT-CF FEA factors at least 4.3 (X-Y) and 5.4 (Z) at the 1.2x proof spin, tip growth 0.05 mm; flight blades printed flat at 0.08 mm lose the same power (+4.3%), so plan a finish for them too; C, D, E stay v6 PETG HF; section 13, "Rotors v7"; notes in sections 1, 2, 7 and 9**). Earlier Dec 13 (**battery baseline changed to the lightest pack for the CD-1 mission: Amprius SA88 silicon-anode cells, 12S8P, 11.6 kg, 3.38 kWh; aircraft 85.5 lb; the semi-solid pack is superseded; section 15, "Battery baseline revised"**; notes in sections 2 and 9). Earlier Dec 13 (**circuit-course design CD-1 with a semi-solid battery: section 15**; same pods, rotors, nacelles and motors; wing 2.0 → 2.75 m², battery high-power Li-ion 7.9 kg → semi-solid 15C 13.6 kg, aircraft estimate 74.6 → 89.9 lb; solid-state options surveyed; notes in sections 2, 9, 10 and 14). Earlier Dec 13: **DARPA's first DLC-2 release read and the course assumption changed: section 14**; DARPA now describes a circuit-style closed-loop course with turns of no more than about 15° of bank, not a lane; notes in sections 2, 9, 10 and 11. Earlier, Dec 9 (reference website updated with the v5/v6 stand-rotor fillets and FEA; FEA scripts added to the project as `claude/code/fea/`; section 1 rows, and a note on root/hub junctions for the flight blades in section 5 and open item 3. Earlier, Dec 8 (later): stand rotors rebuilt as v6 to remove a surface fold that v5's fillet made at the trailing-edge root of the 4-blade rotors; FEA at the 10 kW equivalent: rotor A 12.6 MPa, rotor B 17.3 MPa at the root/hub junction, against 34 MPa; print the v6 files; sections 1 and 13, open item 11. Earlier Dec 8: stand rotors rebuilt as v5 with blade-root fillets after the Dec 7 FEA; re-run FEA puts rotor B's root/hub junction at 12.9 MPa at the loaded-hover equivalent, down from 31.4 MPa, and rotor A's at 10.5 MPa, down from 20.8 MPa; print the v5 files, not v4; sections 1 and 13, open item 11. Earlier, Dec 7: FEA of the D0 stand rotors and nacelle in PETG HF added to section 13, with notes in open item 11 and the stand-rotor printing notes: rotor B's blade-root/hub junction on the 2 mm pocket skirt is at about the material strength already at the loaded-hover equivalent, and the planned 22,750 rpm proof spin would break both rotors; earlier the same day: 3D views of the D0 and L1 CFD added to section 13, with an interactive D0 scene on the website; earlier the same day: CFD learnings carried into sections 2, 3, 9, 10 and the trade study, motor study and verified-findings docs: keep the lip at 0.07 D or larger, the model's top/bottom rotor split is uncertain; CFD images and run practicalities added to section 13; earlier the same day: CFD of the 6 in nacelle complete for D0, G2 and L1: the 0.03 D lip costs about 16% power at equal thrust in CFD against 5.6% in the model, section 13; earlier the same day: flight-blade material changed to printed PPA-CF on the P1S with a metal root insert and carbon-rod spar, pending fatigue coupon tests and proof spins; moulded carbon/epoxy kept as the superseded fallback; section 7, open item 3). Earlier, Dec 6: 6 in stand nacelle designed and built in FreeCAD: split core with both motors, three lips, three diffusers and a 2% R tip-gap core, giving 6 duct configurations × 25 rotor pairs = 150 test configurations; all rotors given one uniform hub (v4); section 13, open item 11). Earlier, Dec 2: load-cell assembly for the 6 in stand built from COTS parts instead of the Tyto Series 1585, section 13 test setup; open item 11). Earlier the same day: 6 in stand rotors A–E built in FreeCAD for the XRotor 2807 and FDM printing on the user's Bambu Lab P1S + AMS, section 13; open item 11). Earlier the same day: sub-scale stand revision 2: 6 in duct, Hobbywing XRotor 2807 1300KV, hub 0.26 R on the stand, section 13. Earlier Dec 2 updates: sub-scale stand revision 1 (0.561 scale, superseded); website verification, section 12: lane-course energy re-run, open item 8; reference website and repo added to section 1; project description now gives 2 nm unloaded, open item 7. Previous update Nov 27, 2026 (verification audit corrections, section 11). This summarizes the propulsion-pod work done so far so that new chats in this project can carry on from it. Detailed method, validation and the 108-case results are in **"Dual-Rotor Ducted Fan Trade Study (108 cases)"**; baseline sizing assumptions are in **"DARPA Lift 2028 Tilt-Duct Study Verified Findings"**; the motor work is in **"Pod Motor Selection Study"**; the Nov 27 re-check is in **"Trade Study Verification Audit (Nov 27 2026)"**.

## 1. Where things live

| Item | Location | Notes |
|---|---|---|
| Trade study summary (108 cases) | Project doc `claude/Dual-Rotor Ducted Fan Trade Study (108 cases).md` | Also exported as an 8-page PDF (Nov 19), held by the user. Reproduced in full Nov 27 |
| Motor selection study | Project doc `claude/Pod Motor Selection Study.md` | Nov 24. Requirements, torque-split runs, candidates, KV/voltage, decision gate. Corrected Nov 27 |
| Verification audit | Project doc `claude/Trade Study Verification Audit (Nov 27 2026).md` | Nov 27. What reproduced, 11 corrections, what was not re-checked |
| BEMT model (Python) | Project doc `claude/code/coax_duct_model.py` | Run `python3 coax_duct_model.py`; writes `coax_duct_cases.csv` |
| Motor requirement runs | Project doc `claude/code/motor_req.py` | Imports `coax_duct_model.py`; hover / control / unloaded points, torque-split sweep, hub-size sweep |
| Validation suite | Project doc `claude/code/validation.py` | `python3 coax_duct_model.py --validate` |
| Lane-course energy check | Project doc `claude/code/lane_energy.py` | Dec 2. `python3 lane_energy.py`. Quasi-steady speed-profile estimate of lane and corridor energy for both legs, sensitivity cases, turn thrust check. *Dec 13:* the lane is no longer the expected course (section 14) |
| Circuit-course check | Project doc `claude/code/circuit_energy.py` | Dec 13. `python3 circuit_energy.py`. Turn radius at 15° of bank against speed; steady cruise power and energy for both legs, straight and banked, with the same model as `lane_energy.py`. Section 14 |
| Battery selection for CD-1 | Project doc `claude/code/battery_select.py` | Dec 13. `python3 battery_select.py` (needs `circuit_design.py` alongside); writes `battery_select.csv`. Candidate cells and packs on one basis, power- and energy-sized pack mass, whole-cell 12S builds, wing variants. Section 15, "Battery baseline revised" |
| Circuit-course design model | Project doc `claude/code/circuit_design.py` | Dec 13. `python3 circuit_design.py`; writes `circuit_design_sweep.csv` (4 radii × 13 wing areas × 9 cruise speeds × 7 batteries) and `circuit_design_points.csv` (design points). Racetrack mission for both legs, battery options, mass budget. Section 15 |
| Sub-scale test stand sizing | Project docs `claude/code/subscale.py`, `claude/code/motor_compare.py` and `claude/code/stand_6in.py` | Dec 2. All import `coax_duct_model.py` unchanged. `python3 subscale.py --rank` (scaled operating points, Reynolds numbers, ranking check); `python3 motor_compare.py <scale>` (requirement vs published motor data, revision 1); `python3 stand_6in.py` (6 in stand: requirement, hub size, tip-gap sensitivity, motor check, revision 2); `python3 testplan_6in.py [rho]` (5 designs × 5 = 25 pairs, writes a CSV). *Dec 14:* `python3 testplan_6in.py --runsheet [rho]` (needs `duct_variants_6in.py` alongside) writes the first campaign's run sheet, `testplan_6in_runsheet_rho<rho>.csv` (section 16). Section 13 |
| 6 in stand rotors (CAD), v6 root fillets without the trailing-edge fold (current) | FreeCAD macro `DLC_6in_Rotors_v6.FCMacro`, kept with its outputs in `DLC_6in_stand\rotors_v6\`; copy in project doc `claude/code/DLC_6in_Rotors.FCMacro` (now v6). Outputs there: `DLC_6in_Rotors_v6.FCStd` (all 10 parts), per part `<name>.step` and `<name>_print.stl`, `build_report.txt`, pictures `*_v6.png`, `*_v6_hub.png`, `*_v6_hub_below.png`, `fea_rotor_v6_summary.csv`; `_first_try\` holds a superseded first v6 build (do not print). FEA surface results `cfd\fea\rotor_A_top_v6_surface.vtu`, `rotor_B_bottom_v6_surface.vtu`; ParaView view `cfd\scripts\pv\fea_view_v6.py` (v6 next to v5) | Dec 8. All 10 parts single valid solids; same hub, pocket, bore and rotor planes as v4 and v5. Print these for C, D and E (and A/B only as the PETG HF reference pair); *Dec 13:* A and B for PAHT-CF are v7 (next row). Section 13 |
| 6 in stand rotors A and B, v7 PAHT-CF / 0.4 mm nozzle (current for A and B) | FreeCAD macro project doc `claude/code/DLC_6in_Rotors_v7.FCMacro` (builds A_top_CCW and B_bottom_CW only; outputs to `DLC_6in_stand\rotors_v7\`: `.FCStd`, `.step`, `_print.stl` in the v7 print orientation, `build_report.txt` with the trailing-edge table). Study: project doc `claude/Stand Rotors v7 PAHT-CF Study.md`. Cloud code: project docs `claude/code/v7/` (`sections.py` geometry and slicer emulation, `cfd2d.py` 2D section CFD, `make_cases.py`, `make_calib.py`, `stand.py`, `bemt_printed.py`, `fea7.py` + `fea_run.py` FEA, `README_v7.md` print, finish and laptop-CFD steps). Laptop 3D CFD: project docs `claude/code/cfd/cfd_geometry.py` and `cfd_solve.py` (now rotor-variant aware: V6, V7, V7R) and `claude/code/cfd/queue_v7.py` | Dec 13. *Built Dec 13 in FreeCAD 1.1.4 on the laptop:* both parts single valid solids, 18.3 g (A) and 17.6 g (B) in PAHT-CF (the FEA geometry, built in gmsh without the sanding allowance, was 17.9 / 17.4 g); trailing-edge table as designed. Renders in `rotors_v7\renders\` (script `render_v7.py` in `rotors_v7\`, run from FreeCAD's Python console after the macro). ~~3D CFD V7 and V6 queued for the laptop, not run.~~ *Dec 14:* run on the laptop (`cfd\cases_V7\`, `cfd\cases_V6\`); results in section 13, "3D CFD of the v7 and v6 rotors". Section 13, "Rotors v7" |
| 6 in stand rotors (CAD), v5 root fillets (*superseded Dec 8 by v6: do not print*) | FreeCAD macro `DLC_6in_Rotors_v5.FCMacro`, kept with its outputs in `DLC_6in_stand\rotors_v5\`; project doc `claude/code/DLC_6in_Rotors.FCMacro` held v5 until v6 (Dec 8). Outputs there: `DLC_6in_Rotors_v5.FCStd` (all 10 parts), per part `<name>.step` (as installed) and `<name>_print.stl` (print orientation), `build_report.txt`, pictures `A_top_CCW_v5*.png`, `B_bottom_CW_v5*.png` | Dec 8. All 10 parts single valid solids; same hub, pocket, bore and rotor planes as v4. Section 13 |
| 6 in stand rotors (CAD), v4 uniform hub (*superseded Dec 8 by v5: do not print*) | FreeCAD macro `DLC_6in_Rotors_v4.FCMacro` in the user's FreeCAD macro folder; project doc `claude/code/DLC_6in_Rotors.FCMacro` held v4 until Dec 8 (now v5). Outputs in `DLC_6in_stand\rotors_v4\`: `DLC_6in_Rotors_v4.FCStd` (all 10 parts), per part `<name>.step` (as installed) and `<name>_print.stl` (print orientation), `build_report.txt` | Dec 6. All 10 parts single valid solids, one hub for all designs. *Superseded:* Dec 2 build with per-design hubs, still in `DLC_6in_rotors\` (macro `DLC_6in_Rotors.FCMacro` in the macro folder); do not print those. Section 13 |
| 6 in stand nacelle and duct variants (CAD) | FreeCAD macro `DLC_6in_Nacelle.FCMacro` in the user's macro folder; copy in project doc `claude/code/DLC_6in_Nacelle.FCMacro`. Outputs in `DLC_6in_stand\nacelle\`: `DLC_6in_Nacelle.FCStd` (10 print parts laid out, plus a D0 reference assembly with motor and rotor envelopes), per part `<name>.step` (as installed, z = 0 at the motor mid-plane) and `<name>_print.stl` (print orientation), `build_report.txt` | Dec 6. All 10 parts single valid solids, all fit the P1S; zero interference with the motors, rotor hubs and rotor discs. Model runs for the duct variants: project doc `claude/code/duct_variants_6in.py`. Section 13. *Dec 20:* strut redesign (root bosses, 26 mm struts, lead window above the motor plate); section 13, "Strut FEA and redesign". *Dec 25:* mounting ears and their ribs added. Built headless in FreeCAD 1.0 in Claude's cloud workspace: all 10 parts single valid solids, all inside 256 mm, zero interference with motors, hubs and rotor discs. The four cores must be printed from it; lips and diffusers are unchanged. Section 13, "Low-cost stand (Dec 25)" |
| 6 in stand fixture: brackets, frame, bill of materials (current) | Project doc `claude/Low-Cost 6 in Stand and BOM (Dec 25 2026).md`; public copy `sources/stand-low-cost.md`. Bracket files `ear_bracket`, `corner_block`, `post_clamp_right`, `post_clamp_left` (`.step`, `_print.stl`) in `sources/cad/stand/` | Dec 25. Section 13, "Low-cost stand (Dec 25)" |
| 6 in stand print package | `DLC_6in_stand\DLC_6in_stand_print_package.zip` on the user's laptop: every part to print for the first campaign (22 parts), as `_print.stl` copies in numbered folders by print job, with a README per folder (printer, nozzle, material, settings, after-print checks) and `print_list.csv` | Dec 14. Built from `rotors_v7\`, `rotors_v6\` and `nacelle\` (STLs unchanged). Not included: ~~the stand frame, nacelle adapter and load-cell mounts, which are not designed yet~~ *Dec 25: designed; the six printed brackets and the four re-made cores still have to be added to the package*. Section 16 |
| 6 in stand CFD (OpenFOAM via CfdOF) | Scripts in `DLC_6in_stand\cfd\scripts\` (run from the FreeCAD Python console); cases in `...\cfd\cases\` (D0), `cases_G2\`, `cases_L1\`; forces in each case's `postProcessing\forces_*\0\forces.dat`; copies of the main scripts in project docs `claude/code/cfd/` (paths made user-independent) | Dec 6–7. FreeCAD 1.1.4 + CfdOF, OpenFOAM 12 (blueCFD-Core 2024-1), MS-MPI. Section 13, CFD. *Dec 14:* cases `cases_V7\` and `cases_V6\` added. On the laptop, `cfd_geometry.py` and `cfd_solve.py` were replaced by the project's rotor-variant versions and `queue_v7.py` was added; the Dec 7 versions are kept in `scripts\_dec7_backup\`. Force analysis: script `cfd\scripts\cfd_rotor_variants.py` (copy in project doc `claude/code/cfd/cfd_rotor_variants.py`; `python cfd_rotor_variants.py`). It writes `cfd\cfd_rotor_variants_summary.csv`, `cfd\cfd_rotor_variants_changes.csv` and `cfd\images\cfd_rotor_variants_D0_V6_V7.png` |
| 6 in stand CFD images and ParaView scripts | Images in `DLC_6in_stand\cfd\images\` (`lip_axial_velocity_D0_G2_L1.png`, `duct_axial_velocity_D0_G2_L1.png`, `duct_velocity_magnitude_D0_G2_L1.png`); ParaView scripts in `...\cfd\scripts\pv\` (`compare.py` loads all three cases side by side, `save2.py` re-saves the images; run from ParaView 5.11's View → Python Shell); copies in project docs `claude/code/cfd/pv/`. 3D views (Dec 7): `...\cfd\images\3d\` (cutaway, streamlines and lip close-up for D0 and L1, interactive `D0_scene.vtkjs`), made by `...\cfd\scripts\pv\view3d.py` then `export3d.py` | Dec 7. Section 13, CFD |
| 6 in stand FEA (PETG HF) | On the user's laptop in `DLC_6in_stand\cfd\fea\`: `FEA_REPORT.md`, `fea_rotor_summary.csv`, `fea_nacelle_summary.csv`, surface results for ParaView (`rotor_A_top_surface.vtu`, `rotor_B_bottom_surface.vtu`, `nacelle_D0_surface.vtu`; arrays per case: U, vonMises, maxPrincipal, Szz_layer), images in `images\`; the CFD surface pressures used as loads (`D0_walls_p.csv`, `D0_rotors_p.csv`, from `cfd\scripts\pv\export_p.py`); ParaView view `cfd\scripts\pv\fea_view.py`. *Dec 8:* v5 and v6 rotor results `rotor_A_top_v5_surface.vtu`, `rotor_B_bottom_v5_surface.vtu`, `rotor_A_top_v6_surface.vtu`, `rotor_B_bottom_v6_surface.vtu` (cases hover, 10kW, proof), views `fea_view_v5.py` (v5 next to v4) and `fea_view_v6.py` (v6 next to v5), pictures `images\v5_*`, `images\v6_*`; summaries `rotors_v5\fea_rotor_v5_summary.csv`, `rotors_v6\fea_rotor_v6_summary.csv`. Meshing and solving (gmsh + CalculiX 2.24) ran in Claude's cloud workspace. *Dec 9:* the rotor FEA scripts are in project docs `claude/code/fea/` (`fea_rotor.py`, `_helpers.py`, `run_v6.py`, `vtu_v6.py`, `crease.py` fold check, `fea_view_v6.py`); paths set by `FEA_DIR` and `STAND_DIR`. The nacelle FEA script was not kept. *Dec 20:* strut FEA of the core halves in `claude/code/fea/fea_struts.py` and `drive_struts.py` (save the second as `drive.py` beside the first; gmsh + CalculiX 2.24, about 16 GB of RAM for the modal runs); results in section 13, "Strut FEA and redesign" | Dec 7–9, Dec 20. Section 13, FEA |
| Reference website (findings by topic) | https://jasonbentley93.github.io/darpa-lift-2028-findings/ | Public, GitHub Pages, live since Nov 27. *Dec 7:* restyled as an encyclopedia article: a short main article (`content/article.md`) with an infobox, every statement footnoted to the topic page or source passage that justifies it (References and Notes at the bottom of each page), caveats moved to a Disclaimers page in the footer. Also a Baseline data page, the topic pages, document conflicts (Open Items), decision history with superseded values, changelog. A commit appears on the site within minutes, no rebuild. *Dec 9:* updated through the v6 stand rotors (test stand page section "Rotor root fillets (Dec 8)", main article, open items, decision history, disclaimers, code list; public copies of this log, the rotor macro and the FEA scripts). *Dec 14:* updated through the v7 stand rotors (test stand page section "Rotors v7 (Dec 13)" with the 2D CFD pictures and renders in `assets/img/v7/`; main article, pod baseline, open items, decision history, code list, disclaimers, baseline data; public copies of this log, the verified findings, the motor study, the v7 study `sources/stand-rotors-v7.md`, the v7 macro and the v7 code in `sources/code/v7/`; live and checked Dec 14). *Dec 14, later:* new "Test Plan" page (section 16); test stand page section "3D CFD of the v7 and v6 rotors (Dec 14)" with the force-comparison figure; main article, open items, decision history, code list, disclaimers and baseline data; public copies of this log, the v7 study, the trade study, the motor study, `README_v7.md`, `testplan_6in.py` and `cfd/cfd_rotor_variants.py`. *Dec 20:* updated with DARPA's Dec 17 DLC-2 announcement and the DLC-1 competitor lessons (section 14): mission page (rules table and a new section), open items, decision history and main article; public copies of this log and the verified findings (the log copy now also carries this row's "Dec 14, later" entry, which the Dec 14 copy had missed). *Dec 25:* updated with the strut redesign of Dec 20 and the low-cost stand: test stand page (two new sections), test plan, open items, decision history, main article, code list, disclaimers, baseline data; public copies of this log, the stand document, the nacelle macro, the strut FEA scripts and the bracket files |
| Website repo | GitHub `JasonBentley93/darpa-lift-2028-findings` (public), https://github.com/JasonBentley93/darpa-lift-2028-findings | Findings in `content/*.md`, home-page numbers in `data/baseline.json`, public copies of the project docs and code in `sources/`. How to add a finding and the commit convention (`finding:` / `decision:` / `supersede:`): `UPDATING.md`. Edits to project docs do not reach the site until committed there. The public copies leave out the Pod Explorer link, local file paths and personal handles |
| Pod Explorer web app | claude.ai artifact (private link) | 3D pod, sliders, live outputs, sweeps, rank, export. Republished Nov 19 to match the user guide |
| Pod Explorer Windows app | `PodExplorer_1_0_0_portable` (rename to .exe), held by the user | Rebuilt Nov 19, unsigned |
| Pod Explorer User Guide | `PodExplorer_User_Guide.pdf`, 111 pages, held by the user | Quick start, 13 worked examples, parameter reference, physics and hand calculations, validation, design guidance, FAQ, appendices |
| FreeCAD propeller | `DuctedFan_Propeller_4blade_CCW.FCStd` on the user's laptop | Built by macro `DuctedFanPropeller` in FreeCAD 1.1.4's user macro folder; macro source also in project doc `claude/code/DuctedFanPropeller.FCMacro` |

PDFs and the exe cannot be stored as project docs; upload them to the project on claude.ai if they should be available to every chat.

## 2. Pod baseline (per pod, 4 pods)

- Duct inner diameter 20.5 in (0.521 m); rotor tip radius R = 258.4 mm (tip gap 0.75% R ≈ 1.9 mm); hub 0.20 R = 51.7 mm.
- Exit area ratio σ = 1.10 (diffuser effectiveness 0.85); inlet lip radius 0.07 D; friction K = 0.02.
  - *Dec 7:* keep the lip at 0.07 D or larger. CFD of the 6 in nacelle (section 13) gives +15.8% power at equal thrust for a 0.03 D lip (model +5.6%). A larger lip needs the thicker duct section of verified-findings correction 15 (about 0.09 D, 1.04 kg per pod at 20.5 in).
- Loads: 225 lb payload + 55 lb aircraft = 280 lb → **70 lbf (311 N) per pod loaded hover**, 13.75 lbf (61 N) unloaded.
  - *Nov 27:* the verified-findings doc sizes at 275 lb (220 lb rule minimum + 55 lb). The pod studies use 280 lb (225 lb mission payload). At 280 lb, FM 0.80 hover is 43.2 kW electrical (38.0 kW shaft), not 42.1 kW (+2.7%).
  - *Dec 13 (section 14):* DARPA's DLC-2 page says "a 220-pound payload" and a drone "under 55 lbs." The 225 lb design payload stays (5 lb above the stated payload). The aircraft must weigh less than 55 lb, not 55.0 lb, so 55 lb in these loads is an upper bound.
  - *Dec 20 (section 14, "DLC-2 announcement of Dec 17"):* DARPA now says "under 55 lbs, excluding only the authorized payload", so the payload mount and fairing count as aircraft weight, as assumed. The requirement is 4:1: competitors must "exceed a 4:1 payload-to-weight ratio". DARPA adds that ratios could be "potentially as high as 6:1 based on DLC-1 demonstrations"; that is not a requirement. At the 225 lb design payload, 6:1 is a 37.5 lb aircraft (225 ÷ 6); the cap gives 4.09:1 (225 ÷ 55) and the current 85.5 lb estimate 2.63:1 (225 ÷ 85.5).
  - *Dec 13, latest (section 15, "Battery baseline revised"):* battery now Amprius SiCore SA88 silicon-anode Li-ion cells, 12S8P (96 cells): 11.6 kg, 3.38 kWh, 50.7 kW for 30 s; aircraft estimate 85.5 lb with the 2.75 m² wing. *Superseded the same day:* the semi-solid pack below.
  - *Dec 13 (section 15):* aircraft-level changes for the circuit course, pods unchanged: wing 2.75 m² (was 2.0 m², verified findings), battery a semi-solid 15C pack of 13.6 kg and 3.17 kWh (was high-power Li-ion, 7.9 kg), aircraft estimate 89.9 lb (was 74.6 lb). At an aircraft weight above 55 lb the hover loads above rise: at 89.9 lb, 78.7 lbf per pod and 10.7–11.7 N·m hover torque against the motor's 11.0 N·m.
- Equal-power comparison point: **10 kW shaft per pod**. ISA sea level, ρ = 1.225 kg/m³.
- Generic cambered airfoil (NACA 4412 / Clark-Y class); helical twist (constant geometric pitch).
- **Motor (proposed Nov 24, revision 2, pending bench gate, section 10):** Hobbywing C8030-160KV (Φ89.1 × 69.5 mm, 1,115 g, stock, 12S) on both rotors. Off-the-shelf only; no custom windings.
  - *Superseded:* T-Motor U13 II with a custom ≈ KV95 winding at 24S (custom windings ruled out).
- **Sub-scale test stand (Dec 2, section 13, revision 2):** 6 in duct (scale 0.293), Hobbywing XRotor 2807 1300KV on both rotors at 6S, hub 0.26 R on the stand only.
  - *Dec 13 (section 13, "Rotors v7"):* stand rotors A and B are v7, printed in Bambu PAHT-CF with a 0.4 mm hardened nozzle (H3C or P1S) and sanded; C, D, E stay v6 PETG HF.
  - *Superseded Dec 2 (user limit: duct no more than 6 in):* 0.561 scale (11.5 in duct), T-Motor AT4130 Long Shaft KV300 at 12S.

## 3. Key findings from the trade study

All of these reproduced exactly on Nov 27 (code rerun).

- Splitting blade count, pitch and chord between the top and bottom rotor changes thrust very little: 1.4% spread across the 27 conventional cases, 4.2–4.4% across all 108 (mostly the toroidal penalty). Ranks 1–10 are within 0.3%; the model cannot separate them.
- What the split does change is the RPM ratio and torque balance (trimmed bottom/top RPM ratio 0.64–1.41), which decides whether both motors can be identical.
- Toroidal rotors do not pay off inside a duct (−1 to −2.5% nominal, up to −15% pessimistic for the worst toroidal/toroidal case; −13% for the best one).
- Duct geometry matters far more than the rotor split: lip radius 0.03D → 0.13D raises duct FM 0.67 → 0.73; tip gap 3% → 0.3% R raises it 0.63 → 0.74.
  - *Dec 7, CFD at 6 in (section 13):* the lip effect is about 3× the model's (0.03 D lip: +15.8% power at equal thrust against +5.6%); a 2% R tip gap is +4.4% against +6.8%. The model's lip sensitivity is a lower bound. CFD also gives a different top/bottom split (top rotor +11% thrust and +22% torque at the model's trim). Total thrust and power agree within about 4%, which does not change the FM 0.80 rule.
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
- *Dec 7:* the practical pick's "same speed, same torque" trim (k 0.987) is a model result. CFD of the scaled pair puts 22% more torque on the top rotor at that trim, so the real balanced k may be about 1.05–1.10. The recommendation stands (both pairs still use one motor frame), but the 6 in stand's measured trim ratio should be read before any motor or pod decision that depends on the torque split. *Dec 14:* with the v7 stand rotors (thin trailing edge) the top rotor's torque excess falls to 12%, and the rough balanced k to about 1.045 (section 13, "3D CFD of the v7 and v6 rotors").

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
- *Dec 8, from the 6 in stand FEA (section 13):* on the stand rotors the blade-root/hub junction, not the blade, set the peak stress: a sharp root corner reached about 2.5–4× the blade's own stress (v4: 20.8 vs 8.0 MPa on A, 31.4 vs 7.6 MPa on B at hover), and 1.5–2.5 mm root fillets at 0.26 R halved it. The hand estimates above cover the blade only; the flight root fitting and hub (open item 3) need the same junction check, with a fillet or a gradual transition at the root.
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
  - Not yet done: FEA of the actual printed blade with insert and spar; the blade-to-hub joint design (open item 3). ~~Any change to the 6 in stand rotors (still PETG HF, section 13).~~ *Dec 13:* stand rotors A and B are now PAHT-CF, v7 (section 13); C, D, E stay PETG HF.
  - *Dec 13 (section 13, "Rotors v7"): surface finish and trailing edge.*
    - Surface: in 2D CFD (Spalart-Allmaras, fully turbulent, 0.75 R, hover angle), the flight section printed flat with 0.08 mm layers has 59% (A) and 69% (B) more section drag than the smooth design; in the BEMT model that is +4.3% hover power and -2.7% thrust at equal power. Nearly all of it is pressure drag from the layer steps. Plan a finish (sanding or a thin coat) for the flight blades, and include it in the proof-spin and fatigue specimens.
    - Trailing edge: a blade printed flat gets a trailing edge set by the layer height, not the 0.4 mm bead width (about one layer, 0.08-0.16 mm), because the edge's thickness lies in the build direction.
    - Both assume the chord lies about horizontal at the station; the twisted blade cannot be flat everywhere.
- *Superseded Dec 7:* **Flight blades: moulded carbon/epoxy**, using resin-printed moulds. Remains the fallback if the PPA-CF blades fail the fatigue tests.
- *Dec 2:* the user prints on a **Bambu Lab P1S with a 4-slot AMS** (FDM, 256 mm cube, 300 °C hotend, 100 °C bed, enclosed; stock 0.4 mm stainless nozzle, 0.2 mm optional; carbon/glass-filled filaments need the hardened hotend and extruder gear and cannot use the 0.2 mm nozzle; TPU does not feed through the AMS). Every part designed for the project must print on it (section 13: 6 in stand rotors).
  - *Dec 13 (user):* a **Bambu Lab H3C** is also available, and parts may print on either. The H3C is a 9-tool toolchanger with 350 °C hardened steel nozzles and a 65 °C actively heated chamber, launched Nov 3, 2026. It suits the carbon-filled nylons, PAHT-CF and PPA-CF, better than the P1S; Bambu's PAHT-CF data sheet asks for a 45-60 °C chamber. On the H3C a support-interface material runs from its own tool.
- Spin-test safety: shielded, nobody in the rotor plane, proof-test every blade set at 1.2–1.5× the highest RPM it will see, check duct clearance after each run (1.9 mm tip gap).
- A 3-inch toothpick prop at 40,000 RPM sees about the same pull-out stress (15 MPa) as this rotor at 4,900 RPM, but small printed props do not test bending, fatigue or the size effect of flaws at this scale. (*Nov 27:* 15 MPa holds for carbon-filled nylon, ~1,200 kg/m³; carbon/epoxy at 1,550 kg/m³ gives about 20 MPa.)
- *Dec 2 (section 13):* sub-scale blades run at full-size tip speed see the same pull-out and bending stresses as full-size blades (all stresses are unchanged under Mach scaling). Printed rectangular blades are not safe at full tip speed on the stand.

## 8. FreeCAD model (built Nov 24)

- Practical-pick **top rotor**: 4 blades, R 258.4 mm (diameter 516.8 mm), chord 59 → 36 mm, t/c 16% → 9%, pitch 25.5° at 75% R (56.8° root, 30.1° mid-span, 19.7° tip), NACA 4-digit sections (4% camber at 40%), stacked at quarter chord, CCW viewed from above, thrust toward +Z.
- One valid solid, 58.9 mm tall; exposed blade 68.8 g each in carbon/epoxy (matches the 68 g estimate).
- Hub is a placeholder: solid 51.7 mm radius × 58.9 mm cylinder with a 10 mm bore (≈ 770 g if solid carbon). It needs the motor's bolt pattern and shaft, and hollowing. *Nov 24, revision 2:* proposed motor is the Hobbywing C8030-160KV (Φ89.1 mm, 10 mm shaft; prop mount 4×M3 @ D20 + 8×M5 @ D30; motor mount 4×M5 @ D45; confirmed against Hobbywing's page Nov 27). It leaves about 7 mm of radial room inside the 103.4 mm hub. *Superseded:* U13 II (Φ100 mm, 15 mm shaft, 1.7 mm clearance).
- The macro builds a fixed solid: edit the parameters at its top and re-run.
  - Best-case top rotor: `THETA75 = 22.5`.
  - Practical-pick bottom rotor: `N_BLADES = 8`, `ROOT_CHORD = 40.0`, `TIP_CHORD = 24.0`, `THETA75 = 22.5`, `ROTATION = "CW"`.
  - Best-case bottom rotor: same but `THETA75 = 25.5`.
  - *Dec 2:* the 6 in stand rotors are built by their own macro `DLC_6in_Rotors.FCMacro` (section 13), not by this one.
  - *Dec 2, revision 2:* for the 6 in stand (section 13), scale R and chords by 0.2927 (R 75.6 mm; tapered top chord 17.6 → 10.5 mm, bottom 11.7 → 7.0 mm) and use a hub radius of 19.7 mm (0.26 R); angles and t/c are unchanged. The macro has no single scale parameter yet. *Superseded:* 0.561 scale (R 145.0 mm, hub radius 29.0 mm).

## 9. Open items and next steps

1. Choose best case vs practical pick (motor matching vs 0.6% thrust and lower top-rotor stress). *Nov 24: motor no longer forces this; recommendation is the practical pick.*
2. ~~Motor and ESC selection: torque ≈ 9.2–10.0 N·m per rotor at 10 kW, ~4,300–5,500 RPM; motor mass scales with torque (verified-findings doc).~~ *Motor proposed Nov 24 (section 10, revision 2: C8030-160KV, 12S), pending the bench gate. ESC still open:* 12S (14S-rated part), ≈ 150 A DC for minutes, ≈ 170–200 A DC for seconds, rpm and current limiting, CAN telemetry. *Nov 27:* size the ESC on phase current too (about 174–190 A at hover torque, section 10). Hobbywing recommends its XRotor Pro H200A 14S. The ESC and wiring mass budget needs redoing at 12S currents. *Superseded:* 24S ESC at ≈ 70 A continuous.
3. Hub and blade-root retention design for ~450 lbf per top blade (more with overspeed), plus FEA of the actual layup. *Dec 2:* about 520 lbf per top blade with the recommended tapered blade (section 12). *Dec 7:* the flight blades are now printed PPA-CF (section 7): about 490 lbf (2,190 N) pull-out per top blade at 10 kW, inside 520 lbf. The root carries it through a metal insert bonded and keyed into the printed blade, plus a bonded carbon-rod spar; the insert-to-hub retention, its FEA and fatigue coupons of the printed material and root joint are open. *Dec 8:* the stand FEA showed the root/hub junction governs over the blade (section 5 note); include the junction's fillet or transition in that FEA.
4. *Dec 14: section 16 lists what only this test can answer; the 6 in stand does not replace it.* Bench tests in the trade study doc, especially a single 20.5 in ducted rotor to anchor absolute FM and duct thrust share. This test is now also the motor decision gate (section 10). *Dec 2:* the sub-scale stand (section 13) is for ratio comparisons of blades and ducts; it does not replace this full-size anchor test. *Dec 7:* include the lip sweep and record each rotor's torque and the trimmed speed ratio (CFD, section 13).
5. Not modelled yet: forward flight, transition, edgewise flow in turns, crosswind, ground effect, rotor spacing, unsteady blade passage. *Dec 7:* steady CFD now covers lip separation and duct thrust share at 6 in scale for three ducts (section 13); none of the other items. The course geometry is still an assumption; DARPA calls the 2028 course "a new course design", so reuse of the 2026 lane is less certain. *Dec 13 (section 14):* DARPA now says the course will be a circuit-style closed loop with turns of no more than about 15° of bank. Forward flight, transition and the banked wing-borne turn are now the conditions that matter most; edgewise flow in tight 180° turns matters less.
6. *New Nov 24:* the control-margin requirement (1.3× thrust assumed) needs a gust and attitude simulation. *Dec 20 (section 14, DLC-1 lessons):* DLC-1 teams found autopilot and altitude hold essentially mandatory, compasses unreliable (GPS heading suggested; this aircraft draws about 1,100 A at hover power) and the empty aircraft harder to control than the loaded one. Include the unloaded hover, transition and cruise in the simulation: pods at about a fifth of loaded thrust and about 2,000 rpm, and wing loading about 9 kg/m² against 46 kg/m² loaded.
7. ~~*New Nov 24:* unloaded-leg distance conflict: the project description says 10 nm unloaded; the verified-findings rules table reads 2028 as 8 nm loaded + 2 nm unloaded.~~ *Resolved Nov 27:* DARPA's 2028 preview gives 10 nm in total, **8 nm loaded + 2 nm unloaded**. The verified-findings doc is right; the project description (10 nm unloaded, about 61 unloaded legs) needs editing on claude.ai. With 2 nm unloaded and the assumed 1,000 ft corridor that is about 12 unloaded legs. *Done Dec 2:* the project description and instructions now give 2 nm unloaded (about 12,150 ft = 2 × 6,076 ft) and about 12 unloaded legs (12,152 ft ÷ 1,000 ft); the reference website records the conflict as resolved.
8. *New Nov 27:* **re-run the lane-course mission energy** with a proper speed-profile model (section 11, item 2). *Dec 2 (section 12):* a rough quasi-steady speed-profile check is done: about 8 kWh for both legs, about 10 kWh with reserve, about 46 kg of battery at 210 Wh/kg against 7.9 kg budgeted. A full mission simulation (tilt and transition dynamics, edgewise duct losses) is still open. If the estimate holds, no ducted tilt-duct closes on a reused lane, and the course question decides whether the pod work continues.
   - *Superseded Dec 2:* "about 9 kWh with reserve, about 43 kg of battery", which carried 1.5 kWh for the unloaded leg.
   - *Dec 13 (section 14):* the lane is no longer the expected course. On a circuit flown wing-borne at 65–80 mph the loaded 8 nm takes about 0.9–1.0 kWh of cruise energy and the whole mission about 1.4–1.5 kWh (about 1.7–1.8 kWh with 20% reserve), back at the straight-course level, where hover power, not energy, sizes the battery. The 8 kWh lane figure stays as the worst case until DARPA publishes the layout. The full mission simulation is still open, now for a circuit.
   - *Dec 13, later (section 15):* a racetrack speed-profile model (`circuit_design.py`) gives, with the 2.0 m² wing, 1.80 kWh with reserve at a 365–500 m turn radius, 2.19 kWh at 250 m and 4.22 kWh at 150 m, where the 15° bank holds turns to 44 mph and the ducts carry part of the weight. The CD-1 design (2.75 m² wing) needs 1.66–2.95 kWh across 150–500 m. A tilt and transition simulation is still open.
9. *New Dec 2:* **turn thrust on the lane course.** A 25 mph turn of 15 m radius needs about 1.21× hover thrust; the proposed motor gives 1.06–1.16× at FM 0.80 (section 10). Either slower turns (about 16–21 mph) or more thrust headroom. Feeds the control-margin requirement (item 6). *Dec 13 (section 14):* on the circuit DARPA describes, turns need at most about 15° of bank: load factor 1/cos 15° = 1.035, inside the 1.06–1.16× headroom. The 1.21× turn point applies only if a lane course returns.
10. *New Dec 2:* DARPA's 2026 competitor guide has a 2.5 lb government tracker that counts as payload and stays on for the unloaded leg. If 2028 keeps it, unloaded gross is 57.5 lb, not 55 lb (14.4 lbf per pod, +4.5% thrust, about +7% hover power). Not yet in the pod numbers; check the 2028 rules. *Dec 13:* DARPA's first DLC-2 release says nothing about a tracker; still open until the rules publish. *Dec 20:* the Dec 17 announcement does not mention one either.
11. *New Dec 2:* **sub-scale stand build (section 13, revision 2: 6 in).** *Dec 25: the frame, brackets and nacelle mount are designed without machined parts, with a bill of materials (section 13, "Low-cost stand (Dec 25)"). Next: (a) buy one motor and one 80 mm load cell of each size and measure them; (b) choose the PETG for the cores, since PETG HF is discontinued; (c) run the Dec 25 nacelle macro and replace the four core STLs; (d) print the brackets and base cores; (e) work out or test whether the shield stops a burst blade; (f) have someone qualified check the design before the first powered run.* *Dec 20: before printing the cores, run the redesigned nacelle macro (struts, section 13 "Strut FEA and redesign"), check valid solids and zero interference, and replace the four core STLs in the print package; print the strut, boss, plate and shell region solid; balance every rotor to about 0.1 g·mm.* *Dec 14: first test campaign, run sheet and print package in section 16.* *Dec 13: rotors A and B are now v7 in PAHT-CF (section 13, "Rotors v7").* ~~Run the v7 macro on the laptop.~~ *Done Dec 13 (valid solids, 18.3 / 17.6 g).* Print A and B in PAHT-CF:
   - 0.4 mm hardened nozzle, 0.08 mm layers in the blade region, suction side up as in the `_print.stl` files.
   - Sand the layer steps off.
   - Proof-spin at 1.2× the highest speed run.
   - ~~Run `queue_v7.py` for the V7 and V6 3D CFD.~~ *Done Dec 14 (section 13): the v7 pair needs 3.5% less power at equal thrust than v6; CFD's balanced k for the v7 pair is about 1.045 (model 0.983).*
   - ~~Suggested first stand test: one sanded and one unsanded A/B pair on D0, to measure the printed-surface effect directly (model: about +4% power and k about 0.02 lower unsanded).~~ *Superseded Dec 14 by section 16, runs 2.1-2.4: the same v7 pair run unsanded, then sanded, which leaves out print-to-print differences.*
   - C, D, E: v6 in PETG HF as before. *Dec 14, decision open:* C's and D's 3.5% c trailing edge differs from the v7 A/B pair by about 1.6% (model) to 3.5% (3D CFD) of power. That is more than the spread the matrix compares between conventional pairs. Either rebuild C and D with the v7 edge in PAHT-CF, or keep a v6 A/B pair in PETG HF as the matrix reference (section 13, "3D CFD of the v7 and v6 rotors"). *Settled for the first campaign (section 16): the v6 A/B pair in PETG HF is the reference for the rotor-design runs, so all of them share the 3.5% c edge. Rebuilding C and D with the v7 edge stays an option for a later campaign.*

   *Dec 8 (later): print the v6 files (`rotors_v6`), not v5 or v4; v6 removes a fold in v5's fillet surface at the trailing-edge root of rotors A and D; FEA at the 10 kW equivalent 12.6 MPa (A) and 17.3 MPa (B), 17.5 / 24.6 MPa at a 1.2 × proof spin (section 13).* *Dec 8: done for the blade roots. The rotors are rebuilt as v5 with root fillets (section 13); FEA puts both junctions at or below 16 MPa at the 10 kW equivalent and 22 MPa at a 1.2 × proof spin. Print the v5 files (`rotors_v5`), not v4 (superseded later Dec 8 by v6). The pocket skirt itself is unchanged (still 2 mm); still open: a CFD re-run with the flared roots, fatigue, and a printed-part proof spin.* *Dec 7, FEA (section 13), superseded by the Dec 8 note: before printing the rotors, add root fillets and stiffen rotor B's pocket skirt; B's root/hub junction is at about the PETG HF strength at the loaded-hover equivalent, and the 22,750 rpm proof spin would break both rotors. Proof-test at 1.2 × the highest speed actually run.* ~~Model the 10 test rotors~~ *done Dec 2 (CAD and print files, section 13); Dec 6: rebuilt with one uniform hub (v4), print the v4 files, not the Dec 2 ones*; ~~design the nacelle~~ *done Dec 6: split core holding both motors, 3 lips, 3 diffusers, 2% R tip-gap core, 6 duct configurations × 25 pairs = 150 (section 13); next: measure a real 2807 (height, base, lead exit, screw depth), print the 10 nacelle parts in PETG, fit heat-set inserts, measure each core's bore at both rotor planes, design the stand bracket that bolts to the joint flange*; print them on the P1S (0.2 mm nozzle, PETG HF + Support for PLA/PETG interface), ream the bores, check the pocket on the motor bell, measure tip diameters and balance, proof-test; buy 4–6 × Hobbywing XRotor 2807 1300KV and 2 VESC-type FOC controllers (6S); ~~make the rotor-plane duct ring machined or turned so the 0.57 mm tip gap holds to about ±0.05 mm, and measure it on every build~~ *(Dec 25: dropped for cost; measure each bore and sand the rotor tips to fit)*; ~~choose the load-cell assembly~~ *Dec 2: built from COTS parts (10 kg thrust bar cell, 2 × 780 g torque cells, 3 × HX711, about $130–150; section 13 test setup); ~~design the stand frame and nacelle adapter~~ (done Dec 25, with two 5 kg and two 2 kg cells instead), then calibrate. Superseded: Tyto Series 1585 (cost)* and a single-motor torque bench to calibrate each motor's torque per amp; optionally a second build with the duct on its own load path; choose a blade material safe at full tip speed (about 15,000–19,000 rpm) or run at reduced tip speed; add boundary-layer trips. *Superseded:* 4 × AT4130 KV300 and 12S controllers for the 0.561-scale stand.
12. *New Dec 7:* **CFD follow-ups (section 13).** Optional cases: L3 (0.13 D lip, to see whether the larger lip gains more than the model's −3.3% hover power), X0 and X2, a finer mesh across the D0 tip gap, an unsteady check of the L1 lip separation. For the full-size duct: keep the lip at 0.07 D or larger, and weigh a 0.13 D lip's power gain against its duct mass once L3 and the stand have run.
13. *New Dec 13:* **DLC-2 course and rules follow-ups (section 14).** (a) Re-run the mission energy for a circuit once a radius or layout is published; (b) size the wing against the circuit's turn radius (the 2.0 m² wing is wing-borne at 280 lb only above about 68–69 mph, which needs a turn radius of about 365 m at 15° of bank); (c) read the official rules, prizes and eligibility when DARPA posts them ("over the coming weeks" as of Nov 2026) and the full special notice PDF, which could not be opened in this chat; (d) the project description on claude.ai still gives the 1,000 ft corridor and needs editing by the user; the reference website has not been updated. *Dec 13, later:* (a) and (b) done as a first pass in section 15 (radius swept 150–500 m; wing 2.75 m² covers all of it); redo with DARPA's layout when it is published. The reference website now has a "Circuit Course Design" page (section 15). *Dec 20:* (c) DARPA will release draft rules "starting in January 2027 on a rolling basis" (Dec 17 announcement, section 14); read each release against sections 14 and 15. The special notice PDF is still unread.
14. *Dec 13, latest (section 15, "Battery baseline revised"):* **battery.** *Dec 20 (section 14):* DLC-1 teams report that high-end cells, Amprius by name, can sell out months before an event; settle (a) and (b) early enough to order the cells, with spares, well before summer 2028. Baseline is now an Amprius SA88 12S8P pack (11.6 kg). Next: (a) confirm SA88 availability, price and lead time with Amprius, and get its discharge curves at 10–15C to check the 15% energy margin on a 150 m circuit; (b) ask Rincell whether the RC50T's 150 A pulse holds for 20–30 s: if it does, and DARPA's turns are 250 m or more, an RC50T 12S8P pack of 7.9 kg (aircraft 77.4 lb) flies the mission; (c) loaded hover blocks must stay under 30 s (pack continuous rating 33.8 kW against 43.2 kW hover); (d) ESC and wiring sizing against about 1,070–1,190 A; (e) watch Molicel's P70X (30C, 340 Wh/kg; no availability yet). (d) of the earlier item still stands: above 55 lb the motors lose their hover torque margin. *Superseded Dec 13, latest:* the semi-solid items below. *Dec 13 (section 15):* (a) Ask GEB (or another semi-solid supplier) for 20–30 s burst data at 20–25C on a 12S build: a confirmed 25C burst would bring the pack from 13.6 kg to about 8.1 kg on a course of 250 m radius or more. (b) The pack has to supply about 1,070–1,190 A at 12S (134–149 A per motor); ESC and wiring need sizing against that. (c) Re-check the semi-solid market before freezing the pack; all-solid-state cells (ProLogium, Ganfeng, Enpower) publish no discharge rate yet. (d) At any aircraft weight above 55 lb the motors lose their hover torque margin (section 15, weight check), so the weight problem comes before the battery choice.
15. *New Dec 20 (section 14):* **payload mount.** DARPA will provide the payload as Barbell Standard cast-iron Olympic plates. Design the mount and fairing around them (2 in centre hole); check the 225 lb stack's size against the faired drag area (0.03 m²) and the 1.0 kg mount-and-fairing budget in the verified findings, both of which count against the 55 lb. Which plate combinations make up the payload is not stated yet.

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
- *Dec 7:* CFD of the scaled pair (section 13) puts 22% more torque on the top rotor at the model's balanced k 0.986. If that holds at full size, equal torque needs k ≈ 1.05–1.10 and a top-heavy split comes with less speed offset than the model's k ≈ 0.93. The bench gate should record each rotor's torque and the trimmed k ("Pod Motor Selection Study", Dec 7 note). *Dec 14:* with the v7 stand rotors, 12% more torque on top and k ≈ 1.045 (section 13).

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
- *Dec 13 (section 14):* on the circuit DARPA now describes, the motors are near hover torque only for takeoff, transition and landing (tens of seconds per leg, as in the straight-course case), and cruise at 65–80 mph takes about 6–9 kW electrical for the whole aircraft against 43.2 kW in hover. The 14-minute thermal case applies only if a lane course returns. The control margin in hover and transition (open item 6) is unchanged.
- *Dec 13, later (section 15):* the racetrack model gives about 32 s per loaded leg above 0.7 × hover power, and at most 1.02 × weight of thrust in the 15° turns. At the estimated aircraft weight, though, the hover torque itself reaches the motor's limit: 10.2–11.1 N·m at 74.6 lb and 10.7–11.7 N·m at 89.9 lb against 11.0 N·m (torque ∝ thrust at fixed pitch).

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
6. Minor: worst toroidal pessimistic case −15%; practical pick is rank 13 on thrust alone; two flap-bending values in sections 5 and 6; DARPA holds the >55 lb FAA waiver (DLC-1 rule 3.5); 2026 rule is "less than 55 pounds", 2028 preview says "55 lbs. or less". *Dec 13:* DARPA's DLC-2 page (published Nov 23, 2026) says "under 55 lbs.", so plan on less than 55 lb (section 14).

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

## 13. Sub-scale test stand: scale and motor (Dec 2, 2026)

Purpose: a cheaper dual-rotor ducted stand for **ratio comparisons** of blade geometries and duct designs (A against B on the same stand). It does not give absolute full-size FM; open item 4's full-size 20.5 in test still anchors that.

### Revision 2 (current): 6 in duct

**Constraint from the user:** duct no more than 6 in diameter. Scale s = 6 / 20.5 = 0.2927, Mach scaling as in revision 1 (same tip speed and disk loading; thrust and power ∝ s², rpm ∝ 1/s, torque ∝ s³; blade stresses same as full size). R = 75.6 mm, tip gap 0.75% R = 0.57 mm. Runs: `claude/code/stand_6in.py` (and `subscale.py --rank`).

**Per-rotor requirement** (practical pick, torque balanced, hub 0.26 R; FM 0.80 band: torque ×1.20–1.31, rpm ×1.00–1.095):

| Point | Model | FM 0.80 sizing | Shaft power per rotor (model) | Re75 top / bottom |
|---|---|---|---|---|
| Loaded hover (70 lbf-equivalent, 26.7 N per pod) | 0.201 N·m @ 15,230 rpm | 0.242–0.265 N·m @ 15,230–16,680 rpm | 321 W (about 420 W at FM 0.80) | 83k / 55k |
| 10 kW-equivalent (858 W per pod) | 0.245 N·m @ 16,780 rpm | — | 429 W | 92k / 61k |
| 1.21× turn (open item 9; lane course assumed) | 0.244 N·m @ 16,720 rpm | 0.292–0.320 N·m @ up to 18,310 rpm | 427 W | — |
| 1.3× control | 0.262 N·m @ 17,320 rpm | 0.314–0.344 N·m @ up to 18,960 rpm | 475 W | 95k / 63k |
| Unloaded hover (13.75 lbf-equivalent) | 0.040 N·m @ 6,800 rpm | 0.048–0.052 N·m @ up to 7,450 rpm | 28 W | 37k / 24k |

**Hub: 0.26 R (39.3 mm) on the stand, not the baseline 0.20 R (30.3 mm).** A 0.20 R hub takes a motor of at most about 26 mm (at the full-size 0.862 motor-to-hub ratio). The motors that size or a little larger (22xx/23xx FPV class) reach about 0.18–0.20 N·m at their rated peaks (Velox V2306 V3 1750KV: 34.9 A for 60 s; F60 Pro V 1750KV: 40.5 A for 10 s; torque per amp 0.92 × 9.549 / KV), short of the 0.24–0.27 N·m hover requirement. Model cost of 0.26 R: +1.1% hover power (638 vs 631 W per pod), the same for every geometry, so ratio comparisons are not affected; hub crowding of the 8-blade bottom rotor is eased.

**Motor: Hobbywing XRotor 2807 1300KV, both rotors, 6S.**
- Φ34 × 20.5 mm, 59 g, 12N14P, 53.8 mΩ, 4–6S, D5 + M5 shaft, Φ19 mm 4 × M3 mount. Maximum 56.7 A / 1,361 W at 6S (20,611 rpm on HQ7×4×3), with full-load runs limited to about 9–14 s; rated continuous output 190 W (Hobbywing datasheet, checked Dec 2). About $25 each.
- Hobbywing gives no torque column. Estimated torque per amp 0.92 × 9.549 / 1300 = 0.0068 N·m/A (0.92 is the measured-to-theory ratio of both the C8030 and the AT4130), so maximum ≈ 0.38 N·m at 56.7 A.
- Headroom: 1.45–1.59× at FM 0.80, 1.90× at model FM (flight motor: 1.06–1.16× / 1.39×). Hover needs about 36–39 A phase. Flight-motor cap to emulate in the controller: 11.0 × s³ = 0.276 N·m, about 41 A.
- Speed: 28,900 rpm no-load at 22.2 V; Hobbywing's data reach 18,360 rpm at 80% throttle and 20,610 rpm at 100% on a 7 in prop, which covers the 18,960 rpm control point.
- Analog of the C8030-160KV: same maker, outrunner, stock winding, 12N14P class; KV × V scaled (160 KV at 12S ↔ 547 KV at 12S ↔ about 1,090 KV at 6S; the 2812 1100KV is the exact match but slower at full load). Two 20.5 mm motors back to back plus a bulkhead put the rotors about 0.28–0.30 D apart (D = 151 mm), close to full size (0.28 D). *Superseded Dec 6 by the nacelle CAD:* the rotor hubs fit over the motor bells, so the rotor planes sit 48.6 mm apart = 0.32 D (section 13, nacelle). Motor-to-hub ratio 34 / 39.3 = 0.865 (full size 0.862).
- **Weak point: heat.** Hover shaft power (about 420 W) is about 2.2× the 190 W continuous rating. Run test points of about 10–20 s with cool-downs and log motor temperature. The 15-minute thermal question stays with the full-size bench. If heat limits testing, the XRotor 2812 1100KV (same Φ34 frame, longer stator, 43.6 mΩ) is the next step; it was not checked against test data.
- Rejected at 6 in: 22xx/23xx FPV motors (above), and anything larger than about Φ34 (needs a hub above about 0.26 R).

**Controller:** VESC-based FOC controller as in revision 1 (Flipsky 75100 works at 6S; 150,000 ERPM limit = 21,400 rpm with 7 pole pairs, above the 18,960 rpm control point). About 570 W electrical per rotor in hover at an assumed 0.75 motor-plus-controller efficiency, about 1.2 kW per stand: a 24 V, 60 A supply or a 6S pack.

**Test setup (user, Dec 2): one nacelle fixed to a strain-gauge (load-cell) assembly; static only, no hovering or translation.**
- The aerodynamic operating points are unchanged (a static stand is the hover condition). "Loaded hover", "unloaded hover", "10 kW-equivalent", "1.21× turn" and "1.3× control" are thrust set points on the stand, not flight requirements. Control and turn headroom are no longer needed for the stand to work; they remain optional test points.
- The motor choice and the 0.26 R hub stand: the hover-equivalent torque alone (0.24–0.27 N·m) rules out the 22xx/23xx class, and the 2807's margin (≈ 0.38 N·m) covers the FM uncertainty (bench gate) and lets the stand reach the 1.3× point. Mass no longer matters; diameter does. Run time per point is set by motor heat (10–20 s points).
- Load ranges for the load-cell assembly (estimates): thrust 26.7 N (6.0 lbf) at the loaded-hover equivalent, 32.5 N at the 10 kW equivalent, up to 39–42 N at the motor's torque limit at FM 0.80 and about 51 N (11.4 lbf) at model FM (T ∝ Q at fixed pitch: 26.7 × 0.383 / Q_hover). Per-rotor torque up to about 0.38 N·m; net reaction torque about 0 when trimmed, but ±0.38 N·m if one motor runs alone (start-up, fault). Resolution: 1% of hover thrust is 0.27 N and 1% of rotor torque is about 2.5 mN·m.
- Torque trim on the stand: the net yaw torque on the load cell is Q_top − Q_bottom, so trim the rpm ratio to zero net torque (the stand analogue of the full-size torque balance). Per-rotor torque then follows from shaft power: Q = P_shaft / (Ω_top + Ω_bottom), with P_shaft from controller current and a torque-per-amp calibration of each motor on a separate single-motor torque bench.
- **Load-cell assembly: superseded Dec 25 by "Low-cost stand (Dec 25)" below.** The Dec 2 layout put all of the thrust sideways through the two 780 g torque cells (51 N ÷ 2 = 25.5 N each against 7.65 N rated), and at ±50 mm they sat inside the duct wall (r 76.2–80.2 mm). It also needed an adapter ring and yoke. Kept for the record:
- *Superseded Dec 25:* **Load-cell assembly (Dec 2, revision 2): built from individual COTS parts, about US$130–150** (the user ruled out about $1,000 for a turnkey stand).
  - Thrust: 1 × SparkFun TAL220 straight-bar load cell, 10 kg (SEN-13329), mounted upright and cantilevered from the base so horizontal thrust bends it while the nacelle weight runs along its length. Repeatability 0.05% FS = 0.049 N (0.18% of the 26.7 N hover-equivalent; 0.9% of the 5.2 N unloaded-equivalent). Range 98 N against at most 51 N.
  - Torque: 2 × Phidgets CZL611CD micro load cells, 780 g (repeatability ±0.39 g), placed above and below the thrust axis at ±50 mm with their sensing direction tangential, so the nacelle weight does not load their sensing axis. One rotor alone (0.38 N·m) gives 3.8 N (387 g) per cell; net-torque repeatability about √2 × 3.8 mN × 0.05 m ≈ 0.27 mN·m.
  - Electronics: 3 × HX711 amplifier boards (SparkFun SEN-13879 or Adafruit 5974; 24-bit, 10 or 80 samples/s; use 10 for mean loads), one Arduino-class board streaming to a laptop; motor current, voltage, power and rpm from the VESC logs (no stand power channel needed).
  - Frame: 2020 aluminium extrusion base and P1S-printed PETG plates and nacelle adapter (100% infill); load cells clamped only at their ends with spacers; mechanical over-travel stops to protect the cells.
  - Calibration: hang known weights over a pulley for thrust and from a lever arm for torque; fit a 2 × 3 matrix (thrust, torque from the three cells) to remove cross-talk; tare every session.
  - Dynamics: with a 0.6 kg nacelle and adapter, the thrust-axis mode is roughly 120–145 Hz (bar-cell deflection assumed 0.2–0.3 mm at 10 kg). Loaded-hover points (1/rev 254–278 Hz) sit well above it; unloaded-equivalent points (1/rev about 113 Hz) are near it. Tap-test, balance the rotors, and do not dwell near the mode.
  - *Superseded Dec 2 (cost):* revision 1 below, Tyto Series 1585.
- *Revision 1 (superseded Dec 2, cost):* **Tyto Robotics Series 1585** (COTS, thrust ±5 kgf = ±49 N and torque ±2 N·m, each to 0.5% of reading ± 0.001 kgf / ± 0.001 N·m; 50 V, 55 A continuous / 60 A burst on one power channel; electrical RPM to 190k eRPM plus an optical probe to 30,000 rpm; load sampling 50–80 Hz; bundle listed at US$1,075 but shown sold out, so get a quote).
  - Fit to our loads: hover-equivalent 26.7 N (±0.14 N, 0.5%), 10 kW-equivalent 32.5 N, motor limit at FM 0.80 39–42 N, all inside 49 N. Only the motor-limit point at model FM (about 51 N) exceeds it: set a 45 N (4.6 kgf) software cut-off. Net torque near zero is read to about ±1 mN·m, which is what the torque trim needs; one rotor alone (±0.38 N·m) is well inside 2 N·m.
  - Electrical: route one motor's supply through the stand's power channel (about 26 A DC per motor in hover; both together would exceed 55 A at the higher points) and log both motors from the VESC controllers (current, power, rpm). Optical probe on one rotor as an rpm cross-check.
  - Mounting: the stand takes motors on a plate (M2–M4 screws, up to 56 mm spacing), so the nacelle needs an adapter that holds it by the duct or centre body, keeps the inlet and exit clear, and puts its centre of gravity close to the load cells (nacelle roughly 0.4 kg; with the thrust axis horizontal its weight bends the load path). Tare every session.
  - 50–80 Hz sampling gives mean loads only, as planned; 1/rev and blade-passing loads are not resolved.
  - **Precision alternative: ATI Mini40, SI-20-1 calibration** (6-axis: Fz ±60 N at 1/100 N, Tz ±1 N·m at 1/8,000 N·m, Fx/Fy ±20 N, Tx/Ty ±1 N·m; 40 mm × 12.2 mm, 50 g; resonance 3,200 Hz Fx/Fy/Tz and 4,900 Hz Fz/Tx/Ty unloaded). About 10× finer resolution and side-load/imbalance data, but quote-only, needs a separate DAQ and has no power or rpm measurement. Keep the nacelle weight moment well under its 1 N·m Tx/Ty range.
  - Rejected: Tyto Flight Stand 15 (±15 kgf; the Standard version's ±0.15 kgf = ±1.5 N is 5.5% of the hover-equivalent thrust; the Pro is 0.5% of reading but far over-ranged and costly) and Series 1780 (75 kgf). Their coaxial kits put each motor on its own stand, which does not fit back-to-back motors inside one duct.
- Thrust split: one load path measures total thrust only. Measuring the duct's share (model: 48%) needs the duct and the centre body on separate load paths; worth a second build because it anchors the model's duct-thrust share.
- Excitation: 1/rev 113 Hz (unloaded-equivalent, 6,800 rpm) to 316 Hz (1.3×, 18,960 rpm); hover-equivalent 1/rev 254–278 Hz, top-rotor blade passing (4/rev) about 1,000–1,110 Hz, bottom (8/rev) about 2,000–2,200 Hz. Find the mounted stand's natural frequencies by tap test, keep test points out of ±10% of them, and average over many revolutions (mean loads only).
- Installation: aim the thrust axis horizontally (or keep the exit at least 5 D, 0.76 m, from the floor) with about 10 D (1.5 m) of clear path behind the exit and about 5 D around the inlet, so room recirculation and ground effect do not bias the results; keep the setup identical between geometries.

**Test matrix (Dec 2): 5 rotor designs, 5 × 5 = 25 top/bottom pairs** (`claude/code/testplan_6in.py`; hub 0.26 R, tip gap 0.75% R, sea level; conventional designs run with the rectangular-equivalent chord of the tapered blade).

Each design is built in both hands (CCW for top, CW for bottom): 10 rotors plus spares. Conventional blades use the recommended taper 0.6, 16% → 9% thickness, helical twist, NACA 4-digit 4% camber, same thrust-weighted solidity as the listed chord (root 1.385 c, tip 0.830 c). R = 75.6 mm, hub radius 19.7 mm.

| Design | Blades | θ75 | Chord (rect.-equivalent) | Tapered root → tip | Tests |
|---|---|---|---|---|---|
| A | 4 | 25.5° | 0.168 R = 12.7 mm | 17.6 → 10.5 mm | Practical-pick top rotor (baseline) |
| B | 8 | 22.5° | 0.112 R = 8.5 mm | 11.7 → 7.0 mm | Practical-pick bottom rotor (baseline) |
| C | 6 | 24.0° | 0.140 R = 10.6 mm | 14.7 → 8.8 mm | Trade-study reference ("equal" split) |
| D | 4 | 28.5° | 0.168 R = 12.7 mm | 17.6 → 10.5 mm | High pitch / lower tip speed (A + 3°); bottom-rotor stall |
| E | 3 closed loops (6 segments) | 24.0° | 0.140 R = 10.6 mm, constant | — | Toroidal in a duct (model −1% to −15%) |

Model results at the loaded-hover equivalent (26.7 N per nacelle) and the 10 kW equivalent (858 W), reference pair A/B:
- All 25 pairs trim within the motor: top rpm 13,900–16,100 (≤ 17,600 with the FM 0.80 rpm factor, limit about 21,000), torque per rotor 0.200–0.220 N·m model and ≤ 0.289 N·m at FM 0.80 (limit ≈ 0.383 N·m).
- Trimmed bottom/top rpm ratio k 0.81–1.09 (D on top 1.04–1.09; D on the bottom 0.81–0.85). This 30% spread is large and directly measurable (trim to zero net torque, read both rpm): the main model check the stand can deliver.
- Thrust at equal power for conventional pairs within −1.1% to +1.1% of A/B; hover power −1.3% to +1.8%. These are below the model's resolution and, at 6 in, below what the stand can resolve with confidence (Reynolds number, ≈ 1% per 0.1 mm of tip gap). Do not rank conventional pairs on thrust alone.
- D on the bottom stalls 22–25% of the bottom span in the model (D/D also 14% of the top span); A on the bottom 11–14%. Measured thrust and torque at these pairs show whether the low-Reynolds stall model holds.
- Toroidal E: −0.6% to −2.6% nominal, band +0.5% to −6% when paired, −0.7% to −15.6% for E/E. Large enough to measure.
- Duct share 0.48 for every pair (one load path cannot measure it; section 13 test setup).

Per pair: trim to zero net torque at (1) the unloaded-hover equivalent (5.2 N), (2) the loaded-hover equivalent (26.7 N), (3) the 10 kW equivalent (858 W shaft); optional 1.21× and 1.3× bursts; on A/B, C/C and the D pairs also a k sweep (±10%) at the loaded-hover equivalent. Points of 10–20 s (motor heat). Repeat A/B after every 5 pairs (≈ 30 runs) and normalize each pair to the bracketing A/B runs. Set points by tip speed and thrust coefficient, so tests at altitude (5,000 ft: ρ ≈ 1.056 kg/m³) keep the same rpm, with thrust and Reynolds number about 14% lower.

**Rotor CAD and printing (Dec 2; hubs superseded Dec 6 by v4 below).** All 10 rotors (A–E, CCW top and CW bottom) are modelled by `DLC_6in_Rotors.FCMacro` and were built and checked in FreeCAD 1.1.4 on the user's laptop: every part is one valid solid.

| Part | Mass (PETG, solid) | Hub length | Motor pocket depth | Web on shaft | Nut counterbore |
|---|---|---|---|---|---|
| A top / bottom | 20.4 / 20.2 g | 16.6 mm | 9.0 mm | 7.6 mm | 0.6 mm |
| B top / bottom | 17.4 / 17.5 g | 11.2 mm | 4.2 mm | 7.0 mm | — |
| C top / bottom | 19.5 / 19.0 g | 13.9 mm | 6.9 mm | 7.0 mm | — |
| D top / bottom | 20.9 / 21.3 g | 17.1 mm | 9.0 mm | 8.1 mm | 1.1 mm |
| E top / bottom | 16.4 / 16.4 g | 10.4 mm | 3.4 mm | 7.0 mm | — |

- Geometry: tip radius 75.63 mm (0.57 mm gap in the 6.00 in duct); blades lofted 1 mm past the tip and trimmed by the tip cylinder, so the tip face follows the duct wall; hub 0.26 R (39.3 mm). Toroid E: three teardrop loops, sections normal to the loop centre line, the cambered section morphing to its mirror and the pitch going θ → 0 → −θ over the outer 10% of the loop (apex at r = 70.3 mm), so both arms keep the leading edge forward and up.
- XRotor 2807 interface: 5.20 mm bore (ream to a slip fit on the D5 shaft); Φ35.3 mm motor pocket over the Φ34 bell (about 0.5 mm radial clearance after FDM shrink), at most 9 mm deep; 7 mm of hub clamped on the shaft, leaving 8 mm of the 15 mm shaft for an M5 nyloc nut, with a Φ10.5 mm counterbore where the hub is thicker. The top rotor's pocket faces −Z (motor below), the bottom rotor's faces +Z (motor above); thrust is +Z for both. Check the rotating bell height against the 9 mm skirt and the bell-top shape on the actual motor.
- FDM rules (P1S): blunt trailing edge 3.5% of chord (0.25 mm at the B tip to 0.61 mm at the A/D root) on the conventional blades; the toroid keeps a sharp (closed) trailing edge, which the slicer prints at its minimum line width. Thinnest section: B tip, 0.71 mm. Built for a **0.2 mm nozzle** (Bambu's optional stainless 0.2 mm hotend; PLA, PETG, ABS and ASA only). With the stock 0.4 mm nozzle the trailing edges print about 0.35–0.4 mm wide (Arachne), thicker than designed on B, C and E.
- Materials and AMS slots: rotor in **PETG HF**, solid (100% infill); **Support for PLA/PETG** (or PLA Basic) as the support **interface only**, from a second AMS slot (Bambu's documented PETG HF pairing; PETG and PLA do not bond, so the blade undersides come off clean). Third slot optional: a second PETG colour to mark top and bottom sets. Do not mix structural materials within a rotor: the blade root carries the highest stress and dissimilar filaments bond poorly. If the motor bell runs above about 70 °C, reprint the hubs' worst cases in ASA. Carbon-filled filaments do not suit these blades (no 0.2 mm nozzle, hardened hotend needed); keep them for stiff stand parts later.
- Print files: STLs come out in print orientation, flat hub face on the bed and the motor pocket facing up (no bridge over the pocket); blades need tree supports underneath with the interface material.
- Blade stress in PETG at the 10 kW-equivalent point (tip speed about 133 m/s, same as full size): pull-out about 4.7 MPa (the 5.8 / 5.6 MPa carbon values × 1,270 / 1,550 density), aerodynamic bending 8.2 MPa top-position and 13 MPa bottom-position designs (section 6, tapered thick-root), about 18 MPa combined on the bottom blades, rising about 30% at the 1.3× point. That is a large fraction of typical printed PETG strength, and fatigue at 250–320 Hz is the real limit: shield the stand, proof-test every rotor at 1.2× its highest test rpm, inspect roots between sessions, and start at reduced rpm. Toroid E stresses have not been estimated. *Dec 7, FEA (section 13):* the blades carry 8–16 MPa, but the blade-root/hub junction is higher: rotor B (roots on the 2 mm pocket skirt) peaks at about 31 MPa at the loaded-hover equivalent and 38 MPa at 10 kW, against 34 MPa X-Y strength. *Dec 8:* the v5 root fillets bring those to 12.9 and 15.6 MPa (section 13, v5); v6, which replaced v5 the same day, gives 14.3 and 17.3 MPa.
- After printing: ream the bore, check the pocket on the bell, measure the tip diameter (target 151.27 mm; record the actual tip gap, about 1% power per 0.1 mm), and balance statically (16–21 g rotors at up to about 19,000 rpm).

**Rotor hub v4 (Dec 6; hub dimensions still current, blade roots superseded Dec 8 by v5 and then v6 below): one hub for every design.** The Dec 2 hubs followed each blade root, so hub length (10.4–17.1 mm), pocket depth (3.4–9 mm) and nut counterbore varied by design, and each design would have put its rotor plane at a different height in the duct. v4 gives all ten rotors the envelope of the five roots (D deepest at −11.3 mm, E highest at +4.3 mm) plus 1 mm each end:
- Hub z −12.30 to +5.30 mm about the rotor plane (17.6 mm long), Φ39.3 mm; motor pocket Φ35.3 × 9.0 mm; web on the shaft 8.6 mm; Φ10.5 nut counterbore 1.6 mm deep. Bore 5.20 mm (ream to fit).
- The rotor planes now sit at the same place in the nacelle for every pair, so a duct or rotor swap changes only that factor.
- Built Dec 6 (`DLC_6in_Rotors_v4.FCMacro`, FreeCAD 1.1.4 on the user's laptop): all 10 parts single valid solids. Mass (PETG, solid): A 21.7 g, B 21.1–21.2 g, C 21.9–22.4 g, D 21.6–22.0 g, E 20.3 g (about 1–4 g more than Dec 2 from the longer hubs). Toroid loop apex unchanged at r = 70.3 mm.
- *Superseded:* the Dec 2 per-design hub table above (do not print the Dec 2 files).

**Nacelle (Dec 6): two motors back to back in a split, modular duct** (`DLC_6in_Nacelle.FCMacro`; built and checked in FreeCAD 1.1.4 on the user's laptop). z = 0 is the joint between the two motor bases; thrust is +z.

Axial stack (mm), from the joint outward on each side: 4.0 motor plate + 20.5 motor (base to bell top) + rotor hub seated on the bell (pocket floor 3.30 mm below the top rotor plane, 3.70 mm below the bottom one, because the hub is not symmetric about the rotor plane):
- Top rotor plane z = 4.0 + 20.5 + 3.30 = **+27.80**; bottom rotor plane z = −(4.0 + 20.5 − 3.70) = **−20.80**. Spacing **48.6 mm = 0.32 D** (full size 0.28 D; spacing is not in the model, section 9 item 5).
- Rotor hubs span z +15.5 to +33.1 and −15.5 to −33.1. The static centre-body shell (Φ39.3 / Φ36.0, 1 mm radial clearance to the Φ34 bell) stops at |z| = 15.0: 0.5 mm axial gap to each spinning hub.
- Struts span |z| ≤ 11; the nearest blade-root point is at |z| = 16.5, so 5.5 mm clearance on both sides. *Dec 20 (strut redesign):* struts span |z| ≤ 13 (3.5 mm clearance) and the root bosses |z| ≤ 14, 1.5 mm below the spinning hub's face (the shell is 0.5 mm from it).
- D0 reference assembly check in FreeCAD: interference volume 0.00 mm³ with both motor envelopes (Φ34 × 20.5), both rotor-hub envelopes and both rotor discs (r = 75.63 mm at the rotor planes). Overall height 158.4 mm, OD 195.1 mm with the D0 lip.

Core (one per half, split at z = 0; printed joint face down):
- Duct wall: bore Φ152.4 (tip gap 0.57 mm, 0.75% R), wall 4.0 mm (OD 160.4). Runs 15 mm past each rotor plane: top half 0 to +42.8, bottom half 0 to −35.8, then a 2 × 2 mm tongue (rabbet) that keeps the bore continuous into the lip or diffuser.
- Motor plate Φ39.3 × 4.0 mm: 8 × Φ3.4 holes on Φ19 at 45° steps with 90° countersinks on the joint face (M3 countersunk screws go in from the joint side before the halves are joined), so the motor can be clocked in 45° steps to put its leads at the wire strut; Φ10 centre hole for the shaft end.
- Three elliptical struts at 0°, 120°, 240°: 22 mm axial chord (11 mm per half) × 7 mm thick, r 18.5 to 79.7 mm, no camber (stators between counter-rotating rotors). *Dec 20:* 26 mm chord (13 mm per half), and a root boss on every strut: 21 mm wide and 14 mm tall per half from the shell out to r 24, tapering into the strut by r 36 (section 13, "Strut FEA and redesign").
- Wiring: each motor's three 18 AWG leads leave the motor base through a 16 mm wide × 12 mm tall window in the shell (top half at 0°, bottom half at 120°; covers ±26° of lead position) and run outward in a 3 × 8 mm channel in that strut, cut half into each joint face (3 × Φ2.2 mm silicone leads stacked), out through the duct wall and joint flange at r = 94 mm. In the half with the window, that strut is open at its root, so each centre-body half hangs on two full struts plus the joint. *Superseded Dec 20:* that open root makes each motor's support one-sided and about 7× too flexible (section 13, "Strut FEA and redesign"). The window now starts on top of the motor plate (the plate stays whole apart from the 3 mm lead slot) and sits inside the strut's root boss (2.5 mm side walls, 2 mm roof), so every strut stays attached; the leads drop from the window through the slot into the joint-face channel.
- Joint flange Φ188 × 6 mm per half: 6 × Φ4.4 bolt holes on r = 88 mm at 30° + 60° k (M4 through bolts; the same bolts hold the stand bracket), 3 × Φ3.05 × 5 mm dowel holes at 60°, 180°, 300°. *Dec 25:* the stand no longer uses these bolts. Each half has two ears at 90° and 270° (72 mm wide, 6 mm thick, out to r 118; 2 × Φ4.4 holes each at 108 mm, ±28 mm) with four 4 mm ribs to the duct wall; a core half is now 188 × 236 mm.
- End flange Φ180 × 6 mm with a 45° chamfer underneath (no supports): 6 × Φ3.4 holes on r = 85 mm at 60° k, Φ6.5 × 12 mm screw-head seats from below (M3 × 12 socket heads driven from the core side with an L-key).
- **G2 core (tip-gap variant):** same as baseline except the bore is Φ154.29 (gap 1.51 mm = 2% R) from the joint to 6 mm past each rotor plane, tapering back to Φ152.4 at the core ends over 9 mm (about 6°), so the lips and diffusers fit both cores. Changing to G2 means moving both motors to the second core.

Lips (bolt on top of the top core; printed mating face down): semicircular nose of radius r on a 7 mm flange (Φ180, recess for the tongue, 6 × M3 heat-set inserts Φ4.0 × 6.5 mm). Wall thickness under the nose = 2r.

| Lip | r / D | r (mm) | OD (mm) | Height (mm) | Mass, solid PETG |
|---|---|---|---|---|---|
| L1 | 0.03 | 4.57 | 180 | 11.6 | 82 g |
| **D0 (baseline)** | 0.07 | 10.67 | 195.1 | 17.7 | 224 g |
| L3 | 0.13 | 19.81 | 231.6 | 26.8 | 681 g |

Diffusers (bolt under the bottom core; printed mating face down, flaring upward): 60 mm cone from the core end, 2.5 mm wall, same flange and inserts as the lips. Exit diameter = 152.4 × √σ; half-angle = atan((R_exit − 76.2) / 60).

| Diffuser | σ (exit / duct area) | Exit Φ (mm) | Half-angle | Mass, solid PETG |
|---|---|---|---|---|
| X0 | 1.00 (straight extension) | 152.4 | 0° | 188 g |
| **D0 (baseline)** | 1.10 | 159.8 | 3.5° | 185 g |
| X2 | 1.25 | 170.4 | 8.5° | 182 g |

Print parts: 4 core halves (Φ188 × 45 / 38 mm, 219–254 g solid each), 3 lips, 3 diffusers: 10 parts, all inside 256 mm (largest L3, Φ232 × 27 mm). PETG (Basic or HF), 0.4 mm nozzle, one material, no supports: every part prints with its mating face on the bed (countersinks, dowel holes, insert holes and wire channels open onto the bed; the end flange has a 45° chamfer). Slicer masses with sparse infill will be well below the solid figures. Printed bores will not hold the ±0.05 mm tip-gap tolerance asked for above: measure each core's bore at both rotor planes, record the actual gap for every run (about 1% power per 0.1 mm), and sand or replace a core that is out of round; comparisons within one core are unaffected.

Hardware (per nacelle): 6 × M4 × 20 socket head + nuts and washers (longer where the stand bracket is clamped in), 3 × Φ3 × 10 mm steel dowels, 8 × M3 × 8 countersunk (ISO 10642; 4 per motor, about 4 mm into the motor: check the motor's maximum screw depth), 12 × M3 × 12 socket head, 36 × M3 heat-set inserts (6 per module × 6 modules), 2 × M5 nyloc nuts for the rotors.

**Measure on a real XRotor 2807 before printing the cores:** motor height (20.5 mm assumed), height of the stationary base (the shell covers the motor up to 11 mm above the plate; the rotor skirt covers the top 9 mm of the bell), lead exit height and angle relative to the mount holes (window assumed at 0–12 mm above the plate), mount screw depth.

**Duct variants (Dec 6): one change at a time from the practical baseline D0** (lip 0.07 D, σ 1.10, gap 0.75% R). Model: `claude/code/duct_variants_6in.py` (coax_duct_model.py unchanged; diffuser efficiency 0.85, friction K 0.02; rotor tip radius fixed at 75.63 mm because the rotors are shared). Changes relative to D0 for 6 pairs (A/B, C/C, D/B, A/D, B/A, E/E); hover power at the loaded-hover equivalent (26.7 N), thrust at the 10 kW equivalent (858 W):

| Duct | What changes | Hover power vs D0 | Thrust at 858 W vs D0 | Duct share (A/B; D0 0.481) |
|---|---|---|---|---|
| L1 | lip 0.03 D | +5.6% to +6.6% | −3.6% to −4.0% | 0.451 |
| L3 | lip 0.13 D | −3.3% to −3.5% | +2.3% to +2.7% | 0.500 |
| X0 | no diffusion (σ 1.00) | −0.4% to +1.2% | −0.8% to +0.3% | 0.460 |
| X2 | σ 1.25 | +0.1% to +1.5% | −1.0% to −0.1% | 0.506 |
| G2 | tip gap 2% R | +6.5% to +7.0% | −4.1% to −4.4% | 0.481 |

D0 hover power 631–664 W per nacelle (E/E highest). Notes:
- Lip and tip-gap effects (3–7%) are well above the stand's resolution. The model's diffuser effects are within about ±1.5%, near the model's resolution and the stand's, and slightly against diffusion with fixed-pitch rotors: in the model a diffuser moves thrust from the rotors to the duct (share 0.46 → 0.51) rather than adding total thrust. They are tested anyway because the model's diffuser treatment is the crudest part of the duct model (constant 0.85 efficiency, no separation), so the bench is the real check; measuring the duct share itself needs the split load path (section 13 test setup).
- σ 1.35 (11.6° half-angle) was run but not built: +1.1% to +3.0% hover power, with a risk of separation over 60 mm. Add it only if X2 shows a measurable trend.
- All changes are within one duct module except G2 (second core; motors move).

*(Dec 14: the first campaign runs 13 configurations in 23 runs instead; section 16. The full matrix below stays available.)* **Test count: 6 ducts × 25 rotor pairs = 150 configurations**, plus A/B repeats after every 5 pairs (about 30 more runs, 180 in all), 3 trim points each (unloaded-hover, loaded-hover and 10 kW equivalents, 10–20 s each). Suggested order: all 25 pairs on D0 first; then lip and diffuser swaps (6 screws each) with the rotor pair held, so each swap is a short series; G2 last, since it needs both motors moved. Normalize every run to the bracketing A/B runs on the same core.

**What a 6 in stand costs in fidelity (all stated with the model's limits):**
- **Reynolds number:** 83k / 55k in loaded hover (full size 285k / 187k). Model ranking check: Spearman 0.888 against full size (0.958 at 0.561 scale), largest change in thrust ratio to the practical pick 0.60 points. The model has no laminar separation bubble, so the real effect is larger, mainly on airfoil section and thickness comparisons; planform, pitch, blade-count and duct comparisons hold up better. Add boundary-layer trips near the leading edge and re-check any result that will drive a full-size decision at a larger scale or at full size.
- **Tip gap:** 0.57 mm. In the model, 0.57 → 0.99 mm raises hover power by 4.1% (about 1% per 0.1 mm), more than the 1.4% thrust spread between the 27 conventional rotor pairs. ~~Hold the gap to about ±0.05 mm (machined or turned rotor-plane ring) and measure it on every build.~~ *Dec 25:* no machined ring (cost). Measure each printed bore at both rotor planes, sand the rotor tips to fit it, and record the gap on every build.
- **Blades:** tapered top chord 17.6 → 10.5 mm, bottom 11.7 → 7.0 mm (tip about 0.6 mm thick at 9%). At full tip speed (about 15,000–19,000 rpm) they see full-size stresses (tapered thick-root: 5.8 MPa pull-out, 13 MPa bending). Shield the stand, proof-test every set, or run at reduced tip speed (stress and Re both fall).
- **Unloaded leg:** Re 37k / 24k, so unloaded-leg results from the stand are qualitative only. The motor has no problem at 0.05 N·m.
- **Turns and transitions:** the 1.21× turn point (0.29–0.32 N·m) is inside the motor's maximum, in short bursts; it depends on the assumed lane course. A static stand does not test tilt, transition or edgewise flow.

**CFD of the 6 in nacelle (Dec 6–7, 2026; all three cases done).** Purpose: an independent check of the BEMT model's duct thrust share, rotor thrust split and duct-variant deltas before printing. It is a model-to-model check at fixed rpm; it does not replace the bench, and absolute power for sizing stays on FM 0.80.

- Tools: FreeCAD 1.1.4 + CfdOF driving OpenFOAM 12 (blueCFD-Core 2024-1, `foamRun -solver incompressibleFluid`), MS-MPI, 12 cores on the user's laptop. L1's first solve was killed at iteration 60 when the laptop restarted overnight; it was rerun from the start.
- Geometry: the nacelle macro's assembly (core, lip, σ 1.10 diffuser, three struts, static centre body Φ39.3 × 31 mm) with rotor A on top (CCW) and B on the bottom (CW), hubs filled; no fastener holes, wire channels or windows. Farfield cylinder r 0.6 m, z −1.0 to +0.6 m, total-pressure opening. Air ρ 1.225 kg/m³, sea level.
- Rotors: steady multiple reference frame (MRF, frozen rotor), cylindrical zones r 75.9 mm around each rotor (z +15.3 to +34.5 and −34.5 to −15.3 mm), top 15,230 rpm and bottom 15,016.8 rpm (the model's torque-balanced loaded-hover-equivalent trim, k = 0.986), counter-rotating.
- Turbulence k-ω SST (fully turbulent: the 55–83k Reynolds numbers mean real laminar regions and separation bubbles are not captured). Mesh: snappyHexMesh, 1.84 M cells (D0), 2.13 M (G2, wider tip refinement band), 1.83 M (L1); 0.31 mm cells on the blades and in the tip bands, so the 0.57 mm D0 tip gap is only about two cells across (G2's 1.51 mm about five). No mesh-independence study.
- Convergence: forces averaged over the last 150 iterations of 1,200–1,300; drift between successive windows under 0.02% (D0, G2) and 0.07% (L1).

| Duct | Source | Total thrust | Top rotor A | Bottom rotor B | Duct (incl. struts, lip, diffuser) | Duct share | Torque top / bottom | Shaft power | Power at D0 thrust vs D0 |
|---|---|---|---|---|---|---|---|---|---|
| D0 | CFD | 25.63 N | 7.66 N | 5.43 N | 12.56 N | 0.490 | 0.222 / 0.182 N·m | 640 W | — |
| D0 | BEMT | 26.66 N | 6.88 N | 6.95 N | 12.83 N | 0.481 | 0.201 / 0.201 N·m | 638 W | — |
| G2 (gap 2% R) | CFD | 25.09 N | 7.64 N | 6.00 N | 11.46 N | 0.457 | 0.218 / 0.191 N·m | 647 W | **+4.4%** |
| G2 | BEMT | 26.20 N | 6.64 N | 6.95 N | 12.61 N | 0.481 | 0.206 / 0.213 N·m | 664 W | +6.8% |
| L1 (lip 0.03 D) | CFD | 24.17 N | 8.14 N | 6.40 N | 9.63 N | 0.399 | 0.229 / 0.199 N·m | 678 W | **+15.8%** |
| L1 | BEMT | 26.14 N | 7.07 N | 7.29 N | 11.79 N | 0.451 | 0.205 / 0.208 N·m | 654 W | +5.6% |

Centre body ≈ −0.01 N in every CFD case. Equal-thrust power = P × (T_D0 / T)^1.5 at fixed rpm: G2 CFD 647.4 × (25.632 / 25.094)^1.5 = 668 W; L1 CFD 678.5 × (25.632 / 24.171)^1.5 = 741 W. BEMT rows from `coax_duct_model.py` at the same fixed rpm.

What it shows:
- **Total thrust and power agree to about 4% for D0 and G2:** CFD thrust 3.9% (D0) and 4.2% (G2) below BEMT at the same rpm, shaft power within 0.3% (D0) and 2.5% (G2). Both are inside what either method can claim at this Reynolds number; no change to the FM 0.80 sizing rule. L1 differs by more (thrust −7.5%, power +3.7%; below).
- **Duct share agrees on D0** (0.490 against 0.481).
- **The rotor split does not, in any of the three ducts.** For D0, CFD gives the top rotor 11% more thrust than BEMT and the bottom rotor 22% less, and the top rotor 22% more torque than the bottom at the model's trim. On the stand, torque balance will need a higher bottom/top rpm ratio than the model's 0.986: roughly 1.05–1.10 (rough: torque ∝ rpm², interaction ignored). The stand's measured k is the direct check (section 13 test matrix).
- **G2 costs less in CFD than in BEMT, for a different reason.** Both rank G2 worse than D0 (CFD +4.4%, BEMT +6.8% power at equal thrust; thrust −2.1% against −1.7% at fixed rpm). In BEMT the loss is in the rotors and the duct share stays at 0.481; in CFD the duct share falls to 0.457 (duct thrust −8.7%) while the bottom rotor gains 10%. In the BEMT model the duct share does not change with the tip gap. Because D0's gap is only about two cells across, CFD may understate D0's advantage; treat the G2 penalty as about 4–7%.
- **The small lip is far worse in CFD than in the model.** L1 (0.03 D lip) loses 5.7% thrust against D0 at fixed rpm and needs **+15.8% power at equal thrust** (BEMT: +5.6%). The loss is in the duct: duct thrust −23% (BEMT −8%), share 0.399 against 0.490; both rotors gain (top +6%, bottom +18%). The likely cause is flow separation at the sharp inlet lip, which the model's lip correction (one constant fitted to one published point) does not capture. With CFD, the ranking of the duct factors is lip ≫ tip gap, the reverse of their near-equal size in the model (5.6% vs 6.8%).
- **Consequence for the design:** keep the full-size lip at 0.07 D or larger, and treat the trade study's lip sensitivity (lip 0.03 → 0.13 D: duct FM 0.67 → 0.73, section 3) as a lower bound. L3 (0.13 D) is the case most worth adding to the CFD set, to see whether CFD also gives a bigger gain than the model (−3.3% to −3.5% hover power) in the other direction. On the stand, L1 vs D0 should be one of the clearest results (15% is far above the stand's resolution).
- Not shown by steady MRF: blade-passing unsteadiness, tip-vortex/gap flow detail, transition, and whether the L1 lip separation is steady (an unsteady run would show it).

CFD images (Dec 7; `...\cfd\images\`): sections through the nacelle axis at iteration 1,000 for D0, G2 and L1 side by side. The lip close-up coloured by axial velocity shows the L1 separation as a strip of reversed flow down the inside wall from the lip to the top rotor's tips; D0 and G2 stay attached. All three show a slow recirculating wake behind the centre body.

3D views (Dec 7, evening; `...\cfd\images\3d\`, script `...\cfd\scripts\pv\view3d.py`, run from ParaView's Python Shell): for D0 and L1, a cutaway (back half of the duct, flow speed on the cut at x = 0, both rotors whole and coloured by surface pressure), streamlines seeded on a disk 0.10 m above the nacelle through a see-through duct, and an inlet-lip close-up with near-wall streamlines coloured by axial speed. In D0 the near-wall streamlines run straight down the inner wall; in L1 several stall, wander sideways and turn back up (reversed flow) between the lip and the top rotor's tips, the 3D picture of the separation behind L1's 23% loss of duct thrust. Blade surface pressure peaks at about −26 kPa (D0) and −23 kPa (L1) at the leading edges; the colour scale is clipped at ±8 kPa. Colour scales are the same for both cases (speed 0–50 m/s). An interactive D0 scene (`D0_scene.vtkjs`, 6.4 MB: decimated walls and rotors, streamlines as lines; `export3d.py`) opens in a web browser; it is also on the reference website (`assets/cfd3d/`).
**FEA of the D0 stand in PETG HF (Dec 7, 2026).** Rotors A (top) and B (bottom) and the D0 nacelle (both core halves, D0 lip, D0 diffuser), gmsh + CalculiX, second-order tetrahedra. Material: Bambu PETG HF datasheet, E = 1,810 MPa (X-Y), 1.28 g/cm³, Poisson 0.38 (assumed); strength 34 MPa along layers (X-Y) and 23 MPa between layers (Z); isotropic stiffness, layers normal to the rotor axis (parts print flat), so Szz is the between-layer stress. Rotors: one-blade sector with cyclic symmetry, clamped at the bore, nut seat and bell face, centrifugal load plus the D0 CFD surface pressure mapped onto the blades (integrates to 8.09 N and 0.2221 N·m on rotor A against the CFD's 7.66 N with viscous force and 0.222 N·m), scaled with rpm²; geometric nonlinearity on (a linear solve gave 3.5 mm of tip flap; centrifugal stiffening brings it to 0.9 mm). Nacelle: parts bonded at their flanges, fixed at the six M4 stand-bolt holes, CFD wall pressure plus each motor's thrust and reaction torque on its motor plate, linear. Not included: fatigue, creep, temperature, print defects, vibration.

| | A hover 15,230 rpm | A 10 kW 16,780 | A proof 22,750 | B hover 15,017 | B 10 kW 16,545 | B proof 22,750 |
|---|---|---|---|---|---|---|
| Blade span, max principal | 8.0 MPa | 9.4 | 15.7 | 7.6 | 8.9 | 15.2 |
| Root/hub junction, peak max principal | 20.8 MPa | 24.8 | 42.8 | **31.4** | **37.9** | **70.0** |
| Same, 99.9th percentile | 17.5 MPa | 20.9 | 36.2 | 23.5 | 28.3 | 51.9 |
| Safety factor, peak vs 34 MPa | 1.63 | 1.37 | 0.79 | 1.08 | 0.90 | 0.49 |
| Max between-layer stress Szz (vs 23 MPa) | 9.6 MPa | 11.4 | 19.5 | 16.3 | 19.6 | 35.4 |
| Tip radial growth | 0.135 mm | 0.162 | 0.288 | 0.149 | 0.178 | 0.322 |
| Running tip gap (from 0.567 mm) | 0.43 mm | 0.40 | 0.28 | 0.41 | 0.38 | 0.24 |

- **The weak point is the blade-root/hub junction, worst on rotor B.** The bottom rotor's motor pocket opens upward, so its blade roots sit on the 2 mm pocket skirt (r 17.65–19.66 mm); the corner where each root meets the skirt reaches about the X-Y strength at the loaded-hover equivalent and exceeds it at 10 kW. Rotor A's roots sit over the solid web (peak 21–25 MPa). The corner has no fillet: refining it from 0.45 to 0.25 mm raised B's centrifugal-only peak from 31.5 to 34.6 MPa while the 99.9th percentile stayed at 23.0–23.4 MPa and mid-blade stress at 7.0 / 6.8 MPa.
- The blades themselves carry 8–16 MPa from hover to proof spin. The earlier hand estimate (about 18 MPa combined on the bottom blades, section 7) did not include the hub junction.
- **The planned proof spin (1.2 × 18,960 = 22,750 rpm) would break both PETG HF rotors** (peak 43 / 70 MPa; B between-layer 35 MPa against 23 MPa).
- Tip growth 0.13–0.18 mm at the test points: no rub, but the running gap is 0.38–0.43 mm, not 0.57 mm, worth about 1.4–1.8% of power at the model's 1% per 0.1 mm, and it changes with speed.
- Nacelle: below 5 MPa everywhere in every case including the motor fault (top motor alone at 0.38 N·m with 13.1 N); highest at the strut roots and motor plates. Duct bore radial change at the rotor planes under 0.01 mm. Motor plates move 0.08 mm along the axis at hover (0.17 mm at proof). The nacelle is not strength-critical.
  - *Superseded Dec 20 for stiffness (section 13, "Strut FEA and redesign"):* a model of each core half on its own, with the lead windows and channels, gives 0.53 mm along the axis at the loaded-hover equivalent (69.8 µm/N × 7.66 N) and 0.98 mm at full throttle. The Dec 7 script was not kept; it most likely bonded the two halves at the joint plane. In the printed assembly the halves touch there without fasteners, and the top rotor pulls its half away from the other. The strength conclusion stands.
- Recommendations: add a 2–3 mm fillet where each blade root meets the hub and stiffen B's pocket skirt (a ring around it, or roots moved over the solid web), then re-check; until then run rotor B no faster than the loaded-hover equivalent, and proof-test at 1.2 × the highest speed actually run, not 22,750 rpm.

**Rotors v5: blade-root fillets (Dec 8, 2026; superseded later Dec 8 by v6 below, do not print).** Response to the FEA above. Built with `DLC_6in_Rotors_v5.FCMacro` in FreeCAD 1.1.4 on the user's laptop; all 10 parts are single valid solids.
- Change: each conventional blade (A–D) flares into the hub. Every blade-surface point within 5.0 mm of the hub cylinder is moved outward along the section normal by g(d) = F × (1 − d / 5.0 mm)³, where d is the radial distance above the hub surface and F is the fillet size at the hub: 2.5 mm for the 4-blade rotors (A, D), 2.0 mm for the 6-blade (C), 1.5 mm for the 8-blade (B). B's fillet is smaller because its roots are 15.4 mm apart around the hub (2π × 19.665 mm / 8) and larger flares would merge. The trailing edge is also extended chordwise by g over the aft 40% of chord so the thin trailing edge does not meet the hub as a sharp notch.
- Why this helps rotor B: the root footprint on the 2 mm pocket skirt becomes about 3 mm wider and longer, and the sharp corner becomes a smooth curve, so the same blade load enters the skirt over more area and without a stress concentration.
- Unchanged: hub (z −12.30 to +5.30 mm, Φ39.33 mm), motor pocket Φ35.3 × 9.0 mm, bore 5.20 mm, nut counterbore, rotor-plane positions, blade shape outboard of d = 5 mm (section dimensions match v4 within 0.005 mm from d = 5.5 mm out), tip radius, toroid E (no change; its loops already blend into the hub and it was not analysed). The skirt was not thickened: making it thicker inward would change the motor-bell fit, and outward would change the 0.26 R hub line.
- Mass (PETG, solid): A 22.6–22.7 g, B 21.7 g, C 22.9–23.0 g, D 22.5–22.6 g, E 20.3 g (v4: 21.7, 21.1–21.2, 21.9–22.4, 21.6–22.0, 20.3 g), about 0.5–1.0 g more per rotor.
- FEA re-run, same method, material, loads and constraints as Dec 7 (the v4 CFD surface pressures mapped onto the v5 blades). The proof case is now 1.2 × the 10 kW-equivalent speed, per the Dec 7 recommendation. v4 values in brackets:

| | A hover 15,230 rpm | A 10 kW 16,780 | A proof 20,136 | B hover 15,017 | B 10 kW 16,545 | B proof 19,854 |
|---|---|---|---|---|---|---|
| Blade span, max principal | 8.1 MPa (8.0) | 9.6 (9.4) | 13.1 | 7.6 (7.6) | 9.0 (8.9) | 12.3 |
| Root/hub junction, peak max principal | 10.5 MPa (20.8) | 12.4 (24.8) | 17.2 | **12.9 (31.4)** | **15.6 (37.9)** | **22.3** |
| Same, 99.9th percentile | 10.2 MPa (17.5) | 12.2 (20.9) | 16.8 | 9.8 (23.5) | 11.8 (28.3) | 16.9 |
| Safety factor, peak vs 34 MPa | 3.25 (1.63) | 2.73 (1.37) | 1.98 | 2.63 (1.08) | 2.17 (0.90) | 1.52 |
| Max between-layer stress Szz (vs 23 MPa) | 2.7 MPa (9.6) | 3.3 (11.4) | 4.6 | 5.2 (16.3) | 6.3 (19.6) | 8.9 |
| Tip radial growth | 0.132 mm (0.135) | 0.158 (0.162) | 0.222 | 0.143 (0.149) | 0.171 (0.178) | 0.241 |
| Running tip gap (from 0.567 mm) | 0.44 mm | 0.41 | 0.34 | 0.42 | 0.40 | 0.33 |

  - Rotor B's junction peak falls by 59% and its between-layer stress by 68%; rotor A's peak falls by 50% and now equals its 99.9th percentile within 0.3 MPa, so the corner concentration is gone. B's peak (12.9) still sits above its 99.9th percentile (9.8): the remaining peak is on the skirt where the root lands, which is the thin wall, not a sharp corner.
  - Scaled by rpm² to the old 22,750 rpm proof speed (an estimate, not a run): A about 22 MPa, B about 29 MPa peak and 12 MPa between layers, below 34 / 23 MPa. The proof speed stays 1.2 × the highest speed actually run.
  - Blade-span stress and tip growth are unchanged within 0.2 MPa and 0.01 mm, so the Dec 7 running-gap note stands.
- Not yet done: CFD with the flared roots (the flare thickens the inner 9% of blade span, the slowest-moving part of the blade; its effect on thrust and power has not been computed); fatigue; a printed-part proof spin. The loft shows a section-area ripple of up to 1.6% (A) and 4% (B) at about 8 mm above the hub, visible as slight surface waviness in the CAD pictures. *Superseded (v6 work): those ripple figures came from areas of sliced sections, which proved unreliable; blade volume in 1 mm slabs puts v4, v5 and v6 alike within about ±1–3% of the exact sections outboard of the fillet (a few hundredths of a mm of surface), and the waviness in the pictures was mostly FreeCAD's coarse display tessellation. v5 did overshoot inside the fillet: +17% and +6.5% excess volume in the first two 1 mm slabs above the hub (A).*
- *Superseded:* the v4 blade roots and the Dec 7 instruction to run rotor B no faster than the loaded-hover equivalent (that limit applied to v4).

**Rotors v6: root fillets without the trailing-edge fold (Dec 8, 2026; current for C, D and E; A and B superseded Dec 13 by v7 below for PAHT-CF).** The user noticed that rotor A's blade-to-hub junction did not look smooth. A check of the v5 surface found a real fold at the trailing-edge root of rotor A (560 folded cells on a 200 × 200 sample of each root face, where the surface turns back on itself; rotor B had none). It came from v5's chordwise extension of the trailing edge, which combined with the outward offset around the blunt trailing edge. A fold at a blade root is a likely fatigue-crack starter, and the FEA mesh (0.45–1.5 mm) was too coarse to see it. Built with `DLC_6in_Rotors_v6.FCMacro` in FreeCAD 1.1.4 on the user's laptop; all 10 parts single valid solids.
- Changes from v5: (1) no chordwise trailing-edge extension; (2) 70% of the flare kept at the trailing edge (full flare forward of 60% chord, reduced to 70% from 95% chord); (3) the flare tapers out before the hub's solid end face (0.5 mm clear) so it is no longer cut flat there (the scalloped hub end in the v5 pictures), but still runs to the end face at the motor-pocket end so the thin skirt carries the root up to its edge; (4) sections inside the hub continue the blade's taper and twist instead of repeating the hub-surface section; (5) loft sections about 0.9 mm apart through the fillet, then growing by at most 25% per gap to about 3.5 mm. Fillet sizes (2.5 / 2.0 / 1.5 mm) and span (5 mm) unchanged.
- Fold check: 0 folded cells on A, B, C and D (v5 A: 560).
- Variants tried and rejected on FEA (loaded-hover equivalent, junction peak): the flare faded to zero at the trailing edge and the outer blade lofted separately from the fillet: A 12.6 MPa (the joint between the two lofts left a slight kink where the peak sat), B 15.5 MPa; keeping 70% of the flare at the trailing edge did not change B (15.4 MPa); also running the flare to both hub end faces: B 15.0 MPa; one loft for the whole blade: A 10.6, B 14.1 MPa (chosen).
- Mass (PETG, solid): A 22.4–22.5 g, B 21.6–21.7 g, C 22.7–22.8 g, D 22.4 g, E 20.3 g.
- FEA, same method, material, loads and constraints as Dec 7 and v5 (v5 values in brackets):

| | A hover 15,230 rpm | A 10 kW 16,780 | A proof 20,136 | B hover 15,017 | B 10 kW 16,545 | B proof 19,854 |
|---|---|---|---|---|---|---|
| Blade span, max principal | 8.2 MPa (8.1) | 9.6 (9.6) | 13.2 (13.1) | 7.6 (7.6) | 9.0 (9.0) | 12.3 (12.3) |
| Root/hub junction, peak max principal | 10.6 MPa (10.5) | 12.6 (12.4) | 17.5 (17.2) | **14.3 (12.9)** | **17.3 (15.6)** | **24.6 (22.3)** |
| Same, 99.9th percentile | 10.4 MPa (10.2) | 12.3 (12.2) | 17.1 (16.8) | 10.0 (9.8) | 12.1 (11.8) | 17.3 (16.9) |
| Safety factor, peak vs 34 MPa | 3.20 (3.25) | 2.69 (2.73) | 1.95 (1.98) | 2.38 (2.63) | 1.97 (2.17) | 1.38 (1.52) |
| Max between-layer stress Szz (vs 23 MPa) | 2.3 MPa (2.7) | 2.8 (3.3) | 4.0 (4.6) | 6.0 (5.2) | 7.3 (6.3) | 10.3 (8.9) |
| Tip radial growth | 0.132 mm (0.132) | 0.158 (0.158) | 0.222 (0.222) | 0.143 (0.143) | 0.172 (0.171) | 0.242 (0.241) |

  - Rotor A is unchanged from v5 (differences of 0.1–0.3 MPa are within the mesh's resolution). Rotor B's peak is about 10% above v5 (14.3 against 12.9 MPa at hover), at the same place: on the pocket skirt at the rounded (leading-edge) end of the root, r 19.7 mm, z +2.4 mm, about 3 mm below the skirt's open edge. v5's chordwise trailing-edge extension, which caused the fold on A, appears to have been what spread that load; the fold-free versions all give 14–15.5 MPa. B's 99.9th percentile and its blade, tip and between-layer values are within 0.2–1.4 MPa of v5.
  - Both rotors remain well below the PETG HF strengths at the test points: B at the 10 kW equivalent has a factor of 1.97 on 34 MPa and 3.2 on 23 MPa between layers; at the 1.2 × proof spin, 1.38 and 2.2. Against v4: B's junction peak is 54% lower (17.3 against 37.9 MPa at 10 kW).
  - Scaled by rpm² to the old 22,750 rpm proof speed (an estimate, not a run): B about 32 MPa peak and 13.5 MPa between layers; do not proof-spin B above about 1.2 × the highest speed actually run.
- Still open: ~~CFD with the flared roots~~ (*done Dec 14: v6 against the v4 rotors, +0.5% power at equal thrust, below resolution; section 13, "3D CFD of the v7 and v6 rotors"*); fatigue; a printed-part proof spin. Toroid E unchanged and not analysed.
- *Superseded:* v5 (fold at the trailing-edge root of A and D) and the first v6 build of Dec 8 (`rotors_v6\_first_try\`, flare faded to zero at the trailing edge, split loft; junction peaks A 12.6, B 15.5 MPa at hover).

**Rotors v7: A and B in PAHT-CF on a 0.4 mm nozzle (Dec 13, 2026, current for A and B).** Full study: project doc `claude/Stand Rotors v7 PAHT-CF Study.md`.

**Constraints from the user (Dec 13):**
- Redesign A and B only, for Bambu PAHT-CF on a 0.4 mm nozzle, printed on the H3C (both the H3C and the P1S are available).
- Change nothing that functionally changes the design: the stand blades stay an apples-to-apples, 0.293-scale copy of the flight blades.
- Loop CFD and FEA, and model the printed surface, especially the edges, in CFD.
- Fast loop in the cloud; 3D CFD on the laptop.

**Method:**
- **Section CFD:** OpenFOAM v1912, 2D, at 0.75 R and the BEMT hover angle (`coax_duct_model.py` unchanged). The printed layer steps come from a slicer emulation and are resolved by the mesh. Spalart-Allmaras, fully turbulent: at 0.08 mm layers the roughness Reynolds number U·k/ν is about 450-510, so printed surfaces trip.
- **Rotor level:** section deltas applied along the span in the BEMT model.
- **FEA:** same sector method as Dec 7-8, on geometry built in gmsh from the macro's section functions, with BEMT loads scaled to the Dec 7 CFD totals.
- **Check:** the v6 rebuild here reproduces the Dec 8 FEA: A junction 10.8 against 10.6 MPa, tip growth 0.131 against 0.132 mm, mass 22.4 g. B's junction peak is 16.4 against 14.3 MPa at the same spot, so the method is conservative there.

**v7 = v6 geometry with three print-only changes:**
1. **Trailing edge: the thinnest edge one 0.4 mm-nozzle bead prints.**
   - Why it can be thin: the rotor prints flat, so each blade section is inclined at its pitch to the layers. A layer cuts the trailing edge obliquely, and an edge of thickness t is t / sin(pitch) wide in the layer.
   - Rule: t = 1.15 × 0.34 mm (Bambu Studio minimum bead) × sin(pitch), added aft of 60% chord.
   - Values: A 0.32 / 0.17 / 0.13 mm and B 0.30 / 0.15 / 0.12 mm at the root, 0.75 R and the tip; 1.25-2.6% c.
   - *Superseded the same day:* a first trial with a 0.40 mm edge, which assumed one bead across the edge thickness. It cost +28% (A) and +45% (B) section drag and +2.7% hover power.
2. **Print orientation:** suction side up for both rotors.
   - B as v6.
   - A the other way up from v6: pocket face on the bed, with support in the 35.3 mm pocket.
   - So no support touches a suction surface.
3. **Sanding allowance:** 0.025 mm on both surfaces, fading to zero from 85% chord to the trailing edge, so blades sanded down to the step valleys land on the design.

**Section CFD at 0.75 R** (change from the smooth design section at the same scale; Cl, Cd):

| | A | B |
|---|---|---|
| v6 edge, 3.5% c, smooth | +0.038, +29% | +0.039, +23% |
| v7 bead edge, smooth (= sanded) | +0.030, +4% | +0.030, +5% |
| v7 printed with 0.08 mm layers, unsanded | +0.094, +63% | +0.116, +63% |
| v7 printed with 0.16 mm layers, unsanded | +0.047, +103% | -0.062, +104% |
| Flight blade printed flat, 0.08 mm layers | -0.005, +59% | -0.028, +69% |

Smooth design Cl/Cd: stand A 0.664 / 0.0190 and B 0.405 / 0.0198 (Re 84k / 58k); flight A 0.676 / 0.0152 and B 0.435 / 0.0144 (Re 280k / 193k).

**Rotor level** (BEMT, loaded hover; hover power, thrust at equal power, trimmed k against 0.986):

| Variant | Hover power | Thrust at equal power | Trimmed k |
|---|---|---|---|
| Stand v6, smooth | +1.8% | -1.2% | -0.005 |
| **Stand v7, sanded** | **+0.2%** | **-0.1%** | **-0.003** |
| Stand v7 as printed, 0.08 mm layers | +4.2% | -2.7% | -0.022 |
| Stand v7 as printed, 0.16 mm layers | +8.7% | -5.4% | +0.029 |
| Flight as printed | +4.3% | -2.7% | +0.004 |

- Sanded, the v7 pair matches the design within the model's resolution.
- Unsanded, the stand loses the same power as unsanded flight blades, but its torque split moves about five times as much. The stand's measured k is its main model check (CFD expects k about 1.05-1.10). *Dec 14:* the 3D CFD with the v7 rotors expects about 1.045 (below).
- **Decision: sand the A/B blades.** Geometric scale makes the stand surface about 3.5× rougher relative to chord at any layer height: 0.08 mm layers give 0.3-0.7% c of surface deviation on the stand against 0.08-0.18% c on the flight blades. Printing cannot close that; at 0.16 mm layers the thin trailing-edge layers also drop out, section drag doubles, B's lift change turns negative and k moves the other way (table above), so print the blade region at 0.08 mm.

**Roughness model for 3D CFD:** a 2D calibration ran SST with wall functions on 0.31 mm wall cells (as the laptop mesh) with nutkRoughWallFunction. Ks 20-150 µm adds only 11-24% section drag, against about 56% from the resolved steps. The steps are 15-20% of the boundary-layer thickness and act as form drag, so a sand-grain model does not represent them. The laptop runs compare V7 (smooth = sanded) with V6; V7R (Ks 150 µm) is a lower bound only and is not queued.

**SST-LM on the smooth stand sections did not settle:** lift swings by up to 0.51 (A) and 0.34 (B) between snapshots, an unsteady laminar separation at Re 58-84k that the full-size blades do not have. Sanded stand blades may need the boundary-layer trips already suggested for the stand (section 13, fidelity) to behave like the tripped flight blades.

**FEA in PAHT-CF** (dry and annealed: E 3,860 MPa X-Y; strength 92 MPa X-Y, 47 MPa Z; 1.06 g/cm³; Poisson 0.35 assumed). Hover computed; 10 kW and 1.2× proof scaled by rpm²:
- Junction peak: A 10.6 / 12.9 / 18.6 MPa; B 12.2 / 14.8 / 21.4 MPa. Factors on 92 MPa: A 8.7 / 7.1 / 5.0; B 7.5 / 6.2 / 4.3.
- Between-layer stress: B 5.0 / 6.0 / 8.7 MPa, factor 5.4 at the proof spin on 47 MPa; A 1.5-2.7 MPa.
- Blade span: 8.9 MPa (A) and 7.8 MPa (B) at hover.
- Tip growth: 0.052 mm at hover and 0.063 mm at 10 kW (PETG HF: 0.13-0.17 mm). The running gap at 10 kW is about 0.50 mm against about 0.40 mm in PETG HF, worth about 1% power.
- Mass: 17.9 g (A) and 17.4 g (B).
- Wet strength is 12-18% lower (Bambu), which still leaves the proof-spin factors at 3.5 or more. Fatigue is not known.
- No geometry change from the FEA. The v6 fillets stay: they touch only the inner 5 mm, the flight-blade root is not designed yet, and printed-nylon fatigue is unknown.

**Print and finish:**
- 0.4 mm hardened nozzle; PAHT-CF dried at 80 °C for 8-12 h; chamber 45-60 °C.
- 0.08 mm layers in the blade region; 100% infill.
- Support for PA/PET interface, tree supports under the pressure side only; remove them within 2 h.
- Seam on the trailing edge; check in the slicer preview that every trailing edge prints as one bead.
- Sand along the chord (400 then 800 grit) until the steps are just gone, leaving the leading edge unrounded and the last 15% of chord unsanded.
- Then as v6: ream, pocket check, tip diameter (target 151.27 mm), balance, proof spin at 1.2× the highest speed run.

**Not done:**
- ~~3D CFD (V7 and V6 queued for the laptop).~~ *Done Dec 14, below.*
- Other radii and angles: one section, 0.75 R at the hover angle, stands for each blade.
- The size of the stand's lift change on unsanded steps (RANS on resolved steps; the least certain number).
- Slicer details: seam, wall order, support-side surface.
- Fatigue.
- ~~A FreeCAD build of the v7 macro~~ *Done Dec 13 on the laptop: both single valid solids, 18.3 g (A) and 17.6 g (B), trailing edges 0.32 / 0.17 / 0.13 mm (A) and 0.30 / 0.15 / 0.12 mm (B) at the root, 0.75 R and the tip, as designed.*

**3D CFD of the v7 and v6 rotors (Dec 14, 2026).** Full detail in the v7 study, section "3D CFD in the D0 nacelle".

Setup:
- Same as the D0 run above: D0 duct, MRF, k-ω SST, 15,230 / 15,016.8 rpm.
- Cases: `cfd\cases_V7\` (v7 rotors, smooth walls including the 0.025 mm sanding allowance) and `cfd\cases_V6\` (v6 rotors).
- Mesh and averaging: 1.82-1.83 M cells, 1,500 iterations, forces averaged over the last 150.
- Run on the laptop Dec 14, 05:53-11:07. Force analysis with Claude Science on the laptop (`cfd_rotor_variants_*`).

| Case | Total thrust | Top A | Bottom B | Duct | Duct share | Torque top / bottom | Shaft power | Power at D0 thrust vs D0 |
|---|---|---|---|---|---|---|---|---|
| D0 (v4 rotors) | 25.63 N | 7.66 N | 5.43 N | 12.56 N | 0.490 | 0.222 / 0.182 N·m | 640 W | — |
| V6 (v6 rotors) | 25.72 N | 7.49 N | 5.64 N | 12.59 N | 0.489 | 0.219 / 0.189 N·m | 646 W | +0.5% |
| V7 (v7 rotors) | 25.87 N | 7.36 N | 5.78 N | 12.73 N | 0.492 | 0.210 / 0.187 N·m | 629 W | -3.0% |

Power at equal thrust = P × (T_ref / T)^1.5. V7 against V6: 629.37 × (25.7207 / 25.8678)^1.5 = 624.0 W against 646.33 W, so -3.45%.

- **Trailing edge (V7 against V6): -3.5% power at equal thrust.**
  - Also +2.4% thrust at equal power; at fixed rpm, thrust +0.6% and power -2.6%.
  - Torque: top -4.1%, bottom -0.9%.
  - The model (BEMT with 2D section CFD) predicted -1.6% and +1.1%. Same direction; the CFD change is about twice the model's.
  - The 0.31 mm wall cells put the v6 edge one to two cells across and the v7 edge under one, so neither is resolved. Take the effect as 1.6-3.5%.
- **Root fillets (V6 against D0): +0.5% power at equal thrust.**
  - Below resolution: the fillets have no measurable cost. This closes "CFD with the flared roots" (v6 notes above).
  - The rotor split moved: bottom thrust +4.0%, top -2.1%. With one mesh per case, that shift is not established.
- **Torque split:**
  - Top/bottom torque ratio: 1.22 (D0), 1.16 (V6), 1.12 (V7).
  - Rough balanced k (0.986 × √ratio): 1.091, 1.063 and **1.045**. The model trims the sanded v7 pair at 0.983. The stand's measured k separates the two.
- **Against BEMT** at the same rpm: V7 needs +3.2% power at the model's thrust (D0: +6.4%). FM 0.80 sizing is unchanged.
- **Convergence:** means drift by under 0.13% between the last two 150-iteration windows; iteration scatter is 0.1-0.3%.
- **Test matrix** (*decision open on Dec 14; settled the same day for the first campaign in section 16: the rotor-design runs use the v6 PETG HF rotors throughout, and the v7 pair is for the finish, speed-ratio and duct runs*):
  - C and D keep the 3.5% c edge (v6, PETG HF). Against the v7 A/B pair the edge moves power by 1.6-3.5%.
  - That is more than the matrix's spread between conventional pairs: ±1.1% thrust at equal power, -1.3% to +1.8% hover power.
  - So thrust and power comparisons that mix v7 A/B with C or D mix design and edge. k comparisons are affected less: the edge moves k by about 0.02, against a 0.81-1.09 spread.
  - Options:
    - Rebuild C and D with the v7 edge in PAHT-CF.
    - Keep a v6 A/B pair in PETG HF as the matrix reference.
  - E (closed toroid edge) is not on the 3.5% c rule.
- **Both legs:** loaded-hover equivalent only. The unloaded-equivalent point was not run (stand results there are qualitative anyway, Re 24-37k). No pod baseline value changes, and nothing here depends on the course assumption.
- **Not done:** a finer trailing-edge mesh; the unloaded-equivalent point; an as-printed stepped rotor.

Practicalities learned (Dec 7):
- Results are written every 500 iterations, so the last saved fields are iteration 1,000, not the final 1,200–1,300 (forces come from every iteration in `postProcessing`). For future runs set `writeInterval` to the end time or add a final write.
- The laptop restarted overnight and killed L1 at iteration 60; nothing restarts it automatically. The run was relaunched from FreeCAD with a keep-awake request, which does not survive a restart, sign-out or Windows update.
- ParaView 5.11: open the case's `pv.foam`, set Case Type to **Decomposed Case** (results are in the `processor*` folders) and click Apply before ticking arrays; the reader lists U, p, k, omega, nut and yPlus but selects none, so the list looks empty before the first Apply. With all three cases loaded ParaView uses about 13 GB of the laptop's 14.8 GB.
- `p` in this solver is kinematic pressure (Pa ÷ ρ); multiply by 1.225 for Pa. Velocity in the rotor zones is absolute (MRF), so it includes swirl.

Next (optional): L3 (largest expected change after L1), X0 and X2; a refined mesh across D0's tip gap; an unsteady (sliding-mesh) check of L1.

**Strut FEA and redesign (Dec 20, 2026).** Question (user): will the small arms (struts) that hold the motors inside the PETG test-fixture duct carry full-throttle thrust with very little warping; redesign the duct structure if not. Scripts: `claude/code/fea/fea_struts.py` and `claude/code/fea/drive_struts.py`.

Method:
- Each core half modelled on its own (gmsh + CalculiX 2.24, C3D10, about 150,000–200,000 nodes, 1.2 mm elements on the struts), rebuilt from the macro's parameters. Left out: countersinks, flange bolt and dowel holes, the tongue.
- PETG HF as Dec 7: E 1,810 MPa, Poisson 0.38, isotropic, linear, printed solid; strength 34 MPa X-Y and 23 MPa between layers.
- Motor and rotor as a stiff column bonded to the plate over the motor-base annulus (r 5–11.5 mm); loads applied at the rotor plane (z 27.8 top, 20.8 bottom); fixed at the joint flange (r ≥ 82 mm). Halves analysed separately.
- Full throttle per rotor: 0.383 N·m (motor maximum estimate, above) with 13.2 N of thrust (7.66 N × 0.383 / 0.222, the top rotor's CFD thrust-to-torque ratio), both torque senses, plus a 0.82 N side load in the worst direction.
- Checks: two machines gave the same baseline compliance (69.77 and 69.79 µm/N); a mesh 2.1× finer changed the adopted design's deflections by 1.0–1.3%.

Results at full throttle (motion of the motor axis at the rotor plane):

| Core half | Axial | Sideways | Tilt | Peak max principal (vs 34 MPa) | Between-layer stress (vs 23 MPa) |
|---|---|---|---|---|---|
| As designed, top | 0.98 mm | 0.68 mm | 29.6 mrad | 9.5 MPa | 5.9 MPa |
| As designed, bottom | 0.95 mm | 0.45 mm | 28.6 mrad | 10.3 MPa | 6.3 MPa |
| Struts intact (no window), top | 0.26 mm | 0.028 mm | 1.1 mrad | 4.5 MPa | 3.1 MPa |
| Root boss, 22 mm struts, top | 0.18 mm | 0.018 mm | 0.70 mrad | 9.4 MPa | 2.6 MPa |
| **Root boss, 26 mm struts (adopted), top** | **0.14 mm** | **0.015 mm** | 0.57 mrad | 7.9 MPa | 2.4 MPa |
| **Same, bottom** | **0.14 mm** | **0.009 mm** | 0.46 mrad | 4.0 MPa | 2.7 MPa |
| Root boss, 26 × 9 mm struts, top | 0.13 mm | 0.013 mm | 0.47 mrad | 7.3 MPa | 2.4 MPa |
| Adopted design printed in PAHT-CF (E 3,860 MPa), top | 0.067 mm | 0.007 mm | 0.27 mrad | 7.9 MPa | 2.5 MPa |

- **Strength is not the problem:** at most 10.3 MPa as designed (factor 3.3 on 34 MPa) and 7.9 MPa redesigned (4.3).
- **Stiffness is.** In each half the lead window cuts one strut free at its root, so the motor hangs on two half-depth struts on one side, and thrust tilts it. The sideways shift (0.45–0.68 mm) is as large as the 0.57 mm tip gap, so the rotor would rub at full throttle.
- Adopted design: the window stays but starts on top of the motor plate and sits inside a root boss, so no strut is cut; the struts go from 22 to 26 mm deep. Axial deflection falls 7× and the sideways shift 45× (top half).
- 9 mm thick struts add only another 10% of stiffness for about 29% more strut blockage: not adopted.
- Running clearances at full throttle: tip gap changes by at most 0.017 mm, the 0.5 mm hub-to-shell gap by at most 0.016 mm. Mass: about 12 g more per core half.

Vibration (modal analysis; rotor stand-in sized for the rotor's estimated rocking inertia; not spinning, undamped):

| | Axial | Sideways / rocking | Twist |
|---|---|---|---|
| As designed | 53 Hz | 130, 156 Hz | 222 Hz |
| Adopted, PETG HF | 154 Hz | 213, 219 Hz | 415 Hz |
| Adopted, PAHT-CF | 229 Hz | 312, 321 Hz | 620 Hz |

- Stand 1/rev: 113 Hz at the unloaded-hover equivalent, 254–278 Hz at loaded hover, 280 Hz at 10 kW, 316 Hz at 1.3×. The adopted PETG design's sideways modes sit 16% below the loaded-hover 1/rev and are crossed at about 12,800–13,100 rpm during run-up. A PAHT-CF core would put them on the 1.3× point and near the 10 kW point, so keep PETG.
- Not modelled: gyroscopic effects and damping. The tap test and a slow run-up on the stand give the real crossing speeds.
- Rotor imbalance (undamped): 0.1 g·mm gives at most 5 µm sideways at the test points; 1 g·mm gives 6–49 µm. **Balance every rotor to about 0.1 g·mm** (about 1 mg at the tip), and pass the 12,500–13,500 rpm band quickly.
- Print the struts, root bosses, motor plate and shell solid. Keep the motor base well below PETG's glass transition (about 80 °C).
- The D0 CFD used 22 mm struts without bosses; the effect of the new ones on thrust and duct share has not been computed. No pod baseline value changes; nothing here depends on the course assumption.

**Low-cost stand (Dec 25, 2026; current).** Constraint from the user: the fixture cannot be mostly metal, and above all cannot have custom-milled parts. Full detail, stress tests and bill of materials: `sources/stand-low-cost.md`.

- **Layout.** Duct axis level, 200 mm above an 18 mm plywood board, held at both sides by its own ears. Each side in series: ear → printed ear bracket → 2 kg bar cell parallel to the duct axis (senses vertical force) → printed corner block → 5 kg bar cell standing upright (senses thrust) → printed post clamp → 2020 rear post. Frame: nine uncut 300 mm lengths of 2020 and 20 corner brackets. Nothing is machined.
- **Readings.** Thrust = sum of the two 5 kg cells. Net torque = difference of the two 2 kg cells × 0.108 m. Four cells and four HX711 boards; calibrate with a 2 × 4 matrix.
- **Loads.** Nacelle 1.23 kg with D0, 1.69 kg with L3 (ears included). Thrust 25.5 N per 5 kg cell (49 N rated) at 51 N. Torque force 0.383 ÷ (2 × 0.108) = 1.77 N per side; peak on a 2 kg cell 10.4 N of 19.6 N.
- **Resolution** at 0.05% of full scale: thrust √2 × 0.0245 N = 0.035 N (0.13% at loaded hover, 0.67% at the unloaded equivalent); net torque √2 × 9.8 mN × 0.108 m = 1.5 mN·m against the 2.5 mN·m target, about 0.3% in k.
- **Stress tests** (FEA estimates, PETG printed solid, 20 h at 40 °C with creep; limits: factor 3, 0.2 mm): ear bracket 5.9 and 0.15 mm; corner block 4.6 and 0.17 mm; post clamp 4.0 and 0.09 mm; duct ears with both halves bolted 5.1 and 0.18 mm. For a weak print (17% of strength left after creep instead of 38%) the factors drop to about 1.8–2.6, below the target of 3, so load-test the stand with hung weights before spinning a rotor on it. One core half alone fails on movement (0.39 mm), so the six joint screws must be tight.
- **Fit.** All four cores, three lips and three diffusers clear the brackets, cells and posts in FreeCAD with zero overlap; closest gap 6.0 mm (diffuser to ear bracket).
- **Stand vibration** (hand estimates, 0.2–0.4 mm cell deflection at rated load): 59–97 Hz axial, 37–62 Hz vertical, 48–80 Hz roll, below 1/rev at unloaded hover (113 Hz) and loaded hover (254–278 Hz). Not analysed further; tap-test.
- **Cost.** Stand $168.86 + fasteners $83.88 = $252.74; motors and power $273.97; filament $230.95; safety parts $116.00; total $873.66 before shipping (Dec 25 prices, $291 of it estimated). Load cells must be the 80 mm size; 55 mm and 75 mm versions do not fit.
- **PETG HF is discontinued (Bambu).** The strut FEA (above) used its 1,810 MPa. The new PETG Basic lists 2,780 MPa: the core's sideways modes would go from 213–219 Hz to about 264–271 Hz (× √(2,780 ÷ 1,810) = 1.24), inside the loaded-hover 1/rev band of 254–278 Hz. Its bending figure (1,950 MPa) would give 221–227 Hz, so this is uncertain. *Recommendation, pending the user's choice:* print the cores in leftover PETG HF or a PETG of about 1,500–1,800 MPa until a tap test settles it. PETG Basic is listed as stronger than HF (51 / 35 against 34 / 23 MPa), so it suits lips, diffusers and brackets, and the v6 rotors if all ten are printed in it.
- **Safety review (Dec 25; estimates, can miss things).** (1) The open ends need steel mesh, and the stand should be run from behind a wall or another room: a blade carries about 4–6 J, half a rotor 10–15 J, and the 6 mm side sheets probably stop a blade. (2) Motors could warm 45–105 °C in 20 s against PETG's softening near 80 °C: temperature sensors and a cut-off at about 60 °C. (3) Fuse of about 100 A at the battery and a DC-rated cut-off at the operator. (4) Full throttle could pass 23,500 rpm, above the 21,060 rpm proof speed: set controller limits before every run. (5) Run 4.5 holds the bottom rotor at 13,147 rpm (219 Hz), inside the band to be passed quickly: move or drop it until the tap test. Parts for (1)–(3) are in the bill of materials; none is in the CAD yet.
- **Not done:** more than a rough estimate of what the 6 mm polycarbonate stops; whole-stand vibration analysis; a real print and load test. The inlet and exit ends of the shield are open: nobody in front, behind or beside the rotors during a run. Have someone qualified check the design before the first powered run.
- Both legs: loaded and unloaded hover stay thrust set points on the stand. Nothing here depends on the course assumption. No pod baseline value changes.

## 14. DLC-2 first release (read Dec 13, 2026)

Sources read: DARPA's DLC-2 page and its Resources page (both darpa.mil), the SAM.gov special notice DARPA-SN-27-16 (web page only), and the captions of DARPA's video "DLC-2: Course & FAA exemption update" (8:42, Nov 2026; the captions are auto-generated). Not read: the special notice PDF (`DARPA-SN-27-16.pdf`, 147 KB, attached to the SAM.gov notice; the download could not be opened from this chat) and FAA Exemption No. 26706 on regulations.gov (the page did not load). The eligibility and "empty takeoff weight" lines below come from HigherGov's summary of the notice, a third-party paraphrase, and need checking against the PDF.

**What DARPA has published**

| Item | DLC-2 as published | Source | Was assumed here |
|---|---|---|---|
| Aircraft weight | VTOL drone "under 55 lbs." (HigherGov's summary: "empty takeoff weight under 55 pounds") | DLC-2 page; notice summary | "55 lbs. or less" (2028 preview) |
| Payload | "a 220-pound payload" (summary: at least 220 lb) | DLC-2 page; notice summary | 220 lb minimum; design payload 225 lb (kept) |
| Distance | 10 nm: 8 nm loaded, payload deposition, 2 nm unloaded, ending in a safe landing | Video; notice summary | Same |
| Course | "a continuous 10 nm circuit". Video: a circuit-style course, a closed-loop track that starts and finishes at the same place, with curvature that supports no more than about 15° of bank, in both left and right turns. DARPA says it chose this "to open up the design space" | DLC-2 page; video | Corridor of about 1,000 ft, flown back and forth: about 49 loaded and 12 unloaded legs, each with a 180° turn |
| Course detail | Not final: it depends on the venue, which is not chosen. More "later in 2027" | Video | — |
| Event | Tentatively summer 2028, venue to be determined | SAM.gov notice | Summer 2028 |
| Applications | Open in early 2027. Special notice response date Dec 29, 2027, 3:00 pm EST (published Nov 23, 2026) | DLC-2 page; SAM.gov | — |
| Rules, prizes, eligibility | Not published. The video says they follow "over the coming weeks". The page says only that "millions of dollars are at stake"; the notice summary says several prizes for payload-to-weight performance and for subjective categories | Video; DLC-2 page | Score and rules assumed as DLC-1 |
| Eligibility (summary only) | Team lead a US citizen, permanent resident or representative of a US entity; cash prizes to US-based entities or US citizens and permanent residents | HigherGov summary | — |
| FAA, under 55 lb | Part 107: Remote Pilot Certificate (commercial), DroneZone registration, unaided visual line of sight | Resources page | Same as DLC-1 |
| FAA, over 55 lb (any loaded flight) | Exemption No. 26706, valid to Jan 31, 2029, 33 conditions: Part 107 plus no night flying, below 250 ft AGL, a NOTAM, safety barricades, at least one visual observer, continuous two-way voice contact. Each team files a new Letter of Intent in the FAA docket before its first flight over 55 lb; DLC-1 letters expired in August 2026 | Resources page; video | DARPA holds the waiver (DLC-1 rule 3.5) |

Not stated anywhere in this release: altitude band, lap length or number of laps, lane or boundary widths, time limit, scoring formula, the government tracker, how the payload is deposited, and whether DLC-1's payload-plate and no-rolling-start rules carry over.

**What changes in our assumptions**

1. **Course: circuit, not lane.** The working assumption is now a closed-loop circuit with gentle turns. The 1,000 ft corridor of the project description and the reused 2026 lane (sections 9, 10 and 12) become a worst case, kept until the layout is published. DARPA's wording is a stated direction, not a rule, and gives no radius, lap length or speed.
2. **Aircraft weight: less than 55 lb.** 55 lb stays as the upper bound in the load cases.
3. **Payload: 225 lb design payload kept** against the published 220 lb.
4. **Everything else in the DLC-1 rules is still assumed**, not confirmed, for DLC-2.

**What a 15° bank limit means** (`claude/code/circuit_energy.py`, run Dec 13; same first-order model and constants as `lane_energy.py`: four 20.5 in pods, FM 0.80 on induced power, cruise propulsive efficiency 0.65, drivetrain 0.88, 2.0 m² wing at usable CL 1.1, faired payload, sea level)

- Load factor in a coordinated 15° turn: 1 / cos 15° = 1.035. Lateral acceleration: tan 15° = 0.268 g.
- Turn radius r = V² / (g tan 15°):

| Speed | Turn radius at 15° bank |
|---|---|
| 25 mph | 48 m (156 ft) |
| 50 mph | 190 m (624 ft) |
| 65 mph | 321 m (1,054 ft) |
| 70 mph | 373 m (1,223 ft) |
| 80 mph | 487 m (1,597 ft) |

- Which speed DARPA's "about 15°" refers to is not stated, so the circuit's radius is unknown. The table reads both ways: a circuit with 190 m turns holds a 15° bank only up to 50 mph.
- Wing-borne limit with the 2.0 m² wing at 280 lb: V = √(2 n W / (ρ S CL)) = √(2 × 1.035 × 1,245.5 N / (1.225 kg/m³ × 2.0 m² × 1.1)) = 30.9 m/s = 69 mph in the turn (68 mph straight). At 69 mph a 15° turn has a radius of about 365 m (1,200 ft). On tighter turns the loaded aircraft must slow below wing-borne speed and carry part of its weight on the ducts, or bank more than 15° if the rules allow it, or carry a larger wing.

Steady cruise power and energy, whole aircraft, electrical:

| Leg | Speed | Time | Straight | Whole leg at 15° bank |
|---|---|---|---|---|
| Loaded, 280 lb, 8 nm | 65 mph | 8.5 min | 6.2 kW, 0.88 kWh | 6.5 kW, 0.92 kWh |
| Loaded, 280 lb, 8 nm | 70 mph | 7.9 min | 7.1 kW, 0.93 kWh | 7.3 kW, 0.96 kWh |
| Loaded, 280 lb, 8 nm | 80 mph | 6.9 min | 8.4 kW, 0.97 kWh | 8.6 kW, 0.99 kWh |
| Unloaded, 55 lb, 2 nm | 65 mph | 2.1 min | 2.3 kW, 0.08 kWh | 2.3 kW, 0.08 kWh |
| Unloaded, 55 lb, 2 nm | 80 mph | 1.7 min | 4.1 kW, 0.12 kWh | 4.1 kW, 0.12 kWh |

- Flying the whole loaded leg in a 15° bank costs 2.5–4% more than flying it straight at 65–80 mph, so the circuit's exact shape matters little as long as it can be flown wing-borne. At 60 mph the wing is at its CL limit and the penalty is 9%.
- Mission total (rough): loaded cruise 0.9–1.0 kWh + unloaded cruise about 0.1 kWh + takeoff and landing 0.22 + 0.05 kWh (section 12) + acceleration and climb about 0.14 kWh (verified-findings transition table) ≈ 1.4–1.5 kWh; × 1.2 reserve ≈ 1.7–1.8 kWh; ÷ 210 Wh/kg ≈ 8.0–8.6 kg. That is close to the 7.9 kg battery in the verified-findings budget (1.37 kWh, 1.65 kWh with reserve, straight course) and far from the 46 kg of the lane case. The pack is again sized by hover power: 43.2 kW × 1.10 ÷ 6 kW/kg = 7.9 kg.
- Check: the script gives 8.33 kW for 275 lb straight at 80 mph (verified findings 8.1 kW, `lane_energy.py` 8.3 kW).
- Not modelled: takeoff, transition and climb dynamics, wind, speed changes between straights and turns, and the limits a venue sets (visual line of sight, the 250 ft ceiling, boundary widths).

**Effect on the design, both legs**

- **Loaded leg (225 lb, 8 nm):** the lane's three problems ease if the circuit can be flown wing-borne: energy (about 8 kWh → about 1 kWh), turn thrust (1.21× → 1.035×, inside the motor's 1.06–1.16× headroom) and motor heat (about 14 min near hover torque → tens of seconds). Hover power, control margin in hover and transition, and aircraft weight are unchanged: the 20.5 in design is still about 74.6 lb with the proposed motors, about 19.6 lb over (section 10). The circuit removes the energy objection to the tilt-duct with a wing; it does not close the weight.
- **Unloaded leg (0 lb, 2 nm):** small on either course (about 0.1 kWh in cruise). At 55 lb the 2.0 m² wing is wing-borne above about 30 mph, so the unloaded aircraft can hold a 15° bank on turns as tight as about 70 m (30 mph).
- **Transitions:** one takeoff and one landing per leg instead of about 48 turnarounds, so transition quality matters less for energy and more for control and safety. Whether the payload drop needs a landing is not stated.
- **No pod baseline value changes** (rotor pair, motor, hub, blade shape, duct). The 6 in stand's "1.21× turn" test point is now optional.

**Depends on the course, still an assumption:** every energy, turn and thermal figure in this section assumes the circuit can be flown at 65–80 mph with turns of 365 m radius or more. If the venue forces tighter turns, redo this with the published radius.
- *Dec 13, later (section 15):* done for radii of 150–500 m with a racetrack model. The figures above hold at 365 m and more (2.0 m² wing: 1.80–1.81 kWh with reserve). At 250 m it is 2.19 kWh and at 150 m 4.22 kWh, because the 15° bank holds turns to 57 and 44 mph, below the speed at which the 2.0 m² wing carries 280 lb (68 mph). The design response is in section 15.

### DLC-2 announcement of Dec 17 and DLC-1 lessons (read Dec 20, 2026)

Sources: DARPA news release "DARPA Lift Challenge doubles the stakes" (Dec 17, 2026, darpa.mil/news/2026/lift-challenge-2-prizes); the DLC-2 page and its Resources page, rechecked Dec 20; "Lessons from DLC-1 competitors" (PDF, Dec 2026, linked from the Resources page; it gives the teams' own views, not DARPA's). Still not read: the special notice PDF and the text of FAA Exemption No. 26706.

**What the Dec 17 release adds**

| Item | DLC-2, Dec 17 release | Was assumed or published before | Effect on the design |
|---|---|---|---|
| Prizes | $13 million in all, which "doubles the previous prize pool"; no breakdown by prize or category | "millions of dollars are at stake" (DLC-2 page, Nov 2026) | None |
| Aircraft weight | "Aircraft must weigh under 55 lbs, excluding only the authorized payload" | "under 55 lbs." (DLC-2 page) | Confirms that the payload mount, fairing and everything else that is not payload count against 55 lb (verified findings, rules table) |
| Payload-to-weight | Competitors must "exceed a 4:1 payload-to-weight ratio", "potentially as high as 6:1 based on DLC-1 demonstrations" | 4:1 implied by 220 lb on a 55 lb aircraft | The competitive bar may sit well inside the cap: 6:1 at 225 lb is 37.5 lb of aircraft. Weight, already the main problem (section 15, weight check), matters more |
| Payload | "exclusively ... Barbell Standard brand cast iron Olympic barbell gym plates", provided by DARPA | DLC-1: standard cast-iron plates of 2.5–45 lb (rule 4) | Design the payload mount around Olympic plates (2 in, about 50 mm, centre hole). The brand fixes plate diameters and thicknesses, so the stack's size and drag (0.03 m² faired, 0.08 m² bare, verified findings) can be checked against real plates. Which plate combinations make up 220 lb is not stated (open item 15) |
| Jettison | "Component and depleted-power jettisoning is prohibited" | DLC-1 rule 3.8 let spent energy storage be dropped (slow descent, marked); the verified findings assumed the same for 2028 | Supersedes the verified findings' "option for spent packs". The design never used it: one pack flies both legs (section 15). No change |
| Course | "intended to be 10 nautical miles in a continuous loop: 8 loaded and 2 unloaded" (one sentence of the release says "10-mile course") | Same (above) | None. Still no radius, lap length or layout |
| Rules and applications | "DARPA will begin releasing draft rules starting in January 2027 on a rolling basis"; team applications begin in 2027 | Rules "over the coming weeks" (Nov video); applications in early 2027 | Open item 13(c): read each draft as it comes out |
| FAA | Exemption extended to Jan 31, 2029, "strictly non-transferable" | Exemption No. 26706 to Jan 31, 2029 | None |
| Programme | Programme manager Phillip "Donna" Smith is handing over to Shawn Naigle | — | — |

Still not stated: the government tracker (open item 10), the scoring formula beyond the ratio, the altitude band, the time limit and the turn radius.

**What the DLC-1 lessons mean here** (only those that bear on this design; the PDF has no figures for motor heat, weights, payload attachment, transitions or turns):

- **Autonomy.** Teams found autopilot, waypoint navigation and altitude control "essentially mandatory", because manual flight could not hold the course boundaries. Plan the circuit legs on autopilot from the start; the flight controller belongs in the control work of open item 6.
- **Heading.** Compasses were "highly susceptible to interference", and teams suggest dual RTK GPS for heading. This aircraft draws about 1,070–1,190 A from its 12S pack at hover power (section 15), so a magnetometer near the power wiring is likely to be unreliable: plan on GPS heading.
- **Battery supply.** High-end cell makers, Amprius by name, "can sell out months before the event". The baseline pack uses 96 Amprius SA88 cells (section 15), so lead time joins open item 14.
- **The empty aircraft.** Light, low-disk-loading rotors were "highly gust-sensitive when unloaded", and flying empty needed more control bandwidth. The ducted pods are not low in disk loading when loaded (about 30 lb/ft²), but the unloaded leg changes the picture:
  - Disk loading falls to about 6 lb/ft²: 55 lb ÷ (4 × π × (10.25 in)² ÷ 144) = 55 ÷ 9.17 ft².
  - Each pod runs at about 13.75 lbf and about 1,970–2,160 rpm (section 10, revision 1 table), against 4,410–4,830 rpm loaded, where speed-controlled thrust responds most slowly.
  - On the 2.75 m² wing the wing loading falls from 46 kg/m² loaded (127.0 kg ÷ 2.75) to 9.1 kg/m² empty (24.9 kg ÷ 2.75). Gust load factor scales with 1 / wing loading, so the same gust gives the empty aircraft about 5 times the loaded aircraft's load factor.
  - So the unloaded hover, transition and cruise need their own cases in the gust and attitude simulation (open item 6).
- **Ground handling.** Landing gear had to cope with unimproved ground and long grass, and every tip-over called for an inspection for hidden damage. The gear is not designed yet; with the pods vertical for takeoff and landing, the duct exits' height above grass is part of it.
- **Test approach.** "Learn small, then scale up", tethered flight tests, spares for attrition, and a budget of about double the estimate. The 6 in stand and the full-size single-pod bench (open item 4) follow that order; a tethered hover of the aircraft would be the next step after the bench.

**Effect, both legs:** no pod baseline value changes (rotor pair, motor, hub, blade, duct, battery, wing). Loaded leg: no change; the 6:1 remark adds to the weight problem. Unloaded leg: the lessons point to control and gust response, not energy, as its risk. The course is still an assumption: the release gives no radius or layout.

## 15. Circuit-course design CD-1 with a solid-state battery (Dec 13, 2026)

**Constraints from the user (Dec 13):** keep the quad tilt-duct architecture; keep the rotor geometry and the pod and nacelle configuration (maximum lift); assume a solid-state battery. So the pods, rotors, ducts, motors and ESCs do not change. What changes is the battery, the wing area, the flight speeds and every mission figure.

**Model:** `claude/code/circuit_design.py` (run Dec 13). Same first-order model and constants as `lane_energy.py` and `circuit_energy.py`: ISA sea level, four 20.5 in pods, FM 0.80 (open-rotor referenced) on induced power, cruise propulsive efficiency 0.65, drivetrain 0.88, wing AR 9, e 0.8, usable CL 1.1, verified-findings drag areas, 280 lb loaded and 55 lb unloaded (the rule cap, as elsewhere in this log). Checks: loaded hover 43.2 kW, unloaded hover 3.76 kW, 275 lb straight at 80 mph 8.33 kW (verified findings 8.1 kW).

**Course assumptions (my picks; DARPA has published only "circuit" and "about 15° of bank"):**
- Racetrack: two 300 m straights and two semicircles of radius R = 150, 250, 365 or 500 m.
- Coordinated turns at no more than 15° of bank, so turn speed = min(cruise speed, √(g R tan 15°)) = 44.4 / 57.3 / 69.3 / 81.1 mph.
- Lap 1,542 / 2,171 / 2,893 / 3,742 m, so 8 nm is 9.6 / 6.8 / 5.1 / 4.0 laps and 2 nm is 2.4 / 1.7 / 1.3 / 1.0 laps.
- The payload is deposited after a landing.
- Each leg: 3 s hover pop, accelerate at 0.2 g to cruise speed, climb to 150 ft (potential energy ÷ 0.65 ÷ 0.88), laps with 0.15 g speed changes into and out of each turn (straight-line speed capped so that they fit in 300 m), decelerate at 0.2 g, 15.5 s of hover to land; unloaded 22.5 s of hover at each end (45 s in all, as in the verified findings).
- Not modelled: tilt and transition dynamics, edgewise duct losses, wind, and the venue's limits (visual line of sight, 250 ft ceiling, boundaries).

### Solid-state battery options

What the pack must do: give 1.10 × hover = 1.10 × 43.2 = **47.5 kW** (the simulated peak is 44.7 kW), and store **1.66–2.95 kWh** including the 20% reserve on the circuit (CD-1, below). That is a power-to-energy ratio of about 16–29C, so **power sizes the pack**, as it did on the straight course.

"Solid-state" drone packs on sale in 2026 are semi-solid: a gel or solid electrolyte with a small liquid fraction. The all-solid-state cells now in production publish no discharge rate (see the last rows below), so none of them can be sized for a 47.5 kW hover yet.

| Option (pack level) | Type | Wh/kg | kW/kg used for sizing | Pack for 47.5 kW | Notes |
|---|---|---|---|---|---|
| High-power Li-ion (current assumption) | liquid Li-ion | 210 | 6.0 | 7.9 kg | Verified-findings budget |
| **GEB-HL-24S40000-SS** | semi-solid pack | 234 (3,552 Wh ÷ 15.2 kg) | **3.51** (600 A × 88.8 V ÷ 15.2 kg; 15C continuous) | **13.6 kg** | Chosen. Listed as 15C continuous, 25C burst. 24S as sold; needs a 12S build for these motors |
| Same, at its 25C burst | semi-solid pack | 234 | 5.84 | 8.1 kg | Unconfirmed: the listed 600 A peak is only 15C, and no burst duration is given |
| XINGTO 14S 36 Ah | semi-solid pack | 330 | 3.30 (10C, 360 A) | 14.4 kg | From a third-party article; 14S |
| Grepow 10C cell GRP9067124 (13.7 Ah, 157 g) | semi-solid cell | 274 (323 cell × 0.85 pack factor) | 2.74 (10C for ≤15 s); 1.20 continuous (60 A) | 17.3 kg | Pulse shorter than one takeoff or landing block |
| Tattu 380 Wh/kg 15 Ah 8S | semi-solid pack | 380 | 1.90 (90 A for ≤15 s); 0.95 continuous (45 A) | 25.0 kg | An endurance pack: highest Wh/kg, lowest power |
| Amprius SiCore SA88 (10.2 Ah) | silicon-anode Li-ion, **not** solid-state (reference) | 292 (365 cell × 0.80) | 4.38 (15C for ≤30 s); 2.92 continuous (10C) | 10.9 kg | Needs 30 psi cell compression |
| ProLogium Gen 3.5 (185.4 Ah) | all-solid-state | 381 cell (TÜV) | not published | — | Mass production since Sep 2026; automotive format |
| Ganfeng 500 Wh/kg-class (10 Ah) | solid-state lithium metal | about 500 cell | not published | — | Small-batch production 2026 |
| Enpower "Sky Series" | solid-state, for drones | 403 cell | not published | — | — |

- Pack mass for power = 47.5 kW ÷ (kW/kg); for energy = kWh with reserve ÷ (Wh/kg ÷ 1,000); the larger one sizes the pack. The pack factors (0.85 for cells, 0.80 for Amprius with its compression fixture) are my assumptions. Wh/kg is quoted at a low discharge rate; at 10–15C usable energy is lower.
- The packs with the most Wh/kg have the least power (Tattu 380 Wh/kg: 1.90 kW/kg). For this aircraft, shop on kW/kg for 20–30 s, not on Wh/kg.
- Pulse length: the loaded leg spends about 32 s above 0.7 × hover power, in two blocks (takeoff and transition; landing). A ≤15 s pulse rating (Grepow, Tattu) is shorter than one block.
- Current at 12S: 47.5 kW ÷ 44.4 V = 1,071 A in all (134 A per motor); 1,189 A (149 A per motor) at 40 V late in the pack. This matches the 123–147 A DC per motor in section 10.
- **Pick: a high-rate semi-solid pack of at least 15C continuous, GEB-HL-24S40000-SS class, built as 12S: 13.6 kg, 3.17 kWh, 47.7 kW.** If the 25C burst is confirmed for about 20 s, the same chemistry gives 8.1 kg (open item 14).

### CD-1: the circuit design (proposed Dec 13)

| | Old design (straight-course budget, verified findings) | **CD-1** |
|---|---|---|
| Pods, rotors, ducts, nacelles, motors, ESCs | Practical pick, 20.5 in, 8 × C8030-160KV | Unchanged |
| Wing (lifting pylons) | 2.0 m² (3.2 kg) | **2.75 m²** (4.4 kg; span 5.0 m at AR 9, was 4.2 m) |
| Battery | High-power Li-ion, 210 Wh/kg, 6 kW/kg: 7.9 kg | **Semi-solid 15C, 234 Wh/kg, 3.51 kW/kg: 13.6 kg, 3.17 kWh** |
| Battery sized by | Hover power | Hover power |
| Aircraft | 74.6 lb | **89.9 lb** (34.9 lb over the cap) |

Mass: motors 8.92 + ESCs 2.2 + wiring 1.0 + ducts and rotors 6.4 + rest of aircraft without wing 4.3 + wing 4.4 + battery 13.6 = 40.8 kg = 89.9 lb.

**Why 2.75 m².** The course radius is unknown, so the pack has to cover every assumed radius. The 13.6 kg pack is fixed by power and holds 3.17 kWh. 2.75 m² is the smallest wing (in 0.25 m² steps) whose 150 m case fits in that: it needs 2.95 kWh. With the old 2.0 m² wing the 150 m case needs 4.22 kWh, which would make the pack 18.0 kg (energy-sized) and the aircraft 97.1 lb. On a 150 m circuit the 15° bank holds turns to 44.4 mph, below the speed at which the wing carries 280 lb (2.0 m²: 68 mph; 2.75 m²: 58 mph), and the turns are 61% of each lap (942 of 1,542 m), so the ducts carry the shortfall for most of the leg.

CD-1 on each assumed radius (cruise speed chosen for least energy):

| Turn radius | Cruise / turns | Loaded leg (225 lb, 8 nm) | Unloaded leg (0 lb, 2 nm) | Mission with 20% reserve | Fits 3.17 kWh |
|---|---|---|---|---|---|
| 150 m | 55 / 44.4 mph | 2.34 kWh, 12.2 min | 0.11 kWh, 3.9 min | 2.95 kWh | Yes |
| 250 m | 55 / 55 mph | 1.29 kWh, 10.6 min | 0.12 kWh, 3.5 min | 1.69 kWh | Yes |
| 365 m | 55 / 55 mph | 1.27 kWh, 10.6 min | 0.12 kWh, 3.5 min | 1.67 kWh | Yes |
| 500 m | 55 / 55 mph | 1.26 kWh, 10.6 min | 0.12 kWh, 3.5 min | 1.66 kWh | Yes |

- Energy is flat from 55 to 75 mph on radii of 250 m or more (250 m: 1.41 kWh at 55 mph and 1.49 kWh at 70 mph for both legs), so the spare energy in the power-sized pack lets the aircraft fly faster for the time tie-break.
- Loads: thrust at most 1.02 × weight in the simulation (1.035 in a 15° turn flown wholly on the ducts), inside the motor's 1.06–1.16× headroom. About 32 s per loaded leg above 0.7 × hover power (the lane case was about 14 min).
- Unloaded leg: small on every radius (0.11–0.12 kWh); the 55 lb aircraft is wing-borne above about 30 mph.

**Variants**

| Variant | Battery | Wing | Aircraft | Radii covered |
|---|---|---|---|---|
| **CD-1** | Semi-solid 15C, 13.6 kg (power-sized) | 2.75 m² | **89.9 lb** | 150–500 m |
| CD-1 if the published radius is 250 m or more | Semi-solid 15C, 13.6 kg (power-sized) | 1.5 m² | 85.5 lb | 250–500 m |
| CD-1 if the 25C burst is confirmed | Semi-solid, 12.6 kg (energy-sized) | 2.75 m² | 87.8 lb | 150–500 m |
| Same, radius 250 m or more | Semi-solid, 8.1 kg (power-sized) | 2.75 m² | 78.0 lb | 250–500 m |
| Li-ion instead (reference) | 210 Wh/kg, 14.0 kg (energy-sized) | 2.75 m² | 90.9 lb | 150–500 m |
| Li-ion, radius 250 m or more (reference) | 210 Wh/kg, 8.1 kg | 2.75 m² | 77.8 lb | 250–500 m |
| Amprius SA88 (not solid-state) | 14.4 kg (energy-sized) | 2.0 m² | 89.2 lb | 150–500 m |

**What solid-state costs or saves here.** On circuits of 250 m radius or more the pack is sized by power, and semi-solid packs give about 3.5 kW/kg against 6 kW/kg for high-power Li-ion: the semi-solid design is 85.5 lb against 77.8 lb (+7.7 lb). On a 150 m circuit, where energy grows, the two are about equal (89.9 against 90.9 lb). On the 2026 lane (9.7 kWh with reserve) semi-solid would save weight (25.5–41.5 kg of pack, energy-sized, against 46.2 kg for Li-ion), but nothing closes there. Solid-state pays on this aircraft only if its power density reaches about 6 kW/kg for 20–30 s.

**Weight check.** CD-1 is 34.9 lb over the 55 lb cap, and every variant is at least 22.8 lb over. All power figures here assume the rule-cap gross of 280 lb. At the estimated aircraft weight the gross is higher: at 89.9 lb it is 314.9 lb (×1.125), so 78.7 lbf per pod, 51.5 kW of hover power and 10.7–11.7 N·m of hover torque against the C8030's 11.0 N·m. Already at 74.6 lb (gross 299.6 lb) hover torque is 10.2–11.1 N·m. The pods and motors work only if the aircraft gets close to 55 lb, so the weight problem comes before the battery choice (open item 14).

**Not changed:** rotor pair, blades, hub, duct, nacelle, motors, the 6 in stand. **Superseded:** the old design's battery (high-power Li-ion, 7.9 kg) and wing (2.0 m²) as the current aircraft baseline; section 14's mission total of 1.4–1.5 kWh, which holds only at radii of 365 m or more with the 2.0 m² wing. *Dec 13, latest: the semi-solid battery and the 89.9 lb estimate above are superseded by the subsection below.*

### Battery baseline revised: lightest battery for the CD-1 mission (Dec 13, later)

**Decision from the user (Dec 13):** drop the solid-state (semi-solid) battery, because it made the design heavier, and baseline the lightest battery that flies the CD-1 mission: both legs, any assumed turn radius of 150–500 m, 20% energy reserve, 47.5 kW peak (1.10 × loaded hover), CD-1 airframe (2.75 m² wing). Model: `claude/code/battery_select.py` (imports `circuit_design.py`; run Dec 13).

**Sizing need with the CD-1 wing:** 47.5 kW, and 2.95 kWh with reserve on the worst (150 m) radius, 1.69 kWh on radii of 250 m or more. Pack mass = max(47.5 kW ÷ kW/kg, kWh ÷ (Wh/kg ÷ 1,000)).

**Candidates on one basis** (pack level; power = rated current × nominal cell voltage ÷ cell mass × pack factor; pack factor 0.85 for bare cylindrical cells, 0.80 for Amprius pouch cells with their 30 psi compression fixture, 1.0 for packs sold as packs; a pulse rating is used only where its stated duration covers one hover block of about 20 s; voltage sag under load lowers every option by roughly 10%, so the ranking holds but absolute masses are optimistic):

| Battery | Type, status | Pack Wh/kg | Pack kW/kg used | Power-sized | Energy-sized (150 m) | Pack for CD-1 | Aircraft |
|---|---|---|---|---|---|---|---|
| **Amprius SiCore SA88** (10.2 Ah pouch, 96.5 g, 3.45 V) | Li-ion, silicon anode; Amprius catalog Q4 2026 | 292 | **4.38** (153 A, 15C, for up to 30 s) | 10.9 kg | 10.1 kg | **10.9 kg** (built: 11.6 kg) | **85.5 lb** (built) |
| Rincell RC50T (5.2 Ah 21700, 70 g, 3.6 V, tabless) | Li-ion, silicon-graphite; shipping since Sep 2026 | 227 | 4.37 (100 A continuous); 6.56 at the 150 A pulse, duration not stated | 10.9 kg (7.2 kg on the pulse) | 13.0 kg | 13.0 kg | 88.6 lb |
| Generic high-power Li-ion (earlier assumption) | not a product | 210 | 6.0 | 7.9 kg | 14.0 kg | 14.0 kg | 90.9 lb |
| GEB-HL-24S40000-SS (previous CD-1 pick) | semi-solid | 234 | 3.51 | 13.6 kg | 12.6 kg | 13.6 kg | 89.9 lb |
| Tattu 6S 22 Ah 25C LiPo (2.544 kg, 488 Wh) | LiPo, shipping | 192 | 4.80 (25C); 50C burst, duration not stated | 9.9 kg | 15.3 kg | 15.3 kg | 93.8 lb |
| Molicel P50B (5.0 Ah 21700, 70 g) | Li-ion, shipping | 218 | 2.62 (60 A to an 80 °C cut-off; no pulse rating) | 18.1 kg | 13.5 kg | 18.1 kg | 100.0 lb |
| Molicel P70X (7.0 Ah 21700, about 74 g) | Li-ion, announced Jul 2026, no availability stated | 289 | 8.67 (30C continuous) | 5.5 kg | 10.2 kg | 10.2 kg | 82.5 lb |

- Every option is energy-limited on a 150 m circuit with the CD-1 wing except those whose power is low. The SA88 is the only one strong in both: 292 Wh/kg and 4.38 kW/kg for 30 s, so its power-sized and energy-sized masses nearly match (10.9 against 10.1 kg).
- The P70X would be lighter (10.2 kg; 5.9 kg on radii of 250 m or more) but Molicel has published no availability, mass or pulse data for it; it is a hybrid-car cell rated at 900 W for 5 s. Watch it, don't baseline it.
- *Checked Dec 13 (user's link): Herewin semi-solid UAV packs* (pack level, nominal voltage × rated continuous C; no burst ratings published; quote-only).
  - 12S1P 43.8 V 41 Ah "400 Wh/kg" (5.05 kg): 1.80 kWh, 356 Wh/kg, but 8C = 2.84 kW/kg → 16.7 kg power-sized, aircraft 96.8 lb. The 400 Wh/kg is a cell figure.
  - 24S2P 88.8 V 90 Ah 15C (T12105212K, 26.3 kg): 304 Wh/kg and 4.56 kW/kg at pack level, slightly better than the SA88 (292, 4.38), and 15C is a continuous rating, not a 30 s pulse. Sized for CD-1: 10.4 kg (power) / 9.7 kg (energy, 150 m), aircraft 83.0 lb. But its cells are about 45 Ah, and a 12S build needs at least 71 Ah in parallel at 15C, so whole cells give 12S2P: 13.2 kg (worse than the SA88). A 12S2P of about 36 Ah cells (or 12S3P of 24 Ah) of the same chemistry would be about 10.5 kg, 3.20 kWh, 48.0 kW: aircraft 83.2 lb, energy margin on a 150 m circuit 8%. Cell masses are scaled from the 24S2P pack. Ask Herewin whether the 15C cell exists in about 36 Ah or 24 Ah, its burst rating, and its cycle life at 15C (pack page: ≥500 cycles).
  - 18S2P 68.4 V 66 Ah 10C: 3.24 kW/kg → 14.7 kg; 14S1P 51.1 V 45 Ah 5C: 1.77 kW/kg → 26.9 kg.

**Baseline: Amprius SA88, 12S8P (96 cells).**
- 96 × 96.5 g = 9.3 kg of cells ÷ 0.80 = **11.6 kg pack**; 96 × 10.2 Ah × 3.45 V = **3.38 kWh** nominal.
- Power: 96 × 153 A × 3.45 V = **50.7 kW** for up to 30 s (15C), against 47.5 kW needed; 96 × 102 A × 3.45 V = 33.8 kW continuous (10C). 12S7P gives 44.3 kW at 15C, below the 47.5 kW sizing point, so 8P is the smallest whole-cell build.
- Energy: 3.38 kWh against 2.95 kWh with reserve on a 150 m circuit (15% margin) and 1.69 kWh on radii of 250 m or more. The rated capacity is at C/5; at 10–15C the usable energy is lower, so check the 15% margin against Amprius discharge curves.
- Current: 8 × 153 A = 1,224 A for 30 s and 816 A continuous at the pack, against about 1,070–1,190 A drawn at 47.5 kW (44.4–40 V).
- **Operating limit:** loaded hover (43.2 kW) is above the pack's continuous rating (33.8 kW), so it runs on the 30 s pulse rating. The model's loaded leg spends about 35 s above the continuous rating, split between takeoff and transition and the landing. Keep each loaded hover block under 30 s, with cruise in between; no loaded hover holds. The unloaded aircraft hovers on 3.8 kW, inside the continuous rating.
- Built pack with the CD-1 wing: fixed masses 27.2 kg (motors 8.92 + ESCs 2.2 + wiring 1.0 + ducts and rotors 6.4 + rest without wing 4.3 + wing 4.4) + 11.6 kg = 38.8 kg = **85.5 lb**, 30.5 lb over the cap (semi-solid CD-1: 89.9 lb; −4.4 lb).
- Weight check at 85.5 lb: gross 310.5 lb (×1.109), 77.6 lbf per pod, hover about 50.5 kW, hover torque 10.5–11.5 N·m against the C8030's 11.0 N·m. The pods and motors still work only near 55 lb.

**How to go lighter (decisions for the user, not taken):**

| Option | Battery | Wing | Aircraft | Condition |
|---|---|---|---|---|
| Baseline | SA88 12S8P, 11.6 kg | 2.75 m² (CD-1) | 85.5 lb | Covers 150–500 m with 15% energy margin |
| Same pack, smaller wing | SA88 12S8P, 11.6 kg | 2.50 m² | 84.7 lb | 150 m case needs 3.32 of 3.38 kWh: about 2% margin |
| Same pack, radius 250 m or more | SA88 12S8P, 11.6 kg | 1.50 m² | 81.1 lb | DARPA publishes turns of 250 m or more |
| **Rincell RC50T 12S8P** | 96 cells, **7.9 kg**, 1.80 kWh, 51.8 kW at 150 A | 2.75 m² | **77.4 lb** | Rincell confirms the 150 A pulse for 20–30 s **and** the turns are 250 m or more (a 150 m circuit needs 2.95 kWh: 39% short) |
| RC50T, all radii | 7.9 kg | 4.0 m² (6.0 m span) | 81.8 lb | 150 A pulse confirmed; a 4 m² wing |

The lightest battery that is actually available is therefore the RC50T pack at 7.9 kg, but it flies the full CD-1 mission only with two things not yet known: a pulse rating that lasts a hover block, and a course whose turns are 250 m or more (or a 4 m² wing). Until those are known, the SA88 pack is the lightest one that covers the whole mission on published ratings.

**Superseded (Dec 13, later):** CD-1's semi-solid battery (GEB-HL-24S40000-SS class, 13.6 kg, 3.17 kWh) and its 89.9 lb aircraft estimate; the "Pick" bullet and the CD-1 table above keep the old values for the record.

### Revision 1 of section 13 (superseded Dec 2: duct larger than the user's 6 in limit)

Runs: `claude/code/subscale.py`, `claude/code/motor_compare.py` (both use `coax_duct_model.py` unchanged; full scale reproduces 86.87 lbf at 4,904 / 4,839 rpm).

**Scaling rule: Mach scaling.** Every length × s (duct, R, chords, tip gap, hub; all fractions unchanged); same disk loading and tip speed as full size. Then thrust and power ∝ s², rpm ∝ 1/s, torque ∝ s³, tip Mach unchanged, chord Reynolds number ∝ s. Blade stresses (pull-out and bending) are the same as full size.

**Scale: s = 0.561, an 11.5 in duct (R 145.0 mm, hub 58.0 mm).**
- Chosen so that a Φ50 mm motor sits in the hub with the same diameter ratio as the C8030 in the full-size hub (50 / 58.0 = 0.862; full size 89.1 / 103.4 = 0.862), about 4 mm radial room.
- Reynolds number at 0.75 R in loaded hover: 160k top / 105k bottom (full size 285k / 187k). Keeping the bottom rotor's chord Reynolds number at about 10⁵ or more is the reason not to go smaller. At s = 0.5 it is 94k; at 0.4, 75k.
- Model ranking check (27 conventional cases, 10 kW-equivalent point): Spearman 0.958 against full size; largest change in any case's thrust ratio to the practical pick 0.29 points; thrust at s² scaling 0.47% lower than full size. The model's Reynolds correction is mild (cd ∝ Re^−0.2) and has no laminar separation bubble, so treat differences under about 2% on the stand as unproven for full size until a few geometries are also run at full size.
- Reynolds sweep: running each geometry at several rpm gives the Reynolds trend of its ratio to the reference blade.

**Per-rotor requirement at s = 0.561** (practical pick, torque balanced; FM 0.80 band as in section 10: torque ×1.20–1.31, rpm ×1.00–1.095):

| Point | Model | FM 0.80 sizing | Thrust per pod | Re75 top / bottom |
|---|---|---|---|---|
| 10 kW-equivalent (3.15 kW per pod) | 1.73 N·m @ 8,730 rpm, 1.59 kW | — | 121 N (27.2 lbf) | 177k / 117k |
| Loaded hover (70 lbf-equivalent) | 1.40 N·m @ 7,870 rpm, 1.16 kW | 1.68–1.84 N·m @ 7,870–8,610 rpm, 1.52 kW | 98.0 N (22.0 lbf) | 160k / 105k |
| 1.3× control | 1.83 N·m @ 8,950 rpm | 2.19–2.40 N·m @ 8,950–9,800 rpm | 127 N | 182k / 120k |
| Unloaded hover (13.75 lbf-equivalent) | 0.28 N·m @ 3,510 rpm | 0.33–0.36 N·m @ 3,510–3,850 rpm | 19.2 N | 71k / 47k |

**Motor: T-Motor AT4130 Long Shaft KV300, both rotors, 12S.**
- Φ50 × 79 mm (length includes the long shaft), 405 g, 12N14P, 6 mm shaft, 32 mΩ, 6–12S, 75 A and 3,200 W for 180 s (T-Motor page, checked Dec 2).
- Highest published point at 12S: 2.171 N·m at 10,572 rpm, 43.1 V, 72.3 A, 3.12 kW input (APC 15×8, 100% throttle; 85 °C surface after 10 min at 100%).
- Torque per amp from the 100% points: 2.171 / 72.26 ≈ 0.030 N·m/A (theory 9.549 / 300 = 0.0318; ratio 0.94, close to the C8030's 0.92).
- Full-load speed ≈ 0.817 × KV × V, so about 10,300 rpm at 42 V: covers the 9,800 rpm control point.
- About $120 each (T-Motor shop $119.90; US distributor stock).

| Motor at s = 0.561 | Fits hub | Max torque | Headroom at FM 0.80 / model | Verdict |
|---|---|---|---|---|
| **AT4130 KV300, 12S** | +4.0 mm | 2.17 N·m | **1.18–1.29× / 1.55×** | **Selected** |
| C8030-160KV scaled by s³ (reference) | — | 1.94 N·m | 1.05–1.15× / 1.38× | The flight motor's limits, for emulation |
| AT4130 KV230, 12S | +4.0 mm | 2.10 N·m at 7,891 rpm | 1.14–1.25× / 1.50× | Too slow: about 7,600 rpm at full load at 42 V |
| AT4125 KV250, 12S | +4.0 mm | 1.72 N·m at 8,831 rpm | 0.93–1.02× / 1.23× | Not enough torque |
| AT3520 / AT3530 (Φ43), 4–6S | would suit s = 0.5 | about 1.1–1.2 N·m (1.1–1.4 kW for 180 s) | below the s = 0.5 hover requirement (1.19–1.31 N·m) | Too weak |

Why this is a good analog of the C8030-160KV:
- Same type (outrunner, stock winding), same 12S bus, and KV × s matches: 300 × 0.561 = 168 against 160.
- Slightly more torque headroom than the flight motor, so the stand is not motor-limited. The flight motor's limit can be imposed in the controller: a motor current limit of about 65 A gives 1.94 N·m (11.0 × s³).
- Same hub-to-motor diameter ratio.

**Controller:** a VESC-based 12S FOC controller (for example Flipsky 75100: 14–84 V, 100 A continuous, FOC, USB/CAN/UART, configurable rpm and current limits). Current (torque) and rpm control modes let the stand hold an exact bottom/top rpm ratio for trim and torque-split runs. Log phase current, rpm and temperature.

**Power:** about 1.8 kW electrical per rotor in FM 0.80 hover, about 3.6 kW per stand; about 61 A phase and about 41 A DC per motor at 1.84 N·m. Seconds near the 2.17 N·m maximum take about 72 A per motor.

**Both legs:**
- Loaded leg: hover, the 10 kW-equivalent point and turn bursts are all inside the motor. The 1.21× turn-thrust point (open item 9; depends on the assumed lane course) needs 2.03–2.23 N·m at FM 0.80, at or just above the 2.17 N·m maximum: run only in short bursts.
- Unloaded leg: 0.33–0.36 N·m is about 16% of maximum torque; no motor issue. Its Reynolds numbers (71k / 47k) are well below full size (127k / 83k), so treat unloaded-leg comparisons from the stand as qualitative.
- Transitions and turnarounds (edgewise flow, tilt) are not tested by a static stand.

**Cautions:**
- Blades at full tip speed see full-size stresses (section 5): up to 13 MPa pull-out and 73 MPa bending for rectangular bottom blades. Printed rectangular blades are unsafe; use the tapered thick-root blade (5.8 / 13 MPa) or moulded blades, or run at reduced tip speed.
- Back-to-back AT4130s probably put the rotors about 0.3 D apart; check the body length on T-Motor's drawing.
- T-Motor's 10-minute temperature is in open-prop airflow; inside the centre body, monitor temperature.

## 16. Stand test plan: first campaign (Dec 14, 2026)

**Decision (user, Dec 14):** run this plan for the first 6 in stand campaign in place of the full 150-configuration matrix (section 13, "Test count"). Run sheet: `python3 testplan_6in.py --runsheet [rho]` (project doc `claude/code/testplan_6in.py`; writes `testplan_6in_runsheet_rho<rho>.csv`). Print files: `DLC_6in_stand_print_package.zip` on the laptop (below).

**Why a reduced plan.** In the model every conventional pair is within ±1.1% of A/B in thrust at equal power and −1.3% to +1.8% in hover power (section 13, test matrix). That is below what the model resolves and probably below what the stand resolves. The plan spends its runs on effects that are large enough to measure and that change a full-size decision:
- the torque split, read as the speed ratio k that balances torque;
- the printed surface;
- the trailing edge;
- the inlet lip;
- the tip gap.

13 configurations in 23 runs, against 150 configurations and about 180 runs.

**Rotor sets**
- **v7 A/B in PAHT-CF** (`A_top_CCW`, `B_bottom_CW`, 0.4 mm nozzle): the pair for the finish, speed-ratio and duct runs. Run unsanded first (runs 2.1-2.2), then sand and run again.
- **v6, all ten rotors in PETG HF** (0.2 mm nozzle): the family for the rotor-design runs (phase 4), referenced to the v6 A/B pair. All of them share the 3.5% c trailing edge, so the pair comparisons are not mixed with an edge difference (section 13, "3D CFD of the v7 and v6 rotors"). This settles the C/D question for this campaign.
- **Sanding (my recommendation, from the v7 study's printed-surface result):**
  - Print every rotor's blades at 0.08 mm layers, and sand every rotor the same way: 400 then 800 grit along the chord until the steps are just gone, leaving the leading edge unrounded and the last 15% of chord unsanded. The only exception is the v7 pair in runs 2.1-2.2.
  - Unsanded steps cost about 4% power and shift k by about 0.02 in the model, as much as the differences being measured.
  - The v6 rotors have no sanding allowance, so they end up to about 0.025 mm per side thinner than designed (about 0.3% of chord at B's 0.75 R). That is small next to the steps it removes.

**Phase 0: before the first run**
- **Before printing the cores:** measure a real XRotor 2807: height (20.5 mm assumed), stationary base height, lead exit height and angle, and screw depth (section 13, nacelle).
- **Stand checks:**
  - Calibrate the load cells: hang weights, fit the 2 × 4 matrix (*Dec 25:* four cells; was 2 × 3).
  - Calibrate each motor's torque per amp on the single-motor bench.
  - Tap-test the mounted stand and keep test points at least 10% away from its modes.
  - Balance every rotor.
  - Measure each core's bore at both rotor planes, and record the tip gap for every run.
- **Proof spins:** proof-spin every rotor, shielded, at 1.2 × its highest planned speed.
  - Highest planned speeds (model, 10 kW-equivalent point): 14,528 rpm (D bottom) to 17,546 rpm (B top, run 4.1).
  - So the proof speeds are 17,430-21,060 rpm.
  - If FM is near 0.80, real speeds can be up to 9.5% higher than the model's. Set each proof speed from the first measured runs.
  - B top's proof speed is at the controller's 21,400 rpm limit. If the stand cannot reach it, cap run 4.1 at a speed that has been proofed.

**Every run**
- **Three trim points:**
  - unloaded-hover equivalent, 5.2 N;
  - loaded-hover equivalent, 26.7 N;
  - 10 kW equivalent, 858 W shaft (model 857 W).
- **At each point:** trim to zero net torque. Hold 10-20 s, then let the motors cool. Log motor temperature, controller current and rpm.
- **Sweep runs:** the runs marked "k ±10%" add a sweep of the speed ratio at loaded hover; read where net torque crosses zero.
- **Altitude:** the values are for sea level, ρ 1.225 kg/m³. At altitude keep the rpm set points: thrust is about 14% lower at 5,000 ft (ρ 1.056 kg/m³; `testplan_6in.py --runsheet 1.056`).

**Run sheet** (D0 = base core, D0 lip, D0 diffuser; rpm are the model's torque-balanced starting values at loaded hover; power changes at equal thrust):

| Run | Pair | Rotors | Duct | Sweep | Loaded-hover rpm top / bottom | Model expects | CFD expects |
|---|---|---|---|---|---|---|---|
| 1.1 | A/B | v6 | D0 | k ±10% | 15,230 / 15,021 | k 0.981 | k about 1.063 |
| 1.2 | A/B | v6 | D0 | | 15,230 / 15,021 | repeat, after cool-down | |
| 1.3 | A/B | v6 | D0 | | 15,230 / 15,021 | repeat, rotors refitted | |
| 2.1 | A/B | v7 unsanded | D0 | k ±10% | 15,230 / 15,021 | power +4.0% vs sanded (2.3); k 0.964 | |
| 2.2 | A/B | v7 unsanded | D0 | | 15,230 / 15,021 | repeat | |
| 2.3 | A/B | v7 sanded | D0 | k ±10% | 15,230 / 15,021 | k 0.983; power −1.6% vs v6 A/B | k about 1.045; power −3.5% vs v6 A/B |
| 2.4 | A/B | v7 sanded | D0 | | 15,230 / 15,021 | repeat | |
| 2.5 | A/B | v6 | D0 | | 15,230 / 15,021 | bracket | |
| 3.1 | A/B | v7 | lip L1 | | 15,413 / 15,131 | power +5.6% vs D0 | power +15.8% vs D0 |
| 3.2 | A/B | v7 | lip L3 | | 15,118 / 14,954 | power −3.4% vs D0 | not run |
| 3.3 | A/B | v7 | D0 | | 15,230 / 15,021 | bracket | |
| 3.4 | A/B | v7 | diffuser X0 | | 15,018 / 14,660 | power −0.4% vs D0 | not run |
| 3.5 | A/B | v7 | diffuser X2 | | 15,581 / 15,567 | power +1.3% vs D0 | not run |
| 3.6 | A/B | v7 | D0 | | 15,230 / 15,021 | bracket | |
| 3.7 | A/B | v7 | G2 core | k ±10% | 15,432 / 15,076 | power +6.8% vs D0 | power +4.4% vs D0 |
| 3.8 | A/B | v7 | D0 | | 15,230 / 15,021 | bracket (motors back in the base core) | |
| 4.1 | B/A | v6 | D0 | k ±10% | 15,930 / 14,377 | power +0.2% vs v6 A/B; k 0.903; 14% of span stalled | |
| 4.2 | C/C | v6 | D0 | k ±10% | 15,321 / 14,411 | power +0.0%; k 0.941 | |
| 4.3 | D/B | v6 | D0 | k ±10% | 13,895 / 15,111 | power −0.4%; k 1.088 | |
| 4.4 | A/B | v6 | D0 | | 15,230 / 15,021 | bracket | |
| 4.5 | A/D | v6 | D0 | k ±10% | 15,500 / 13,147 | power −1.1%; k 0.848; 22% of span stalled | |
| 4.6 | E/E | v6 | D0 | k ±10% | 15,928 / 14,971 | power +4.1%; k 0.940 | |
| 4.7 | A/B | v6 | D0 | | 15,230 / 15,021 | bracket | |

Sources:
- Model k for the v6 and v7 A/B pairs: the BEMT trim (0.986) plus the v7 study's printed-surface shifts (−0.005 for v6, −0.003 for v7 sanded, −0.022 for v7 unsanded).
- Duct and pair expectations: `coax_duct_model.py` through `duct_variants_6in.py` and `testplan_6in.py`. These reproduce section 13 (A/B on D0: 638 W, k 0.986; L1 +5.6%, G2 +6.8%).
- CFD: section 13.

**How to read the results**
- **Resolution:** the stand's resolution is the spread of runs 1.1-1.3 and of the bracket runs (2.5, 3.3, 3.6, 3.8, 4.4, 4.7). Normalize every run to the bracketing reference runs, and treat smaller differences as unresolved.
- **Finish:** 2.1 against 2.3 (same rotors).
- **Speed ratio:** 2.3 (v7) and 1.1 (v6) against the model's 0.983 and 0.981 and the CFD's 1.045 and 1.063. This is the stand's main check of the torque split, and it feeds the motor bench gate (section 10).
- **Trailing edge (2.3 against 1.1):** the comparison also includes the material.
  - At hover, the PETG HF rotors grow 0.13-0.14 mm at the tip and PAHT-CF 0.05 mm (section 13, FEA). So the v7 pair runs with about 0.09 mm more tip gap, worth about +0.9% power at 1% per 0.1 mm.
  - Expect the v7 pair to need about 0.7% (model) to 2.6% (CFD) less power than v6, not 1.6-3.5%.
- **Ducts:** compare each with the bracketing D0 runs. The lip is the clearest test (model +5.6%, CFD +15.8% for L1). L3 decides whether a larger full-size lip is worth its duct mass. G2 sets the full-size tip-gap tolerance. X0 and X2 are near resolution.
- **Rotor designs:** read k first; the model spread is 0.85-1.09 across the six pairs. Rank on power only where a difference beats the repeat spread. A/D checks the predicted bottom-rotor stall (22% of span); E/E closes the toroid question (model +4.1% power, band from the trade study).

**Both legs and the course**
- All three trim points (loaded hover, 10 kW and unloaded hover equivalents) are run every time. The unloaded point is qualitative only (Re 24-37k).
- Dropped: the 1.21× turn point. It came from the lane course; the 15° circuit needs 1.035× (section 14). That depends on the course assumption.
- Optional: the 1.3× control burst.

**Not answered by the stand.** These need the full-size single-pod bench (open item 4):
- absolute FM (the FM 0.80 sizing assumption);
- full-size hover torque against the C8030's 11.0 N·m (bench gate);
- motor heat over a mission;
- tilt, transition, edgewise flow and forward flight.

**Print package** (`DLC_6in_stand\DLC_6in_stand_print_package.zip` on the laptop; my picks: a spare of each v7 rotor, and the nacelle infill and walls):

| Folder | Parts | Material and printer | Notes |
|---|---|---|---|
| `1_rotors_v7_PAHT-CF` | A_top_CCW, B_bottom_CW (print 2 of each: one spare) | Bambu PAHT-CF, dried; 0.4 mm hardened nozzle; H3C (heated chamber) or P1S | 0.08 mm layers in the blades, 100% infill, Support for PA/PET interface, tree supports under the pressure side; 18.3 / 17.6 g |
| `2_rotors_v6_PETG-HF\A` to `\E` | top_CCW and bottom_CW of each of A-E (10) | PETG HF; P1S with the 0.2 mm nozzle | 0.08 mm layers in the blades, 100% infill, Support for PLA/PETG interface; 20.3-22.8 g |
| `3_nacelle_PETG\1_core_baseline` | core_base_top, core_base_bottom | PETG Basic or HF; 0.4 mm nozzle; either printer | no supports, mating face down; 254 / 237 g solid |
| `3_nacelle_PETG\2_core_G2_tip_gap` | core_G2_top, core_G2_bottom | as above | 232 / 219 g solid |
| `3_nacelle_PETG\3_lips` | lip_D0_r07, lip_L1_r03, lip_L3_r13 | as above | 224 / 82 / 681 g solid; L3 is the largest part (Φ232 mm) |
| `3_nacelle_PETG\4_diffusers` | diffuser_D0_s110, X0_s100, X2_s125 | as above | 185 / 188 / 182 g solid |
| `4_not_designed_yet` | none (README only) | — | stand frame plates, nacelle adapter (bolts to the six M4 joint-flange holes), load-cell mounts and over-travel stops. *Superseded Dec 25 by the next row* |
| `4_stand_brackets_PETG` (*Dec 25, to be added*) | ear_bracket × 2, corner_block × 2, post_clamp_right, post_clamp_left | PETG; 0.4 mm nozzle; either printer | 5 walls, solid, no supports; 34 / 79 / 79 / 79 g |

- *Dec 25:* the core masses are now 302 / 284 g (baseline top / bottom) and 280 / 267 g (G2), with the strut redesign and the ears. Older cores do not fit the stand.
- *Dec 20:* print the struts, root bosses, motor plate and shell solid. In Phase 0, also balance every rotor to about 0.1 g·mm and find the centre body's sideways modes in the tap test (FEA: about 210–220 Hz, crossed near 12,800–13,100 rpm).

- **Print order, by test phase:**
  1. Base cores, D0 lip and D0 diffuser.
  2. v6 A_top and B_bottom.
  3. v7 pair.
  4. L1, L3, X0, X2 and the G2 cores.
  5. The other eight v6 rotors.
- **Materials:** about 0.1 kg of PAHT-CF; about 0.25 kg of PETG HF for the rotors; up to 2.5 kg of PETG for the nacelle if printed solid, less with sparse infill. *Dec 25:* 2.7 kg with the new cores, plus 0.4 kg for the brackets; PETG HF is discontinued (section 13, "Low-cost stand (Dec 25)").
