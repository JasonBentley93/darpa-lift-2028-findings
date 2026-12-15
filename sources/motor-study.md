# Pod Motor Selection Study

> Public copy of the project document `claude/Pod Motor Selection Study.md`, as of Dec 14, 2026. Private links, local file paths and personal handles are removed.

Nov 24, 2026 (revision 2: off-the-shelf only; corrections Nov 27 from the verification audit) · motor pick for the 20.5 in ducted coaxial pod (8 motors, 4 pods). Builds on "Pod Propulsion Design Log", "Dual-Rotor Ducted Fan Trade Study (108 cases)" and "DARPA Lift 2028 Tilt-Duct Study Verified Findings". Model runs: `claude/code/motor_req.py` (uses `coax_duct_model.py` unchanged). All model numbers below reproduced on Nov 27. *Dec 7: CFD note on the top/bottom torque split added (sections "Top versus bottom" and 2). Dec 13: circuit-course note (duty cycle) and a gross-weight warning (Recommendation, Thermal). Dec 14: v7 stand-rotor CFD and the stand test plan (section "Top versus bottom").*

## Revision 2 (Nov 24): off-the-shelf motors only

The user ruled out custom windings, so the U13 II at KV95 (first recommendation, kept below as superseded) is out. The stock U13 II windings can't reach the rotor speed:
- KV130 needs 4.09 V per cell at 14S to reach 5,500 rpm at full load, which means close to full charge only.
- KV65 at 24S is slower still.

### Recommendation: Hobbywing C8030-160KV on both rotors, 12S

- **Fit:** Φ89.1 × 69.5 mm, 1,115 g, stock 12S winding. It fits the 103 mm hub with about 7 mm of radial room.
- **Speed:** full-load speed is 0.916 × KV × V (7,032 rpm at 11.0 N·m, 48 V). Reaching 5,500 rpm needs only 37.5 V (3.13 V per cell), so the speed requirement is met almost all the way down the pack.
- **Torque:** highest published point 11.0 N·m at 201 A, 100% throttle, 25 °C lab. This is the most torque of any off-the-shelf motor found in the hub-size class.
- **Efficiency** from Hobbywing data (mechanical power from torque and rpm, divided by DC input): 0.84–0.86.
- **The catch is control margin.** At fixed pitch, torque ∝ thrust, so thrust headroom = 11.0 / hover torque:

| Hover torque per rotor | Thrust headroom with C8030-160KV |
|---|---|
| FM 0.80 sizing, 9.5–10.4 N·m | **1.06–1.16×**, about the 15% control margin of the verified-findings budget, not 1.3× |
| Model FM, 7.89 N·m | 1.39× |

- **Mass:** 8 × 1.115 kg = 8.92 kg, against 6.6 kg in the verified-findings budget: +2.3 kg (+5.1 lb). The ducted aircraft goes from about 69.5 lb to about 74.6 lb.
- **Current at 12S (42 V under load):**
  - DC bus: 123–147 A per motor in hover and about 168 A at maximum torque.
  - *Phase current (added Nov 27):* Hobbywing's 100%-throttle points give 0.055 N·m per amp (11.00 N·m / 201.1 A, 9.68 / 175.7, 6.62 / 121.0). Hover torque of 9.5–10.4 N·m therefore needs about **174–190 A in the windings**, 86–95% of the highest published point. Copper loss and ESC heating follow phase current, so the thermal margin is thinner than the DC figures suggest.
  - Hobbywing recommends its XRotor Pro H200A 14S ESC. Eight ESCs at that rating plus 12S wiring are heavier than the 24S plan; the ESC and wiring budget needs redoing.
- **Thermal:** Hobbywing gives no duration for the 201 A point (its lab stops tests at a coil temperature of 180 °C). The continuous rating (1,430 W) is a cruise rating. A straight course (about 40 s of hover torque per loaded sortie) is probably fine. The lane course (about 14 minutes near hover torque loaded, see duty cycle) is a real risk until benched.
  - *Dec 13 (design log sections 14 and 15):* DARPA now describes a circuit course with turns of no more than about 15° of bank, so the lane case applies only if a lane course returns. On a circuit the loaded leg spends about 32 s above 0.7 × hover power (racetrack model, turn radius 150–500 m), and turns need at most 1.02 × weight of thrust.
