# Disclaimers

This site records a design study in progress. Its figures are engineering estimates from models, simulation and published data, not test results, and they change as work continues.

## Assumptions behind the figures

- **Hover efficiency.** Hover power and motor torque use a figure of merit of 0.80, referenced to an ideal open rotor. It is an assumption, not a measurement; the rotor model gives a higher value but over-predicted the one comparable published test by 34%. A full-size bench test is planned to replace it. {{>open-items#work-to-do}}
- **Course.** DARPA has not published the 2028 course. Energy, motor duty and turn figures use either a straight course or the 2026 lane reused, and say which. {{>mission#course}}
- **Gross weight.** The pod studies use 280 lb (225 lb payload plus 55 lb aircraft); the earlier sizing study uses 275 lb. {{>mission#design-load-and-gross-weight}}
- **Air.** Sea-level standard air, density 1.225 kg/m³, unless stated.

## Limits of the models

- The rotor model's thrust differences under about 1% are below its resolution, and its absolute power is good to about ±30%. Designs are not ranked on smaller differences. {{>rotor-trade#accuracy}}
- The CFD is a steady, fully turbulent simulation of a 6 in scale model with no mesh-independence study. It is a check on the rotor model, not validation data. {{>test-stand#cfd-of-the-nacelle-dec-6-7}}
- The sub-scale stand runs at about a third of full-size Reynolds number, so it compares designs against each other and does not give full-size efficiency. {{>test-stand#what-a-6-in-stand-costs-in-fidelity}}
- The structural analysis of the stand is static and linear-elastic in the material, with an isotropic stiffness and datasheet strengths. It leaves out fatigue, creep, heat from the motors, print defects and vibration. Its peak stress at the blade root depends on the mesh: on the original sharp-cornered rotors it kept rising slowly as the mesh was refined, and on the filleted rotors small changes to the root's shape moved it by up to about 10%. The fillets' effect on thrust and power has not been computed. {{>test-stand#structural-analysis-dec-7}} {{>test-stand#rotor-root-fillets-dec-8}}
- Motor data are manufacturers' published bench figures on open propellers.

## Safety

Blades on the stand and at full size run at full-size tip speeds and stresses. Printed blades need proof spins and fatigue tests before use, and spin tests need shielding with nobody in the rotor plane. {{>pod-baseline#manufacturing}}

## Status of the documents

The detailed pages and the source documents keep superseded values, marked, for the record. Where two documents disagree the difference is listed under [Open items](#/open-items/conflicts-between-documents).
