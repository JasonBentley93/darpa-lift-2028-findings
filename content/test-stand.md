# Sub-scale Test Stand

The **sub-scale test stand** is a small static rig for comparing rotor and duct designs before any full-size hardware is built.{{log#13}} It holds one nacelle, about a third of full size, on a set of load cells and measures thrust, torque and electrical power. Because both designs in any comparison run on the same stand, most of the stand's own errors cancel, so it is built to answer "is A better than B, and by how much?" rather than to measure full-size efficiency. That absolute number still has to come from a single full-size ducted rotor on a bench.{{log#13}}

The stand was designed between December 2 and 7, 2026. Its geometry was also simulated with computational fluid dynamics (CFD) before anything was printed, which produced the project's first independent check on the rotor model.{{log#13}} On December 13 its reference rotors were redesigned for a stiffer carbon-fibre-filled nylon, after a simulation of the printed blade surface showed that unsanded layer steps would distort the very measurement the stand is built to make.{{log#13}}{{>test-stand#rotors-v7-dec-13}} Three-dimensional CFD of the new rotors on December 14 confirmed that their thinner trailing edge saves power, and the first test campaign was then cut from 150 configurations to 13, chosen for the effects the stand can actually resolve.{{log#13}}{{log#16}}{{>test-plan}} On December 20 the arms that hold the motors were redesigned after an analysis found them too flexible, and on December 25 the stand itself was redesigned so that no part of it has to be machined.{{log#13}}{{>test-stand#motor-supports-dec-20}}{{>test-stand#low-cost-stand-dec-25}}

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

Rather than a commercial thrust stand costing about $1,000, the stand uses standard bar load cells of the kind found in kitchen scales, read by an Arduino-class board.{{log#13}} Each side of the nacelle hangs on one 2 kg cell and one 5 kg cell. The two 5 kg cells together read the thrust, and the difference between the two 2 kg cells gives the torque.{{standdoc#load-path}} The thrust reading repeats to about 0.035 N, 0.13% of the hover thrust, which is fine enough to see differences of a few percent between designs.{{standdoc#loads-and-resolution}}

Because the two rotors spin in opposite directions, the 2 kg cells read the difference between their torques. Each run is therefore trimmed by adjusting the speed ratio of the two rotors until the net torque is zero, which is how the full-size pod is meant to fly.{{log#13}} The torque of each rotor separately comes from its electrical power and a one-off calibration of the motor.{{log#13}} A single load path measures only the total thrust; finding how much of it the duct carries needs a second build with the duct mounted on its own load cell.{{log#13}}

## Test matrix

Five rotor designs, labelled A to E, are combined into 25 top-and-bottom pairs. A and B are the current top and bottom rotors; C is the even-split reference from the trade study; D has a steeper pitch to probe stall on the bottom rotor; and E is a toroidal rotor made of three closed loops.{{log#13}}{{testplan}}

The rotor model expects every conventional pair to give nearly the same thrust for the same power, within about 1%, which is below what either the model or the stand can rank.{{log#13}}{{!res}} The more useful check is the speed ratio needed to balance the two rotors' torques: the model predicts it varies by about 30% across the pairs, from 0.81 to 1.09, and that is easy to measure.{{log#13}} The toroidal rotor is expected to lose 1–3% when paired with a conventional rotor and up to about 16% as a pair of two, large enough to show up clearly.{{log#13}}

Each pair is trimmed at the unloaded-hover, loaded-hover and high-power points, and the reference pair A/B is repeated after every five pairs so that drift in the stand can be removed.{{log#13}}

On December 14 the first campaign was reduced to 13 configurations in 23 runs: the reference pairs, the printed-surface check, the five duct variants and six rotor pairs. Most of the full matrix's comparisons fall below what the stand can resolve, and the reduced plan keeps those that change a full-size decision. The full matrix remains available. The schedule, expected results and print list are on the [test plan](#/test-plan) page.{{log#16}}{{>test-plan}}

## Rotors

All ten rotors, the five designs in both spin directions, are generated by FreeCAD macros and share one hub design, so the rotor sits at the same height in the nacelle whatever blades it carries.{{log#13}}{{rotormacro}} The reference pair, top rotor A and bottom rotor B, is printed in PAHT-CF, a carbon-fibre-filled nylon, through a 0.4 mm hardened nozzle and sanded smooth; the two weigh 18.3 g and 17.6 g.{{log#13}}{{rotormacro7}} The other three designs, C, D and E, are printed solid in PETG and weigh about 20–23 g each.{{log#13}} The team prints on a Bambu Lab P1S and a Bambu Lab H3C, whose heated chamber suits the carbon-filled nylon better.{{log#7}}

Since the blade tips run at full-size speed, the printed rotors carry full-size stresses. A finite-element analysis showed that the blades themselves are comfortable but that the corner where each blade root met the hub was close to the material's strength, especially on the bottom rotor.{{log#13}}{{>test-stand#structural-analysis-dec-7}} The blade roots were therefore given fillets that halve the peak stress there.{{log#13}}{{>test-stand#rotor-root-fillets-dec-8}} In carbon-fibre nylon the reference pair is stronger again, with a margin of at least four on the material's strength at the proof spin.{{log#13}}{{>test-stand#strength-in-carbon-fibre-nylon}} Even so, the stand is shielded and every rotor is spun to 1.2 times the highest speed it will actually run before use.{{log#13}}

## Nacelle and duct variants

The nacelle mounts the two motors back to back inside a duct that splits into a core and bolt-on inlet lips and exit sections, so different duct shapes can be tried without reprinting the whole part.{{log#13}}{{nacellemacro}} The rotors are 48.6 mm apart, slightly farther than full scale because the rotor hubs have to clear the motor housings.{{log#13}} All ten parts print in PETG without supports. Because a printed bore cannot be held to a twentieth of a millimetre, each core's bore is measured, the rotor tips are sanded to fit it, and the actual tip gap is recorded: every 0.1 mm of gap costs about 1% of power.{{log#13}}{{standdoc#what-changed}}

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

Stress in the original (v4) bottom rotor at the 10 kW-equivalent speed; red is the 34 MPa strength of the material. The highest stress sits in the sharp corner where each blade root meets the thin wall of the motor pocket.{{log#13}}

The blades themselves are lightly loaded, at 8–16 MPa across all the test speeds, because the spin stretches them and the aerodynamic load is small.{{log#13}} The critical spot is where each blade root joins the hub. On the bottom rotor this is worst, because its motor pocket opens upward and the roots of its eight blades sit on a pocket wall only 2 mm thick. There the stress reaches about the material's strength at the loaded-hover speed and exceeds it at the 10 kW-equivalent speed. The top rotor's roots sit over solid material and stay at 21–25 MPa.{{log#13}}

| Peak stress at the blade root | Loaded hover | 10 kW equivalent | Proof spin, 22,750 rpm |
|---|---|---|---|
| Top rotor A | 21 MPa | 25 MPa | 43 MPa |
| Bottom rotor B | 31 MPa | 38 MPa | 70 MPa |

Source: {{log#13}}

As drawn, the planned proof spin at 22,750 rpm would have broken both rotors, and the bottom rotor could not safely run faster than the loaded-hover speed. The blade roots were therefore redesigned with fillets and analysed again, as described below, and the proof speed was set at 1.2 times the highest speed actually run.{{log#13}}{{>test-stand#rotor-root-fillets-dec-8}}

The spin also stretches each blade by 0.13–0.18 mm at the test speeds. The tips do not touch the duct, but the running gap shrinks from 0.57 mm to about 0.4 mm, which changes the measured power by about 1.5% and varies with speed.{{log#13}}

![Nacelle at the 10 kW equivalent](assets/img/fea/nacelle_10kW.png)

Stress in the nacelle at the 10 kW-equivalent speed, with the front half removed; red is 3 MPa. The highest stresses are at the roots of the struts that carry the motors.{{log#13}}

The nacelle is far from its limits. Its stresses stay below 5 MPa in every case, including one motor running alone at full torque, and the duct bore moves by less than 0.01 mm, so the duct itself does not change the tip gap.{{log#13}} A closer look on December 20 found that the arms holding the motors, though strong enough, were too flexible.{{>test-stand#motor-supports-dec-20}}

## Rotor root fillets (Dec 8)

![Rotor A of the v6 design in FreeCAD](assets/img/fea/rotorA_v6_cad_hub.png)

The v6 top rotor A in FreeCAD. Each blade widens smoothly into the hub over the last 5 mm of its span, so there is no sharp corner where it meets the hub.{{log#13}}

After the structural analysis, the blade roots of all the conventional stand rotors were redesigned with fillets. Each blade widens smoothly into the hub over its last 5 mm, so the blade's load passes into the hub over a larger area and without a sharp corner to concentrate it.{{log#13}} The flare is 2.5 mm deep at the hub on the four-blade rotors, 2.0 mm on the six-blade rotor and 1.5 mm on the eight-blade rotor, whose roots are only about 15 mm apart, so a larger flare would run into its neighbours.{{log#13}}{{rotormacro}} The hub, the motor pocket and the rotor positions were left as they were, so the redesigned rotors fit the same motors and nacelle. The thin pocket wall of the bottom rotor was not thickened, because that would have changed either its fit over the motor or the size of the hub.{{log#13}}

The first version of the fillet, v5, also lengthened each trailing edge along the chord near the hub. On the four-blade rotors this made the surface fold back on itself at the trailing-edge root, a defect too small for the analysis mesh to resolve but a likely starting point for a fatigue crack.{{log#13}} The current version, v6, leaves out the lengthening, keeps most of the flare around the trailing edge, and ends the flare just short of the hub's solid end face, while still running it to the open end of the motor pocket so the thin wall carries the root right up to its edge. A check of the finished surfaces finds no folds on any of the four conventional designs.{{log#13}} Several other variants were analysed and rejected because they raised the stress; one of them lofted the fillet separately from the rest of the blade, and the slight kink where the two pieces met raised the peak stress by a fifth.{{log#13}}{{fearun}}

![Top rotor hub, v5 and v6, at the 10 kW equivalent](assets/img/fea/rotorA_hub_10kW_v5.png)

The v5 top rotor at the 10 kW-equivalent speed, on the same colour scale as the other stress pictures. The flare is cut off flat at the hub's end, and a lip sticks out where the surface folds at the trailing-edge root.{{log#13}}

![Top rotor hub, v6, at the 10 kW equivalent](assets/img/fea/rotorA_hub_10kW_v6.png)

The v6 top rotor at the same speed. The trailing-edge root is smooth, and the stress across the whole junction stays below about 13 MPa.{{log#13}}

![Bottom rotor hub, v6, at the 10 kW equivalent](assets/img/fea/rotorB_hub_10kW_v6.png)

The v6 bottom rotor at the 10 kW-equivalent speed. Compared with the original rotor above, the red corners are gone; the highest stress now sits on the pocket wall at the rounded leading-edge end of each root.{{log#13}}

| Peak stress at the blade root | Loaded hover | 10 kW equivalent | Proof spin, 1.2 × the 10 kW speed |
|---|---|---|---|
| Top rotor A, original (v4) | 20.8 MPa | 24.8 MPa | — |
| Top rotor A, filleted (v6) | 10.6 MPa | 12.6 MPa | 17.5 MPa |
| Bottom rotor B, original (v4) | 31.4 MPa | 37.9 MPa | — |
| Bottom rotor B, filleted (v6) | 14.3 MPa | 17.3 MPa | 24.6 MPa |

Source: {{log#13}}

The fillets roughly halve the peak stress at the blade root on both rotors. On the bottom rotor at the 10 kW-equivalent speed it falls from above the material's 34 MPa strength to about half of it, and the stress between the printed layers falls to 7.3 MPa, about a third of the 23 MPa interlayer strength.{{log#13}} As a result, both rotors can run the whole test range, and the proof spins at 1.2 times the 10 kW-equivalent speed, about 20,000 rpm, stay below the strength of the material, with the bottom rotor reaching about 25 MPa.{{log#13}} The blade stresses and the stretch of the blades are the same as before, so the running tip gap is still about 0.4 mm at the test speeds.{{log#13}}

## Rotors v7 (Dec 13)

![The v7 stand rotors A and B in FreeCAD](assets/img/v7/rotor_renders.png)

The v7 rotors A and B as built by their FreeCAD macro on December 13, drawn in grey for clarity; the printed parts are black. The blade roots keep the v6 fillets (c, d). At the tip (e, f) the trailing edge is 0.12–0.13 mm thick, one bead of the nozzle per printed layer.{{log#13}}{{render7}}

On December 13 the reference pair of stand rotors, A on top and B below, was redesigned to be printed in PAHT-CF, a carbon-fibre-filled nylon, through a 0.4 mm hardened nozzle. The aim was a stiffer, stronger rotor that is still an exact 0.29-scale copy of the flight blades, because the stand can only check the flight design if its blades have the same shape.{{log#13}}{{v7study#brief}} The planform, twist, pitch, airfoil, thickness, hub and tip were therefore left as they were, and only three things that depend on how the blade is printed were changed.{{v7study#v7-specification}}

The first is the trailing edge. A 0.4 mm nozzle cannot lay a bead much narrower than about 0.34 mm. Because the rotor prints lying flat, though, each blade section crosses the printed layers at its pitch angle, so every layer cuts the trailing edge at a slant, and an edge much thinner than a bead still comes out about one bead wide within the layer. The trailing edge is therefore made as thin as one bead allows, 1.15 × 0.34 mm × the sine of the local pitch: on rotor A 0.32 mm at the root, 0.17 mm at three-quarters of the radius and 0.13 mm at the tip, and on rotor B 0.30, 0.15 and 0.12 mm.{{log#13}}{{v7study#v7-specification}} The second change is the print orientation: both rotors print with the suction side, the upper surface that does most of the lifting, facing up, so that no support material touches it. The third is a 0.025 mm sanding allowance on both surfaces, so that a blade sanded down to the bottom of its layer steps ends up on the design surface.{{log#13}}{{rotormacro7}}

![Rotor B section: trailing-edge options and the printed surface](assets/img/v7/printed_sections_rotorB.png)

(a) The rear of rotor B's section at three-quarters of the radius with the trailing edges considered: v6's (grey), a first v7 trial at a flat 0.40 mm (orange, not used) and the v7 edge (green). (b) The suction side of the same section as it prints with 0.08 mm layers. On the stand rotor (green), which crosses the layers at 22.5°, every layer leaves a step with a rounded nose; the full-size flight blade printed flat (dashed) shows only shallow terraces.{{v7study#printed-surface}}{{sections7}}

### The printed surface in CFD

To see what the printed surface does to the flow, the layer steps were reproduced by an emulation of how the slicer lays down each bead, then drawn into the mesh of a two-dimensional CFD model of the blade section at three-quarters of the radius, at the speed and angle of loaded hover.{{log#13}}{{v7study#method}}{{cfd2d}} The steps are large enough to make the boundary layer turbulent from near the leading edge, so the simulation treats the flow as turbulent throughout.{{log#13}}

![Flow around rotor A's section: design, sanded and unsanded](assets/img/v7/section_flow_rotorA.png)

Flow speed around rotor A's section, as a fraction of the blade's own speed, for the design section, the v7 section sanded smooth, and v7 as printed with 0.08 mm and with 0.16 mm layers. Sanded, the flow is almost the same as the design's; the only new feature is a small eddy behind the blunt trailing edge (close-up 1). Unsanded, every layer step traps a small vortex (close-up 2), so a thick layer of slow air builds up along both surfaces. At 0.16 mm the thin trailing-edge layers drop out and the back of the blade becomes a row of separated pockets.{{v7study#section-cfd}}

![Flow around rotor B's section: design, sanded and unsanded](assets/img/v7/section_flow_rotorB.png)

The same for rotor B, whose blade is narrower. With 0.16 mm layers it loses lift as well as gaining drag.{{v7study#section-cfd}}

| Section at 0.75 R | Rotor A: lift | Rotor A: drag | Rotor B: lift | Rotor B: drag |
|---|---|---|---|---|
| v6 trailing edge, smooth | +0.038 | +29% | +0.039 | +23% |
| v7 trailing edge, sanded | +0.030 | +4% | +0.030 | +5% |
| v7 as printed, 0.08 mm layers | +0.094 | +63% | +0.116 | +63% |
| v7 as printed, 0.16 mm layers | +0.047 | +103% | −0.062 | +104% |
| Flight blade printed flat, 0.08 mm layers | −0.005 | +59% | −0.028 | +69% |

Source: {{log#13}}{{v7study#section-cfd}}

The table gives the change in lift coefficient and the change in drag against the smooth design section at the same scale. Almost all of the extra drag of a printed surface is pressure on the faces of the steps rather than skin friction.{{v7study#section-cfd}}

![Surface pressure and wake: design, sanded and unsanded](assets/img/v7/pressure_and_wake.png)

Surface pressure along each section (top) and the flow speed across the wake a quarter of a chord behind the trailing edge (bottom). The sanded section's curves lie on the design's. Unsanded, the pressure becomes uneven just behind the leading edge and the wake is deeper and wider, which is what the extra drag looks like in the flow.{{v7study#section-cfd}}

### What it means for the stand

The section results were applied along the whole blade in the rotor model, to see their effect on what the stand measures.{{log#13}}{{bemtprinted}}

| Stand rotor pair A/B | Hover power | Thrust at equal power | Change in balanced speed ratio |
|---|---|---|---|
| v6, smooth | +1.8% | −1.2% | −0.005 |
| v7, sanded | +0.2% | −0.1% | −0.003 |
| v7 as printed, 0.08 mm layers | +4.2% | −2.7% | −0.022 |
| v7 as printed, 0.16 mm layers | +8.7% | −5.4% | +0.029 |
| Flight blades as printed flat, 0.08 mm layers | +4.3% | −2.7% | +0.004 |

Source: {{log#13}}{{v7study#rotor-level}}{{!res}}

![Rotor-level effect of each printing option](assets/img/v7/rotor_level_effects.png)

The rotor model's change in hover power (a) and in the speed ratio at which the two rotors' torques balance (b), against the design; "as printed" means 0.08 mm layers.{{v7study#rotor-level}}

Sanded, the v7 pair matches the design within what the model can resolve, so it is a faithful copy of the flight blades apart from its size.{{log#13}} Unsanded, it costs about as much power as unfinished flight blades, but it also moves the balanced speed ratio about five times as far. That ratio is the stand's main check on how the two rotors share the load, and the shift is about as large as the differences between rotor pairs that the stand is meant to measure.{{log#13}}{{>test-stand#test-matrix}} The reference rotors are therefore printed with 0.08 mm layers and sanded.{{log#13}} The underlying cause is scale: printed with the same layers, a blade a third of full size is about three and a half times rougher in proportion to its chord, and no layer height the printers offer closes that gap. At 0.16 mm the trailing-edge layers also drop out, which rules that option out, sanded or not.{{log#13}}{{v7study#printed-surface}}

The usual way of modelling roughness in CFD, as an equivalent layer of sand grains on the wall, was also tried on the same section. It added only 11–24% drag, against about 56% from the steps drawn into the mesh, because the steps are a sizeable fraction of the boundary layer's thickness and act through their shape rather than as roughness. The three-dimensional CFD of the stand rotors, run on the team's laptop on December 14, therefore compared the sanded v7 pair with v6 rather than trying to model the unsanded surface.{{log#13}}{{v7study#roughness-model}}{{queue7}}{{>test-stand#3d-cfd-of-the-v7-and-v6-rotors-dec-14}}

### Strength in carbon-fibre nylon

The structural analysis of December 7–8 was repeated for the v7 rotors in PAHT-CF, which is about twice as stiff as PETG HF and about 2.7 times as strong along its layers.{{log#13}}{{fea7}}

| v7 in PAHT-CF | Loaded hover | 10 kW equivalent | Proof spin, 1.2 × the 10 kW speed |
|---|---|---|---|
| Top rotor A, peak at the blade root | 10.6 MPa | 12.9 MPa | 18.6 MPa |
| Bottom rotor B, peak at the blade root | 12.2 MPa | 14.8 MPa | 21.4 MPa |
| Bottom rotor B, between layers | 5.0 MPa | 6.0 MPa | 8.7 MPa |
| Tip growth | 0.052 mm | 0.063 mm | 0.091 mm |

Source: {{log#13}}{{v7study#fea-paht-cf}}

Against the material's strengths of 92 MPa along the layers and 47 MPa between them, both rotors keep a factor of at least 4.3 at the proof spin.{{log#13}} Because the stiffer material stretches less, the blade tips grow by only about 0.05 mm at hover instead of 0.13–0.14 mm, so the running tip gap stays closer to the design's 0.57 mm and the stand's power readings stay closer to the design's as well.{{log#13}} Nothing in the analysis called for a change of shape, so the v6 root fillets were kept.{{log#13}}

The v7 macro was run in FreeCAD on December 13. Both rotors came out as single valid solids, weighing 18.3 g and 17.6 g, with the trailing edges as specified.{{log#13}}{{rotormacro7}}

### Printing and finishing

The rotors are printed solid with 0.08 mm layers in the blade region, from PAHT-CF dried beforehand, in a printer chamber at 45–60 °C, with support material only under the lower surfaces. The blades are then sanded along the chord until the steps are just gone, leaving the leading edge unrounded and the last 15% of the chord untouched, and finished like v6: bore reamed, tip diameter measured, balanced and proof-spun.{{log#13}}{{v7study#print-and-finish}}{{v7readme}} The test plan measures the effect of the printed surface directly by running the same pair first as printed and then again after sanding, so that no difference between two prints enters the comparison.{{log#16}}{{v7study#suggested}}{{>test-plan#reading-the-results}}

## 3D CFD of the v7 and v6 rotors (Dec 14)

On December 14 the v7 and v6 rotor pairs were run in the same three-dimensional CFD as the baseline duct in December, at the same speeds and with the same mesh settings. The baseline run had used the v4 rotors, which have neither root fillets nor the thin trailing edge.{{log#13}}{{v7study#3d-cfd-in-the-d0-nacelle-run-dec-14}} The comparison separates two changes: the root fillets added in v6, and the thinner trailing edge of v7.{{log#13}}

| Rotors | Total thrust | Top / bottom rotor torque | Shaft power | Power at the baseline's thrust |
|---|---|---|---|---|
| v4 (baseline run, Dec 7) | 25.63 N | 0.222 / 0.182 N·m | 640 W | — |
| v6, root fillets | 25.72 N | 0.219 / 0.189 N·m | 646 W | +0.5% |
| v7, thin trailing edge | 25.87 N | 0.210 / 0.187 N·m | 629 W | −3.0% |

Source: {{log#13}}{{v7study#3d-cfd-in-the-d0-nacelle-run-dec-14}}{{cfdvariants}}

![CFD force comparison of the v4, v6 and v7 rotors](assets/img/v7/cfd_rotor_variants_D0_V6_V7.png)

Total thrust (a) and shaft power (b) through each run, with the iterations averaged shaded, and (c) the change each step makes, with the rotor model's prediction for the trailing edge as diamonds.{{log#13}}{{cfdvariants}}

**Root fillets.** The fillets cost about 0.5% of power at equal thrust, which is within what the model can resolve, so they are aerodynamically free.{{log#13}}{{!res}} They thicken only the slowest-moving tenth of the blade.

**Trailing edge.** The thinner trailing edge of v7 saves about 3.5% of power at equal thrust compared with v6, mostly on the top rotor. The rotor model, built from a two-dimensional simulation of one blade section, predicted 1.6%.{{log#13}} The two agree on the direction, but the three-dimensional mesh is too coarse to settle the size. Its cells at the blade surface are 0.31 mm across, so the v6 trailing edge is only one or two cells thick and the v7 edge less than one. The effect is therefore taken as 1.6–3.5%.{{log#13}}

**Torque split.** With the v7 rotors the top rotor carries 12% more torque than the bottom at the model's balance speeds, against 22% with the v4 rotors. To balance the torques the bottom rotor would have to run about 4.5% faster than the top, against about 2% slower in the model.{{log#13}} This rough estimate assumes each rotor's torque grows with the square of its speed. The 6% gap between the two is the clearest thing the stand can check.{{>test-plan#reading-the-results}}

**Consequence for testing.** Because the trailing edge alone shifts power by more than the differences between rotor designs, the comparisons between designs on the stand are made within the v6 family. All of those rotors share the same edge, and the v7 pair is kept for the speed-ratio, finish and duct runs.{{log#16}}{{>test-plan#rotors-and-finish}}

The run has the same limits as the December 7 CFD: steady, fully turbulent, a single mesh and the stand's low Reynolds number. Its total thrust is 3% below the rotor model's, and its power at the model's thrust 3% above.{{log#13}}

## Motor supports (Dec 20)

Each motor sits on a plate at the centre of the duct, held by three thin arms, or struts. On December 20 each half of the duct core was analysed on its own, at the motor's full torque of 0.383 N·m and 13.2 N of thrust.{{log#13}}{{feastruts}} The struts were strong enough, with a peak stress of about 10 MPa against 34 MPa. They were also far too flexible. The window that lets the motor wires out cut one strut free at its root, so the motor hung from the other two and tilted.{{log#13}}

| Movement at the rotor, full throttle | Before | After |
|---|---|---|
| Along the axis | 0.95–0.98 mm | 0.14 mm |
| Sideways | 0.45–0.68 mm | 0.009–0.015 mm |

Source: {{log#13}}

The old sideways movement was as large as the 0.57 mm gap between the blade tips and the duct, so the rotor would have rubbed. In the new design a thicker block around each strut root encloses the wire window, and the struts are 26 mm deep instead of 22 mm.{{log#13}}{{nacellemacro}}

The motors can still vibrate sideways on the new struts at about 213–219 Hz, which the rotors pass through at 12,800–13,100 rpm on the way up to hover speed.{{log#13}} Every rotor is therefore balanced to about 0.1 g·mm, roughly a milligram at the blade tip.{{log#13}}

## Low-cost stand (Dec 25)

![The low-cost stand in CAD](assets/img/stand/low_cost_stand.png)

The stand in CAD, from the inlet side. The duct (white) is held at both sides by printed brackets (orange) and load cells on an aluminium frame, with clear polycarbonate sheets at the sides and top.{{standdoc}}

The first layout needed an adapter ring and yoke around the nacelle and a machined ring at the rotors. Custom metal parts proved too expensive, so on December 25 the stand was redesigned around printed brackets and parts sold off the shelf.{{log#13}}{{standdoc#what-changed}} The old layout also had a fault: the thrust passed sideways through two small torque cells, at more than three times their rating.{{standdoc#what-changed}}

Each half of the duct core now has two flat ears, one on each side, printed as part of it.{{nacellemacro}} From each ear the load runs through a printed bracket, a 2 kg load cell lying along the duct, a printed corner block, a 5 kg load cell standing upright and a printed clamp on the frame.{{standdoc#load-path}} A bar load cell bends easily in one direction and resists the others, so each cell reads one force and passes the rest along. The frame is nine 300 mm lengths of standard aluminium extrusion, used uncut on a plywood board.{{standdoc#bill-of-materials}}

| Part | Safety factor, typical print | Same, weak print | Movement |
|---|---|---|---|
| Ear bracket | 5.9 | 2.6 | 0.15 mm |
| Corner block | 4.6 | 2.0 | 0.17 mm |
| Post clamp | 4.0 | 1.8 | 0.09 mm |
| Duct ears, halves bolted together | 5.1 | 2.3 | 0.18 mm |

Source: {{standdoc#stress-tests}}

These are analysis results for solid PETG held under the greatest thrust of 51 N for 20 hours at 40 °C, against targets of a factor of 3 and 0.2 mm.{{standdoc#stress-tests}} A typical print meets both. A print at the weak end for the material would miss the first, so the finished stand is to be loaded with hanging weights before a rotor spins on it.{{standdoc#stress-tests}} In CAD, every lip, exit section and core clears the brackets, by at least 6 mm.{{standdoc#fit-check}}

The stand and its fasteners cost about $253 at December 2026 prices, and about $874 with the motors, controllers, battery, filament and safety parts.{{standdoc#bill-of-materials}}

A safety review of the design found five things to settle before a powered run: steel mesh over the open ends, temperature sensors on the motors, a fuse and cut-off switch, a speed limit in the controllers, and one planned test run that sits on a resonance.{{standdoc#safety-review}} The parts are in the bill of materials but not yet in the CAD.

The plastic of the duct cores is still open. The PETG HF they were analysed in has been discontinued, and the maker's new PETG Basic is listed as about 1.5 times as stiff. That could raise the motors' sideways vibration to about 264–271 Hz, inside the 254–278 Hz the rotors produce at loaded hover, so a softer PETG is recommended until the built stand has been tapped and measured.{{standdoc#plastic-for-the-cores}}

## What a 6 in stand costs in fidelity

The main price of the small scale is the Reynolds number. Because the blades are about a third of full-size chord, the air behaves somewhat differently over them: the stand's top rotor runs at about 83,000 against about 285,000 at full size.{{log#13}} The rotor model still ranks designs at the two scales in much the same order, with a rank correlation of 0.89, but comparisons of airfoil section or thickness are the most affected, so boundary-layer trips will be added to the blades.{{log#13}}

A transition model of the smooth stand sections did not settle on a steady flow, the sign of a laminar separation that full-size blades, at about three times the Reynolds number, do not have; the trips are meant to remove it from sanded stand blades too.{{log#13}}

The tip gap is the second limit. At 0.57 mm, every 0.1 mm of manufacturing error moves power by about 1%, which is more than the whole spread between the conventional rotor pairs.{{log#13}} The unloaded condition runs at such low Reynolds numbers that it can only be judged qualitatively, and a static stand says nothing about turns or transitions.{{log#13}}{{!course}}

Surface finish is the third. Printed with the same layers as a full-size blade, a stand blade is about three and a half times rougher in proportion to its chord, which is why the reference rotors are sanded.{{log#13}}{{>test-stand#what-it-means-for-the-stand}}

## Earlier design

The first version of the stand, on December 2, used an 11.5 in duct with larger T-Motor AT4130 motors, chosen to keep the bottom rotor's Reynolds number near 100,000. It was replaced the same day when the duct size was capped at 6 in.{{log#13}}{{subscale}}{{motorcmp}} The load cells and mount of the 6 in stand were replaced in turn on December 25.{{>test-stand#low-cost-stand-dec-25}}
