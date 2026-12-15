# 6 in stand: v7 rotors (PAHT-CF, 0.4 mm nozzle) - build and 3D CFD on the laptop

Dec 13, 2026. Design log section 13, "Rotors v7".

## 1. Build the rotors (FreeCAD 1.1.4)

1. Copy `DLC_6in_Rotors_v7.FCMacro` into the FreeCAD macro folder.
2. Run it (Macro > Macros > DLC_6in_Rotors_v7 > Execute). It builds A_top_CCW and B_bottom_CW only and writes
   `DLC_6in_stand\rotors_v7\`: `DLC_6in_Rotors_v7.FCStd`, `A_top_CCW.step`, `B_bottom_CW.step`,
   `A_top_CCW_print.stl`, `B_bottom_CW_print.stl`, `build_report.txt` (with the trailing-edge table).
3. Check `build_report.txt`: both parts `valid=True solids=1`; masses about 18.3 g (A) and 17.6 g (B) in PAHT-CF.
   *Dec 13:* built this way on the laptop (FreeCAD 1.1.4): both valid single solids, 18.3 g and 17.6 g, trailing edges as
   designed. The macro also runs from any folder through the Python console:
   `exec(open(r"<folder>\DLC_6in_Rotors_v7.FCMacro").read())`.

## 2. Print (H3C or P1S)

- 0.4 mm hardened steel nozzle; Bambu PAHT-CF dried at 80 C for 8-12 h; chamber 45-60 C (H3C: actively heated).
- 0.08 mm layers in the blade region (variable layer height is fine for the hub). Do not print the blades at 0.16 mm or
  more: thin trailing-edge layers drop out and the steps double in height.
- 100% infill. Bambu Support for PA/PET as the support interface (separate tool on the H3C, second AMS slot on the P1S),
  tree supports under the pressure side only. Remove supports within 2 h of printing.
- The `_print.stl` files are already in print orientation: suction side up for both rotors. B: flat solid face on the bed,
  pocket up (as v6). A: pocket face on the bed (the other way up from v6), with support inside the 35.3 mm pocket.
- Z seam aligned to the trailing edge. Check in the slicer preview that every trailing edge prints as one continuous bead.

## 3. Finish

*Dec 14, first test campaign (design log section 16):* run the pair unsanded first (runs 2.1-2.2), then sand it and run it
again (2.3 onward). Sand the v6 PETG HF rotors the same way before they run. Print the second A and B as spares. Every
print file and its settings are in `DLC_6in_stand\DLC_6in_stand_print_package.zip` on the laptop.

Sand both blade surfaces lightly along the chord (400 then 800 grit) until the layer steps are just gone, without rounding
the leading edge and without sanding the last 15% of chord or the trailing edge. The macro prints the surfaces 0.025 mm
proud (`SAND_ALLOWANCE_MM`, about half the 0.05 mm peak-to-valley step height) so a blade sanded down to the step valleys
lands on the design surface; set it to 0 if the blades will not be sanded. In 2D CFD the unsanded 0.08 mm steps add about 60% section drag and raise lift at the hover angle,
which in the BEMT model moves the trimmed speed ratio from 0.986 to 0.965 and costs about 4% hover power. The smooth
sections match the design within the model's resolution. Then ream the bore, check the pocket on the bell, measure the tip
diameter (target 151.27 mm), balance, and proof-spin at 1.2 x the highest test speed.

## 4. 3D CFD (CfdOF + OpenFOAM 12, as the Dec 6-7 runs)

1. Copy `cfd_geometry.py`, `cfd_solve.py` and `queue_v7.py` into `DLC_6in_stand\cfd\scripts\`
   (the two existing files are replaced; D0, G2 and L1 still work as before and still use the v4 rotors).
2. Make sure `rotors_v6\` and `rotors_v7\` hold `A_top_CCW.step` and `B_bottom_CW.step`.
3. In the FreeCAD Python console (CfdOF installed):
   `exec(open(r"DLC_6in_stand\cfd\scripts\queue_v7.py").read())`
   It builds and writes cases `cases_V7` and `cases_V6` (a few minutes each in FreeCAD), then starts one background job
   that meshes and solves them in turn. Progress: `cfd\queue_v7_log.txt`. Keep the laptop awake and plugged in.
4. Forces: `cases_V7\case\postProcessing\forces_rotorTop\0\forces.dat` (and rotorBot, duct, centrebody), as before.

V7 is the smooth (sanded) v7 rotor pair; V6 is the v6 pair (also closes the open "CFD with the flared roots" item).
Compare total thrust, each rotor's thrust and torque, and the duct share with the Dec 7 D0 run (v4 rotors).
V7R (rough rotor walls) is in `cfd_solve.py` but not queued: the sand-grain model reaches only about 20-40% of the resolved
layer-step drag, so it would understate the as-printed penalty.

## 5. Renders (optional)

With the macro's document open in FreeCAD, run `render_v7.py` (project doc `claude/code/v7/render_v7.py`) from the Python
console: `exec(open(r"<folder>\render_v7.py").read())`. It saves orthographic pictures of both rotors (above, below, blade
root, tip section, outer blade from behind the trailing edge) to `rotors_v7\renders\`, with `renders.json` giving each
picture's view height in mm for scale bars. It adds and removes temporary objects and does not save the document.
