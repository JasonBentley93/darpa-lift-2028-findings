# 6 in stand rotors v7: A and B for PAHT-CF on a 0.4 mm nozzle (Dec 13, 2026)

> Public copy of the project document `claude/Stand Rotors v7 PAHT-CF Study.md`, as of Dec 14, 2026. Private links, local file paths and personal handles are removed. The code is in `sources/code/v7/`.

Companion to the design log, section 13, "Rotors v7". Code: `claude/code/v7/` (cloud runs) and `claude/code/cfd/` (laptop 3D
CFD); macro `claude/code/DLC_6in_Rotors_v7.FCMacro`.

## Brief (user, Dec 13)

- Redesign the two practical-pick stand rotors, A (top) and B (bottom), for Bambu PAHT-CF on a 0.4 mm nozzle, printed on
  the Bambu Lab H3C (both the H3C and the P1S are available; every part is still to print on one of them). C, D and E stay as
  the v6 PETG HF parts.
- Change only what does not functionally change the design: the stand blades must stay an apples-to-apples, 0.293-scale
  copy of the flight blades, so the stand verifies the flight design. Planform, twist, pitch, camber, t/c, stacking, hub and
  tip are fixed; the levers are trailing-edge treatment, layer height, print orientation, root fillets and finishing.
- Loop CFD and FEA to check and adjust; model the effect of the printed surface (especially the edges) in CFD.
- Compute: the fast loop (section CFD, BEMT, FEA) in the cloud; 3D CFD on the laptop (CfdOF, as Dec 6-7).

## Result in one paragraph

v7 keeps the v6 geometry and changes three print-related things:
- **Trailing edge:** the thinnest edge that prints as one 0.4 mm-nozzle bead per layer, 0.12-0.32 mm along the span against
  v6's 0.25-0.61 mm.
- **Orientation:** both rotors print suction side up.
- **Sanding allowance:** 0.025 mm so the layer steps can be sanded off.

With the steps sanded off, the 2D CFD + BEMT model puts the v7 pair within 0.2% of the smooth design in hover power and
-0.003 in the trimmed speed ratio k. That is below the model's resolution, so the stand rotor is a faithful scale copy of
the flight blade apart from Reynolds number. Unsanded, the 0.08 mm layer steps cost +4.2% hover power and shift k by
-0.022; at 0.16 mm layers it is +8.7% and +0.029. The flight blades printed flat lose the same power as the 0.08 mm stand
blades (+4.3%) but their k moves only +0.004. Print at 0.08 mm, sand the stand blades, and
plan the same finish for the flight blades. In PAHT-CF the FEA margins are at least 4.3 on X-Y strength and 5.4 on
between-layer strength at the 1.2× proof spin. Tip growth falls from 0.13-0.14 mm (PETG HF) to 0.05 mm.

## Printers and material

- Bambu PAHT-CF (PA12 + carbon fibre), Bambu TDS v3, dry, annealed:
  - Moduli: E 3,860 MPa X-Y and 2,180 MPa Z.
  - Tensile strength: 92 MPa X-Y and 47 MPa Z.
  - Other: density 1.06 g/cm³; HDT 194 °C at 0.45 MPa; 0.88% saturated water absorption.
  - Printing: 0.4, 0.6 (recommended) and 0.8 mm hardened nozzles; no 0.2 mm; chamber 45-60 °C; dry at 80 °C for 8-12 h.
  - Bambu lists it as AMS compatible, with Support for PA/PET as its support material.
- The H3C (launched Nov 3, 2026) is a 9-tool toolchanger with 350 °C hardened steel nozzles and a 65 °C actively heated
  chamber. It suits PAHT-CF better than the P1S, whose chamber is only passively warmed. On the H3C the support interface
  runs from its own tool.

## Method

1. **Operating point.** `coax_duct_model.py` unchanged. Stand pair A/B trimmed at the loaded-hover equivalent: 26.67 N,
   15,230 / 15,021 rpm, k 0.986, 638 W, the same as the log. Sections taken at 0.75 R:
   - A: W 96 m/s, 2.10°.
   - B: W 98 m/s, -0.15°.
   - Re: 84k (A) and 58k (B) on the stand; 280k (A) and 193k (B) full size.
2. **Geometry** (`sections.py`). Same section functions as the rotor macros. Trailing-edge options:
   - v6: 3.5% c, linear over the whole chord.
   - 0.40 mm: aft-blended from 60% chord.
   - Bead-limited: 1.15 × 0.34 mm × sin(pitch), aft-blended.
   - Flight design: effectively sharp.
