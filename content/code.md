# Models & Code

The **models and code** of the project are a small set of Python scripts and FreeCAD macros that produce every number on this site.{{log#1}} At their centre is a blade-element model of the ducted coaxial pod, which runs the 108-case rotor trade study and supplies the motor requirement; the other scripts size the sub-scale test stand, estimate the energy on the 2026 lane and on a circuit, build the CAD parts, set up the CFD and model the printed surface of the stand rotors.{{trade#files-and-re-running}}{{log#13}} All of them are public, and the main results have been reproduced exactly by an independent audit.{{audit#reproduced}}

## Files

The table lists every script, macro and data file published with the site. Each can be read on the site through its "view" link or downloaded as it stands in the repository.{{log#1}}

| File | What it does | View | Download |
|---|---|---|---|
| `coax_duct_model.py` | BEMT model of the ducted coaxial pod; runs the 108-case study | [view](#/source/model) | [file](sources/code/coax_duct_model.py) |
| `validation.py` | Calibration and validation suite | [view](#/source/validation) | [file](sources/code/validation.py) |
| `motor_req.py` | Motor requirement runs: hover, control and unloaded points, torque split, hub size | [view](#/source/motorreq) | [file](sources/code/motor_req.py) |
| `lane_energy.py` | Rough speed-profile check of lane-course energy for both legs; turn thrust check (Dec 2) | [view](#/source/lane) | [file](sources/code/lane_energy.py) |
| `circuit_energy.py` | Turn radius at 15° of bank against speed; steady cruise power and energy on a circuit for both legs (Dec 13) | [view](#/source/circuitenergy) | [file](sources/code/circuit_energy.py) |
| `circuit_design.py` | Circuit-course design CD-1: racetrack mission for both legs over turn radii of 150–500 m, battery options including semi-solid packs, wing sweep, mass budget; writes the design-point CSV (Dec 13) | [view](#/source/circuit) | [file](sources/code/circuit_design.py) |
| `battery_select.py` | Lightest battery for the CD-1 mission: candidate cells and packs on one basis, power- and energy-sized pack mass, whole-cell 12S builds, wing variants (Dec 13) | [view](#/source/battsel) | [file](sources/code/battery_select.py) |
| `DuctedFanPropeller.FCMacro` | FreeCAD macro that builds the propeller solid | [view](#/source/macro) | [file](sources/code/DuctedFanPropeller.FCMacro) |
| `subscale.py` | Sub-scale stand sizing: scaled operating points, Reynolds numbers, ranking check (Dec 2) | [view](#/source/subscale) | [file](sources/code/subscale.py) |
| `motor_compare.py` | Stand motor requirement against published motor data (revision 1, 0.561 scale; Dec 2) | [view](#/source/motorcmp) | [file](sources/code/motor_compare.py) |
| `stand_6in.py` | 6 in stand: requirement, hub size, tip-gap sensitivity, motor check (Dec 2) | [view](#/source/stand) | [file](sources/code/stand_6in.py) |
| `testplan_6in.py` | 6 in stand test matrix: 5 designs, 25 pairs, writes a CSV (Dec 2); with `--runsheet`, the first campaign's 23 runs with set points and expected results (Dec 14) | [view](#/source/testplan) | [file](sources/code/testplan_6in.py) |
| `duct_variants_6in.py` | 6 in stand duct variants D0, L1, L3, X0, X2, G2 (Dec 6) | [view](#/source/ductvar) | [file](sources/code/duct_variants_6in.py) |
| `DLC_6in_Rotors.FCMacro` | FreeCAD macro: the 10 stand rotors A–E with the uniform hub and the v6 blade-root fillets; STEP and print STL per part (Dec 8). A and B in carbon-fibre nylon come from the v7 macro | [view](#/source/rotormacro) | [file](sources/code/DLC_6in_Rotors.FCMacro) |
| `DLC_6in_Rotors_v7.FCMacro` | FreeCAD macro: stand rotors A and B, v7, for PAHT-CF through a 0.4 mm nozzle: one-bead trailing edge, sanding allowance, suction side up in the print files; STEP, print STL and build report (Dec 13) | [view](#/source/rotormacro7) | [file](sources/code/DLC_6in_Rotors_v7.FCMacro) |
| `v7/sections.py`, `cfd2d.py`, `make_cases.py`, `make_calib.py`, `op_points.json` | Stand-rotor and flight-blade sections with each trailing-edge option, an emulation of the slicer's printed surface, 2D section CFD in OpenFOAM with the layer steps in the mesh, the sand-grain roughness calibration, and the hover operating points they start from (Dec 13) | [sections](#/source/sections7), [cfd2d](#/source/cfd2d) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/v7) |
| `v7/stand.py`, `bemt_printed.py` | Stand and full-size operating points from the BEMT model, and the rotor-level effect of each printed section (Dec 13) | [bemt_printed](#/source/bemtprinted) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/v7) |
| `v7/fea7.py`, `fea_run.py` | FEA of the v7 rotors in PAHT-CF: geometry rebuilt in gmsh from the macro's sections, CalculiX one-blade sector (Dec 13) | [fea7](#/source/fea7) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/v7) |
| `v7/render_v7.py`, `README_v7.md` | FreeCAD renders of the built v7 rotors; build, print, finishing and laptop-CFD steps (Dec 13) | [render](#/source/render7), [readme](#/source/v7readme) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/v7) |
| `cfd/cfd_rotor_variants.py` | Force analysis of the v4, v6 and v7 rotor CFD runs: averages, changes, comparison figure (Dec 14) | [view](#/source/cfdvariants) | [file](sources/code/cfd/cfd_rotor_variants.py) |
| `cfd/queue_v7.py` | 3D CFD queue for the v7 and v6 rotor pairs on the laptop; `cfd_geometry.py` and `cfd_solve.py` now take the rotor variant (Dec 13) | [queue](#/source/queue7) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/cfd) |
| `DLC_6in_Nacelle.FCMacro` | FreeCAD macro: split nacelle cores, lips and diffusers, D0 reference assembly (Dec 6; stiffer motor supports Dec 20, mounting ears Dec 25) | [view](#/source/nacellemacro) | [file](sources/code/DLC_6in_Nacelle.FCMacro) |
| `cfd/cfd_geometry.py`, `cfd_case.py`, `cfd_mesh.py`, `cfd_solve.py`, `variant_setup.py` | CFD of the 6 in nacelle: geometry, CfdOF case, mesh, MRF solve setup, one-call duct variant (run from FreeCAD's Python console; Dec 6) | [geometry](#/source/cfdgeom), [case](#/source/cfdcase), [solve](#/source/cfdsolve) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/cfd) |
| `cfd/bg.py`, `queue.py`, `mpi_env.py`, `ps_check.py` | Run helpers: background launch of the OpenFOAM scripts, the G2/L1 queue, MS-MPI path, process check (Dec 6) | — | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/cfd) |
| `cfd/pv/compare.py`, `save2.py`, `axial.py`, `mag.py`, `lip.py`, `view.py` | ParaView 5.11 Python: load D0, G2, L1 side by side, switch colouring, zoom to the lip, save the images (Dec 7) | [compare](#/source/pvcompare), [save](#/source/pvsave) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/cfd/pv) |
| `cfd/pv/view3d.py`, `export3d.py` | ParaView 5.11 Python: 3D cutaway, streamlines and inlet-lip close-up for D0 and L1, and the interactive D0 scene for the browser (Dec 7) | [view3d](#/source/pv3d), [export](#/source/pvexport3d) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/cfd/pv) |
| `fea/fea_rotor.py`, `_helpers.py`, `run_v6.py`, `vtu_v6.py`, `crease.py`, `fea_view_v6.py` | Stand rotor FEA in gmsh and CalculiX: one-blade cyclic sector loaded by spin and the CFD blade pressures, the v6 runs, ParaView output of the whole rotor, the blade-root fold check and the ParaView view (Dec 8) | [fea_rotor](#/source/fearotor), [run](#/source/fearun) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/code/fea) |
| `fea/fea_struts.py`, `drive_struts.py` | FEA of one core half: stiffness, stress and vibration of the struts that hold the motors (Dec 20) | [view](#/source/feastruts) | [file](sources/code/fea/fea_struts.py) |
| `cad/stand/` | Printed brackets of the low-cost stand as STEP and STL files: ear bracket, corner block, right and left post clamps (Dec 25) | [folder](https://github.com/JasonBentley93/darpa-lift-2028-findings/tree/main/sources/cad/stand) | [ear bracket](sources/cad/stand/ear_bracket_print.stl) |
| `coax_duct_cases.csv` | 108 model cases | [summary](#/rotor-trade/top-cases) | [file](data/coax_duct_cases.csv) |
| `validation_results.csv` | 18 validation rows | [table](#/rotor-trade/validation) | [file](data/validation_results.csv) |
| `testplan_6in.csv` | 25 stand rotor pairs at sea level | [view](#/source/tpcsv) | [file](data/testplan_6in.csv) |
| `circuit_design_points.csv` | CD-1 and its variants on each assumed turn radius (Dec 13) | [view](#/source/cdcsv) | [file](data/circuit_design_points.csv) |

## Running them

The Python scripts need only a standard scientific Python installation and run from the command line. Each writes its results to a CSV or JSON file or prints them:

```
python3 coax_duct_model.py              # writes coax_duct_cases.csv
python3 coax_duct_model.py --validate   # writes validation_results.csv
python3 motor_req.py                    # writes motor_req.json
python3 lane_energy.py                  # prints lane and corridor energy, sensitivity, turn check
python3 circuit_energy.py               # turn radius at 15° of bank, circuit cruise energy
python3 circuit_design.py               # circuit design CD-1: writes circuit_design_sweep.csv and circuit_design_points.csv
python3 battery_select.py               # lightest battery for CD-1 (needs circuit_design.py); writes battery_select.csv
python3 subscale.py --rank              # scaled operating points and ranking check
python3 stand_6in.py                    # 6 in stand requirement, hub, tip gap, motor check
python3 testplan_6in.py 1.225           # 25 pairs at sea level, writes a CSV
python3 testplan_6in.py --runsheet 1.225   # first campaign: 23 runs, set points and expectations (needs duct_variants_6in.py)
python3 duct_variants_6in.py            # duct variants against D0
```

The trade study's scoring weights and inputs can be changed from the command line, for example `--w-thrust 0.5 --w-eff 0.3 --w-unloaded 0.2` or `--set P0_shaft_W=12000`.{{trade#files-and-re-running}} The model reports hover efficiency in two ways. Referenced to an open rotor of the same diameter, a duct can score above 1 because the duct itself adds thrust; referenced to the duct's exit area, the figure must stay below 1. The project's sizing rule of 80% uses the first definition.{{trade#files-and-re-running}}{{!fm}}

The CFD runs on Windows. Its setup scripts are run from FreeCAD's Python console with the CfdOF add-on, which writes an OpenFOAM case that is then meshed and solved in the background; the images are made from ParaView's Python shell.{{log#13}}{{cfdcase}}{{pvcompare}}

The v7 stand-rotor scripts run on Linux with gmsh, OpenFOAM v1912 and CalculiX, as they did in the cloud workspace where the results on the test stand page were produced. They expect `coax_duct_model.py` and the v7 macro in the same folder, and the section geometry needs the shapely package. The 2D section runs take one case list per rotor, and the rotor-level step reads all the results files in the folder:{{log#13}}{{cfd2d}}

```
python3 make_cases.py                                       # writes cases_sa_A.json and cases_sa_B.json
python3 cfd2d.py cases_sa_A.json results2d_sa_A.jsonl       # one worker per rotor (and B)
python3 bemt_printed.py                                     # rotor-level effect of the printed sections
FEA_CASES=hover python3 fea_run.py v7 PAHT_CF A             # FEA of rotor A in PAHT-CF (and B)
```

The v7 macro and its render script run in FreeCAD, from the macro menu or the Python console.{{v7readme}}

## Calibration and reproducibility

The rotor model has two constants that are each fitted to a single published measurement, one for the loss of a duct and one for its inlet lip.{{trade#validation}}{{audit#reproduced}} Against the other published points it predicts trends well but over-predicts ducted efficiency by about a third, which is why sizing uses a fixed 80% efficiency rather than the model's figure.{{trade#validation}}{{!fm}}

The November 27 audit reproduced every headline number of the trade study and all eighteen validation rows, and on December 2 both result files were again identical byte for byte, along with the motor runs and the blade shape study.{{audit#reproduced}}{{log#12}}

## FreeCAD propeller macro

A FreeCAD macro builds the full-size rotor as a solid from a handful of parameters at the top of the file: blade count, radius, hub, chord at root and tip, pitch, thickness, camber and spin direction.{{macro}} Its default settings give the practical-pick top rotor:

| Parameter | Practical-pick top rotor |
|---|---|
| Blades | 4 |
| Tip radius / hub radius | 258.41 mm / 51.68 mm |
| Root / tip chord | 60.1 mm / 36.0 mm |
| Pitch at 75% radius | 25.5° |
| Thickness, root / tip | 16% / 9% |
| Spin | anticlockwise from above |

Source: {{macro}}

The bottom rotor uses the same macro with eight narrower blades at a pitch of 22.5°, spinning clockwise; the best-case rotors differ only in pitch.{{log#8}}

## Where things live

The project documents and code are kept in the team's claude.ai Project, and public copies of them, with personal paths and private links removed, are in this site's repository.{{log#1}} The site itself is plain Markdown and JSON on GitHub Pages; a commit to the [repository](https://github.com/JasonBentley93/darpa-lift-2028-findings) appears on the site within minutes, and `UPDATING.md` there explains how to add a finding.{{log#1}}

The CAD files for the stand's rotors and nacelle, the CFD cases and their images are kept on the team's laptop, with copies of the scripts that make them in the Project.{{log#1}}{{log#13}} The Pod Explorer, an interactive app for the trade study, and its 111-page user guide are held privately and are not published here.{{log#1}}
