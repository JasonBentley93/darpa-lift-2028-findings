# Verification Audit

Nov 27, 2026. Re-check of the 108-case trade study, the motor selection study, the verified findings and the design log. {{audit}}

## Method

- Copied `coax_duct_model.py`, `validation.py` and `motor_req.py` from the project and reran them (108 cases, validation suite, motor runs, extra torque-split points at k = 0.85, 0.93, 0.95).
- Recomputed the first-order sizing figures by hand in a separate script (ISA sea level, ρ = 1.225 kg/m³).
- Read the DLC-1 rules PDF in the project, DARPA's Lift Challenge pages and the Hobbywing C8030 page.

Source: {{audit#method}}

## Reproduced with no change

**108-case study.** Every headline number regenerates: rank 1 at 87.14 lbf / 7.208 kW / duct FM 0.711 / 0.635 kW unloaded / RPM ratio 0.784; practical pick at 86.87 lbf / 7.237 kW / 0.987; rank 108 at 83.50 lbf / 7.70 kW. Torque imbalance −142% to +107%, trimmed ratio 0.64–1.41, torque 9.2–10.0 N·m, 12 medium / 96 low confidence, configuration means, main effects, physics checks, duct share 48%.

**Validation table.** All 18 rows match, including calibration constants (κ_x 1.3306, lip scale 0.4488), the +34% miss on Li's ducted FM, and the lip and tip-gap trends (0.67 → 0.73, 0.63 → 0.74).

**Motor runs.** Hover 7.89 N·m at 4,410 / 4,349 rpm; 1.3× at 10.27 N·m; unloaded 1.56 N·m at 1,968 rpm; torque-split table; hub sweep (+0.9% at 0.25 R, +2.1% at 0.29 R). FM 0.80 scaling: 7.61 kW ideal → 9.51 kW per pod, ×1.314; torque 9.5–10.4 N·m; headroom 1.06–1.16× (1.39× at model FM).

**C8030-160KV data.** 1,115 g, Φ89.1 × 69.5 mm, 11.00 N·m at 7,032 rpm / 48 V / 201.1 A, 1,430 W continuous, mounting patterns, efficiency 0.84–0.86, 3.13 V per cell for 5,500 rpm.

**First-order sizing.** Hover 42.1 / 49.9 / 35.9 kW electrical at 20.5 / 17.3 / 24 in (275 lb); disk loading 30.0 lb/ft², v_h 79 ft/s; translational-lift reductions −1.9 / −7.4 / −15.6%; wing CL, stall speeds, L/D and cruise power tables; ideal ratios 1.587, 1.26, 1.30; motor torque 9.9 N·m at every diameter; battery 7.7 / 7.9 kg; 20.5 in mass total 69.5–69.7 lb; open-rotor disk loadings.

**Blade loads.** Tip speed 132.7 m/s, 6,950 g, pull-out 13.1 MPa (glass 16, 7075 24), root force 2,030 N top / ~880–900 N bottom.

**Rules.** 55 lb limit, 110 lb minimum (2026), rules 3.2, 3.8, 3.9, 3.9.1, 4.3–4.6, 5.1–5.4. 2026 results (3.84 / 3.64 / 3.45, Katana 29.3 lb + 112.4 lb, DefendTex 9.63).

Source: {{audit#reproduced}}

## Corrections

| # | Where | Stated | Found | Effect |
|---|---|---|---|---|
| 1 | Project description; design log open item 7 | Unloaded leg 10 nm | DARPA: 10 nm total, 8 loaded + 2 unloaded | Verified-findings doc is right. Unloaded energy is about one-fifth of what a 10 nm leg implies. Closes open item 7 |
| 2 | Verified findings, lane-course check; motor study duty cycle | 24 loaded laps = "about 24 180° turns", about 7.4 min, about 3.25 kWh | 2026 lap = 4 nm / 12 = 2,025 ft, i.e. out and back on a ~1,013 ft lane. 8 nm = 24 laps = about 48 legs and 48 turns. 7.4 min would need a 75 mph average, above the doc's own 72 mph peak. Simple kinematics (25 mph turns, 72 mph peak, 0.33 g): about 17 s per leg → about 13.7 min loaded, 3.4 min unloaded | Lane-course energy roughly doubles: about 6 kWh loaded if the doc's 26 kW average holds (rough, not re-simulated). Motor thermal case becomes about 14 min near hover torque, not 7. *Energy figures superseded Dec 2: see the re-check below* |
| 3 | Verified findings, architecture section | An open rotor about 1.4× larger (about 29 in) matches a 20.5 in duct's hover power | With the doc's own FM values (0.80 ducted, open-referenced; 0.72 open) the match is 20.5 × 0.80 / 0.72 = 22.8 in (1.11×). 1.4–1.5× applies only against an ideal duct | Strengthens the open-rotor conclusion; the number is wrong |
| 4 | Design log §3; trade study | Model 28.8 kW shaft vs 42.1 kW | 42.1 kW is electrical at 275 lb. Like for like at 280 lb: 28.9 kW vs 38.0 kW shaft (model 24% lower), or 32.9 vs 43.2 kW electrical | Wording only; "about 25% below" holds |
| 5 | All docs | 275 lb gross (verified findings) vs 280 lb (pod studies) | 225 lb payload is 5 lb above the 220 lb rule minimum | At 280 lb, FM 0.80 hover is 43.2 kW electrical, not 42.1 (+2.7%) |
| 6 | Motor study, currents | 123–147 A per motor in hover at 12S | That is DC bus current. Published torque per amp is 0.055 N·m/A, so 9.5–10.4 N·m needs about 174–190 A in the windings: 86–95% of the highest published point, which has no duration rating | Sharpens the thermal risk already flagged; ESC sizing should use phase current |
| 7 | Verified findings | "Not verified: DARPA holds the FAA waiver above 55 lb" | Rule 3.5 of the DLC-1 PDF says DARPA holds the Part 107 waiver | Verified for 2026 |
| 8 | Verified findings, rules table | 2028 "55 lb or less" | Rule 3.1 (2026) says "less than 55 pounds"; DARPA's 2028 preview says "55 lbs. or less" | Treat 55.0 lb as not safe until 2028 rules publish |
| 9 | Trade study, toroidal | Pessimistic band "up to 13%" for toroidal/toroidal | 13% is the best D case. Worst D case is −15.4% against the best A case | Conclusion unchanged |
| 10 | Trade study | Practical pick is rank 12 | Rank 12 on combined score, rank 13 on thrust alone | None |
| 11 | Design log §5 vs §6 | Flap bending 42 / 73 MPa and 39 / 64 MPa for the same blade | Hand estimate gives about 36 / 63 MPa | Two values in the log; both inside the stated ±30% |

Also: DARPA describes 2028 as "a new course design", so reuse of the 2026 lane is less certain than the verified-findings doc assumes. Rule 4.5 also requires the payload attachment to stay on (or be reattached) for the last nautical mile.

Source: {{audit#corrections}}

## Checked in the verified findings

**Checked and correct:** the 55 lb limit, 110 lb (2026) and 220 lb (2028) minimum payloads, the score formula, 210/55 = 3.8, the 4:1 implication, Rule 3.2 (no rolling starts), Rule 3.9.1 (0.5 nm loaded and 0.2 nm unloaded for climb and descent), Rules 4.4 and 4.5, two 90-minute windows, wing S·CL of 0.96 m² at 100 mph and 2.7 m² at 60 mph, NASA disk loading of 30.0 lb/ft², the scaled diameters 20.5 / 17.3 / 24.0 in, the T3 mass-table sums, 390 Wh/kg, ESC unit mass, and the printed-duct arithmetic in T12. *Nov 27:* DARPA's waiver (Rule 3.5) is now verified, and the 2028 8 nm loaded / 2 nm unloaded split is confirmed on DARPA's Lift page. **Not reproduced Nov 27:** "the 23 kW ideal hover in T1"; ideal power at 275 lb is 25.3 kW at 24 in or 29.6 kW at 20.5 in, so the T1 conditions are unclear. {{vf#corrections-log}}

The 26-item corrections log is on [Decision History](#/history/corrections-to-the-sizing-conversations).

## Not re-checked

- Transition power schedule and the climb / landing / unloaded energy columns of the diameter sweep (need the original mission model, which is not in the project).
- Duct structural mass, ESC and wiring mass.
- Blade shape study table (design log §6): its code is in the source backup zip, not rerun here. *Rerun Dec 2: matches (below).*
- T-Motor published data (U13 II, U15 II, AT series, V200A) and the Cameron, Li, Eng and NASA source figures.
- "23 kW ideal hover in T1": ideal power at 275 lb comes to 25.3 kW (24 in) or 29.6 kW (20.5 in), so the T1 conditions are unknown.

Source: {{audit#not-re-checked}}

## Re-check, Dec 2, 2026

A second pass over everything on this site. {{log#12}} {{audit#re-check}}

**Reproduced again:** the 108-case and validation CSVs (byte-identical), the motor runs, the first-order sizing, the C8030-160KV data, and the DARPA rule and result figures.

**Now also checked:**
- Blade shape study, rerun from the source backup: every practical-pick row matches.
- Hobbywing C8025-160KV: 966 g, Φ89.1 × 64.5 mm, 8.75 N·m at 6,875 rpm, 48 V, 155.2 A. Matches.
- Unloaded straight-course energy (0.13 kWh): consistent with an independent estimate.

**Corrected:**

| # | Stated | Found | Effect |
|---|---|---|---|
| 12 | Lane course unloaded: about 1.5 kWh (3.4 min at the 26 kW average) | The unloaded aircraft is 55 lb and needs about 2.5 kW on average: about 0.2 kWh with takeoff and landing | Unloaded leg is about 3% of lane-course energy |
| 13 | Lane course loaded: about 6 kWh "if the doc's 26 kW average holds" | It does not hold on 1,013 ft legs. A quasi-steady speed-profile check gives about 32 kW: about 8 kWh (7–10 kWh) {{lane}} | Total about 8 kWh, about 10 kWh with reserve, about 46 kg of battery (was 7.5 kWh, 9 kWh, 43 kg) |

**New, not corrections:** lane turns need about 1.21× hover thrust against 1.06–1.16× motor headroom; a 2.5 lb tracker rides on the unloaded leg in DARPA's 2026 guide; the tapered blade's root pull-out force is about 520 lbf per top blade, not 450 lbf. Details: [Mission](#/mission/reused-2026-lane), [Open Items](#/open-items/work-to-do).

**Still not re-checked:** T-Motor published data, the Cameron / Li / Eng / NASA source figures, the transition schedule, the climb and landing columns of the diameter sweep, and duct, ESC and wiring masses.