3. **Slicer emulation** (`sections.printed`). The chordwise plane contains the build direction:
   - Stand: rotor printed flat, so each section is inclined at its local pitch (18-54°).
   - Flight blade: printed flat, chord horizontal at the station.
   - Each layer is sliced at mid-height and printed as a bead stack with rounded sides.
   - Extents under 0.10 mm are dropped and under 0.34 mm widened (Bambu Studio/Arachne defaults for a 0.4 mm nozzle:
     minimum feature 25%, minimum bead 85% of the nozzle).
4. **2D section CFD** (`cfd2d.py`). OpenFOAM v1912 simpleFoam, incompressible.
   - Mesh: gmsh triangles grown from 4-5 µm wall cells (y+ < 2 on smooth walls), far field 20 chords, extruded one cell.
   - The printed steps are resolved by the mesh.
   - Forces are integrated from the wall cells, because the Debian v1912 build crashes on any function object.
   - Turbulence models:
     - Spalart-Allmaras, fully turbulent. This is the comparison model. At 0.08 mm layers the roughness Reynolds number
       U·k/ν is about 450-510 on both stand and flight printed blades, so the printed surfaces should trip near the leading
       edge.
     - SST-LM (Langtry-Menter) for the untripped smooth reference.
     - SST with wall functions for the roughness calibration.
5. **Rotor level** (`bemt_printed.py`). For each variant, per rotor, a drag factor Cd/Cd_design and a zero-lift shift
   -ΔCl/(lift slope) are taken against the smooth design at the same scale. These are applied along the whole span in the
   unchanged BEMT model, then the pair is re-trimmed.
6. **FEA** (`fea7.py`, `fea_run.py`). Same one-blade cyclic sector, constraints, C3D10 mesh sizes and NLGEOM as the Dec 7-8
   FEA.
   - Geometry is built in gmsh's OpenCASCADE kernel from the macro's own section functions.
   - Aero load: the BEMT spanwise distribution scaled to the Dec 7 CFD rotor totals, applied as a chordwise-uniform pressure
     difference (2/3 on the suction side, 1/3 on the pressure side). The CFD pressure file is on the laptop.
   - 10 kW and proof values are scaled from hover by rpm². In the Dec 8 log this scaling reproduces the computed 10 kW values
     within 2% and errs high at the proof spin.

## Checks

- **v6 rebuilt here (PETG HF, hover) against the Dec 8 log:**

| | Rebuilt here | Dec 8 log |
|---|---|---|
| A junction peak | 10.8 MPa | 10.6 |
| A junction 99.9th percentile | 10.6 MPa | 10.4 |
| A blade stress | 8.4 MPa | 8.2 |
| A tip growth | 0.131 mm | 0.132 |
| A mass | 22.42 g | 22.4-22.5 |
| B blade stress | 7.7 MPa | 7.6 |
| B junction peak | 16.4 MPa | 14.3 |
| B junction 99.9th percentile | 9.5 MPa | 10.0 |
| B between-layer stress (Szz) | 6.6 MPa | 6.0 |
| B tip growth | 0.142 mm | 0.143 |
| B mass | 21.62 g | 21.6-21.7 |

  B's peak is at the same place (r 19.7 mm, z +2.5 mm), so the method is conservative there.
- **Section CFD:** smooth-wall SA cases converge to a lift spread of at most 0.008 over the last 500 iterations (most under
  0.002). Stand-model trims reproduce the log.

## Results

### Section CFD at 0.75 R, Spalart-Allmaras (change from the smooth design section at the same scale)

| Section | A: Cl | A: Cd | B: Cl | B: Cd |
|---|---|---|---|---|
| Stand design (smooth) | 0.664 | 0.0190 | 0.405 | 0.0198 |
| v6 edge, 3.5% c (smooth) | +0.038 | +29% | +0.039 | +23% |
| First v7 trial, 0.40 mm edge (smooth) | +0.037 | +28% | +0.051 | +45% |
| **v7 bead-limited edge (smooth = sanded)** | +0.030 | **+4%** | +0.030 | **+5%** |
| v7 printed, 0.08 mm layers (unsanded) | +0.094 | +63% | +0.116 | +63% |
| v7 printed, 0.16 mm layers (unsanded) | +0.047 | +103% | -0.062 | +104% |
| Flight design (smooth) | 0.676 | 0.0152 | 0.435 | 0.0144 |
| Flight printed flat, 0.08 mm layers | -0.005 | +59% | -0.028 | +69% |

- The printed-surface drag is almost all pressure drag from the steps: stand Cd_p 0.026 against 0.007 smooth; friction
  drag falls.