- **Gross-weight warning (Dec 13, design log section 15):** every torque figure here assumes the 280 lb rule-cap gross (55 lb aircraft). Torque ∝ thrust at fixed pitch, so at the current aircraft estimates hover torque is 10.2–11.1 N·m (74.6 lb aircraft, gross 299.6 lb) and 10.7–11.7 N·m (89.9 lb, circuit design CD-1 with a semi-solid battery), against the C8030-160KV's 11.0 N·m. The motor choice holds only if the aircraft comes close to 55 lb. The 47.5 kW battery at 12S also means about 1,070–1,190 A in all (134–149 A per motor).
- **Packaging:** two 69.5 mm motors back to back put the rotor planes about 0.28 D apart (vs 0.20 D baseline).

### Stock candidates compared (practical pick, balanced torque)

| Motor | Size | Mass | Highest published torque | Thrust headroom, FM 0.80 / model FM | Pack voltage needed for 5,500 rpm | 8 motors vs 6.6 kg budget |
|---|---|---|---|---|---|---|
| **Hobbywing C8030-160KV** | Φ89.1 × 69.5 | 1,115 g | 11.00 N·m @ 7,032 rpm, 48 V, 201 A | 1.06–1.16× / 1.39× | 3.13 V per cell, 12S | +2.3 kg (+5.1 lb) |
| Hobbywing C8030-190KV | Φ89.1 × 69.5 | 1,126 g | 10.07 N·m @ 7,621 rpm, 48 V | 0.97–1.06× / 1.28× | 2.89 V per cell, 12S | +2.4 kg |
| Hobbywing C8025-160KV | Φ89.1 × 64.5 | 966 g | 8.75 N·m @ 6,875 rpm, 48 V, 155 A | 0.84–0.92× / 1.11× | 3.20 V per cell, 12S | +1.1 kg |
| T-Motor AT8030 KV160 | Φ90 × 80.8 | 1,110 g | 7.92 N·m @ 5,757 rpm, 41 V; 155 A / 7,500 W for 180 s at 14S | 0.76–0.84× / 1.00× | 2.81 V per cell, 14S | +2.3 kg |
| T-Motor AT7224 KV160 | Φ81.4 × 66.9 | 780 g | 5.25 N·m (180 s rating 105 A) | 0.51–0.55× / 0.67× | 3.04 V per cell, 12S | −0.4 kg |
| T-Motor U13 II KV130 (stock) | Φ100 × 60 | 990 g | 10.0 N·m @ 4,609 rpm, 48 V | 0.96–1.06× / 1.27× | **4.09 V per cell, 14S: fails** | +1.3 kg |
| T-Motor U15 II KV100, 24S | Φ147.5 × 55 | 1,740 g | about 18 N·m | >1.3× | OK at 24S | +7.3 kg (+16 lb); needs 0.29 R hub (+2.1% power) |

T-Motor publishes 180 s ratings; Hobbywing publishes a maximum current at 25 °C lab temperature with no duration. All figures are manufacturer bench data on open props, "for reference only". C8030 figures re-checked against Hobbywing's page Nov 27; the others were not re-checked.

### Top versus bottom (user's suggestion), with stock motors

