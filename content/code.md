# Models & Code

## Files

| File | What it does | View | Download |
|---|---|---|---|
| `coax_duct_model.py` | BEMT model of the ducted coaxial pod; runs the 108-case study | [view](#/source/model) | [file](sources/code/coax_duct_model.py) |
| `validation.py` | Calibration and validation suite | [view](#/source/validation) | [file](sources/code/validation.py) |
| `motor_req.py` | Motor requirement runs: hover, control and unloaded points, torque split, hub size | [view](#/source/motorreq) | [file](sources/code/motor_req.py) |
| `lane_energy.py` | Rough speed-profile check of lane-course energy for both legs; turn thrust check (Dec 2) | [view](#/source/lane) | [file](sources/code/lane_energy.py) |
| `DuctedFanPropeller.FCMacro` | FreeCAD macro that builds the propeller solid | [view](#/source/macro) | [file](sources/code/DuctedFanPropeller.FCMacro) |
| `subscale.py` | Sub-scale stand sizing: scaled operating points, Reynolds numbers, ranking check (Dec 2) | [view](#/source/subscale) | [file](sources/code/subscale.py) |
| `motor_compare.py` | Stand motor requirement against published motor data (revision 1, 0.561 scale; Dec 2) | [view](#/source/motorcmp) | [file](sources/code/motor_compare.py) |
| `stand_6in.py` | 6 in stand: requirement, hub size, tip-gap sensitivity, motor check (Dec 2) | [view](#/source/stand) | [file](sources/code/stand_6in.py) |
| `testplan_6in.py` | 6 in stand test matrix: 5 designs, 25 pairs, writes a CSV (Dec 2) | [view](#/source/testplan) | [file](sources/code/testplan_6in.py) |
| `duct_variants_6in.py` | 6 in stand duct variants D0, L1, L3, X0, X2, G2 (Dec 6) | [view](#/source/ductvar) | [file](sources/code/duct_variants_6in.py) |
| `DLC_6in_Rotors.FCMacro` | FreeCAD macro: the 10 stand rotors A–E with the v4 uniform hub; STEP and print STL per part (Dec 6) | [view](#/source/rotormacro) | [file](sources/code/DLC_6in_Rotors.FCMacro) |
| `DLC_6in_Nacelle.FCMacro` | FreeCAD macro: split nacelle cores, lips and diffusers, D0 reference assembly (Dec 6) | [view](#/source/nacellemacro) | [file](sources/code/DLC_6in_Nacelle.FCMacro) |
| `cfd/cfd_geometry.py`, `cfd_case.py`, `cfd_mesh.py`, `cfd_solve.py`, `variant_setup.py` | CFD of the 6 in nacelle: geometry, CfdOF case, mesh, MRF solve setup, one-call duct variant (run from FreeCAD's Python console; Dec 6) | [geometry](#/source/cfdgeom), [case](#/source/cfdcase), [solve](#/source/cfdsolve) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/cfd) |
| `cfd/bg.py`, `queue.py`, `mpi_env.py`, `ps_check.py` | Run helpers: background launch of the OpenFOAM scripts, the G2/L1 queue, MS-MPI path, process check (Dec 6) | — | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/cfd) |
| `cfd/pv/compare.py`, `save2.py`, `axial.py`, `mag.py`, `lip.py`, `view.py` | ParaView 5.11 Python: load D0, G2, L1 side by side, switch colouring, zoom to the lip, save the images (Dec 7) | [compare](#/source/pvcompare), [save](#/source/pvsave) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/cfd/pv) |
| `coax_duct_cases.csv` | 108 model cases | [chart and table](#/rotor-trade/all-108-cases) | [file](data/coax_duct_cases.csv) |
| `validation_results.csv` | 18 validation rows | [table](#/rotor-trade/validation) | [file](data/validation_results.csv) |
| `testplan_6in.csv` | 25 stand rotor pairs at sea level | [view](#/source/tpcsv) | [file](data/testplan_6in.csv) |

## Running them

```
python3 coax_duct_model.py              # writes coax_duct_cases.csv
python3 coax_duct_model.py --validate   # writes validation_results.csv
python3 motor_req.py                    # writes motor_req.json
python3 lane_energy.py                  # prints lane and corridor energy, sensitivity, turn check
python3 subscale.py --rank              # scaled operating points and ranking check
python3 stand_6in.py                    # 6 in stand requirement, hub, tip gap, motor check
python3 testplan_6in.py 1.225           # 25 pairs at sea level, writes a CSV
python3 duct_variants_6in.py            # duct variants against D0
# CFD (Windows, FreeCAD 1.1 + CfdOF + blueCFD OpenFOAM 12): run cfd/variant_setup.py from FreeCAD's Python console,
#   then the case's Allmesh.bat and Allrun.bat (cfd/bg.py starts them in the background)
# ParaView 5.11 Python Shell: exec cfd/pv/compare.py, then cfd/pv/save2.py
```

- Change score weights with `--w-thrust 0.5 --w-eff 0.3 --w-unloaded 0.2`. {{trade#files-and-re-running}}
- Change inputs with `--set P0_shaft_W=12000`, or edit `BASE` and the toroidal factors at the top of the file. {{trade#files-and-re-running}}
- FM definitions: open-referenced = T^1.5 / (P·√(2ρA)), which can exceed 1 for a duct; duct-referenced = T^1.5 / (P·√(4ρAσ)), which must be below 1. {{trade#files-and-re-running}}

## Calibration and reproducibility {{!fm}}

- Two constants are each fitted to one published point: κ_x = 1.3306 and lip scale 0.4488. {{audit#reproduced}} {{trade#validation}}
- The Nov 27 audit reproduced every headline number of the 108-case study and all 18 validation rows. {{audit#reproduced}}
- Dec 2 re-run: both CSV files again identical byte for byte; `motor_req.py` and the blade shape study also reproduce. {{log#12}}
- The code files here are from the project's source backup (`coax_duct_model.py`, `validation.py`) and project docs (`motor_req.py`, the macro). Re-running the two backup scripts while building this site (Nov 27) gave CSV files identical byte for byte to the backup's.

## FreeCAD propeller macro

| Parameter | Practical-pick top rotor |
|---|---|
| `N_BLADES` | 4 |
| `R_TIP` | 258.41 mm |
| `HUB_R` | 51.68 mm |
| `ROOT_CHORD` / `TIP_CHORD` | 60.1 mm / 36.0 mm |
| `THETA75` | 25.5° |
| `TC_ROOT` / `TC_TIP` | 0.16 / 0.09 |
| `CAMBER` at `CAMBER_POS` | 0.04 at 0.4 |
| `STACK` | 0.25 chord |
| `ROTATION` | CCW from above, thrust +Z |
| `BORE_D` | 10.0 mm |
| `DENSITY_G_MM3` | 0.00155 (carbon/epoxy) |

Source: {{macro}}

Variants: best-case top rotor `THETA75 = 22.5`. Practical-pick bottom rotor `N_BLADES = 8`, `ROOT_CHORD = 40.0`, `TIP_CHORD = 24.0`, `THETA75 = 22.5`, `ROTATION = "CW"`. Best-case bottom rotor: the same with `THETA75 = 25.5`. {{log#8}}

## Where things live

| Item | Location | Notes |
|---|---|---|
| Trade study summary (108 cases) | Project doc `claude/Dual-Rotor Ducted Fan Trade Study (108 cases).md` | Also exported as an 8-page PDF (Nov 19), held by the user. Reproduced in full Nov 27 |
| Motor selection study | Project doc `claude/Pod Motor Selection Study.md` | Nov 24. Requirements, torque-split runs, candidates, KV/voltage, decision gate. Corrected Nov 27 |
| Verification audit | Project doc `claude/Trade Study Verification Audit (Nov 27 2026).md` | Nov 27. What reproduced, 11 corrections, what was not re-checked |
| BEMT model (Python) | Project doc `claude/code/coax_duct_model.py` | Run `python3 coax_duct_model.py`; writes `coax_duct_cases.csv` |
| Motor requirement runs | Project doc `claude/code/motor_req.py` | Imports `coax_duct_model.py`; hover / control / unloaded points, torque-split sweep, hub-size sweep |
| Validation suite | Project doc `claude/code/validation.py` | `python3 coax_duct_model.py --validate` |
| Lane-course energy check | Project doc `claude/code/lane_energy.py` | Dec 2. `python3 lane_energy.py`. Quasi-steady speed-profile estimate of lane and corridor energy for both legs, sensitivity cases, turn thrust check |
| Sub-scale test stand sizing | Project docs `claude/code/subscale.py`, `claude/code/motor_compare.py` and `claude/code/stand_6in.py` | Dec 2. All import `coax_duct_model.py` unchanged. `python3 subscale.py --rank` (scaled operating points, Reynolds numbers, ranking check); `python3 motor_compare.py <scale>` (requirement vs published motor data, revision 1); `python3 stand_6in.py` (6 in stand: requirement, hub size, tip-gap sensitivity, motor check, revision 2); `python3 testplan_6in.py [rho]` (5 designs × 5 = 25 pairs, writes a CSV). Section 13 |
| 6 in stand rotors (CAD), v4 uniform hub (current) | FreeCAD macro `DLC_6in_Rotors_v4.FCMacro` in the user's FreeCAD macro folder; copy in project doc `claude/code/DLC_6in_Rotors.FCMacro` (now v4). Outputs on the user's laptop in `DLC_6in_stand\rotors_v4\`: `DLC_6in_Rotors_v4.FCStd` (all 10 parts), per part `<name>.step` (as installed) and `<name>_print.stl` (print orientation), `build_report.txt` | Dec 6. All 10 parts single valid solids, one hub for all designs. *Superseded:* Dec 2 build with per-design hubs, still on the user's laptop in `DLC_6in_rotors\` (macro `DLC_6in_Rotors.FCMacro` in the macro folder); do not print those. Section 13 |
| 6 in stand nacelle and duct variants (CAD) | FreeCAD macro `DLC_6in_Nacelle.FCMacro` in the user's macro folder; copy in project doc `claude/code/DLC_6in_Nacelle.FCMacro`. Outputs on the user's laptop in `DLC_6in_stand\nacelle\`: `DLC_6in_Nacelle.FCStd` (10 print parts laid out, plus a D0 reference assembly with motor and rotor envelopes), per part `<name>.step` (as installed, z = 0 at the motor mid-plane) and `<name>_print.stl` (print orientation), `build_report.txt` | Dec 6. All 10 parts single valid solids, all fit the P1S; zero interference with the motors, rotor hubs and rotor discs. Model runs for the duct variants: project doc `claude/code/duct_variants_6in.py`. Section 13 |
| 6 in stand CFD (OpenFOAM via CfdOF) | Scripts on the user's laptop in `DLC_6in_stand\cfd\scripts\` (run from the FreeCAD Python console); cases in `...\cfd\cases\` (D0), `cases_G2\`, `cases_L1\`; forces in each case's `postProcessing\forces_*\0\forces.dat`; copies of the main scripts in project docs `claude/code/cfd/` (paths made user-independent) | Dec 6–7. FreeCAD 1.1.4 + CfdOF, OpenFOAM 12 (blueCFD-Core 2024-1), MS-MPI. Section 13, CFD |
| 6 in stand CFD images and ParaView scripts | Images on the user's laptop in `DLC_6in_stand\cfd\images\` (`lip_axial_velocity_D0_G2_L1.png`, `duct_axial_velocity_D0_G2_L1.png`, `duct_velocity_magnitude_D0_G2_L1.png`); ParaView scripts in `...\cfd\scripts\pv\` (`compare.py` loads all three cases side by side, `save2.py` re-saves the images; run from ParaView 5.11's View → Python Shell); copies in project docs `claude/code/cfd/pv/` | Dec 7. Section 13, CFD |
| Reference website (findings by topic) | https://jasonbentley93.github.io/darpa-lift-2028-findings/ | Public, GitHub Pages, live since Nov 27. *Dec 7:* restyled as an encyclopedia article: a short main article (`content/article.md`) with an infobox, every statement footnoted to the topic page or source passage that justifies it (References and Notes at the bottom of each page), caveats moved to a Disclaimers page in the footer. Also a Baseline data page, the topic pages, document conflicts (Open Items), decision history with superseded values, changelog. A commit appears on the site within minutes, no rebuild |
| Website repo | GitHub `JasonBentley93/darpa-lift-2028-findings` (public), https://github.com/JasonBentley93/darpa-lift-2028-findings | Findings in `content/*.md`, home-page numbers in `data/baseline.json`, public copies of the project docs and code in `sources/`. How to add a finding and the commit convention (`finding:` / `decision:` / `supersede:`): `UPDATING.md`. Edits to project docs do not reach the site until committed there. The public copies leave out the Pod Explorer link, local file paths and personal handles |
| Pod Explorer web app | claude.ai artifact (private link) | 3D pod, sliders, live outputs, sweeps, rank, export. Republished Nov 19 to match the user guide |
| Pod Explorer Windows app | `PodExplorer_1_0_0_portable` (rename to .exe), held by the user | Rebuilt Nov 19, unsigned |
| Pod Explorer User Guide | `PodExplorer_User_Guide.pdf`, 111 pages, held by the user | Quick start, 13 worked examples, parameter reference, physics and hand calculations, validation, design guidance, FAQ, appendices |
| FreeCAD propeller | `DuctedFan_Propeller_4blade_CCW.FCStd` on the user's laptop | Built by macro `DuctedFanPropeller` in FreeCAD 1.1.4's user macro folder; macro source also in project doc `claude/code/DuctedFanPropeller.FCMacro` |

PDFs and the exe cannot be stored as project docs; upload them to the project on claude.ai if they should be available to every chat.

Source: {{log#1}}. Pod Explorer, its user guide and the source backup are not published here.
