# Rotor Trade Study

The **rotor trade study** compared 108 ways of pairing the two rotors inside one 20.5 in ducted pod, to find out which combination of blade count, blade pitch and blade width gives the most thrust for the power.{{trade}} It used a fast blade-by-blade model of the rotors and duct, checked against published tests, and was re-run in full in a verification audit on 27 November 2026, which reproduced every result.{{trade}}{{audit#reproduced}}

## Bottom line

The study's main finding is that, inside a duct, the way the blades are shared between the two rotors hardly matters for performance. Among conventional rotors the thrust at equal power varied by only 1.4%, too little for the model to rank them, because the duct forces both rotors to pass the same airflow and makes them behave like two stages of a single fan.{{trade#bottom-line}}{{!res}}

What the split does change is the balance between the rotors. Depending on the choice, the bottom rotor has to spin anywhere from 0.64 to 1.41 times as fast as the top one to cancel its torque, and that decides whether the two motors can be identical.{{trade#bottom-line}} The chosen pair, a 4-blade top rotor at 25.5° and an 8-blade bottom rotor at 22.5°, balances at almost equal speed, so both motors can be the same part. It gives up only 0.3% of thrust to the best pairing.{{trade#bottom-line}}{{>pod-baseline#rotor-pair}}

Looped, or toroidal, rotors did not pay off. Their main advantage, eliminating the tip vortex, is already largely provided by the tight duct, while their extra drag remains, so they lost 1–2.5% of thrust in the central estimate and up to about 15% in the pessimistic one.{{trade#bottom-line}}

The duct mattered far more than any rotor choice. Rounding the inlet lip raised efficiency by about 9% over the range studied, and narrowing the tip gap by about 19%.{{trade#bottom-line}} A later simulation found the lip effect about three times larger again.{{>rotor-trade#cfd-check-dec-7}}

## Study setup

Every case used the same duct: 20.5 in across, with a 1.9 mm tip gap, a lip radius of 7% of the diameter and a slightly flared exit, all taken from the earlier sizing study.{{trade#baseline}} The rotors used a generic cambered airfoil and a constant-pitch twist, which suits the uniform flow inside a duct.{{trade#baseline}}

Starting from a 6-blade rotor at 24° on both levels, the study shifted three things between top and bottom while keeping their totals fixed: the number of blades (8 and 4, or 4 and 8), the pitch (25.5° and 22.5°, or the reverse) and the blade width (20% wider on one level, 20% narrower on the other). Combined with four rotor types, conventional or toroidal on each level, that gives 108 cases.{{trade#baseline}} Because there are no measurements of toroidal rotors in a duct, each toroidal case was run with an optimistic, a central and a pessimistic set of correction factors, the pessimistic one matched to the only published test.{{trade#baseline}}

Each case was solved at four conditions: equal shaft power of 10 kW, loaded hover at 70 lbf, unloaded hover at 13.75 lbf, and equal rotor speeds to show the natural torque imbalance.{{trade#part-3}}

## Top cases

The cases were ranked on a combined score that weighs thrust and hover efficiency equally and adds a smaller weight for unloaded power.{{trade#part-4}}

| Rank | Top rotor | Bottom rotor | Thrust at 10 kW | Hover power | Speed ratio, bottom/top |
|---|---|---|---|---|---|
| 1 | 4 blades, 22.5° | 8 blades, 25.5° | 87.1 lbf | 7.21 kW | 0.78 |
| 12 (chosen) | 4 blades, 25.5° | 8 blades, 22.5° | 86.9 lbf | 7.24 kW | 0.99 |
| 108 | toroidal | toroidal | 83.5 lbf | 7.70 kW | 1.11 |

Source: {{trade#part-4}}

The top ten were all within 0.3% of each other.{{trade#part-4}}{{!res}} The leaders share a pattern. They put more blades or more pitch on the bottom rotor and let it turn more slowly, because the bottom rotor already gets extra speed over its blades from the swirl the top rotor leaves behind, and running slower cuts the drag losses that grow with the cube of tip speed. They also put a few wide blades on top, which work closer to their best lift-to-drag ratio.{{trade#part-4}} The weakest cases asked the bottom rotor to run fast with high pitch, which stalls the inner part of its blades.{{trade#part-4}}

The ranking was the same for the empty aircraft as for the loaded one, so no choice trades one leg against the other.{{trade#part-4}} All 108 cases are in a [data file](data/coax_duct_cases.csv) on the [models and code](#/code) page.

## Physics background

In an open coaxial rotor, the air from the top rotor contracts and speeds up before it reaches the bottom rotor, so the bottom rotor works in air already moving downward and needs more power for the same thrust. Inside a duct this interference largely disappears, because the duct's constant cross-section forces both rotors to pass air at the same speed.{{trade#part-1}}

What remains is swirl. The top rotor leaves the air turning in its own direction; the counter-rotating bottom rotor meets that swirl head-on, which loads it more heavily but also straightens the flow and recovers energy a single rotor would lose. In the model the swirl left in the exit costs only about 2–16 W out of 7 kW.{{trade#part-1}}

The duct itself adds thrust in three ways. Its rounded lip is sucked forward by the air flowing in, carrying up to half of the total thrust in an ideal duct; its slightly flared exit slows the outgoing air, giving more thrust for the same power; and its wall stops air leaking around the blade tips, provided the gap is small.{{trade#part-1}} A sharp lip loses most of this benefit because the air cannot follow the tight curve and separates from the wall.{{trade#part-1}}

## Method

The study used blade element momentum theory (BEMT), which divides each blade into short sections and balances the lift and drag on each against the momentum given to the air passing through that ring of the disk. It is fast enough to solve thousands of trimmed cases in minutes and captures the main effects: blade loading, stall, the influence of blade size and speed on the airfoil, the swirl from the top rotor and the duct's contribution.{{trade#part-3}}

For each case the two rotors are trimmed, by changing their speeds, until their torques are equal and opposite, as they would be on the aircraft.{{trade#part-3}} Two constants were tuned to published tests: one for the induced losses that BEMT tends to miss, and one for the loss at the inlet lip.{{trade#part-3}}

The model does not represent rotor spacing, unsteady effects from blades passing each other, radial flow, forward flight, or the detailed flow over a lip; those need simulation or testing.{{trade#part-3}}

## Validation

The model was checked against three published sets of measurements. For a large open coaxial rotor tested by Cameron and colleagues, it matched hover efficiency within 1–3% and the share of thrust carried by the top rotor within about 3%, showing that it handles the interaction between rotors well.{{trade#validation}}

For a small ducted coaxial rotor tested by Li and colleagues, it reproduced the gain from adding a duct within about 3%, but overestimated the overall hover efficiency by 34%.{{trade#validation}} The likely cause is that small, slow blades suffer more airfoil drag than the model's simple scaling allows. For that reason the design is sized on an assumed efficiency of 80% of ideal rather than on the model.{{trade#validation}}{{!fm}}

For toroidal rotors, the central estimate was 21% optimistic against the one published test, which is why the pessimistic factors were matched to it.{{trade#validation}} The model also reproduces the expected trends: a rounder lip and a tighter tip gap both improve performance, as in tests by Pereira and by Li.{{trade#validation}}

## CFD check (Dec 7)

In December 2026 the team simulated the airflow through a 6 in scale model of the pod with the chosen rotors, using computational fluid dynamics (CFD), and compared it with the model run at the same rotor speeds.{{log#13}}

| Duct | Thrust, CFD / model | Lip and duct share of thrust, CFD / model | Extra power for the same thrust, CFD / model |
|---|---|---|---|
| Baseline | 25.63 / 26.66 N | 0.490 / 0.481 | — |
| Tip gap widened to 2% | 25.09 / 26.20 N | 0.457 / 0.481 | +4.4% / +6.8% |
| Sharp lip (3%) | 24.17 / 26.14 N | 0.399 / 0.451 | +15.8% / +5.6% |

Source: {{trade#cfd-check}}{{log#13}}

For the baseline duct the two methods agree within about 4% on total thrust and power and closely on the share carried by the duct, which supports the model's overall balance.{{trade#cfd-check}} The simulation found the sharp lip much more costly, because the flow separates inside it, which the model's single-point lip correction cannot capture.{{trade#cfd-check}} It also put more of the load on the top rotor than the model does, so the real balance point may need the bottom rotor turning a little faster.{{trade#cfd-check}}

## Accuracy

The model's strengths are in comparing designs against each other and in predicting how the two rotors share speed and torque; its weakness is absolute efficiency.{{trade#how-much-to-trust}} Twelve conventional cases with little stall were rated medium confidence; toroidal cases and cases with more than 5% of the blade stalled were rated low.{{trade#how-much-to-trust}} The findings that hold most firmly are the torque-balance trends, the swirl recovery, the dominance of duct geometry and the weak case for toroidal rotors in a duct.{{trade#how-much-to-trust}} The limits of the figures are listed on the [disclaimers page](#/disclaimers).

## Bench tests that would confirm the results

The study proposed a set of tests to confirm its findings.{{trade#bench-tests}} The most important is a single full-size ducted rotor with the duct and rotor on separate load cells, which would measure the real hover efficiency and the share of thrust carried by the duct at full scale.{{trade#bench-tests}} Others would measure the torque imbalance of a symmetric pair, compare the best and the chosen pairings back to back, sweep the lip radius and tip gap, compare a toroidal bottom rotor with a conventional one, vary the rotor spacing, and check temperatures over a long hover.{{trade#bench-tests}} The 6 in [sub-scale stand](#/test-stand) covers the comparisons between designs; the full-size test is still needed for absolute efficiency.{{log#9}}

## Published sources used

- Cameron, Karpatne and Sirohi, "Performance of a Mach-Scale Coaxial Counter-Rotating Rotor in Hover", *Journal of Aircraft* 53(3), 2016. [PDF](https://sites.utexas.edu/sirohi/files/2017/07/031_cameron16_joa.pdf)
- Li, Chen and Jia, "Experimental Investigation on Hover Performance of a Ducted Coaxial-Rotor UAV", *Sensors* 23(14), 2023. [Article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10386733/)
- "Comparative Study on the Performance of a Conventional Two-Blade and a Three-Blade Toroidal Propeller for UAVs", *Eng* 7(1), 2026. [Article](https://www.mdpi.com/2673-4117/7/1/42)
- Pereira, "Hover and Wind-Tunnel Testing of Shrouded Rotors for Improved MAV Design", PhD thesis, University of Maryland, 2008. [Thesis](https://drum.lib.umd.edu/handle/1903/8752)
- Lim, McAlister and Johnson, "Hover Performance Correlation for Full-Scale and Model-Scale Coaxial Rotors", *Journal of the American Helicopter Society* 54, 2009. [PDF](https://rotorcraft.arc.nasa.gov/Publications/files/Lim_JAHS2009.pdf)