- Natural pair: C8030-160KV on top and the lighter C8025-160KV (966 g, 8.75 N·m) on the bottom, at k ≈ 0.93 (model: Q_top 8.73, Q_bottom 7.01 N·m, +0.01% power).
- At model FM: headroom is top 1.26× and bottom 1.25×, and it saves 0.15 kg per pod (0.6 kg in total).
- At FM 0.80: headroom is 0.95–1.05×, which isn't enough.
- So the mixed pair is worth it only if the bench shows hover torque close to the model.
- *Dec 7, CFD of the 6 in sub-scale nacelle (design log section 13):* at the model's balanced speeds (k = 0.986) the CFD top rotor carries 22% more torque than the bottom (0.222 / 0.182 N·m scaled), not equal torque. If that holds at full size, equal torque needs the bottom rotor faster than the top (rough estimate k ≈ 1.05–1.10), and the top-heavy split that the mixed pair needs comes with less speed offset than the model's k ≈ 0.93. The bench gate should therefore record each rotor's torque and the trimmed k, not only the balanced torque. Fully turbulent RANS at Re 55–83k: a direction to check, not a number to size on.
- *Dec 14 (design log sections 13 and 16):*
  - The same CFD with the printable v7 stand rotors (thin trailing edge) narrows the top rotor's torque excess to 12%, and the rough balanced k to about 1.045.
  - The first 6 in stand campaign measures the balanced k directly for A/B and five other pairs (runs 1.1, 2.3 and 4.1-4.6).
  - The stand is not a substitute for this bench gate: hover torque at full size still needs the single-rotor bench.

### Bench decision gate (measured hover torque per rotor at 70 lbf, balanced)

| Bench result | Motors | Thrust headroom | Mass vs budget |
|---|---|---|---|
| ≤ 7.6 N·m | C8030-160KV top + C8025-160KV bottom, k ≈ 0.93, mirrored pods | ≥ 1.3× | +1.7 kg |
| 7.6–8.5 N·m | C8030-160KV both | ≥ 1.3× | +2.3 kg |
| 8.5–10.4 N·m | C8030-160KV both | 1.06–1.3×; the control-margin requirement decides whether that's acceptable | +2.3 kg |
| > 11 N·m | No stock motor of about 1 kg works. The next step is the U15 II class (+16 lb), and the ducted coaxial concept then doesn't close | — | — |

Buy 2–3 C8030-160KV now for the single-rotor bench test. Run them at 12S on the bench, and include 20 s, 3 min and **15 min** runs at hover torque inside a representative centre body. Log phase current and coil temperature. (*Superseded Nov 27:* a 7 min run, based on the 24-leg lane-course count.)

**Mass context:** with stock motors the ducted design is about 19.6 lb over the 55 lb cap before any other change. The verified-findings doc's closure alternative (four open tilt rotors, 32–40 in) would need about 22 N·m at low rpm. That points to U15 II / MN1118-class heavy-lift motors, which are built for that operating point. Worth re-checking before committing to duct hardware.

---

## Superseded: first recommendation (custom winding), kept for the record

## Bottom line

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

## 1. Requirements

### Method

1. Ran `coax_duct_model.py` (practical pick and best case, 20.5 in duct, ISA sea level) at the 10 kW check point, at 70 lbf loaded hover, at 1.3× and 1.5× thrust, and at 13.75 lbf unloaded hover. It reproduces the trade study: 86.9 / 87.1 lbf at 10 kW and 4,904 / 4,839 rpm.
2. **Applied the FM 0.80 sizing rule** (open-rotor reference):
   - Ideal power per pod: P_ideal = T^1.5 / √(2ρA) = 311.4^1.5 / √(2 × 1.225 × 0.2129) = 7.61 kW.
   - Shaft power at FM 0.80: 7.61 / 0.80 = 9.51 kW per pod.
   - The model gives 7.24 kW, so power is ×1.314.
   - The extra power is either all torque at the same rpm (torque ×1.314) or a thrust deficit that needs more rpm (torque ×1.20 at rpm ×1.095, from P ∝ Ω³ at fixed pitch). The tables give that range.
3. At fixed pitch, torque ∝ thrust (Q, T ∝ Ω²); the model gives 1.302× torque at 1.3× thrust. **Control margin 1.3× thrust for peaks of a few seconds is an assumption.** The verified-findings budget used 15%. The 1.5× row is shown for comparison.

### Per-rotor requirements (sized, FM 0.80)

