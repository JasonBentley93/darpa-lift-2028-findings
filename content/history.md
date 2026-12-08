# Decision History

## Decisions

| Date | Decision or result | Source |
|---|---|---|
| 2026-11-15 | Ducted concept doesn't close as configured; four open tilt rotors of 32–40 in close on paper; get the 2028 course geometry first | {{vf#summary=summary}} {{vf#recommendations=recommendations}} |
| 2026-11-18 | 108-case study: rotor split barely changes thrust; practical pick identified | {{trade#bottom-line}} |
| 2026-11-19 | Pod Explorer app and user guide republished and rebuilt | {{log#1}} |
| 2026-11-24 | Motors must be off the shelf; no custom windings | {{motor#revision-2}} |
| 2026-11-24 | Motor proposed: Hobbywing C8030-160KV, 12S, both rotors, pending bench gate; stay with the practical pick | {{log#10}} |
| 2026-11-24 | FreeCAD practical-pick top rotor built | {{log#8}} |
| 2026-11-27 | Verification audit: model results reproduced, 11 corrections, no baseline choice changes | {{audit#corrections}} {{log#11}} |
| 2026-11-27 | Unloaded leg set to 2 nm per DARPA (8 nm loaded + 2 nm unloaded) | {{log#9}} |
| 2026-12-02 | Project description updated: unloaded leg 2 nm (about 12,150 ft), about 12 unloaded legs | {{brief#mission-requirements}} |
| 2026-12-02 | Reference website and repo recorded in the design log; open item 7 marked done | {{log#1}} {{log#9}} |
| 2026-12-02 | Website verification: code, blade study, motor data and DARPA figures reproduced; lane-course energy re-run (unloaded and loaded corrected); no baseline choice changes | {{log#12}} {{audit#re-check}} |
| 2026-12-02 | Sub-scale test stand, revision 1: 0.561 scale (11.5 in duct), T-Motor AT4130 KV300 at 12S | {{log#13}} |
| 2026-12-02 | Stand limited to a 6 in duct (revision 2): scale 0.293, Hobbywing XRotor 2807 1300KV at 6S, hub 0.26 R on the stand only | {{log#13}} |
| 2026-12-02 | Stand is static, one nacelle on a load-cell assembly; load cells built from COTS parts (about $130–150) | {{log#13}} |
| 2026-12-02 | Test matrix: 5 rotor designs (A–E), 25 top/bottom pairs; 10 rotors built in FreeCAD for printing in PETG HF on the P1S | {{log#13}} |
| 2026-12-06 | One uniform hub (v4) for all 10 stand rotors | {{log#13}} |
| 2026-12-06 | Nacelle built in FreeCAD: split core with both motors, 3 lips, 3 diffusers, 2% R tip-gap core; 6 ducts × 25 pairs = 150 configurations | {{log#13}} |
| 2026-12-07 | CFD (OpenFOAM, MRF) of the nacelle, D0, G2 and L1: total thrust within about 4% of BEMT for D0 and G2, rotor split differs; the 0.03 D lip costs +15.8% power at equal thrust (model +5.6%), so keep the full-size lip at 0.07 D or larger | {{log#13}} |
| 2026-12-07 | Keep the inlet lip at 0.07 D or larger (CFD: 0.03 D costs +15.8% power, model +5.6%); model lip sensitivity treated as a lower bound; top/bottom rotor split flagged as uncertain until the stand measures the trim ratio | {{log#2}} {{log#13}} {{trade#cfd-check}} |
| 2026-12-07 | Flight blades: best printable material, resin excluded for now → PPA-CF printed on the P1S with a metal root insert and bonded carbon-rod spar, pending fatigue coupon tests and proof spins | {{log#7}} |

## Superseded values

| Superseded | Date | Superseded value | Current value | Reason | Source |
|---|---|---|---|---|---|
| {{superseded}} | 2026-12-06 | Stand rotor spacing about 0.28–0.30 D | 48.6 mm = 0.32 D | Nacelle CAD: rotor hubs fit over the motor bells | {{log#13}} |
| {{superseded}} | 2026-12-06 | Stand rotors with per-design hubs (Dec 2 build) | One v4 hub for all designs | Rotor plane must sit at the same height for every pair | {{log#13}} |
| {{superseded}} | 2026-12-02 | Stand load cells: Tyto Robotics Series 1585 (about $1,075) | COTS load-cell assembly, about $130–150 | Cost | {{log#13}} |
| {{superseded}} | 2026-12-02 | Stand scale 0.561 (11.5 in duct), AT4130 KV300 at 12S | 6 in duct (0.293), XRotor 2807 1300KV at 6S | Duct limited to 6 in | {{log#13}} |
| {{superseded}} | 2026-12-07 | Flight blades: moulded carbon/epoxy in resin-printed moulds; "neither resin nor FDM printing is suitable for flight blades" | PPA-CF printed on the P1S, metal root insert and carbon-rod spar, pending fatigue tests (moulded carbon/epoxy is the fallback) | Requirement changed to the best printable material; PPA-CF untwist 0.21° / 0.19° and root stress 8–11% of strength at 10 kW | {{log#7}} |
| {{superseded}} | 2026-12-02 | Lane course, unloaded leg: about 1.5 kWh | about 0.2 kWh | The loaded leg's 26 kW average was applied to the 55 lb aircraft, which needs about 2.5 kW | {{log#12}} {{lane}} |
| {{superseded}} | 2026-12-02 | Lane course, loaded leg: about 6 kWh at a 26 kW average | about 8 kWh (7–10 kWh) at about 32 kW | 26 kW came from the 2,025 ft-leg estimate; speed-profile check on 1,013 ft legs | {{log#12}} {{lane}} |
| {{superseded}} | 2026-12-02 | Lane course total about 7.5 kWh; about 9 kWh with reserve; about 43 kg of battery | about 8 kWh; about 10 kWh; about 46 kg | Sum of the two rows above | {{log#12}} |
| {{superseded}} | 2026-12-02 | Lane course, no wing: not re-run (expected roughly double 5.35 kWh) | about 12 kWh | Speed-profile check | {{vf#course-geometry-check}} |
| {{superseded}} | 2026-11-27 | Unloaded leg 10 nm, about 61 legs | 2 nm, about 12 legs | DARPA's 2028 preview: 8 nm loaded + 2 nm unloaded | {{log#9}} |
| {{superseded}} | 2026-11-27 | Model 28.8 kW shaft vs 42.1 kW for four pods | 28.9 vs 38.0 kW shaft (32.9 vs 43.2 kW electrical) | Mixed basis: 42.1 kW is electrical at 275 lb | {{log#3}} |
| {{superseded}} | 2026-11-27 | Model "about 25% below" the sizing assumption | about 24% below | Same mixed basis | {{trade#bottom-line}} |
| {{superseded}} | 2026-11-27 | Toroidal/toroidal pessimistic penalty "up to 13%" | up to about 15% (13% is the best case) | 13% was the best D case, not the worst | {{trade#bottom-line}} {{audit#corrections}} |
| {{superseded}} | 2026-11-27 | Thrust spread across all 108 cases 4.4% | about 4.2% | Re-run | {{trade#bottom-line}} |
| {{superseded}} | 2026-11-27 | Lane course: about 24 loaded 180° turns | about 48 legs and turns | A 2026 lap is out and back | {{vf#corrections-log}} |
| {{superseded}} | 2026-11-27 | Lane course: about 7.4 min and 3.25 kWh loaded | about 13.7 min and about 6 kWh | 24 legs counted instead of about 48 | {{vf#course-geometry-check=course check}} {{vf#corrections-log=corrections}} |
| {{superseded}} | 2026-11-27 | Near-hover torque about 7 minutes; 7 min bench run | about 14 minutes; 15 min run | Same leg count | {{log#10}} {{motor#bench-decision-gate}} |
| {{superseded}} | 2026-11-27 | Open rotor about 29 in (1.4×) matches the 20.5 in duct | about 23 in (1.11×) | 1.4× applies only against an ideal duct | {{vf#rotor-architecture}} {{audit#corrections}} |
| {{superseded}} | 2026-11-27 | DARPA holding the >55 lb waiver not verified | Verified: rule 3.5 | Read the rules PDF | {{vf#corrections-log}} |
| {{superseded}} | 2026-11-27 | 2028 weight "55 lb or less, unchanged" | 2026 "less than 55 pounds"; 2028 preview "55 lbs. or less" | Wording differs | {{vf#corrections-log}} |
| {{superseded}} | 2026-11-24 | T-Motor U13 II with custom winding about KV95, 24S | Hobbywing C8030-160KV, 12S | Custom windings ruled out | {{log#2}} {{motor#revision-2}} |
| {{superseded}} | 2026-11-24 | Best case needs two windings (about KV105 top, KV82 bottom, 24S) | Both pairs can use the same motor frame | Pairs are trimmed to equal torque | {{log#3}} |
| {{superseded}} | 2026-11-24 | Motor mass 7.9 kg, +1.3 kg (+2.9 lb); aircraft about 72.4 lb | 8.92 kg, +2.3 kg (+5.1 lb); about 74.6 lb | Motor change | {{log#10}} |
| {{superseded}} | 2026-11-24 | Hub fit: U13 II Φ100 mm, 15 mm shaft, 1.7 mm clearance | C8030 Φ89.1 mm, 10 mm shaft, about 7 mm room | Motor change | {{log#8}} |
| {{superseded}} | 2026-11-24 | Rotor spacing from U13 II packaging about 0.25 D | about 0.28 D | Motor change | {{log#10}} |
| {{superseded}} | 2026-11-24 | ESC: 24S at about 70 A continuous | 12S, about 150 A DC for minutes | Motor and voltage change | {{log#9}} |

## First motor recommendation

{{superseded 2026-11-24}} Custom windings are not allowed. Kept for the record.

- **Recommended motor (superseded Nov 24, custom windings not allowed): T-Motor U13 II frame (Φ100 × 60 mm, about 0.98 kg) on both rotors, with a custom winding of about KV 95 for 24S.** It is the only catalogue motor found that fits inside the 103 mm hub (0.20 R) and reaches the hover torque. Use the stock KV130 on 14S for the bench rig now. Order the flight windings after the bench test.
- **Requirement per rotor (practical pick, FM 0.80 sizing):**
  - Hover at 70 lbf per pod: 9.5–10.4 N·m at 4,400–4,830 rpm, 4.8 kW shaft.
  - Control peaks of a few seconds at 1.3× thrust: 12.3–13.5 N·m at up to 5,500 rpm.
  - Unloaded leg: about 2 N·m at about 2,000 rpm.
- **Different top and bottom motors cost no thrust in this duct, but don't save mass with the motors on the market today.**
  - The model lets the bottom rotor carry 70% of the top's torque for a 0.1% power change, and 43% for 0.7%. Both are inside the model's resolution.
  - Total torque, and so total motor mass, barely changes (−0.5% to −2.6%). The torque just moves to the top motor.
  - At FM 0.80, no motor that fits the hub can take the extra top torque. A U13 II top with a lighter U12 II bottom works only if the bench shows hover torque of about 8.6 N·m or less per rotor (balanced). That would save 0.85 kg (1.9 lb) across the aircraft.
- **The motor choice no longer forces the practical pick over the best case.** Both pairs are trimmed to equal torque, so both can use the same frame. The best case needs two windings (top about KV105, bottom about KV82 at 24S) and gains 0.3% thrust, which is below the model's resolution. Recommendation: stay with the practical pick and one motor part number.
- **Mass:** 8 × 0.98 kg = 7.9 kg, against 6.6 kg in the verified-findings budget, so +1.3 kg (+2.9 lb). The ducted design goes from about 14.5 lb over the cap to about 17.4 lb over.
- **The thermal rating depends on the course.** On a straight course the pods carry full hover torque for about 40 s per loaded sortie, well inside the U13 II's 180 s rating. On the assumed lane course they carry near-hover torque for about 7 minutes (*corrected Nov 27: about 14 minutes*). T-Motor's 10-minute run (below) suggests the frame can do that, but the motor will sit inside a centre body, so a bench thermal test has to confirm it.

Electrical per motor at the first study's voltages, practical pick, 0.86 motor-plus-ESC efficiency:

| | Electrical power | 24S DC current (88.8 V nominal / 79.2 V end) | 14S DC current (51.8 V / 46.2 V) |
|---|---|---|---|
| Hover | 5.57 kW | 63 / 70 A | 107 / 120 A |
| 1.3× peak | 8.24 kW | 93 / 104 A | 159 / 178 A |

24S roughly halves ESC and wiring current. That matters because the verified-findings doc already flagged the ESC running above its continuous rating at 14S (121 A).

### Winding and voltage (U13 II)

U13 II published data runs at full load at about 0.74 × KV × V (KV130: 4,609 / (130 × 48) = 0.739; KV65: 4,654 / (65 × 98.5) = 0.727). The winding has to reach the 1.3× control speed at end-of-pack voltage (3.3 V per cell under load):

| Winding | Full-load rpm, end of pack | Practical-pick need (5,500 rpm peak) |
|---|---|---|
| Stock KV130 at 14S (46.2 V) | 4,440 rpm | Fails late in the pack: below even the upper hover figure of 4,830 |
| Stock KV130 at 14S, full charge (58.8 V) | 5,660 rpm | OK; fine for a bench supply |
| Stock KV65 at 24S (79.2 V) | 3,810 rpm | Fails |
| **Custom KV ≈ 95 at 24S** | 5,570 rpm | **Meets it**; 63–70 A in hover, 93–104 A peak |
| Custom KV ≈ 160 at 14S | 5,470 rpm | Meets it, but 107–178 A |

Best case, if chosen: top about KV105 and bottom about KV82 at 24S. Same frame and same torque.

### First bench plan and gate

1. Buy 2–3 stock U13 II KV130 for the single-rotor bench test (trade study test 1). Run on a 58.8 V supply.
   - Measure torque, rpm, thrust and motor temperature at 70 lbf-equivalent.
   - Do 20 s, 3 min and 7 min runs at hover torque, with the motor inside a representative centre body. (*Revision 2 / Nov 27: now C8030-160KV, with a 15 min run.*)
2. **Decision gate from that test:**
   - Hover torque ≤ 8.6 N·m: U13 II top + U12 II bottom, split k ≈ 0.90, mirrored pods (−0.85 kg).
   - 8.6–10.4 N·m: U13 II on both rotors.
   - Above about 10.4 N·m: the frame lacks control margin; look at a custom longer-stack motor within the hub diameter.
3. Ask T-Motor for a quote on U13 II custom windings at about KV95 for 24S, with 10 s and 60 s current ratings.
4. ESC (next step): 24S, about 70 A continuous and about 110 A for 10 s, with rpm and current limiting, CAN telemetry and yaw-rate response good enough for differential-torque yaw control.
5. Get a control-margin requirement (1.3× assumed) from a gust and attitude simulation of the 4-pod layout.

Source: {{motor#superseded-first-recommendation}} {{log#10}}

## Corrections to the sizing conversations

Items 1–18 are dated Nov 15; items 19–24 Nov 27; items 25–26 Dec 2. Each original claim is superseded by the corrected value.

| # | Where | Original claim | Corrected | Effect |
| --- | --- | --- | --- | --- |
| 1 | Chat T1 / Agentic T1 | The 2026 course "only requires a climb, a hold at altitude and a descent" | 2026 course: 4 nm loaded (12 laps), drop payload, 1 nm unloaded (3 laps), 30-minute run window, lane 100 × 1,100 ft | The "skip full transition" advice rested on a wrong course model |
| 2 | T3 | 8 nm loaded cruise at 7.4 kW = 0.74 kWh | 8 nm at 80 mph is 6.9 min, so 0.85 kWh | Total of 2.2 kWh understated by about 0.1 kWh |
| 3 | T3 | 24 in × 4 hover = 54.5 kW | That implies 46% overall efficiency. With duct FM 0.8 and 0.88 drivetrain efficiency it's 35.9 kW | Superseded later in both conversations |
| 4 | T4 | Open coaxial: 1.10–1.15× (equal power), 1.55–1.65× (double power) | About 1.00–1.07× and 1.45–1.58×. The ideal ceiling at double power is 2^(2/3) = 1.587 | Coaxial adds thrust density, not efficiency |
| 5 | T4 | Ducted coaxial: 1.28–1.36× and 1.95–2.15× | About 1.10–1.30× and 1.70–1.95×. The ideal at σ = 1 and double power is 2.0, so 2.15 is impossible | Architecture ranking unchanged, margins smaller |
| 6 | T6–T8 | Hover 57.6 / 68.3 / 49.2 kW (20.5 / 17.3 / 24 in) | 42.1 / 49.9 / 35.9 kW. The agentic T9 correction holds; the chat T9 values (40.7 / 47.7 / 35.2) assume slightly higher efficiency | About 27% lower peak power |
| 7 | T6 | NASA vehicle named "Direct Drive Turboelectric (DD TE)" | Slide 17 shows two variants. Direct drive (DD) is 7,089 lb with 7.08 ft ducts; turboelectric (TE) is about 6,750 lb with 7.33 ft ducts | Scaling numbers unchanged |
| 8 | Chat T9 | NASA cruise power \~210 kW | Derived from slide data: \~362 hp (\~270 kW) at 151 kt. Not comparable to this mission | Reference only |
| 9 | T8 | v\_h ≈ 28–32 ft/s; translational lift cuts power 50% at 15 mph | v\_h = 79 ft/s (54 mph) at 30 lb/ft². Induced power falls about 2% at 15 mph, 7% at 30 mph and 16% at 45 mph | Transition table rebuilt (below) |
| 10 | T7–T8 | 1.2 m² wing is fully wing-borne at 80 mph | Needs CL 1.30 at 80 mph; stall at about 77 mph with CLmax 1.4 | Wing must grow to about 2.0–2.5 m² (plus 1–2 kg) |
| 11 | T2–T13 | Cruise L/D ≈ 9.5–10 | Payload plates add about 0.08 m² of drag area. Bare: L/D ≈ 7.3. With a fairing and a 2 m² wing: about 9.5 | A payload fairing is worth about 1.5 kg of battery |
| 12 | T7 | Running climb saves 0.24 kWh compared with vertical | The vertical case still has to transition at altitude afterward. The real saving is about 0.15 kWh (vertical climb alone 0.29 kWh; full running climb 0.14 kWh) | Conclusion holds, saving smaller |
| 13 | Chat T9 | Total mission energy "down to \~1.0 kWh" | Its own table shows 1.16 kWh, and used only 7 nm of loaded cruise | Use 1.37 kWh (1.65 with reserve) |
| 14 | Agentic T10 | High-power plus high-energy hybrid pack helps small ducts | The power cells alone would weigh about 7 kg (42 kW at 6 kW/kg). A single high-power pack is lighter | Drop this option |
| 15 | Agentic T12 | Duct section 15% thick, 0.82 kg/pod at 20.5 in | A 15% section (2.7 cm thick) can't hold the 0.06–0.08 D lip radius recommended in T5. At about 0.09 D thickness: 1.04 kg/pod | Ducts about 25% heavier |
| 16 | Agentic T12–T13 | Motors at 7.5 kW/kg | T-Motor U15 II: 8.58 kW test point at 1,740 g, about 4.9 kW/kg, 18 N·m | Model is optimistic by about 1.5× unless short-duty ratings are proven |
| 17 | Agentic T14 | Torque-scaled motors: 3.1 kg at 10 in, 6.4 kg at 20.5 in | That needed tip speeds of 175–217 m/s at small sizes. With tip speed capped near 140 m/s, torque is about 9.9 N·m per motor at every size, so motor mass is roughly constant (about 6.6 kg for 8) | Motor mass no longer favors small rotors |
| 18 | Agentic T13 | "Left for rest of aircraft" 8 lb is workable | The rest needs about 16.5 lb (7.5 kg) plus about 2.2 lb of wiring | Design over the cap (see mass budget) |
| 19 | This doc, course-geometry check (Nov 27) | 24 laps = about 24 180° turns | A 2026 lap is 4 nm / 12 ≈ 2,025 ft, i.e. out and back on a ~1,013 ft lane. 8 nm = 24 laps = about 48 one-way legs and 48 turns; 2 nm unloaded = about 12 | Twice as many turns and accelerations |
| 20 | This doc, course-geometry check (Nov 27) | About 7.4 min and 3.25 kWh loaded on the lane | 7.4 min would need a 75 mph average, above the 72 mph peak. Rough kinematics (25 mph turns of 15 m radius, 72 mph peak, 0.33 g): about 17 s per leg → about 13.7 min loaded, 3.4 min unloaded. At the same 26 kW average: about 6 kWh loaded, 1.5 kWh unloaded | Lane-course energy and motor duty roughly double; battery would be far over budget (see mass budget note); needs a proper mission re-run. *Energy figures superseded Dec 2: corrections 25–26* |
| 21 | This doc, architecture section (Nov 27) | An open rotor about 1.4× larger (about 29 in) matches the 20.5 in duct's hover power | With this doc's FM assumptions (0.80 ducted, open-referenced; 0.72 open): 20.5 × 0.80 / 0.72 ≈ 22.8 in (1.11×). The 1.4–1.5× figure applies only against an ideal duct | Open-rotor case is stronger than stated |
| 22 | This doc, rules table (Nov 27) | 2028 aircraft weight "55 lb or less, unchanged" | DLC-1 rule 3.1 says "less than 55 pounds"; DARPA's 2028 preview says "55 lbs. or less" | Don't plan on exactly 55.0 lb until the 2028 rules publish |
| 23 | This doc, "Not verified" note (Nov 27) | DARPA holding the FAA waiver above 55 lb not verified | DLC-1 rule 3.5: DARPA holds the Part 107 waiver and distributed it to selected teams | Verified for 2026 |
| 24 | Whole doc (Nov 27) | Gross weight 275 lb | Pod studies use 280 lb (225 lb mission payload). FM 0.80 hover at 280 lb, 20.5 in: 38.0 kW shaft, 43.2 kW electrical | +2.7% on hover power if the 225 lb payload is the design point |
| 25 | This doc, course-geometry check (Dec 2) | Unloaded leg on the lane: "roughly 1.5 kWh at the same average power" (26 kW) | The unloaded aircraft weighs 55 lb: 3.8 kW electrical in hover (FM 0.80), wing-borne above about 30 mph with the 2 m² wing. Speed-profile check (`lane_energy.py`): about 2.5 kW average over 12 legs = 0.15 kWh, about 0.2 kWh with takeoff and landing (0.1–0.3 kWh across the cases run) | Unloaded leg is about 3% of the lane-course energy, not 20% |
| 26 | This doc, course-geometry check and mass-budget note (Dec 2) | About 6 kWh loaded at a 26 kW average; about 7.5 kWh in total, about 9 kWh with reserve, about 43 kg of battery | 26 kW was the average of the 2,025 ft-leg estimate. On 1,013 ft legs the same assumptions give about 32 kW: 48 legs × 18.1 s × 32.0 kW = 7.7 kWh, about 8 kWh with pop and landing (7–10 kWh across acceleration, peak-speed and turn cases; about 12 kWh with no wing). Total about 8 kWh, about 10 kWh with 20% reserve, about 46 kg at 210 Wh/kg | Conclusion unchanged: on a reused lane energy sizes the battery and the ducted design is far over the cap |

Source: {{vf#corrections-log}}
