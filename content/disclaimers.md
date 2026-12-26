# Disclaimers

This site records a design study in progress. Its figures are engineering estimates from models, simulation and published data, not test results, and they change as work continues.

## Assumptions behind the figures

- **Hover efficiency.** Hover power and motor torque use a figure of merit of 0.80, referenced to an ideal open rotor. It is an assumption, not a measurement; the rotor model gives a higher value but over-predicted the one comparable published test by 34%. A full-size bench test is planned to replace it. {{>open-items#work-to-do}}
- **Course.** DARPA has not published the 2028 course layout. Energy, motor duty and turn figures use a straight course, the 2026 lane reused, or an assumed racetrack circuit with turns of 150–500 m radius at up to 15° of bank, and say which. {{>mission#course}} {{>circuit-design}}
- **Gross weight.** The pod studies use 280 lb (225 lb payload plus 55 lb aircraft); the earlier sizing study uses 275 lb. {{>mission#design-load-and-gross-weight}}
- **Air.** Sea-level standard air, density 1.225 kg/m³, unless stated.

## Limits of the models

- The rotor model's thrust differences under about 1% are below its resolution, and its absolute power is good to about ±30%. Designs are not ranked on smaller differences. {{>rotor-trade#accuracy}}
- The CFD is a steady, fully turbulent simulation of a 6 in scale model with no mesh-independence study. It is a check on the rotor model, not validation data. {{>test-stand#cfd-of-the-nacelle-dec-6-7}}
- The sub-scale stand runs at about a third of full-size Reynolds number, so it compares designs against each other and does not give full-size efficiency. {{>test-stand#what-a-6-in-stand-costs-in-fidelity}}
- The structural analysis of the stand is static and linear-elastic in the material, with an isotropic stiffness and datasheet strengths. It leaves out fatigue, creep, heat from the motors, print defects and vibration. Its peak stress at the blade root depends on the mesh: on the original sharp-cornered rotors it kept rising slowly as the mesh was refined, and on the filleted rotors small changes to the root's shape moved it by up to about 10%. The fillets' effect on thrust and power has not been computed. {{>test-stand#structural-analysis-dec-7}} {{>test-stand#rotor-root-fillets-dec-8}}
- The CFD of the printed stand-rotor surface is two-dimensional, at one radius (three-quarters of the span) and the hover angle, and fully turbulent. Its layer steps come from an idealised emulation of the slicer: the seam, the order of the walls and the surfaces left by supports are not modelled. It shows how the steps cause drag, but the lift change it gives for unsanded stand blades is its least certain figure. A sanded blade is modelled as the smooth design; at the stand's Reynolds numbers a sanded blade may keep laminar flow that this model does not show. The rotor-level figures apply the one section's changes along the whole blade. {{>test-stand#the-printed-surface-in-cfd}} {{>test-stand#what-it-means-for-the-stand}}
- The three-dimensional CFD of the v7 and v6 rotors uses 0.31 mm cells at the blade surface, so the trailing edges it compares are only one or two cells thick (v6) or less than one (v7). Its 3.5% trailing-edge saving is therefore given as a range of 1.6–3.5% with the rotor model. Its balanced speed ratio is a rough estimate that takes each rotor's torque as growing with the square of its speed.
- The test plan's expected results come from the rotor model and the CFD, not from measurement. Its speeds and proof speeds are the model's and may be up to about 9.5% higher if the hover efficiency is as low as the sizing assumption.
- The structural analysis of the v7 rotors used geometry rebuilt outside FreeCAD from the macro's section functions, and scaled its 10 kW and proof-spin values from hover with the square of the speed. The PAHT-CF strengths are datasheet values for dry, annealed specimens; the maker gives them as 12–18% lower when the material has absorbed moisture, and the fatigue strength of the printed material is not known. {{>test-stand#strength-in-carbon-fibre-nylon}}
- The analysis of the motor supports treats each core half alone, printed solid in PETG HF, without the rotors' gyroscopic effect or any damping. {{>test-stand#motor-supports-dec-20}}
- The low-cost stand has not been built or load-tested. Its strength and movement figures are analysis estimates, its vibration figures are hand estimates, and its threads, stop bolts and layer bonding were not tested. Its prices were seen on December 25, 2026, before shipping and tax, and some are guesses. {{>test-stand#low-cost-stand-dec-25}}
- Motor data are manufacturers' published bench figures on open propellers.

## Safety

Blades on the stand and at full size run at full-size tip speeds and stresses. Printed blades need proof spins and fatigue tests before use, and spin tests need shielding with nobody in the rotor plane. {{>pod-baseline#manufacturing}} Rough estimates suggest the stand's 6 mm polycarbonate would probably stop a broken blade, but this has not been tested and its two ends are drawn open, so nobody should stand in front of, behind or beside it during a run. A safety review can miss things. Anyone building from these files should have the design checked by someone qualified first. {{>test-stand#low-cost-stand-dec-25}}

## Status of the documents

The detailed pages and the source documents keep superseded values, marked, for the record. Where two documents disagree the difference is listed under [Open items](#/open-items/conflicts-between-documents).