| Point | Practical pick, top = bottom | Best case, top | Best case, bottom |
|---|---|---|---|
| Loaded hover, 70 lbf per pod | 9.5–10.4 N·m @ 4,410–4,830 rpm; 4.8 kW shaft | 9.4–10.3 N·m @ 4,920–5,390 rpm; 5.3 kW | 9.4–10.3 N·m @ 3,850–4,220 rpm; 4.2 kW |
| Control, 1.3× (91 lbf), seconds | 12.3–13.5 N·m @ 5,020–5,500 rpm; 7.1 kW | 12.2–13.4 N·m @ 5,590–6,130 rpm | 12.2–13.4 N·m @ 4,390–4,800 rpm |
| 1.5× (105 lbf), for comparison | 14.2–15.6 N·m @ 5,380–5,890 rpm | 14.1–15.5 N·m @ 6,000–6,570 rpm | 14.1–15.5 N·m @ 4,710–5,160 rpm |
| Unloaded hover, 13.75 lbf | 1.9–2.0 N·m @ 1,970–2,160 rpm; 0.42 kW | 1.9–2.0 N·m @ 2,200–2,410 rpm | 1.9–2.0 N·m @ 1,710–1,880 rpm |
| Model only (no FM correction), hover | 7.89 N·m @ 4,410 rpm | 7.85 N·m @ 4,919 rpm | 7.85 N·m @ 3,851 rpm |

Electrical per motor, practical pick, motor plus ESC efficiency 0.86 (U13 II data, section 3):

| | Electrical power | 24S DC current (88.8 V nominal / 79.2 V end) | 14S DC current (51.8 V / 46.2 V) |
|---|---|---|---|
| Hover | 5.57 kW | 63 / 70 A | 107 / 120 A |
| 1.3× peak | 8.24 kW | 93 / 104 A | 159 / 178 A |

24S roughly halves ESC and wiring current. That matters because the verified-findings doc already flagged the ESC running above its continuous rating at 14S (121 A).

### Duty cycle (depends on the course)

