# DARPA Lift 2028 Tilt-Duct Study: Verified Findings

> Public copy of the project document `DARPA Lift 2028 Tilt-Duct Study Verified Findings.md`, as of Dec 20, 2026. Private links, local file paths and personal handles are removed.

Nov 15, 2026 · *Corrections added Nov 27, 2026 from "Trade Study Verification Audit (Nov 27 2026)" (corrections 19–24 below; changed values marked, originals kept as superseded). Corrections 25–26 added Dec 2, 2026 from the website verification (design log section 12). Dec 7, 2026: CFD note on the lip radius (duct and nozzle geometry table); aircraft weight with the proposed motors noted in the summary, mass budget, closure scenarios and recommendations. Dec 13, 2026: DARPA's first DLC-2 release (circuit-style course, "under 55 lbs.") noted in the summary, corrections 27–28, the rules table, the course-geometry check and recommendation 1; detail in design log section 14. Later Dec 13: circuit-course design CD-1 with a semi-solid battery (design log section 15): correction 29, summary note, battery data, closure scenarios and recommendation 5. Latest Dec 13: battery baseline changed to the lightest pack for CD-1, Amprius SA88 cells, 12S8P, 11.6 kg; aircraft 85.5 lb (correction 30, battery data, closure scenarios, recommendation 5). Dec 20, 2026: DARPA's Dec 17 DLC-2 announcement (correction 31: jettisoning prohibited; rules table: weight wording, payload-to-weight, payload plates, jettison, prizes, rules timing) and DLC-1 competitor lessons (recommendations 5 and 6); detail in design log section 14.*

This doc combines the chat conversation (Turns 1–9) and the agentic conversation (Turns 1–14). I checked the rule claims against DARPA's pages and the NASA slides, checked component claims against manufacturer pages, and reran every sizing figure in one consistent first-order model. Everything below is a first-order estimate, not test data.

## Summary

**The concept doesn't close as configured.** With corrected numbers, the four-pod ducted coaxial tilt-duct comes out at about 69–70 lb at its best diameters (17–20.5 in), against a 55 lb limit. That's about 14 lb over. Even on the conversations' own numbers it's about 9 lb over.
- *Dec 7 (design log section 10):* these totals use the budgeted 6.6 kg of motors. With the proposed stock motors (8 × Hobbywing C8030-160KV = 8.92 kg, +2.3 kg = +5.1 lb) the 20.5 in design comes to about 74.6 lb, about 19.6 lb over. This is the current estimate; the budget table below is kept as the like-for-like comparison across diameters. The agentic conversation's 47 lb for pods plus battery left 8 lb for the rest of the aircraft, but the chat conversation had already estimated that the wing, frame, tilt system, payload mount and avionics need about 16.8 lb.

**The course geometry may matter more than anything else.** The 2026 course wasn't a single climb and descent, as Turn 1 said. It was 12 loaded laps plus 3 unloaded laps in a lane 100 ft wide and 1,100 ft long. Each lap was about 2,025 ft, i.e. out and back. If 2028 reuses that lane for 8 nm, the aircraft makes about 48 loaded 180° turns inside 100 ft (24 laps) and never reaches wing-borne cruise. Loaded energy then rises from about 0.9 kWh to roughly 8 kWh (rough speed-profile check, correction 26), which would need several times the battery in the mass budget. The 2028 rules aren't out yet, and DARPA describes the 2028 course as "a new course design", so confirm this first.
- *Dec 13 (design log section 14):* DARPA has now described the DLC-2 course as circuit-style: a closed loop that starts and finishes at the same place, with turns needing no more than about 15° of bank, left and right. The layout, radius and lap length are not published (they depend on a venue not yet chosen; more is promised later in 2027). The lane case above is therefore a worst case, not the expected course. On a circuit flown wing-borne at 65–80 mph the loaded leg takes about 0.9–1.0 kWh, close to the straight-course figure, and the mass budget's battery again holds. The 14–20 lb weight overrun is unchanged.
- *Dec 13, later (design log section 15):* a racetrack model over turn radii of 150–500 m refines this. With the 2.0 m² wing the mission needs 1.80 kWh with reserve at 365–500 m, 2.19 kWh at 250 m and 4.22 kWh at 150 m, because a 15° bank caps tight turns below wing-borne speed. With the user's choice of a solid-state battery, the circuit design CD-1 (same pods, wing 2.75 m², semi-solid 15C pack of 13.6 kg) comes to about 89.9 lb, about 34.9 lb over: semi-solid packs give about 3.5 kW/kg against the 6 kW/kg assumed here, and hover power still sizes the pack.
- *Superseded Nov 27:* "about 24 loaded 180° turns … Loaded energy then rises from about 0.9 kWh to about 3.3 kWh."
- *Superseded Dec 2:* "roughly 6 kWh (rough estimate, correction 20)".

**The 2026 result points the same way.** The winner was a conventional electric helicopter, Avidrone's Katana: 29.3 lb aircraft, 112.4 lb payload, 3.84:1. Single-rotor aircraft took two of the three podium places. Low disk loading beat compact disk area.

**Several aerodynamic claims were wrong:**

