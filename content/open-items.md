# Open Items

The **open items** are the decisions and work still standing between the current paper design and hardware.{{log#9}} Most of them wait on one of two things: the 2028 course, which DARPA has not yet published, or a bench test of a single full-size ducted rotor, which will replace the model's efficiency with a measured one.{{log#9}}{{!course}}{{!fm}}

## Decisions waiting

Four decisions are open. The first is whether to build the "practical pick" rotor pair or the slightly better "best case". The recommendation is the practical pick: the best case's advantage is below what the model can resolve, and since the motors no longer force the choice, the simpler design wins.{{log#9}}{{>rotor-trade#bottom-line}}

The second, and the most important, is the course. DARPA has said it will be a circuit with turns of no more than about 15° of bank, but not how tight those turns are. The turn radius decides the wing area and whether energy or power sets the size of the battery, so the design covers radii of 150–500 m until DARPA publishes the layout, expected later in 2027.{{log#14}}{{log#15}}{{>circuit-design}}{{!course}} DARPA will start releasing draft rules in January 2027, and each release is to be read against the design.{{log#9}}{{log#dlc-2-announcement}}

The third is the control margin. The motors were sized for 1.3 times hover thrust, but that figure is an assumption; a simulation of gusts and attitude control on the four-pod layout is needed to set it properly.{{log#9}} Teams in 2026 found the empty aircraft the harder one to control, so the simulation is to cover the unloaded hover, transition and cruise as well, where the pods run at about a fifth of their loaded thrust and the wing is lightly loaded. The same teams found autopilot and altitude hold essentially mandatory and compasses unreliable near high currents.{{log#9}}{{log#dlc-2-announcement}}

The fourth is the open-rotor alternative. Four unducted rotors of 32–40 in close the weight budget on paper, so the team intends to re-check that option before committing to duct hardware.{{log#10}}{{vf#closure-scenarios}}

## Work to do

**Motor bench test.** One full-size 20.5 in ducted rotor is to be run at 70 lbf to measure the real hover torque, with runs of 20 s, 3 minutes and 15 minutes that log winding current and temperature. The result decides the final motor choice.{{motor#bench-decision-gate}}{{log#9}}{{>motor#bench-decision-gate}}

**Speed controllers.** A 12-cell controller has to be chosen, after which the controller and wiring weight can be estimated properly.{{log#9}}

**Hub and blade root.** Each top blade pulls on its root with about 490 lbf at full power because of its spin. With printed PPA-CF blades that load passes through a metal insert bonded and keyed into the blade, plus a carbon-rod spar. The joint between insert and hub, a stress analysis of it, and fatigue tests of the printed material and root joint are still to do.{{log#7}}{{>pod-baseline#manufacturing}}

**Flight blade finish.** Unfinished, the printed layer steps would cost the flight blades about 4% of hover power, so a finish, sanding or a thin coat, is to be chosen, and the proof-spin and fatigue specimens are to carry it too.{{log#7}}{{>pod-baseline#manufacturing}}

**Mission simulation.** A racetrack speed-profile model of the circuit gives 1.66–2.95 kWh with reserve for the circuit design, depending on the turn radius; the 2026 lane, now the worst case, would need about 10 kWh.{{log#15}}{{log#12}}{{>circuit-design#mission-on-each-turn-radius}} A full simulation with tilt, transition and the losses of a duct moving edgewise is still needed.{{log#9}}{{!course}}

**Turns on the lane (worst case only).** A 25 mph turn of 15 m radius needs about 1.21 times hover thrust, more than the motors have to spare at the sizing efficiency, so turns would have to be slower or the motors stronger. This feeds the control-margin decision.{{log#9}}{{!course}}{{!fm}} On the circuit DARPA has described, turns need at most about 1.02 times the weight.{{log#15}}

**Battery.** The baseline is a pack of 96 Amprius SA88 cells, 11.6 kg. Amprius is to confirm availability, price and the cells' usable energy at high discharge, since the pack's energy margin on a tight circuit is 15%. Rincell is to be asked whether its RC50T cell's 150 A pulse lasts 20–30 seconds: if it does and the course's turns are wide, a 7.9 kg pack would do. Loaded takeoffs and landings must each stay under 30 seconds, and the speed controllers and wiring are still to be sized for about 1,070–1,190 A.{{log#15}}{{>circuit-design#battery}} Because 2026 teams found that high-end cells, Amprius among them, can sell out months before an event, the cells are to be ordered, with spares, well ahead of the 2028 event.{{log#9}}{{log#dlc-2-announcement}}

**Weight and motor torque.** At its estimated 85.5 lb the circuit design would need 10.5–11.5 N·m per motor to hover, at or beyond the 11.0 N·m the chosen motor can give, so the motors work only if the aircraft comes close to 55 lb.{{log#15}}{{>circuit-design#weight-and-motor-loads}}

**Tracker weight.** DARPA's 2026 guide put a 2.5 lb tracker on the unloaded leg; if the 2028 rules keep it, the empty aircraft flies at 57.5 lb rather than 55 lb.{{log#9}} DARPA's announcements for 2028 have not mentioned it.{{log#9}}

**Payload mount.** DARPA will provide the payload as Barbell Standard cast-iron Olympic plates. The mount and its fairing are to be designed around them, and the size of the 225 lb stack checked against the fairing's assumed drag and its 1.0 kg allowance, all of which counts toward the 55 lb.{{log#9}}{{log#dlc-2-announcement}}{{vf#diameter-sweep-mass-budget}}

**Building the sub-scale stand.** The 6 in stand needs its motors and controllers bought and measured, its nacelle and rotors printed, each duct's tip gap measured and its load cells calibrated.{{log#9}}{{log#13}}{{>test-stand}} A print package of the 22 rotor and duct parts is ready, sorted by printer setup.{{log#16}}{{>test-plan#printing-the-stand}} The frame, brackets and load-cell mounts were designed on December 25 without machined parts, with a bill of materials.{{log#13}}{{>test-stand#low-cost-stand-dec-25}} A real XRotor 2807 motor and one load cell of each size are to be measured before the duct cores and brackets are printed.{{log#9}}

**Plastic for the duct cores.** The PETG HF the cores were analysed in is discontinued, and its replacement may be stiff enough to put the motor supports' vibration at hover speed. The choice is between leftover PETG HF, another PETG of similar stiffness, or the new one after a tap test.{{log#9}}{{standdoc#plastic-for-the-cores}}

**Stand safety.** A review of the stand asks for steel mesh over its open ends, motor temperature sensors, a fuse and cut-off switch, controller speed limits, and a change to test run 4.5. The mesh and sensors are still to be added to the CAD, and the whole stand is to be checked by someone qualified before its first powered run.{{standdoc#safety-review}}

**First test campaign.** The plan has 13 configurations in 23 runs. The v7 pair runs first as printed and then sanded, and is used for the speed-ratio and duct runs. The ten PETG v6 rotors are used for the comparisons between rotor designs, since they all share one trailing edge.{{log#16}}{{>test-plan}}

**Stand rotor checks.** The rotors' blade roots now have fillets that halve the peak stress at the hub, and the reference pair, redesigned in carbon-fibre nylon, keeps a factor of at least 4.3 on its strength at the proof spin.{{log#13}}{{>test-stand#rotor-root-fillets-dec-8}}{{>test-stand#strength-in-carbon-fibre-nylon}} Two checks remain before the stand results are relied on: a proof spin of every printed rotor at 1.2 times the highest speed it will run, 17,430–21,060 rpm in the plan, and fatigue of the printed materials at the 250–320 Hz loading of the test points.{{log#13}}{{log#16}}{{>test-plan#before-the-first-run}} The three-dimensional CFD of the v7 and v6 pairs was run on December 14: the fillets cost nothing measurable, and the thin trailing edge saves 1.6–3.5% of power.{{log#13}}{{>test-stand#3d-cfd-of-the-v7-and-v6-rotors-dec-14}}

**Further CFD.** Useful next cases are the large lip L3, the two exit variants, a finer mesh across the baseline's tip gap and an unsteady check of the lip separation seen on L1.{{log#13}}{{>test-stand#cfd-of-the-nacelle-dec-6-7}}

**Bench tests of the trade study.** The rotor trade study lists the measurements that would confirm or overturn its ranking.{{trade#bench-tests}}{{>rotor-trade#bench-tests-that-would-confirm-the-results}}

## Not yet modelled

Several flight conditions are outside the current models: forward flight, transition, edgewise flow in turns, crosswind, ground effect and the unsteady passing of blades.{{log#9}} Some effects need CFD: stall and radial flow at the bottom rotor's hub, the effect of rotor spacing, flow between toroidal loops and the duct, and thrust pulsation as the blades pass.{{trade#how-much-to-trust}} The CFD of December 7 has covered lip separation and the duct's share of thrust at sub-scale, for the practical pick in three ducts, a two-dimensional CFD of December 13 the printed surface of the stand rotors' blades, and a three-dimensional CFD of December 14 the stand rotors' root fillets and trailing edge; the rest remains open.{{log#13}}

## Conflicts between documents

Because the design grew over several studies, some figures appear in more than one document with different values. The table lists those not yet reconciled and the page where each is discussed.{{audit#corrections}}

| # | Topic | One side | Other side | Where |
|---|---|---|---|---|
| 1 | Gross weight | 275 lb (verified findings) | 280 lb (pod studies) | [Mission](#/mission/design-load-and-gross-weight) |
| 2 | Weight cap | "less than 55 pounds" (2026 rule 3.1); "under 55 lbs." (DLC-2 page, Nov 2026) | "55 lbs. or less" (2028 preview, now superseded) | [Mission](#/mission/rules-baseline) |
| 3 | Course | 1,000 ft corridor (project brief) | closed circuit with turns of up to 15° of bank (DARPA, Nov 2026); racetrack of 150–500 m radius assumed | [Circuit design](#/circuit-design) |
| 4 | Pylon lift | pylons act as wings (project brief) | separate 2 m² wing and tail (sizing) | [Vehicle](#/vehicle/layout) |
| 5 | Best case's thrust edge | 0.3% (trade study) | 0.6% (design log open items) | [Pod baseline](#/pod-baseline/blade-shape) |
| 6 | Best case's blade stress | lower on the top rotor (design log open items) | higher (blade shape tables) | [Pod baseline](#/pod-baseline/blade-shape) |
| 7 | Blade bending stress | 42 / 73 MPa | 39 / 64 MPa; 36 / 63 MPa by hand | [Pod baseline](#/pod-baseline/blade-loads) |
| 8 | Rotor spacing | 0.20 D (baseline) | about 0.28 D (motor packaging) | [Pod baseline](#/pod-baseline/motor-and-esc) |
| 9 | Root chord and pitch | 59 mm, 56.8° | 60.1 mm at the hub | [Pod baseline](#/pod-baseline/cad-model) |
| 10 | Drivetrain efficiency | 0.88 (verified findings) | about 0.84 (motor data) | [Motor](#/motor/both-mission-legs) |
| 11 | T-Motor U15 II winding | KV80 | KV100 | [Motor](#/motor/other-frames-checked) |
| 12 | U13 II KV65 full-load speed | 4,397 rpm | 4,654 rpm | [Motor](#/motor/other-frames-checked) |
| 13 | Toroidal thrust spread | 4.2% (current) | 4.4% (first reported) | [Rotor trade](#/rotor-trade/bottom-line) |
| 14 | Turn thrust | about 1.21 × hover (lane turn, now the worst case) | 1.06–1.16 × motor headroom; at most 1.02 × on a circuit | [Circuit design](#/circuit-design/figures-compared) |
| 15 | Rotor thrust split on the stand | about even (rotor model) | top rotor carries more (CFD) | [Test stand](#/test-stand/cfd-of-the-nacelle-dec-6-7) |
| 16 | Penalty of a small inlet lip | +6% power (rotor model) | +16% (CFD) | [Test stand](#/test-stand/cfd-of-the-nacelle-dec-6-7) |

## Resolved

The motor was chosen on November 24, pending the bench test, although the speed controllers are still open.{{log#9}} The length of the unloaded leg was settled on November 27 at 2 nm, as DARPA's 2028 preview gives it, and the project brief was updated to match on December 2.{{log#9}}{{brief#mission-requirements}}
