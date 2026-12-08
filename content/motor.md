# Motor Selection

The **motor selection** chose the electric motors that drive the eight rotors, one per rotor in each of the four pods.{{motor}} The motors have to fit inside the small hub at the centre of each duct, deliver enough torque to hover at full weight with some to spare, and keep the aircraft's weight down. Custom-wound motors were ruled out, so the choice was limited to standard catalogue motors.{{log#10}} The current choice is the Hobbywing C8030-160KV, to be confirmed by a full-size bench test.{{log#10}}

## Proposed motor

The Hobbywing C8030-160KV is an outrunner motor 89.1 mm across and 69.5 mm long, weighing 1,115 g and designed for a 12-cell battery. It fits inside the 103 mm hub with about 7 mm to spare.{{motor#recommendation-hobbywing}}

It was chosen because it has the highest torque of any standard motor found that fits the hub: up to 11.0 N·m at 7,032 rpm in Hobbywing's published tests.{{motor#recommendation-hobbywing}} Its winding also reaches the rotor's top required speed of 5,500 rpm with only about 3.1 V per cell, so it keeps enough speed in reserve until the battery is almost empty.{{motor#recommendation-hobbywing}} Hobbywing's data put its efficiency, including the speed controller, at about 84–86%.{{motor#recommendation-hobbywing}}

Its weak point is the margin for control. Because a fixed-pitch rotor's torque rises in step with its thrust, the spare thrust available equals the motor's maximum torque divided by the hover torque. With the hover torque expected at full-size efficiency, that gives only 6–16% of spare thrust, about the 15% the weight budget assumed but well short of the 30% the team would like for gusts and manoeuvring.{{motor#recommendation-hobbywing}}{{!fm}}

| Hover efficiency basis | Hover torque per rotor | Spare thrust |
|---|---|---|
| 80% of ideal (sizing) | 9.5–10.4 N·m | 6–16% |
| Rotor model | 7.89 N·m | 39% |

Source: {{motor#recommendation-hobbywing}}{{log#10}}

## Requirement per rotor

The requirement starts from the rotor model, which gives the torque and speed each rotor needs at each flight condition. Because the model is optimistic about efficiency, its power is scaled up to what a fan at 80% of ideal efficiency would need: about 9.5 kW per pod in hover, 31% more than the model's 7.24 kW.{{motor#method}}{{!fm}} That extra power can appear either as more torque at the same speed or as more speed at lower torque, so the requirement is given as a range covering both.{{motor#method}}

| Condition | Torque per rotor | Speed | Shaft power per rotor |
|---|---|---|---|
| Loaded hover, 70 lbf per pod | 9.5–10.4 N·m | 4,410–4,830 rpm | 4.8 kW |
| Control peak, 1.3 × hover thrust for a few seconds | 12.3–13.5 N·m | up to 5,500 rpm | 7.1 kW |
| Unloaded hover, 13.75 lbf per pod | 1.9–2.0 N·m | 1,970–2,160 rpm | 0.42 kW |

Source: {{motor#per-rotor-requirements}}

The 1.3 times control margin is the team's working assumption; the real figure will come from a flight simulation of gusts and turns.{{log#9}}

## Duty cycle and thermal

How long the motors work near full torque depends on the course. On a straight course they carry hover torque only during takeoff, climb and landing, about 40 s per loaded flight, and spend most of the mission at a quarter of their torque or less while the wing carries the weight.{{motor#duty-cycle}}{{!course}}

If the 2026 lane is reused, the aircraft spends about 14 minutes of the loaded leg in short runs and turns, flying mostly on duct thrust, plus about 3.5 minutes empty. A speed-profile check puts the average motor torque on the loaded leg at about 80% of hover torque, with peaks of about 1.2 times hover in the turns.{{motor#duty-cycle}}{{log#12}} That is a much harder thermal duty, and since Hobbywing gives no time limit for its maximum rating, it has to be proven on the bench.{{log#10}}

The turns themselves are a problem. A 25 mph turn of 15 m radius needs about 1.21 times hover thrust for a few seconds, more than the 6–16% spare thrust these motors have, so on the lane the turns would have to be flown more slowly, at about 16–21 mph.{{lane}}{{log#12}}

## Stock candidates

The study compared every standard motor found in the right size class. Most fell short on torque; the rest were too heavy or too wide for the hub.{{motor#stock-candidates}}

| Motor | Weight | Highest published torque | Spare thrust at 80% efficiency | Verdict |
|---|---|---|---|---|
| **Hobbywing C8030-160KV** | 1,115 g | 11.0 N·m | 6–16% | Chosen |
| Hobbywing C8030-190KV | 1,126 g | 10.1 N·m | up to 6% | Too little torque |
| Hobbywing C8025-160KV | 966 g | 8.75 N·m | none | Too little torque |
| T-Motor AT8030 KV160 | 1,110 g | 7.9 N·m | none | Too little torque |
| T-Motor U13 II KV130 | 990 g | 10.0 N·m | up to 6% | Too slow late in the battery |
| T-Motor U15 II KV100 | 1,740 g | about 18 N·m | over 30% | 7.3 kg heavier in total, needs a larger hub |

Source: {{motor#stock-candidates}}

The T-Motor U13 II was the first choice when custom windings were still allowed, because its frame fits the hub and a special winding would have matched the rotor speed. With its standard windings it can reach the required speed only on a nearly full battery, so it was replaced.{{log#10}}{{>history#first-motor-recommendation}}

## Top versus bottom motor

The team also looked at using a lighter motor on the bottom rotor. The rotor model shows that the two rotors can share the load unequally with almost no loss: letting the bottom rotor carry only 70% of the top rotor's torque costs less than 0.1% in efficiency.{{motor#2}}{{!res}} With a C8030 on top and the lighter C8025 below, each pod would save 0.15 kg.{{motor#top-versus-bottom}}

The idea only works if hover takes less torque than the sizing assumes, because otherwise the more heavily loaded top motor runs out of margin. Unequal rotors would also leave each pod with a small net twisting force, so the pods would have to be built as mirror-image pairs to cancel it across the aircraft.{{motor#2}} For now both rotors use the same motor.{{motor#2}}

Simulation of a scale model suggests that the top rotor naturally carries more torque than the model expects, about 22% more at the model's balanced speeds. If that holds at full size, the bench test should measure each rotor's torque separately, since it affects both the equal-motor balance and the case for a lighter bottom motor.{{log#13}}

## Bench decision gate

The final motor choice depends on a bench test of one full-size ducted rotor, which will measure the torque actually needed to hover at 70 lbf.{{motor#bench-decision-gate}}

| Measured hover torque per rotor | Motor choice | Spare thrust |
|---|---|---|
| 7.6 N·m or less | C8030 on top, lighter C8025 below, mirror-image pods | at least 30% |
| 7.6–8.5 N·m | C8030 on both rotors | at least 30% |
| 8.5–10.4 N·m | C8030 on both rotors | 6–30%, depending on the control requirement |
| over 11 N·m | no standard motor of about 1 kg is enough | — |

Source: {{motor#bench-decision-gate}}

The bench runs should include hover-torque runs of 20 s, 3 minutes and 15 minutes inside a representative hub, logging the current in the windings and their temperature, to cover both the straight course and the lane.{{motor#bench-decision-gate}}

## Overspeed and limits

Because the motor can spin much faster than the rotor needs, the speed controller is set to limit rotor speed to about 6,000 rpm and current to about 1.5 times hover torque.{{motor#5}} That limit sets the worst case for the blades: at 6,000 rpm the pull on the blade roots is about 1.5 times its normal value, and each blade set is test-spun at 7,200–9,000 rpm to prove it.{{motor#5}}

## ESC (open)

The electronic speed controllers have not yet been chosen. Running at 12 cells rather than 24 roughly doubles the current for the same power, so each controller must carry about 150 A for minutes and up to about 200 A for seconds, with speed and current limits and data telemetry.{{log#9}} The current in the motor windings is higher still, about 174–190 A at hover torque, because of how the controller converts voltage, and the controller must be rated for that too.{{log#10}}

## Both mission legs

The loaded leg sets the motor size: each rotor needs 9.5–10.4 N·m to hover at full weight.{{motor#per-rotor-requirements}}{{!fm}} The unloaded leg asks for only about 2 N·m at about 2,000 rpm, where the motors work efficiently but well below their rating.{{motor#6}} The course changes the thermal duty far more than either leg's peak: on the lane the motors spend about 14 minutes near hover torque instead of about 40 s.{{motor#6}}{{!course}}

## Packaging and mass

Two 69.5 mm motors mounted back to back put the rotors about 0.28 duct diameters apart.{{motor#recommendation-hobbywing}} Eight C8030 motors weigh 8.92 kg, 2.3 kg (5.1 lb) more than the original budget, raising the aircraft to about 74.6 lb, about 19.6 lb over the limit.{{motor#recommendation-hobbywing}}{{log#10}}

## Other frames checked

Larger heavy-lift motors such as the T-Motor MN1118, MAD AeroMax AM30 and Hobbywing's integrated X-series units were also considered. They are built for propellers of 40–60 in and are too wide for the hub or too heavy; the hub could be enlarged at a cost of only 1–2% in hover power, but the weight rules them out.{{motor#3}} An open-rotor version of the aircraft, with rotors of 32–40 in, would suit motors of that class.{{motor#bench-decision-gate}}

## Published motor data

- Hobbywing C8030 specifications and test tables. [Hobbywing](https://www.hobbywing.com/en/products/c8030)
- Hobbywing C8025. [Hobbywing](https://www.hobbywing.com/en/products/c8025)
- T-Motor AT8030. [T-Motor](https://store.tmotor.com/goods-1289-AT8030+85CC.html)
- T-Motor U13 II KV65 and KV130 specifications and test data. [T-Motor](https://store.tmotor.com/product/u13-v2-kv65-motor-u-power.html)
- T-Motor U15 II KV80. [T-Motor](https://store.tmotor.com/goods-731-U15_KV80.html)
- T-Motor MN1118. [T-Motor](https://store.tmotor.com/product/mn1118-multirotor-uav-motor.html)