- **Translational lift:** Hover induced velocity at 30 lb/ft² is about 79 ft/s, not 28–32 ft/s. Forward speed at 15 mph cuts power by only about 2–6%, not 50%. The power drop during transition comes from the wing.
- **Wing area:** The 1.2 m² wing stalls at about 77 mph, so it can't cruise at 80 mph. About 2.0–2.5 m² is needed.
- **Coaxial rotors:** They add thrust per unit of disk area, not efficiency. At equal power they give about 0–7% more thrust than a single rotor, not 10–15%.
- **Payload drag:** An unfaired stack of 220 lb of plates cuts cruise L/D from about 9.5 to about 7.3.

**Hover power was corrected correctly.** The agentic conversation's 42 kW at 20.5 in replaces the earlier 57.6 kW, and the scaled diameters (20.5, 17.3 and 24 in) check out. (These are electrical at 275 lb gross. The pod studies size at 280 lb, where the same method gives 43.2 kW.)

**What closes on paper:** Four open (unducted) tilt rotors of 32–40 in, with a 2 m² wing and a faired payload, come to about 54 lb, roughly at the limit. Ducts cost about 5–6 kg of structure, and at this size the hover efficiency they add doesn't pay for that.

## Corrections log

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
| 27 | This doc, rules table and course-geometry check (Dec 13) | 2028 course not released; lane reuse treated as the main risk | DARPA's DLC-2 course update (Nov 2026 video): circuit-style closed-loop course, start and finish at the same place, curvature for no more than about 15° of bank in both directions; DLC-2 page: "a continuous 10 nm circuit". No radius or lap length yet. At 15° of bank the turn radius is V² / (g tan 15°): 321 m at 65 mph, 487 m at 80 mph; load factor 1.035. Loaded 8 nm at 280 lb: 0.88–0.97 kWh straight, 0.92–0.99 kWh if flown entirely at 15° of bank (`circuit_energy.py`) | Wing-borne cruise is back as the expected case; lane-course energy (about 8 kWh) becomes the worst case. The 2.0 m² wing needs turns of about 365 m radius or more to stay wing-borne at 280 lb |
| 30 | This doc, mass budget and component data (Dec 13, latest) | Battery 6 kW/kg at 210 Wh/kg (a generic assumption, not a product); CD-1 semi-solid pack 13.6 kg | No shipping product found at 6 kW/kg for 20–30 s. Lightest pack that flies CD-1 (2.75 m² wing, turn radius 150–500 m, 20% reserve, 47.5 kW) on published ratings: Amprius SiCore SA88 silicon-anode cells, 12S8P, 11.6 kg, 3.38 kWh, 50.7 kW for 30 s (`battery_select.py`). The generic assumption would need 14.0 kg on a 150 m circuit (energy-sized) | Aircraft 85.5 lb with the CD-1 wing. A Rincell RC50T pack of 7.9 kg would do if its 150 A pulse lasts 20–30 s and the turns are 250 m or more. Details in design log section 15 |
| 29 | This doc, course-geometry check and mass budget (Dec 13, later) | Circuit mission about 1.4–1.5 kWh, battery about 8 kg (correction 27, wing-borne turns assumed) | Racetrack model (`circuit_design.py`; 300 m straights, turn radius 150–500 m, 15° bank, speed changes into and out of turns): 2.0 m² wing 1.80–4.22 kWh with reserve. Circuit design CD-1: wing 2.75 m², semi-solid 15C pack (234 Wh/kg, 3.51 kW/kg) of 13.6 kg, 1.66–2.95 kWh with reserve, aircraft 89.9 lb | The pack stays power-sized; a solid-state pack adds about 5.7 kg against the 7.9 kg Li-ion pack. Details in design log section 15 |
| 28 | This doc, rules table (Dec 13) | 2028 aircraft weight "55 lbs. or less" in DARPA's preview | DARPA's DLC-2 page (Nov 23, 2026): "under 55 lbs."; payload "a 220-pound payload" | Plan on less than 55 lb. Supersedes the preview wording in correction 22 |
| 31 | This doc, rules table (Dec 20) | Jettison: DLC-1 rule 3.8 (spent energy storage may be dropped) assumed for 2028, "option for spent packs" | DARPA's DLC-2 announcement (Dec 17, 2026): "Component and depleted-power jettisoning is prohibited". Same release: "under 55 lbs, excluding only the authorized payload"; payload-to-weight must "exceed a 4:1" ratio, "potentially as high as 6:1"; payload "exclusively" Barbell Standard cast-iron Olympic plates provided by DARPA; $13 million in prizes; draft rules from January 2027 | No design change: the battery was never planned as droppable (one pack for both legs). 6:1 at a 225 lb payload is a 37.5 lb aircraft |

**Checked and correct:** the 55 lb limit, 110 lb (2026) and 220 lb (2028) minimum payloads, the score formula, 210/55 = 3.8, the 4:1 implication, Rule 3.2 (no rolling starts), Rule 3.9.1 (0.5 nm loaded and 0.2 nm unloaded for climb and descent), Rules 4.4 and 4.5, two 90-minute windows, wing S·CL of 0.96 m² at 100 mph and 2.7 m² at 60 mph, NASA disk loading of 30.0 lb/ft², the scaled diameters 20.5 / 17.3 / 24.0 in, the T3 mass-table sums, 390 Wh/kg, ESC unit mass, and the printed-duct arithmetic in T12. *Nov 27:* DARPA's waiver (Rule 3.5) is now verified, and the 2028 8 nm loaded / 2 nm unloaded split is confirmed on DARPA's Lift page. **Not reproduced Nov 27:** "the 23 kW ideal hover in T1"; ideal power at 275 lb is 25.3 kW at 24 in or 29.6 kW at 20.5 in, so the T1 conditions are unclear.
- *Superseded:* "Not verified: the T1 claim that DARPA holds the FAA waiver above 55 lb."