| Course | Loaded hover-level time | Thermal requirement |
|---|---|---|
| Straight (verified-findings assumption) | 3 s pop + 18 s running climb + 15.5 s landing ≈ 40 s per loaded sortie; cruise about 1 kW per rotor | 180 s rating is plenty; motors spend most of the mission at 10–25% torque |
| Circuit, turns of at most about 15° of bank (DARPA's DLC-2 direction, Dec 13; racetrack model, radius 150–500 m) | About 32 s above 0.7 × hover power per loaded leg; cruise and turns at 1.02 × weight of thrust or less | Close to the straight-course case |
| Lane, 100 × 1,100 ft (2026 lane reused) | **About 13.7 min loaded** (about 48 one-way legs and 48 turns for 8 nm), plus about 3.4 min unloaded (about 12 legs for 2 nm). Mostly duct-borne, with turns at about 25 mph on duct thrust. *Superseded Nov 27:* "about 24 loaded laps, about 7.4 min", which treated each out-and-back lap as one leg | Near-hover torque for over 10 minutes: needs a continuous rating of roughly 8–10 N·m |

Lane-course times are rough kinematics (25 mph turns of about 15 m radius, 72 mph peak, about 0.33 g acceleration), not a mission simulation.

*Added Dec 2 (design log section 12):* a speed-profile check with the same kinematics gives about 32 kW average electrical on the loaded legs against 43.2 kW in hover, so mean torque is about 0.8× hover torque. The 25 mph, 15 m turn itself needs about 1.21× hover thrust for about 4 s, which is above the C8030-160KV's 1.06–1.16× headroom at FM 0.80; at that headroom a 15 m turn is limited to about 16–21 mph.

## 2. One motor or two: top versus bottom

The model normally trims the pair to equal torque. To test unequal torque, I fixed the RPM ratio k = Ω_bottom / Ω_top and solved for 70 lbf (model FM, practical-pick blades):

| k | Q_bottom / Q_top | Shaft power | Q top / bottom (N·m) | Sum of torques | Thrust share top / bottom / duct | Bottom stall |
|---|---|---|---|---|---|---|
| 0.986 (balanced) | 1.00 | 7.237 kW | 7.89 / 7.89 | 15.78 | 25.7 / 26.3 / 48.0% | 3% |
| 0.95 | 0.87 | 7.237 | 8.43 / 7.33 | 15.77 | 27.9 / 24.0 / 48.0% | 3% |
| 0.93 | 0.80 | 7.238 | 8.73 / 7.01 | 15.74 | 29.2 / 22.7 / 48.0% | 3% |
| 0.90 | 0.71 | 7.243 | 9.19 / 6.50 | 15.70 | 31.2 / 20.7 / 48.1% | 0% |
| 0.85 | 0.56 | 7.260 | 9.97 / 5.60 | 15.57 | 34.6 / 17.3 / 48.1% | 0% |
| 0.80 | 0.43 | 7.289 | 10.76 / 4.61 | 15.37 | 38.2 / 13.7 / 48.1% | 0% |
| 0.70 | 0.19 | 7.392 | 12.34 / 2.38 | 14.72 | 45.7 / 6.1 / 48.1% | 0% |

The best-case blades give the same picture: Q_bottom/Q_top = 0.65 at k = 0.70 costs +0.25%.

**What this means:**
- **Thrust and efficiency:** down to a bottom/top torque ratio of about 0.7, the change is under 0.1%, below the model's resolution. Even 0.43 costs only 0.7%. The duct still carries 48% of the thrust, and the residual exit swirl stays small (13 W at k = 0.90 versus 6 W balanced). The model gives no efficiency gain from a weaker bottom rotor, and no loss either.
- **Mass:** motor mass scales roughly with torque. The sum of torques drops only 0.5% at k = 0.90 and 2.6% at k = 0.80, so total motor mass is roughly unchanged. Any saving comes from the sizes that are actually available.
- **Side benefits of a lighter-loaded bottom rotor:**
  - The 3% bottom-rotor hub stall disappears.
  - Bottom-blade thrust falls from 10.2 to 8.1 N per blade. The bottom blade has the highest flap bending stress.
- **Costs:**
  - The top rotor runs 4% faster, which adds 9% centrifugal stress at k = 0.90.
  - Each pod has a net reaction torque. At k = 0.90 (sized) that is about 3–3.5 N·m. It must cancel across the aircraft, so pods have to be built in mirrored pairs (diagonal pods matched, as on a quadcopter). That gives two pod variants. The same pairing cancels the roll moment in cruise.
  - Yaw control headroom moves to the motor with the least spare torque.
- **Verdict:** keep equal torque, with both rotors on the same motor, until bench data exists. With FM 0.80, the top motor at k = 0.90 needs 11.0–12.0 N·m in hover, beyond any motor that fits the hub.
  - Switch to a U13 II top with a U12 II bottom at k ≈ 0.90 if the bench hover torque at 70 lbf is **≤ 8.6 N·m per rotor (balanced)**. Derivation: top 9.19 / 7.89 = 1.165 × balanced, against the U13 II's 10 N·m 180 s point.
  - That saves 0.21 kg per pod, 0.85 kg in total.
- *Dec 7:* the CFD check above (section "Top versus bottom") suggests the model under-loads the top rotor at a given k. The torque-versus-k table here is model-only; re-derive it from bench data before choosing unequal motors.

## 3. Candidate motors

| Motor | Size (Φ × height) | Mass incl. cable | Highest published torque point | Mass-specific torque | Fits 103 mm hub? | Verdict |
|---|---|---|---|---|---|---|
| **T-Motor U13 II KV130** | 100 × 60 mm | 990 g | 10.0 N·m @ 4,609 rpm, 48 V, 5,659 W (100% throttle); peak current 118 A for 180 s; 10–14S | 10.1 N·m/kg | Yes | **Recommended frame.** Stock winding too slow late in a 14S pack (below) |
| **T-Motor U13 II KV65** | 100 × 60 mm | 975 g | 11.4 N·m @ 4,397 rpm, about 99 V (24S), 6,727 W; surface 115 °C after 10 min at 100% | 11.7 N·m/kg | Yes | Same frame; too slow for this rotor (KV too low) |
| T-Motor U12 II KV120 | 106.8 × 47.6 mm | 778 g | 7.9 N·m @ 4,742 rpm, 48 V, 4,526 W | 10.2 N·m/kg | 3.4 mm over (hub 0.207 R) | Bottom motor only, if bench torque is low |
| T-Motor P80 III KV120 | 91.6 × 43 mm | 649 g | 6.28 N·m @ 4,209 rpm, 46.7 V, 3,498 W; 70 A for 180 s | 9.7 N·m/kg | Yes | Too weak, even as a bottom motor |
| T-Motor MN1118 (2026) | 120.5 × 50.9 mm | — | 38 kg max thrust, 16–18 kg rated per arm, 12–14S | — | No | Larger hub needed; no torque data checked |
| T-Motor U15 II KV80 | 147.5 × 55 mm | 1,740 g | 8,580–9,942 W (180 s); about 18 N·m | about 10 N·m/kg | No | Too heavy (about 6 kg more than U13 II across 8 motors) and too wide |
| MAD AeroMax AM30 / M40C30 | AM30: 150 × 77 mm | 2.7–3.5 kg | 70–74 kgf max thrust | — | No | Sized for 54–60 in props; far too heavy |
| Hobbywing X11 Plus / X13 (integrated motor, ESC, prop) | motor 111–138 mm stator | 2.5–4.3 kg per system | 37–57 kg max thrust | — | No | Built around a 50 mm arm tube and 43–57 in props; can't go in a duct centre body |

Notes:
- **Hub size isn't what rules out the big motors.** Model (practical pick, 70 lbf): hub 0.25 R (129 mm) costs +0.9% hover power, and 0.29 R (150 mm, U15-class) costs +2.1%. Mass is what rules them out.
- **U13 II measured motor-plus-ESC efficiency** (mechanical power from published torque and rpm, divided by DC input): 85.3% at 10 N·m, 87.9% at 8.1 N·m, 86.6% at 3.1 N·m and 2,612 rpm. This is about 0.86 with no drop at light load. Another U13 II table (G32 prop) gives about 79% at the same torque, so treat these as ±5% until bench data exists.
- These figures come from manufacturer bench data on open props, and T-Motor says they are for reference only.

## 4. Winding (KV) and voltage

U13 II published data runs at full load at about 0.74 × KV × V (KV130: 4,609 / (130 × 48) = 0.739; KV65: 4,654 / (65 × 98.5) = 0.727). The winding has to reach the 1.3× control speed at end-of-pack voltage (3.3 V per cell under load):

| Winding | Full-load rpm, end of pack | Practical-pick need (5,500 rpm peak) |
|---|---|---|
| Stock KV130 at 14S (46.2 V) | 4,440 rpm | Fails late in the pack: below even the upper hover figure of 4,830 |
| Stock KV130 at 14S, full charge (58.8 V) | 5,660 rpm | OK; fine for a bench supply |
| Stock KV65 at 24S (79.2 V) | 3,810 rpm | Fails |
| **Custom KV ≈ 95 at 24S** | 5,570 rpm | **Meets it**; 63–70 A in hover, 93–104 A peak |
| Custom KV ≈ 160 at 14S | 5,470 rpm | Meets it, but 107–178 A |

Best case, if chosen: top about KV105 and bottom about KV82 at 24S. Same frame and same torque.

## 5. Overspeed and blade loads

- With KV95 at 24S, the free speed at full charge is far above the design speed. With blades on, the ESC current limit and an rpm limit set the real ceiling.
- **Set the ESC rpm limit near 6,000 rpm** and the current limit at about 1.5× hover torque.
- Proof-test blades at 1.2–1.5 × 6,000 rpm = 7,200–9,000 rpm, per the design log.
- Tapered top blade (5.8 MPa pull-out at 4,904 rpm, scaling with rpm²): 8.7 MPa at 6,000 rpm, 12.5 MPa at 7,200 and 19.5 MPa at 9,000. Tip speed is 162 m/s at 6,000 rpm and 244 m/s at 9,000.
- The hub retention load scales the same way: about 1.5× the 10 kW values at 6,000 rpm.

## 6. Both mission legs

- **Loaded leg, 225 lb, 8 nm:** this sets the motor. Hover power is at 83–98% of the U13 II's 180 s power point (5.57 kW electrical against 5.66–6.73 kW). Control peaks are about 1.2–1.45× that rating for seconds, which is acceptable thermally but has to be shown on the bench. Transition starts at the pop (45.4 / 42.1 = 1.08× hover power in the verified-findings schedule), inside the 1.3× peak.
- **Unloaded leg, 0 lb, 2 nm:** about 2 N·m and 2,000 rpm per rotor in hover, and similar light loads in cruise. The U13 II holds about 0.86 efficiency at 3 N·m. Below that, idle losses (1.5 A at 18 V, about 27 W per motor) take a larger share. Expect 0.82–0.86 motor-plus-ESC efficiency; this is not measured.
- **Drivetrain efficiency:** the 0.88 drivetrain figure in the verified-findings doc covers motor, ESC and wiring. U13 II data suggests about 0.86 × 0.98 ≈ 0.84, which would add about 4–5% to battery energy and peak power.
- **Distance (resolved Nov 27):** DARPA's 2028 preview gives 10 nm in total, 8 nm loaded and 2 nm unloaded, matching the verified-findings doc. The project description's 10 nm unloaded leg is wrong. Motor sizing is unaffected.
  - *Superseded:* "Distance conflict, flagged: the project description sets the unloaded leg at 10 nm, but the verified-findings rules table reads 2028 as 8 nm loaded plus 2 nm unloaded."
- **Course dependence:** see the duty-cycle table. The lane course turns a 40 s requirement into one of about 14 minutes.

## 7. Packaging

- U13 II at Φ100 mm inside the 103.4 mm hub leaves 1.7 mm radial clearance. Mount the rotor hub ring to the face of the can rather than around it.
- Two 60 mm motors back to back on a bulkhead put the rotor planes about 128 mm apart (0.25 D), against the 0.20 D (104 mm) baseline. The model can't see spacing; bench test 6 (spacing sweep) covers it.
- Cooling: the motors have centrifugal fans and are rated against free-air prop tests. Inside a closed centre body they need an inlet and exit for duct air through the can.

## 8. Next steps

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

## Sources

- Hobbywing C8030 (specs and thrust/torque tables): https://www.hobbywing.com/en/products/c8030
- Hobbywing C8025: https://www.hobbywing.com/en/products/c8025
- T-Motor AT8030: https://store.tmotor.com/goods-1289-AT8030+85CC.html
- T-Motor AT7224: https://store.tmotor.com/goods.php?id=1094
- T-Motor U13 II KV65/KV130 specifications and test data: https://store.tmotor.com/product/u13-v2-kv65-motor-u-power.html
- T-Motor U15 II KV80 specifications: https://store.tmotor.com/goods-731-U15_KV80.html
- T-Motor U12 II KV120 (size, mass, 7.9 N·m point): https://www.robotshop.com/products/t-motor-u12-ii-efficiency-type-uav-motor-kv120 and https://m.made-in-china.com/product/T-Motor-U12II-Kv120-Heavy-Thrust-BLDC-Motor-for-Uav-Drone-849423245.html
- T-Motor P80 III data: https://store.tmotor.com/goods.php?id=784 and https://cdn.robotshop.com/media/T/Tmo/RB-Tmo-279/pdf/ligpower_p80iii_kv100_pin_heavy_lift_agricultural_datasheet.pdf
- T-Motor MN1118: https://store.tmotor.com/product/mn1118-multirotor-uav-motor.html
- MAD AeroMax AM30: https://www.unmannedsystemstechnology.com/feature/product-spotlight-mad-components-am-series-heavy-lift-drone-motors/ ; MAD M40C30: https://rcdrone.top/products/src-mad-503-m40c30-pro-ipe-brushless-drone-motor
- Hobbywing X11 Plus / X13: https://hobbywingdirect.com/products/xrotor-x11-plus and https://hobbywing.com/en/products/xrotorx13
- DARPA Lift Challenge 2028 preview (8 nm loaded, 2 nm unloaded): https://darpa.mil/Lift
- Verification audit: project doc `claude/Trade Study Verification Audit (Nov 27 2026).md`
