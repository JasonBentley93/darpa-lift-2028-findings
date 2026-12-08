# Sub-scale Test Stand

The **sub-scale test stand** is a small static rig for comparing rotor and duct designs before any full-size hardware is built.{{log#13}} It holds one nacelle, about a third of full size, on a set of load cells and measures thrust, torque and electrical power. Because both designs in any comparison run on the same stand, most of the stand's own errors cancel, so it is built to answer "is A better than B, and by how much?" rather than to measure full-size efficiency. That absolute number still has to come from a single full-size ducted rotor on a bench.{{log#13}}

The stand was designed between December 2 and 7, 2026. Its geometry was also simulated with computational fluid dynamics (CFD) before anything was printed, which produced the project's first independent check on the rotor model.{{log#13}}

## Scale and operating points

The team limited the stand's duct to 6 in, so everything is scaled by 6 / 20.5, about 0.29, from the full-size 20.5 in duct. The rotor radius is 75.6 mm and the gap between blade tips and duct wall is 0.57 mm.{{log#13}}

Due to this small size the stand cannot match every full-size condition at once, so it keeps the two that matter most for comparing designs: the blade tip speed and the thrust per unit of disk area. With those held equal, the blades see the same stresses and roughly the same Mach numbers as at full size, while thrust and power shrink with the square of the scale and the rotors spin about 3.4 times faster.{{log#13}} Since a static stand can only reproduce hover, the test points are hover thrusts that stand in for the flight conditions.{{log#13}}

| Test point | Equivalent full-size condition | Thrust per nacelle | Rotor speed (model) | Shaft power per rotor (model) |
|---|---|---|---|---|
| Loaded hover | 70 lbf per pod | 26.7 N | 15,230 rpm | 321 W |
| High power | 10 kW per pod | — | 16,780 rpm | 429 W |
| Control peak | 1.3 × hover thrust | — | 17,320 rpm | 475 W |
| Unloaded hover | 13.75 lbf per pod | — | 6,800 rpm | 28 W |

Source: {{log#13}}{{stand}}

At the more conservative efficiency used for sizing, each point needs about 20–30% more torque than the model predicts, and the stand's motors are sized for that.{{log#13}}{{!fm}}

The stand's hub is slightly larger than full scale, 26% of the radius rather than 20%, because no motor small enough to fit a scaled hub has the torque. The rotor model puts the cost of the bigger hub at about 1% of hover power for every design alike, so it does not change any comparison.{{log#13}}

## Motor and controller

Both rotors are driven by Hobbywing XRotor 2807 1300KV motors on a 6-cell battery or supply. They were chosen because they are small enough to fit the hub, strong enough for the control peak with about 50% to spare, and made by the same company in the same style as the full-size C8030 motor, with almost the same ratio of motor diameter to hub diameter.{{log#13}}{{>motor#proposed-motor}} At about $25 each they are also cheap to replace.{{log#13}}

Their weak point is heat. Hover takes about twice the power they can carry continuously, so each test point lasts only 10–20 s, with a cool-down and a motor-temperature log between points.{{log#13}} The motors are run by field-oriented speed controllers of the VESC type, which log current, voltage and speed for every run.{{log#13}}

## Load cells and measurement

Rather than a commercial thrust stand costing about $1,000, the stand uses standard parts costing about $130–150: one straight-bar load cell for thrust and two small cells on 50 mm arms for torque, read by an Arduino-class board.{{log#13}} The thrust cell repeats to about 0.05 N, under 0.2% of the hover thrust, which is fine enough to see differences of a few percent between designs.{{log#13}}

Because the two rotors spin in opposite directions, the torque cells read the difference between their torques. Each run is therefore trimmed by adjusting the speed ratio of the two rotors until the net torque is zero, which is how the full-size pod is meant to fly.{{log#13}} The torque of each rotor separately comes from its electrical power and a one-off calibration of the motor.{{log#13}} A single load path measures only the total thrust; finding how much of it the duct carries needs a second build with the duct mounted on its own load cell.{{log#13}}

## Test matrix

Five rotor designs, labelled A to E, are combined into 25 top-and-bottom pairs. A and B are the current top and bottom rotors; C is the even-split reference from the trade study; D has a steeper pitch to probe stall on the bottom rotor; and E is a toroidal rotor made of three closed loops.{{log#13}}{{testplan}}

The rotor model expects every conventional pair to give nearly the same thrust for the same power, within about 1%, which is below what either the model or the stand can rank.{{log#13}}{{!res}} The more useful check is the speed ratio needed to balance the two rotors' torques: the model predicts it varies by about 30% across the pairs, from 0.81 to 1.09, and that is easy to measure.{{log#13}} The toroidal rotor is expected to lose 1–3% when paired with a conventional rotor and up to about 16% as a pair of two, large enough to show up clearly.{{log#13}}

Each pair is trimmed at the unloaded-hover, loaded-hover and high-power points, and the reference pair A/B is repeated after every five pairs so that drift in the stand can be removed.{{log#13}}

## Rotors

All ten rotors, the five designs in both spin directions, are generated by a FreeCAD macro and share one hub design, so the rotor sits at the same height in the nacelle whatever blades it carries.{{log#13}}{{rotormacro}} They are printed solid in PETG on a Bambu Lab P1S and weigh about 20–22 g each.{{log#13}}

Since the blade tips run at full-size speed, the printed rotors carry full-size stresses. A finite-element analysis shows the blades themselves are comfortable, but the corner where each blade root meets the hub is close to the material's strength, especially on the bottom rotor.{{log#13}}{{>test-stand#structural-analysis-dec-7}} For that reason the stand is shielded and every rotor is spun to 1.2 times the highest speed it will actually run before use.{{log#13}}

## Nacelle and duct variants

The nacelle mounts the two motors back to back inside a duct that splits into a core and bolt-on inlet lips and exit sections, so different duct shapes can be tried without reprinting the whole part.{{log#13}}{{nacellemacro}} The rotors are 48.6 mm apart, slightly farther than full scale because the rotor hubs have to clear the motor housings.{{log#13}} All ten parts print in PETG without supports. Because a printed bore cannot be held to a twentieth of a millimetre, each core's actual tip gap is measured and recorded: every 0.1 mm of gap costs about 1% of power.{{log#13}}

Besides the baseline duct D0, five variants change one feature each: a smaller or larger inlet lip, more or less expansion in the exit, or a wider tip gap. The model's predictions for them are:

| Duct | What changes | Hover power against D0 (model) |
|---|---|---|
| L1 | small lip, 3% of diameter | +6% |
| L3 | large lip, 13% of diameter | −3% |
| X0 | no exit expansion | about the same |
| X2 | more exit expansion | about the same |
| G2 | tip gap of 2% of the radius | +7% |

Source: {{log#13}}{{ductvar}}

The lip and tip-gap effects are well above the stand's resolution. The exit-section effects are close to the limit of both the model and the stand, but they are tested anyway because the model's treatment of the exit is its crudest part.{{log#13}}{{!res}} Six ducts with 25 rotor pairs make 150 configurations, about 180 runs with the repeats.{{log#13}}

## CFD of the nacelle (Dec 6–7)

Before building the stand, three of the ducts were simulated in OpenFOAM, driven from FreeCAD's CfdOF add-on. The rotors were modelled as zones of rotating flow, a common steady-state approximation, with the A/B pair at the speeds the rotor model gives for loaded hover.{{log#13}}

| Duct | Method | Total thrust | Duct share of thrust | Shaft power | Extra power at equal thrust |
|---|---|---|---|---|---|
| D0 | CFD | 25.6 N | 49% | 640 W | — |
| D0 | rotor model | 26.7 N | 48% | 638 W | — |
| G2 | CFD | 25.1 N | 46% | 647 W | +4% |
| G2 | rotor model | 26.2 N | 48% | 664 W | +7% |
| L1 | CFD | 24.2 N | 40% | 678 W | +16% |
| L1 | rotor model | 26.1 N | 45% | 654 W | +6% |

Source: {{log#13}}

For the baseline duct the two methods agree well: total thrust within about 4%, power within 2.5%, and almost the same share of thrust carried by the duct. Because of this agreement the sizing rule of 80% hover efficiency stays as it is.{{log#13}}{{!fm}}

They disagree on how the two rotors share the work. In CFD the top rotor makes 11% more thrust and the bottom rotor 22% less than the model predicts, so the top rotor needs about 22% more torque at the model's speeds. To balance the torques on the stand, the bottom rotor will probably have to spin 5–10% faster than the top rather than slightly slower, as the model expects.{{log#13}} The measured speed ratio will settle which is right.{{log#13}}

The wider tip gap, G2, costs power in both methods, about 4–7%, although CFD puts the loss in the duct rather than the rotors.{{log#13}} The small lip, L1, is much worse in CFD than in the model: 16% more power for the same thrust instead of 6%. The images below show why: the flow separates from the inside of the sharp lip, and the duct loses almost a quarter of its thrust, a loss the model's simple lip correction cannot capture.{{log#13}} As a result the full-size lip is to be kept at 7% of the diameter or larger, and the model's lip predictions are treated as a lower limit.{{log#13}}{{>pod-baseline#geometry-and-loads}}

### CFD images (Dec 7)

The images are cuts through the nacelle's axis after 1,000 iterations, with D0, G2 and L1 from left to right; air enters at the top and leaves downward. They were rendered in ParaView by two scripts kept with the project code.{{pvcompare}}{{pvsave}}

![Inlet lip close-up, axial velocity, D0 G2 L1](assets/img/cfd/lip_axial_velocity_D0_G2_L1.png)

Close-up of the inlet lips, coloured by the speed along the axis (blue is flow down through the duct, red is flow going back up). Inside L1's sharp lip a strip of reversed flow runs down the wall to the top rotor's tips, while D0 and G2 stay attached. This separation is what costs L1 so much of its duct thrust.{{log#13}}

![Whole duct, axial velocity, D0 G2 L1](assets/img/cfd/duct_axial_velocity_D0_G2_L1.png)

The whole duct, coloured by the speed along the axis. All three ducts have a slow, recirculating wake behind the centre body.{{log#13}}

![Whole duct, velocity magnitude, D0 G2 L1](assets/img/cfd/duct_velocity_magnitude_D0_G2_L1.png)

The whole duct, coloured by total speed. The rotor zones look uniformly fast because the solver reports the speed there including the swirl from the rotors; the jet leaves the duct at about 40 m/s.{{log#13}}

### CFD in 3D (Dec 7)

![Cutaway of the D0 nacelle](assets/img/cfd/3d/D0_cutaway.png)

Cutaway of the baseline nacelle, with the front half of the duct removed. The cut face is coloured by flow speed and the rotors by surface pressure. The upper surfaces of the blades are blue because they are the low-pressure suction side that produces the lift; the lowest pressure, about −26 kPa, sits along the leading edges, beyond the colour scale's ±8 kPa.{{log#13}}

![Streamlines through the D0 nacelle](assets/img/cfd/3d/D0_streamlines.png)

Paths of the air through the baseline nacelle, coloured by speed, with the duct drawn see-through. The air speeds up as it is drawn in over the lip, passes through both rotors and leaves as a jet below the duct; the paths start on a ring 0.10 m above the nacelle.{{pv3d}}

![Near-wall flow below the inlet lip, D0 and L1](assets/img/cfd/3d/lip_closeup_D0_L1.png)

Flow along the inside of the duct between the inlet lip and the top rotor, D0 on the left and L1 on the right, coloured by axial speed. In D0 the air follows the wall straight down into the rotor. In L1 a number of the paths slow down, wander sideways and turn back up toward the lip, shown in red, because the flow cannot stay attached around the sharp lip. This is the separation that costs L1 almost a quarter of its duct thrust.{{log#13}}

The same results were also drawn in three dimensions, which makes the rotors and the flow through the duct easier to picture than a flat section does. The views were made in ParaView for the baseline duct D0 and the small-lip duct L1, with the same colour scales for both.{{pv3d}}{{log#13}} An [interactive version of the D0 scene](assets/cfd3d/index.html) can be turned and zoomed in a web browser.{{pvexport3d}}

The streamlines in the interactive view show the job the two rotors share. Air drawn in over the lip is set spinning by the top rotor, and because the bottom rotor turns the other way it takes most of that spin back out, recovering energy that a single rotor would leave in its wake. That is one of the reasons a counter-rotating pair suits a duct.{{trade#part-1-physics-background}}

### Running and viewing the CFD

Each case takes about 2–2.5 hours on 12 processor cores. The project's scripts build the geometry, set up the case and add the rotor zones, wall conditions and force output.{{cfdgeom}}{{cfdcase}}{{cfdsolve}}{{log#13}} To view the results in ParaView, the case has to be opened as a decomposed case, and the data fields only appear after the first Apply, since the reader selects none by default.{{log#13}}

## Structural analysis (Dec 7)

Before printing, the D0 configuration was checked with a finite-element analysis (FEA) in the chosen material, Bambu PETG HF. Both rotors were loaded with their own spin and with the blade surface pressures from the CFD, and the nacelle with the duct pressures and the motors' thrust and torque.{{log#13}} Because a printed part is weaker between its layers than along them, stresses were compared with both of the datasheet strengths: 34 MPa along the layers and 23 MPa between them.{{log#13}}

![Bottom rotor hub at the 10 kW equivalent](assets/img/fea/rotorB_hub_10kW.png)

Stress in the bottom rotor at the 10 kW-equivalent speed; red is the 34 MPa strength of the material. The highest stress sits in the sharp corner where each blade root meets the thin wall of the motor pocket.{{log#13}}

The blades themselves are lightly loaded, at 8–16 MPa across all the test speeds, because the spin stretches them and the aerodynamic load is small.{{log#13}} The critical spot is where each blade root joins the hub. On the bottom rotor this is worst, because its motor pocket opens upward and the roots of its eight blades sit on a pocket wall only 2 mm thick. There the stress reaches about the material's strength at the loaded-hover speed and exceeds it at the 10 kW-equivalent speed. The top rotor's roots sit over solid material and stay at 21–25 MPa.{{log#13}}

| Peak stress at the blade root | Loaded hover | 10 kW equivalent | Proof spin, 22,750 rpm |
|---|---|---|---|
| Top rotor A | 21 MPa | 25 MPa | 43 MPa |
| Bottom rotor B | 31 MPa | 38 MPa | 70 MPa |

Source: {{log#13}}

As a result, the planned proof spin at 22,750 rpm would break both rotors as drawn, and the bottom rotor should not run faster than the loaded-hover speed until it is changed. The recommended fix is a 2–3 mm fillet at each blade root and a stiffer pocket wall on the bottom rotor, followed by a repeat of the analysis.{{log#13}}

The spin also stretches each blade by 0.13–0.18 mm at the test speeds. The tips do not touch the duct, but the running gap shrinks from 0.57 mm to about 0.4 mm, which changes the measured power by about 1.5% and varies with speed.{{log#13}}

![Nacelle at the 10 kW equivalent](assets/img/fea/nacelle_10kW.png)

Stress in the nacelle at the 10 kW-equivalent speed, with the front half removed; red is 3 MPa. The highest stresses are at the roots of the struts that carry the motors.{{log#13}}

The nacelle is far from its limits. Its stresses stay below 5 MPa in every case, including one motor running alone at full torque, and the duct bore moves by less than 0.01 mm, so the duct itself does not change the tip gap.{{log#13}}

## What a 6 in stand costs in fidelity

The main price of the small scale is the Reynolds number. Because the blades are about a third of full-size chord, the air behaves somewhat differently over them: the stand's top rotor runs at about 83,000 against about 285,000 at full size.{{log#13}} The rotor model still ranks designs at the two scales in much the same order, with a rank correlation of 0.89, but comparisons of airfoil section or thickness are the most affected, so boundary-layer trips will be added to the blades.{{log#13}}

The tip gap is the second limit. At 0.57 mm, every 0.1 mm of manufacturing error moves power by about 1%, which is more than the whole spread between the conventional rotor pairs.{{log#13}} The unloaded condition runs at such low Reynolds numbers that it can only be judged qualitatively, and a static stand says nothing about turns or transitions.{{log#13}}{{!course}}

## Earlier design

The first version of the stand, on December 2, used an 11.5 in duct with larger T-Motor AT4130 motors, chosen to keep the bottom rotor's Reynolds number near 100,000. It was replaced the same day when the duct size was capped at 6 in.{{log#13}}{{subscale}}{{motorcmp}}