## Rules baseline (2026 rules, used as the 2028 reference)

| Item | 2026 (DLC-1) | 2028 (DLC-2, announced) | Design effect |
| --- | --- | --- | --- |
| Aircraft weight | < 55 lb at weigh-in, including power sources, excluding payload (3.1) | "under 55 lbs." on DARPA's DLC-2 page (Dec 13); "under 55 lbs, excluding only the authorized payload" (Dec 17 announcement). *Superseded:* "55 lbs. or less" in DARPA's preview (2026 rule was "less than") | Hard cap on everything except plates; plan on less than 55 lb |
| Minimum payload | 110 lb (4.2) | 220 lb | Minimum gross 275 lb; at least 4:1 at 55 lb |
| Score | Max payload ÷ aircraft weight; ties to fastest time (5.1, 5.2) | Assumed same. Dec 17: competitors must "exceed a 4:1 payload-to-weight ratio", "potentially as high as 6:1 based on DLC-1 demonstrations"; no formula yet | Mass drives the score, not speed. 6:1 at 225 lb is a 37.5 lb aircraft |
| Prizes | Not used here | $13 million in all, double DLC-1's pool; no breakdown (Dec 17) | None |
| Course | 4 nm loaded (12 laps), deposit payload, 1 nm unloaded (3 laps); 30-minute run window | 10 nm: 8 nm loaded, payload deposition, 2 nm unloaded; "a continuous 10 nm circuit"; circuit-style closed loop, start and finish at the same place, no more than about 15° of bank, left and right (Dec 13; stated direction, not final) | Wing-borne cruise with gentle turns is the expected case. *Superseded as the expected case:* lane reuse, about 48 legs and turns |
| Lane | 100 ft × 1,100 ft; green zone 60 × 1,060 ft; red zone 35 ft outside the lane ends the attempt. Lap ≈ 2,025 ft (out and back) | Layout, radius, lap length and boundaries not released; they depend on the venue (more later in 2027) | Turn radius decides the cruise speed and wing size: 15° of bank needs 321 m at 65 mph and 487 m at 80 mph |
| Altitude | 150 ft ± 50 ft (3.9) | Assumed same | — |
| Takeoff/landing | Vertical, no rolling or sliding starts (3.2) | Assumed same | Vertical pop, then tilt once clear |
| Climb/descent | Within 0.5 nm of start/finish loaded, 0.2 nm unloaded (3.9.1) | Assumed same | Running climb allowed |
| Payload | Plates co-located at one point, not used as structure, largest combinations, unmodified; attachment counts as aircraft weight and must stay on (or be reattached) for the last nautical mile (4.3–4.6) | "exclusively ... Barbell Standard brand cast iron Olympic barbell gym plates", provided by DARPA (Dec 17); the rest assumed same | A fairing counts against the 55 lb; design the mount around Olympic plates (2 in centre hole) |
| Flight windows | Two 90-minute windows, unlimited attempts (5.3, 5.4) | Assumed same | — |
| Jettison | Spent energy storage may be dropped with slow descent and marking (3.8) | "Component and depleted-power jettisoning is prohibited" (Dec 17). *Superseded:* assumed same as 2026 | No dropping of spent packs; the current design carries one pack for both legs anyway (correction 31) |
| Rules timing | — | Draft rules from January 2027 "on a rolling basis"; team applications in 2027; event summer 2028, venue not chosen (Dec 17) | Read each draft against this table |
| FAA | DARPA holds the Part 107 waiver for operations above 55 lb (3.5) | FAA Exemption No. 26706, valid to Jan 31, 2029, for DLC-2 contestants above 55 lb: no night flying, below 250 ft AGL, NOTAM, safety barricades, visual observer; each team files a new Letter of Intent in the FAA docket before flying above 55 lb (Dec 13) | File the LOI before the first loaded test flight |

## 2026 benchmark results

| Place | Team | Ratio | Aircraft |
| --- | --- | --- | --- |
| 1 | AVIDrone (Avidrone Aerospace) | 3.84:1 (112.4 lb on a 29.3 lb aircraft) | Conventional electric helicopter (Katana) |
| 2 | MTech Operations | 3.64:1 | Not stated |
| 3 | Xtreme Aerial Concepts | 3.45:1 | Not stated |
| Most promising technology | DefendTex | 9.63:1, no completed scored run | String-supported motors |

No team reached 4:1. For 2028 you need at least 4:1 over twice the distance.

## Rotor architecture thrust ratios (corrected)

Thrust per assembly relative to a single open rotor of the same diameter, static (hover).

| Architecture | Equal power: original | Equal power: corrected | Double power: original | Double power: corrected | Notes |
| --- | --- | --- | --- | --- | --- |
| 1. Single open rotor | 1.00 | 1.00 | 1.00 | 1.00 | FM about 0.65–0.72 |
| 2. Coaxial open | 1.10–1.15 | 1.00–1.07 | 1.55–1.65 | 1.45–1.58 | Swirl recovery offset by interference; ideal limit 1.587 |
| 3. Single ducted | 1.18–1.26 | 1.10–1.26 | 1.20–1.28 | Same as equal power (one motor) | Ideal (2σ)^(1/3): 1.26 at σ = 1, 1.30 at σ = 1.1 |
| 4. Ducted coaxial | 1.28–1.36 | 1.10–1.30 | 1.95–2.15 | 1.70–1.95 | Ideal limit about 2.0 at σ = 1 |