- On the stand the steps also add lift. The sections are inclined 22-26° to the layers, so the step faces act on the flow
  very differently from the flat-printed flight blade's sparse terraces.
- SST-LM on the smooth stand sections did not settle. A's lift swings between snapshots by up to 0.51 around a mean of 0.43;
  B's by up to 0.34 around 0.16. The steady solver is chasing an unsteady laminar separation, a regime the full-size blades
  (Re 190-280k) do not share. A tripped (printed, or sanded and then tripped) stand blade avoids it.
- Full table: `section_cfd_results.csv`.

### Rotor level (BEMT, stand loaded hover; flight at 311 N per pod)

| Variant | Hover power | Thrust at equal power | Trimmed k (design 0.986) |
|---|---|---|---|
| Stand v6 (PETG, 0.2 mm nozzle, smooth) | +1.8% | -1.2% | -0.005 |
| Stand v7 trial, 0.40 mm edge | +2.7% | -1.8% | -0.014 |
| **Stand v7, sanded** | **+0.2%** | **-0.1%** | **-0.003** |
| Stand v7 as printed, 0.08 mm layers | +4.2% | -2.7% | -0.022 |
| Stand v7 as printed, 0.16 mm layers | +8.7% | -5.4% | +0.029 |
| Flight blades as printed flat, 0.08 mm layers | +4.3% | -2.7% | +0.004 |

The model resolves about 1% in thrust. The stand's measured k (CFD expects 1.05-1.10, the model 0.986) is the stand's main
check of the torque split. An unsanded print would move it by about as much as the gap between pairs the test matrix is
meant to separate.

### Printed-surface size (slicer emulation, 95th-percentile deviation from the outline)

| Layers | Stand A | Stand B | Flight (flat) |
|---|---|---|---|
| 0.08 mm | 0.31-0.47% c | 0.47-0.68% c | 0.08-0.18% c |
| 0.16 mm | 0.62-0.91% c | 0.93-1.34% c | 0.17-0.37% c |

At 0.16 mm layers the sharp trailing edge's last layers drop out. In the section CFD that doubles the section drag (+103-104%)
and, on B, turns the lift gain at 0.08 mm into a loss (-0.062), so the trimmed k moves the other way (+0.029) and hover
power rises 8.7%. The 0.16 mm steps also deviate about twice as far from the outline (95th percentile about 0.10 mm
on A and B, against about 0.05 mm at 0.08 mm layers), and sanding cannot restore the lost trailing-edge layers, so print the
blade region at 0.08 mm. Geometric scale alone makes the stand surface about 3.5×
rougher relative to chord at the same layer height. Printing cannot close that gap (0.08 × 0.293 = 0.023 mm layers); sanding
can.

### Roughness model for 3D CFD

A 2D calibration ran SST with wall functions on the same 0.31 mm wall cells as the laptop mesh, with nutkRoughWallFunction
and Ks 20-150 µm. Drag rose only 11-24%, against the 56% the resolved steps add to the same smooth section. A sand-grain
model does not represent these steps: they are about 15-20% of the boundary-layer thickness and act as form drag. The laptop
runs therefore compare V7 (smooth, as sanded) with V6. V7R (rough walls, Ks 150 µm) stays available as a lower bound only.

### FEA, PAHT-CF (hover computed; 10 kW and 1.2× proof scaled by rpm²)

| | A hover | A 10 kW | A proof | B hover | B 10 kW | B proof |
|---|---|---|---|---|---|---|
| Blade span, max principal | 8.9 MPa | | | 7.8 MPa | | |
| Root/hub junction peak | 10.6 MPa | 12.9 | 18.6 | 12.2 MPa | 14.8 | 21.4 |
| Junction 99.9th percentile | 10.3 MPa | | | 9.1 MPa | | |
| Factor on 92 MPa (X-Y) | 8.7 | 7.1 | 5.0 | 7.5 | 6.2 | 4.3 |
| Between-layer stress Szz | 1.5 MPa | 1.9 | 2.7 | 5.0 MPa | 6.0 | 8.7 |
| Factor on 47 MPa (Z) | 31 | 25 | 18 | 9.5 | 7.8 | 5.4 |
| Tip radial growth | 0.052 mm | 0.063 | 0.091 | 0.052 mm | 0.063 | 0.091 |
| Running tip gap (from 0.567 mm) | 0.52 mm | 0.50 | | 0.52 mm | 0.50 | |

- Margins: bending strength and moduli are for dry, annealed specimens. Bambu gives a 12-18% loss when wet, which leaves the
  proof-spin factors at 3.5 or more. Fatigue is not known.