The catch: these ratios are at equal **diameter**. At equal **mass**, an open rotor only about 1.1× larger (about 23 in versus a 20.5 in duct, using this doc's FM 0.80 ducted and 0.72 open) matches the duct's hover power without the duct structure. Against an ideal duct the factor would be about 1.4–1.5×. That's why the open-rotor variant closes and the ducted one doesn't.
- *Superseded Nov 27:* "an open rotor about 1.4× larger (about 29 in versus a 20.5 in duct) matches the duct's hover power."

## Duct and nozzle geometry (verified)

| Feature | Conclusion | Status |
| --- | --- | --- |
| Convergent (compressing) exit in hover | Cuts thrust at fixed power. Ideal thrust ∝ (2σ·A·P²)^(1/3) falls as σ drops below 1 | Correct |
| Diffusing exit | σ ≈ 1.08–1.18 (5–7° half-angle) gives about 1.29–1.33× ideal | Correct; real gains lower |
| Lip thrust share | About 30–50% of total in hover (ideal duct: 50%) | Correct range |
| Lip radius | r/D ≈ 0.06–0.08 is a sensible hover/cruise compromise | Correct, but the duct section must be about 0.09 D thick to hold it (see correction 15). *Dec 7:* CFD of the 6 in sub-scale nacelle (design log section 13) finds a 0.03 D lip separates and costs about 16% hover power at equal thrust against 0.07 D (the BEMT model said 5.6%). Don't trade lip radius for duct mass below about 0.07 D without test data |
| Tip gap | Under about 1% of radius (about 2 mm at 18–20 in) | Correct; printed shells need a stiff band at the rotor plane |
| Variable trailing edge | Possible, but adds mass and complexity | Low priority given the mass deficit |

## NASA reference and scaling

| Item | NASA Tiltduct DD (slide 17) | Direct scale | Compact coaxial | Low-power scale |
| --- | --- | --- | --- | --- |
| Gross weight | 7,089 lb | 275 lb | 275 lb | 275 lb |
| Assemblies | 6 | 4 | 4 | 4 |
| Rotor | Single ducted | Ducted coaxial | Ducted coaxial | Ducted coaxial |
| Diameter | 7.08 ft (85 in) | 20.5 in | 17.3 in | 24.0 in |
| Disk loading | 30.0 lb/ft² | 30.0 | 42.0 | 21.9 |
| Hover induced velocity | 79 ft/s | 79 ft/s | 94 ft/s | 68 ft/s |
| Peak hover power (electrical) | \~968 hp (\~722 kW, derived) | **42.1 kW** | **49.9 kW** | **35.9 kW** |
| Hover FM | 0.76 (slide) | 0.80 assumed | 0.80 assumed | 0.80 assumed |
| Cruise | 151 kt, \~362 hp derived | 80 mph | 80 mph | 80 mph |

At 280 lb gross (the pod studies' basis) the three hover powers are 43.2 / 51.2 / 36.9 kW.

Dropping from six assemblies to four is reasonable at this size, but one pod lost during the hover pop can't be survived.

## Transition power schedule (rebuilt)

20.5 in ducts, 275 lb, accelerating to 80 mph in 18 s while climbing to 150 ft, wing at CL ≤ 1.1. Hover baseline 42.1 kW. Above about 65 mph the power shown includes about 250 N of acceleration thrust. Steady cruise is in the next section. *Not re-checked Nov 27.*

| Speed | Original T8 power | Corrected, 1.2 m² wing: wing share / tilt / power | Corrected, 2.0 m² wing: wing share / tilt / power |
| --- | --- | --- | --- |
| 0 mph (pop) | 57.6 kW | 0% / 11° / 45.4 kW | 0% / 11° / 45.4 kW |
| 15 mph | 28.5 kW (−50%) | 3% / 12° / 43.9 kW (+4%) | 5% / 12° / 42.7 kW (+1%) |
| 30 mph | 24.8 kW | 12% / 14° / 38.2 kW (−9%) | 20% / 15° / 33.7 kW (−20%) |
| 45 mph | 20.5 kW | 27% / 17° / 30.3 kW (−28%) | 44% / 22° / 22.4 kW (−47%) |
| 60 mph | 16.2 kW | 48% / 25° / 22.7 kW (−46%) | 79% / 50° / 14.7 kW (−65%) |
| 70 mph | 10.4 kW (at 75 mph) | 65% / 36° / 19.5 kW | 100% / 90° / 15.1 kW |
| 80 mph | 8.8 kW, fully wing-borne | 83% at max usable CL; not fully wing-borne | 100% / 90° / 8.1 kW steady |
| Transition energy | 0.14 kWh | 0.16 kWh | 0.14 kWh |

Numbers above 0 mph are gross power while accelerating (+4% means slightly above hover). The ducts carry nearly all the weight up to about 30 mph.

## Wing and cruise (80 mph, 275 lb, 20.5 in ducts)

| Wing area | Cruise CL | Stall speed (CLmax 1.4) | L/D, bare plates | L/D, faired | Power, bare | Power, faired |
| --- | --- | --- | --- | --- | --- | --- |
| 1.2 m² (conversation) | 1.30 | 77 mph | 6.4 | 8.1 | 11.9 kW | 9.4 kW |
| 2.0 m² | 0.78 | 60 mph | 7.3 | 9.5 | 10.5 kW | 8.1 kW |
| 2.5 m² | 0.62 | 53 mph | 7.5 | 9.8 | 10.2 kW | 7.8 kW |

Cruise speed with a 2.0 m² wing and a faired payload:

| Speed | CL | L/D | Power | 8 nm energy |
| --- | --- | --- | --- | --- |
| 65 mph | 1.18 (too close to stall) | 10.1 | 6.2 kW | 0.87 kWh |
| 70 mph | 1.02 | 10.0 | 6.7 kW | 0.88 kWh |
| 75 mph | 0.89 | 9.8 | 7.3 kW | 0.90 kWh |
| 80 mph | 0.78 | 9.5 | 8.1 kW | 0.93 kWh |
| 90 mph | 0.62 | 8.5 | 10.1 kW | 1.03 kWh |

About 75–80 mph is right for a 2 m² wing. Energy is flat from 65 to 80 mph, and faster speeds also help the time tie-break. (All rows reproduced Nov 27 within rounding.)

## Diameter sweep: power and energy (straight-course assumption)

Four ducted coaxial pods, 2.0 m² wing, faired payload, 7.6 nm loaded cruise at 80 mph, 2 nm unloaded at 65 mph, 20% reserve.

| Dia. | Disk loading (lb/ft²) | v\_h (ft/s) | Peak hover | Per pod | Rotor rpm (tip ≥140 m/s) | Cruise L/D | Cruise power | Climb | Loaded cruise | Loaded landing | Unloaded | Total | With reserve |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10 in | 126.1 | 163 | 86.2 kW | 21.6 kW | 13,200 (175 m/s) | 11.4\* | 6.7 kW | 0.34 | 0.74 | 0.37 | 0.16 | 1.60 | 1.92 kWh |
| 12 in | 87.5 | 136 | 71.9 kW | 18.0 kW | 9,150 (146 m/s) | 11.1\* | 6.9 kW | 0.29 | 0.76 | 0.31 | 0.14 | 1.49 | 1.79 kWh |
| 14 in | 64.3 | 116 | 61.6 kW | 15.4 kW | 7,500 | 10.7\* | 7.1 kW | 0.25 | 0.78 | 0.27 | 0.14 | 1.43 | 1.72 kWh |
| 16 in | 49.2 | 102 | 53.9 kW | 13.5 kW | 6,600 | 10.3 | 7.4 kW | 0.22 | 0.81 | 0.23 | 0.13 | 1.39 | 1.67 kWh |
| 17.3 in | 42.1 | 94 | 49.9 kW | 12.5 kW | 6,100 | 10.1 | 7.6 kW | 0.21 | 0.83 | 0.21 | 0.13 | 1.38 | 1.65 kWh |
| 18 in | 38.9 | 90 | 47.9 kW | 12.0 kW | 5,850 | 10.0 | 7.7 kW | 0.20 | 0.84 | 0.21 | 0.13 | 1.37 | 1.65 kWh |
| 20 in | 31.5 | 81 | 43.1 kW | 10.8 kW | 5,250 | 9.6 | 8.0 kW | 0.18 | 0.87 | 0.19 | 0.13 | 1.37 | 1.65 kWh |
| 20.5 in | 30.0 | 79 | 42.1 kW | 10.5 kW | 5,150 | 9.5 | 8.1 kW | 0.18 | 0.88 | 0.18 | 0.13 | 1.37 | 1.65 kWh |
| 22 in | 26.0 | 74 | 39.2 kW | 9.8 kW | 4,800 | 9.2 | 8.3 kW | 0.17 | 0.91 | 0.17 | 0.13 | 1.38 | 1.66 kWh |
| 24 in | 21.9 | 68 | 35.9 kW | 9.0 kW | 4,400 | 8.8 | 8.7 kW | 0.16 | 0.95 | 0.15 | 0.14 | 1.40 | 1.68 kWh |

\*Optimistic: the duct drag fit is extrapolated, and small high-rpm fans lose cruise efficiency. Energy columns are in kWh. Energy is almost flat (1.37–1.43 kWh) from 14 to 24 in. **Peak power, not energy, separates the options.** *Nov 27:* climb, landing and unloaded columns not re-checked (the mission model isn't in the project).

## Diameter sweep: mass budget

Motors: torque-scaled at 12 N·m/kg (U15 II data is about 10.3 N·m/kg at its 180 s rating, plus credit for 20 s duty). ESCs: 0.27 kg each, scaled up above 150 A. Battery: 210 Wh/kg and 6 kW/kg, sized by whichever limit is larger. Ducts: printed PA-CF, 0.8 mm skin, 3% ribs, length 0.35 D, thickness 0.09 D, plus 0.56 kg/pod for center body, mounts, pivot, two rotors and a stiffening band. Rest of aircraft: 7.5 kg, covering a 2 m² wing (3.2 kg), fuselage, booms and gear (1.6 kg), tail (0.3 kg), ganged tilt actuators (0.8 kg), payload mount and fairing (1.0 kg), and avionics, Remote ID and kill switch (0.6 kg).

| Dia. | Battery: energy / power limit | Battery used | Motors (8) | ESCs (8) | Wiring | Ducts + rotors | Pods + battery | Aircraft total | Margin to 55 lb |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10 in | 9.1 / 15.8 kg | 15.8 kg | 5.3 kg | 3.6 kg | 1.5 kg | 2.4 kg | 28.6 kg | 79.5 lb | **−24.5 lb** |
| 12 in | 8.5 / 13.2 | 13.2 | 6.3 | 3.0 | 1.3 | 2.9 | 26.7 | 75.5 lb | **−20.5 lb** |
| 14 in | 8.2 / 11.3 | 11.3 | 6.6 | 2.6 | 1.2 | 3.5 | 25.2 | 72.1 lb | **−17.1 lb** |
| 16 in | 8.0 / 9.9 | 9.9 | 6.6 | 2.2 | 1.1 | 4.3 | 24.1 | 69.7 lb | **−14.7 lb** |
| 17.3 in | 7.9 / 9.1 | 9.1 | 6.6 | 2.2 | 1.1 | 4.8 | 23.8 | 69.0 lb | **−14.0 lb** |
| 18 in | 7.9 / 8.8 | 8.8 | 6.6 | 2.2 | 1.1 | 5.1 | 23.8 | 68.9 lb | **−13.9 lb** |
| 20 in | 7.8 / 7.9 | 7.9 | 6.6 | 2.2 | 1.0 | 6.1 | 23.8 | 69.0 lb | **−14.0 lb** |
| 20.5 in | 7.9 / 7.7 | 7.9 | 6.6 | 2.2 | 1.0 | 6.4 | 24.1 | 69.5 lb | **−14.5 lb** |
| 22 in | 7.9 / 7.2 | 7.9 | 6.6 | 2.2 | 1.0 | 7.3 | 25.0 | 71.5 lb | **−16.5 lb** |
| 24 in | 8.0 / 6.6 | 8.0 | 6.6 | 2.2 | 1.0 | 8.6 | 26.4 | 74.5 lb | **−19.5 lb** |

- **With the proposed motors (Dec 7, design log section 10):** 8 × C8030-160KV = 8.92 kg instead of 6.6 kg, so every row is about 2.3 kg (5.1 lb) heavier: 20.5 in comes to about 74.6 lb (−19.6 lb). 69.5 + (8.92 − 6.6) × 2.2046 = 69.5 + 5.1 = 74.6 lb.
- **Best ducted range: 17–20 in**, where it is flat at about 69 lb (about 74 lb with the proposed motors). Below about 17 in, battery power sets pack size and grows fast. Above about 21 in, duct mass grows fast.
- **Hard floor near 14 in** stands, now set by battery power and wiring current rather than motor mass.
- **Comparison:** the agentic T13 had 47.0 lb for pods plus battery at 20.5 in. This model gives 53.1 lb, mostly from thicker ducts, ESC and wiring.
- **This budget assumes the straight course (Nov 27; lane figures revised Dec 2).** On the reused lane, the rough speed-profile check (correction 26) gives about 8 kWh before reserve and about 10 kWh with the 20% reserve. At 210 Wh/kg that is about 46 kg of battery, against 7.9 kg here. Even the original 24-leg estimate (3.25 kWh loaded) implied over 20 kg. The check is quasi-steady (no transition dynamics, no edgewise duct losses), so run a proper mission simulation before drawing a final conclusion. On this estimate, though, no ducted tilt-duct closes on a reused lane, and energy rather than peak power sizes the battery.
  - *Superseded Dec 2:* "at the rough 26 kW average power, the mission needs about 7.5 kWh before reserve and about 9 kWh with the 20% reserve … about 43 kg of battery". The 26 kW average was also applied to the unloaded leg (correction 25).

## Closure scenarios (20.5 in unless noted)

| Scenario | Aircraft total | Margin |
| --- | --- | --- |
| Conversations' own figures (agentic T13 pods + battery 47.0 lb, plus chat T9 rest-of-aircraft 16.8 lb) | 63.8 lb | −8.8 lb |
| Corrected baseline (above) | 69.5 lb | −14.5 lb |
| Corrected baseline with the proposed motors (8 × C8030-160KV, 8.92 kg; Dec 7) | 74.6 lb | −19.6 lb |
| Bare plates, no fairing | 72.0 lb | −17.0 lb |
| Silicon-anode pack, 300 Wh/kg at 3 kW/kg (power-limited) | 86.2 lb | −31.2 lb |
| Silicon-anode pack, 375 Wh/kg at 3.75 kW/kg | 79.4 lb | −24.4 lb |
| Motors at U15 II torque density (10.3 N·m/kg) | 71.9 lb | −16.9 lb |
| Single rotor + stator per duct (4 motors, 4 ESCs) | 67.4 lb | −12.4 lb |
| Single rotor, 10% reserve, 6.5 kg rest of aircraft (aggressive) | 64.9 lb | −9.9 lb |
| Circuit design CD-1, current battery (Dec 13, latest): 2.75 m² wing, Amprius SA88 12S8P pack 11.6 kg, proposed motors; covers circuit radii 150–500 m | 85.5 lb | −30.5 lb |
| Same with a Rincell RC50T 12S8P pack, 7.9 kg, if its 150 A pulse lasts 20–30 s and the turns are 250 m or more | 77.4 lb | −22.4 lb |
| Circuit design CD-1 with a semi-solid pack (Dec 13; superseded the same day) | 89.9 lb | −34.9 lb |
| Same with high-power Li-ion, circuit radius 250 m or more (Dec 13) | 77.8 lb | −22.8 lb |
| **Four open tilt rotors, 28 in (disk loading 16.1)** | 55.3 lb | −0.3 lb |
| **Four open tilt rotors, 32–40 in (disk loading 7.9–12.3)** | 53.9–54.2 lb | **+0.8 to +1.1 lb** |

The open-rotor rows use FM 0.72, propeller efficiency 0.80 in cruise, the same wing and rest-of-aircraft mass, and about 22 N·m motors, which is above the U15 II's 18 N·m. They are rough, but the gap they show is about 15 lb. For the ducted design, high-energy cells don't help because the hover power peak sets pack mass. *All rows assume the straight course.*

## Course-geometry check (if 2028 reuses the 2026 lane)

| Case | Loaded-leg energy | Notes |
| --- | --- | --- |
| Straight course, 8 nm at 80 mph (both conversations' assumption) | 0.93 kWh | Wing-borne nearly the whole way |
| Circuit with turns of no more than about 15° of bank, 8 nm at 65–80 mph, 280 lb (Dec 13; DARPA's stated direction for DLC-2) | 0.9–1.0 kWh | `circuit_energy.py`: 0.88–0.97 kWh straight, 0.92–0.99 kWh if the whole leg is flown at 15° of bank (+2.5–4%). Needs turns of about 365 m radius or more to stay wing-borne with the 2.0 m² wing; radius not published |
| 24 laps (about 48 legs) in a 100 × 1,100 ft lane, tilt-duct with 2 m² wing | **\~8 kWh (7–10 kWh; rough speed-profile check, Dec 2)** | Peaks around 72 mph per straight; 180° turns of about 15 m radius at about 25 mph on duct thrust; about 14 min loaded at about 32 kW average. *Superseded:* \~6 kWh at a 26 kW average (Nov 27); \~3.25 kWh and about 7.4 min, which counted 24 legs |
| Same lane, tilt-duct with no wing | \~12 kWh (Dec 2 check; was \~5.35 kWh on the 24-leg count) | About 50 kW average, above hover power |

Unloaded leg on the lane: about 12 legs, about 3.5 min, about 0.2 kWh including takeoff and landing (about 2.5 kW average; the 55 lb aircraft hovers on 3.8 kW and is wing-borne above about 30 mph).
- *Superseded Dec 2:* "about 3.4 min, roughly 1.5 kWh at the same average power (rough)", which applied the loaded 26 kW average to the unloaded aircraft.

Turn thrust: a 25 mph turn of 15 m radius is 0.85 g of lateral acceleration and needs about 1.21× hover thrust for about 4 s. The 15% control margin in this budget does not cover that; at 1.15× the turn is limited to about 21 mph.

A wing-borne aircraft at 80 mph needs a turn radius of about 75 m even at 60° of bank, so it can't turn inside a 30 m-wide lane. On a lane course, low disk loading matters most, and the wing mostly adds weight. Confirm the 2028 course before committing to wing-borne cruise.

## Component data checked

| Component | Source data | Conversation assumption | Verdict |
| --- | --- | --- | --- |
| T-Motor U15 II KV80 | 1,740 g with cables; 1,932 W max continuous; 143 A for 180 s; 8,580 W test point at 60 V; 36.5 kg thrust; 18 N·m | 5–5.7 kW/kg (T12), then 7.5 kW/kg in the model | Data matches T12; the 7.5 kW/kg model figure is optimistic |
| T-Motor V200A 14S ESC | 243 g bare, 470 g with cables; 100 A continuous; 200 A peak (page says both 3 s and <10 s); 6–14S | 0.24–0.27 kg each, 30 kW/kg | Mass is right. At 20.5 in each ESC carries about 121 A for about 20 s, above its continuous rating, so it needs testing or a larger unit |
| High-power cells (Rincell RC50T, 21700) | 100 A continuous, 150 A pulse, >265 Wh/kg at cell level | Pack at 200 Wh/kg and 6 kW/kg | Plausible but at the upper end; pulse duration not stated |
| High-energy packs (silicon-anode, 2026) | 300–375 Wh/kg at pack level, but only 8–10C (about 3–3.75 kW/kg) | "Use 350+ Wh/kg cells" (T3) | Power-limited for this hover peak, so no gain for ducted fans on the straight course. On a lane course, where energy sizes the pack, they come back into play |
| Semi-solid ("solid-state") packs (Dec 13, design log section 15) | GEB-HL-24S40000-SS 234 Wh/kg, 15C, 3.51 kW/kg; XINGTO 14S 330 Wh/kg, 10C, 3.3 kW/kg; Grepow 10C cells 2.74 kW/kg for ≤15 s; Tattu 380 Wh/kg 8S 1.90 kW/kg for ≤15 s. All-solid-state cells (ProLogium 381 Wh/kg, Ganfeng about 500 Wh/kg, Enpower 403 Wh/kg) publish no discharge rate | User's choice: solid-state | Power-limited: 13.6–25 kg for 47.5 kW against 7.9 kg at 6 kW/kg. Best fit: a 15C-class semi-solid pack (13.6 kg); a confirmed 25C burst for about 20 s would give 8.1 kg |

## Recommendations

1. **Get the 2028 course geometry first.** *Dec 13:* DARPA now says the course will be a circuit with turns of no more than about 15° of bank, which favours wing-borne cruise; the radius and lap length are still to come, and they set the cruise speed and wing area. The lane advice that follows applies only if a lane course returns. Lane width and lap structure decide whether a wing helps at all. If the 100 ft lane carries over, drop wing-borne cruise and optimize for low disk loading and efficient flight at 30–50 mph, as the 2026 winner did. On that course the loaded leg is about 48 turns and roughly 8 kWh, so energy, not peak power, sizes the battery, and the ducted design is far over the cap on this estimate.
2. **If the course allows long straights, re-baseline to open tilt rotors (about 32–40 in, four rotors)** or a single-rotor-plus-stator duct, and run a component-level mass budget. The four-pod ducted coaxial design is about 14.5 lb over with the budgeted motors and about 19.6 lb over with the proposed C8030-160KV motors (74.6 lb).
3. **Size the wing at about 2.0–2.5 m²**, cruise at 75–80 mph, and budget 3–4 kg for it.
4. **Fair the payload.** About 0.4 kg of fairing saves about 1.5 kg of battery.
5. **Battery choice:** high-power tabless cells at about 200–210 Wh/kg beat high-energy cells on the straight course. Ask suppliers for 20–30 s pulse data at the peak hover current. *Dec 13 (design log section 15):* with a solid-state battery required, use a high-rate semi-solid pack of at least 15C (GEB-HL-24S40000-SS class, 13.6 kg as a 12S build) and ask for 20–30 s burst data at 20–25C; judge packs on kW/kg, not Wh/kg. *Dec 13, latest (superseding the semi-solid choice):* the solid-state requirement is dropped; the baseline is an Amprius SA88 12S8P pack (11.6 kg, 3.38 kWh, 50.7 kW for 30 s), the lightest that covers CD-1 on published ratings. Ask Rincell for the RC50T's 150 A pulse duration (a 7.9 kg pack if it lasts 20–30 s and the turns are 250 m or more). *Dec 20:* DLC-1 teams report that high-end cells, Amprius by name, can sell out months before an event, so order early once the cell is chosen.
6. **Test early:** weigh one printed duct section, run a thrust stand with a real motor and rotor (FM, torque, ESC temperature over 20 s and, for the lane case, about 15 min), and measure the plate stack's drag. *Dec 20:* DLC-1 teams' lessons (design log section 14) add: fly the course on autopilot with altitude hold, take heading from GPS rather than a compass, and test the empty aircraft's gust response, since light aircraft were hardest to control unloaded.

## Model assumptions

- Sea-level standard air. At about 5,000 ft density altitude, hover power rises about 8%.
- Hover FM 0.80 for ducted coaxial (relative to an ideal open rotor), 0.72 for open rotors; drivetrain efficiency 0.88; cruise propulsive efficiency 0.65 (ducted) or 0.80 (open).
- Drag area: wing CD0 0.010 × S; fuselage and booms 0.025 m²; ducts about 0.035 m² at 20.5 in; payload 0.03 m² faired or 0.08 m² bare; aspect ratio 9; e = 0.8.
- Mission: 3 s pop, 18 s running climb to 80 mph and 150 ft, 7.6 nm cruise, 15.5 s of equivalent hover to land, unloaded takeoff and landing (45 s at 55 lb), 2 nm at 65 mph unloaded, 20% reserve.
- Gross weight 275 lb (220 lb minimum payload + 55 lb). The pod studies use 280 lb (225 lb payload).
- Control margin 15% on motors, ESCs and wiring; battery sized for 1.10 × hover power.

## Sources

- [DARPA: Lift Challenge doubles the stakes (DLC-2 announcement, Dec 17, 2026)](https://www.darpa.mil/news/2026/lift-challenge-2-prizes)
- [DARPA: Lessons from DLC-1 competitors (PDF, Dec 2026)](https://www.darpa.mil/sites/default/files/attachment/2026-12/dlc-1-competitor-lessons-learned.pdf)
- [DARPA Lift Challenge 2026 rules (DLC-1)](https://www.darpa.mil/sites/default/files/attachment/2026-09/darpa-dlc-1-rules.pdf)
- [DARPA Lift Challenge page (2028 changes: 8 nm loaded, 2 nm unloaded)](https://darpa.mil/Lift)
- [DARPA Lift Challenge about page (course, lane, winners)](https://www.darpa.mil/research/challenges/lift/about)
- [DARPA: Lift Challenge results](https://www.darpa.mil/news/2026/lift-challenge-awards)
- [PickDrones: Avidrone Katana, 112.4 lb on 29.3 lb](https://pickdrones.com/darpa-lift-challenge-avidrone-katana-winner-2026/)
- [NASA RVLT tiltduct presentation, Whiteside et al.](https://ntrs.nasa.gov/api/citations/20220000161/downloads/2022-0125-VFS_Presentation-Tiltduct-Whiteside-STRIVES%2001%2031.pdf)
- [T-Motor U15 II KV80](https://store.tmotor.com/product/u15-v2-motor-u-power-kv80.html)
- [T-Motor V200A 14S ESC](https://store.tmotor.com/product/v200a-14s-bldc-foc-drone-esc.html)
- [Rincell RC50T high-power 21700 cell](https://www.unmannedsystemstechnology.com/2026/09/high-power-21700-battery-cell-set-for-european-debut-at-dronex/)
- [Tulip Tech 375 Wh/kg 8S1P pack](https://www.unmannedsystemstechnology.com/company/tulip-tech/17ah-8s1p/)
- Project doc: "Trade Study Verification Audit (Nov 27 2026)"
- Project code: `claude/code/lane_energy.py` (lane-course speed-profile check, Dec 2)