- No geometry change came out of the FEA. Smaller root fillets would pass, but the fillets only touch the inner 5 mm of span,
  the flight-blade root is not designed yet, and printed-nylon fatigue is unknown, so the v6 fillets (fold-free) stay.
- Masses: A 17.9 g, B 17.4 g (PAHT-CF, solid), against 22.4 / 21.6 g in PETG HF.
- The tip-gap gain is worth about 1.0-1.1% power at the stand's 1% per 0.1 mm. It brings the running gap closer to the
  design gap, which is another part of keeping the stand comparable.

## v7 specification (macro `DLC_6in_Rotors_v7.FCMacro`)

- Rotors A top CCW and B bottom CW only. Everything else is as v6: planform, twist, pitch, NACA 44xx, t/c 16% → 9%, quarter
  chord stacking, root fillets 2.5 / 1.5 mm over 5 mm, uniform hub, 2807 interface, tip trim.
- Trailing edge: t = max(1.15 × 0.34 mm × sin(pitch), 0), added from 60% chord with a quadratic ramp:
  - A: 0.32 mm at the root, 0.17 mm at 0.75 R, 0.13 mm at the tip (1.25-1.8% c).
  - B: 0.30, 0.15 and 0.12 mm (1.65-2.6% c).
  - v6 (3.5% c): A 0.62-0.37 mm, B 0.41-0.25 mm.
- Sanding allowance 0.025 mm on both surfaces, fading to zero from 85% chord to the TE (`SAND_ALLOWANCE_MM`; 0 if not sanding).
- Print orientation: suction side up for both rotors.
  - B as v6 (solid face on the bed).
  - A the other way up from v6 (pocket face on the bed, support in the 35.3 mm pocket), so no support touches a suction
    surface, matching the flat-printed flight blades as modelled here (pressure side down).

## Print and finish procedure

The full procedure is in `README_v7.md`.
- Printer and material: 0.4 mm hardened nozzle; PAHT-CF dried; chamber 45-60 °C.
- Layers: 0.08 mm in the blade region; 100% infill.
- Supports: Support for PA/PET interface, tree supports under the pressure side only; remove them within 2 h.
- Seam on the trailing edge.
- Sanding: sand along the chord (400 then 800 grit) until the steps are just gone. Leave the leading edge unrounded and the
  last 15% of chord unsanded.
- Then as v6: ream the bore, check the pocket, measure the tip diameter (target 151.27 mm), balance, and proof-spin at 1.2×
  the highest test speed.

## Suggested stand check of this study

Print two A/B pairs and sand one. Run both on D0 at the loaded-hover and 10 kW points; also run the v6 PETG pair if printed.
The model expects the unsanded pair to need about 4% more power and to trim about 0.02 lower in k. That measures the printed
surface directly, which is the least certain number here.

## Not done or uncertain

- **3D CFD:** not yet run. V7 and V6 are queued for the laptop (`queue_v7.py`); the cloud workspace (2 cores) cannot run the
  1.8 M-cell rotor cases.
- **One radius, one angle:** each blade is represented by 0.75 R at the hover angle. TE and step effects vary along the
  span, stronger at B's tip (TE 1.65% c, steps 0.68% c).
- **RANS on resolved steps:** gives the right drag mechanism (step form drag). The size of the lift change on the stand
  (+0.09 to +0.12) is the least certain number. Sanding removes the question.
- **Slicer emulation:** idealised (mid-layer slicing, rounded bead sides, Bambu Studio minimum widths). Seam, wall ordering,
  flow-rate and support-side surfaces are not modelled. Check the slicer preview of the real STL.
- **Sanded surface:** modelled as the smooth design. A sanded surface with residual roughness under about 10 µm (k+ < 5) is
  hydraulically smooth here.
- **Laminar effects:** at stand Reynolds numbers, sanded blades may run partly laminar (SST-LM did not settle). Boundary-layer
  trips (already an open item for the stand) would make sanded stand blades behave like the tripped/printed flight blades.
- **Fatigue:** of printed PAHT-CF, not covered.
- **Inputs:** the v7 FEA geometry was built in gmsh from the macro's functions, not the FreeCAD STEP. *Dec 13, later:* the
  macro has been run in FreeCAD 1.1.4 on the laptop: both parts are single valid solids, 18.3 g (A) and 17.6 g (B), 0.2-0.4 g
  above the gmsh FEA geometry (which left out the 0.025 mm sanding allowance), with the trailing edges of the specification.
  Renders are in `rotors_v7\renders\` (script `render_v7.py`).
