# Mission & Requirements

## The two legs

| Leg | Payload | Distance |
|---|---|---|
| Loaded | 225 lb | 8 nm (about 48,600 ft) |
| Unloaded | 0 lb | 2 nm |

Each leg is one flight without landing, and the vehicle has to meet both. Source: {{brief#mission-requirements}} {{audit#corrections}}

**Unloaded distance, resolved.** DARPA's 2028 preview gives 10 nm in total: 8 nm loaded plus 2 nm unloaded {{audit#corrections}} {{log#9}} {{motor#6}}. The project brief gave 10 nm unloaded (about 60,800 ft) until Dec 2, 2026; it now gives 2 nm (about 12,150 ft) {{brief#mission-requirements}}. The 10 nm figure is superseded {{superseded 2026-11-27}}.

## Rules baseline

2026 rules (DLC-1), used as the 2028 reference.

| Item | 2026 (DLC-1) | 2028 (DLC-2, announced) | Design effect |
| --- | --- | --- | --- |
| Aircraft weight | < 55 lb at weigh-in, including power sources, excluding payload (3.1) | "55 lbs. or less" in DARPA's preview (2026 rule was "less than") | Hard cap on everything except plates; don't plan on exactly 55.0 lb |
| Minimum payload | 110 lb (4.2) | 220 lb | Minimum gross 275 lb; at least 4:1 at 55 lb |
| Score | Max payload ÷ aircraft weight; ties to fastest time (5.1, 5.2) | Assumed same | Mass drives the score, not speed |
| Course | 4 nm loaded (12 laps), deposit payload, 1 nm unloaded (3 laps); 30-minute run window | 10 nm: 8 nm loaded, 2 nm unloaded; "a new course design" | If the lane is reused: about 24 loaded laps = about 48 legs and turns |
| Lane | 100 ft × 1,100 ft; green zone 60 × 1,060 ft; red zone 35 ft outside the lane ends the attempt. Lap ≈ 2,025 ft (out and back) | Not released | 180° turns within about 100 ft |
| Altitude | 150 ft ± 50 ft (3.9) | Assumed same | — |
| Takeoff/landing | Vertical, no rolling or sliding starts (3.2) | Assumed same | Vertical pop, then tilt once clear |
| Climb/descent | Within 0.5 nm of start/finish loaded, 0.2 nm unloaded (3.9.1) | Assumed same | Running climb allowed |
| Payload | Plates co-located at one point, not used as structure, largest combinations, unmodified; attachment counts as aircraft weight and must stay on (or be reattached) for the last nautical mile (4.3–4.6) | Assumed same | A fairing counts against the 55 lb |
| Flight windows | Two 90-minute windows, unlimited attempts (5.3, 5.4) | Assumed same | — |
| Jettison | Spent energy storage may be dropped with slow descent and marking (3.8) | Assumed same | Option for spent packs (check 2028 rules) |
| FAA | DARPA holds the Part 107 waiver for operations above 55 lb (3.5) | Assumed same | — |

Source: {{vf#rules-baseline}} {{rules}}

> [conflict] **Weight cap wording.** DLC-1 rule 3.1 says "less than 55 pounds" {{rules#3}}. DARPA's 2028 preview says "55 lbs. or less" {{audit#corrections}}. Don't plan on exactly 55.0 lb until the 2028 rules publish {{vf#corrections-log}}.

## Design load and gross weight {{!gross}}

- Design payload 225 lb, 5 lb above the 220 lb rule minimum. {{audit#corrections}}
- Pod studies: 225 lb payload + 55 lb aircraft = 280 lb, so 70 lbf (311 N) per pod in loaded hover and 13.75 lbf (61 N) unloaded. {{log#2}}
- Tracker (added Dec 2): DARPA's 2026 [competitor guide](https://www.darpa.mil/sites/default/files/attachment/2026-09/darpa-dlc-1-guide.pdf) has a 2.5 lb government tracker that counts as payload and stays on for the unloaded leg. If 2028 keeps it, the unloaded leg flies at 57.5 lb, not 55 lb: 14.4 lbf per pod, +4.5% thrust and about +7% hover power. Not yet in the pod numbers. {{log#12}}

> [conflict] **Gross weight basis.** The verified findings size at 275 lb (220 lb minimum payload + 55 lb) {{vf#model-assumptions}}; the pod studies use 280 lb {{log#2}}. At FM 0.80, hover is 42.1 kW electrical at 275 lb, and 43.2 kW electrical (38.0 kW shaft) at 280 lb, +2.7% {{log#2}} {{!fm}}.

## Course

### Working assumption {{!course}}

- Corridor about 1,000 ft long × 150 ft high × 100 ft wide. {{brief#course}}
- Flown back and forth until the distance is covered: about 49 one-way legs loaded, each with a turnaround. {{brief#course}}
- Unloaded: about 12 legs at 2 nm {{log#9}} {{brief#course}}.

### 2026 course, for comparison

- 4 nm loaded (12 laps), payload deposit, then 1 nm unloaded (3 laps), in a 30-minute run window. {{vf#rules-baseline}}
- Lane 100 ft × 1,100 ft; green zone 60 × 1,060 ft; red zone 35 ft outside the lane ends the attempt. A lap is about 2,025 ft, out and back. {{vf#rules-baseline}}
- DARPA describes the 2028 course as "a new course design", so reuse of the 2026 lane is not certain. {{audit#corrections}}

> [conflict] **Course used in estimates.** The brief assumes a 1,000 ft corridor (about 49 loaded legs) {{brief#course}}. The energy estimates use either a straight course or a reused 2026 lane (about 48 loaded legs) {{vf#course-geometry-check}}. The Dec 2 speed-profile check puts the 1,000 ft corridor about 2% above the lane {{log#12}}.

## Energy for both legs

### Straight course {{!course}} {{!fm}} {{!gross}}

Four ducted coaxial pods, 20.5 in, 2.0 m² wing, faired payload, 275 lb.

| Phase | Energy |
|---|---|
| Climb | 0.18 kWh |
| Loaded cruise (7.6 nm at 80 mph) | 0.88 kWh |
| Loaded landing | 0.18 kWh |
| Unloaded leg (2 nm at 65 mph) | 0.13 kWh |
| Total | 1.37 kWh |
| With 20% reserve | 1.65 kWh |

Source: {{vf#diameter-sweep-power=power sweep}} {{vf#model-assumptions=assumptions}}. The climb, landing and unloaded columns were not re-checked on Nov 27 {{audit#not-re-checked}}.

### Reused 2026 lane {{!course}} {{!fm}} {{!gross}}

Rough speed-profile check, Dec 2: 280 lb loaded and 55 lb unloaded, 2.0 m² wing, 1,013 ft legs, 0.33 g acceleration, 72 mph peak, 25 mph turns of 15 m radius. {{lane}}

| | Loaded, 8 nm | Unloaded, 2 nm |
|---|---|---|
| One-way legs and turns | about 48 | about 12 |
| Flight time | about 14 min | about 3.5 min |
| Average electrical power | about 32 kW | about 2.5 kW |
| Energy, with takeoff and landing | about 8 kWh (7–10 kWh across the cases run) | about 0.2 kWh (0.1–0.3 kWh) |

Total about 8 kWh. With 20% reserve: about 10 kWh, or about 46 kg of battery at 210 Wh/kg against 7.9 kg budgeted. Source: {{log#12}} {{lane}} {{vf#course-geometry-check}}

- Loaded: 48 legs × 18.1 s × 32.0 kW = 7.7 kWh, plus 18.5 s of pop and landing at 43.2 kW = 0.2 kWh.
- Unloaded: 12 legs × 18.1 s × 2.5 kW = 0.15 kWh, plus 45 s of takeoff and landing at 3.8 kW = 0.05 kWh. The 55 lb aircraft is wing-borne above about 30 mph, so this leg is about 3% of the total.
- (7.9 + 0.2) kWh × 1.2 = 9.7 kWh; 9.7 kWh ÷ 210 Wh/kg = 46 kg.
- With no wing the loaded leg is about 12 kWh.
- This is a quasi-steady point-mass estimate: no tilt or transition dynamics and no edgewise duct losses. A full mission simulation is still open {{log#9}}.

{{superseded 2026-12-02}} Loaded about 6 kWh and unloaded about 1.5 kWh, both at a 26 kW average; about 7.5 kWh in total, about 9 kWh with reserve, about 43 kg of battery. The 26 kW average came from the earlier 2,025 ft-leg estimate and was also applied to the unloaded aircraft, which needs about one-tenth of it.

> [conflict] **Turn thrust.** The lane kinematics use 25 mph turns of 15 m radius: 0.85 g of lateral acceleration and about 1.21× hover thrust for about 4 s {{lane}}. The proposed motor gives 1.06–1.16× at FM 0.80 {{log#10}}. At that headroom a 15 m turn is limited to about 16–21 mph, which adds about 1–2 min to the loaded leg {{log#12}}.

### Course-geometry check {{!course}}

| Case | Loaded-leg energy | Notes |
| --- | --- | --- |
| Straight course, 8 nm at 80 mph (both conversations' assumption) | 0.93 kWh | Wing-borne nearly the whole way |
| 24 laps (about 48 legs) in a 100 × 1,100 ft lane, tilt-duct with 2 m² wing | **\~8 kWh (7–10 kWh; rough speed-profile check, Dec 2)** | Peaks around 72 mph per straight; 180° turns of about 15 m radius at about 25 mph on duct thrust; about 14 min loaded at about 32 kW average. *Superseded:* \~6 kWh at a 26 kW average (Nov 27); \~3.25 kWh and about 7.4 min, which counted 24 legs |
| Same lane, tilt-duct with no wing | \~12 kWh (Dec 2 check; was \~5.35 kWh on the 24-leg count) | About 50 kW average, above hover power |

Unloaded leg on the lane: about 12 legs, about 3.5 min, about 0.2 kWh including takeoff and landing (about 2.5 kW average; the 55 lb aircraft hovers on 3.8 kW and is wing-borne above about 30 mph). *Superseded Dec 2:* roughly 1.5 kWh at the loaded leg's average power.

A wing-borne aircraft at 80 mph needs a turn radius of about 75 m even at 60° of bank, so it can't turn inside a 30 m-wide lane. On a lane course, low disk loading matters most, and the wing mostly adds weight. Confirm the 2028 course before committing to wing-borne cruise.

Source: {{vf#course-geometry-check}}

## 2026 results

| Place | Team | Ratio | Aircraft |
| --- | --- | --- | --- |
| 1 | AVIDrone (Avidrone Aerospace) | 3.84:1 (112.4 lb on a 29.3 lb aircraft) | Conventional electric helicopter (Katana) |
| 2 | MTech Operations | 3.64:1 | Not stated |
| 3 | Xtreme Aerial Concepts | 3.45:1 | Not stated |
| Most promising technology | DefendTex | 9.63:1, no completed scored run | String-supported motors |

No team reached 4:1. For 2028 you need at least 4:1 over twice the distance.

Source: {{vf#2026-benchmark-results}}

**The 2026 result points the same way.** The winner was a conventional electric helicopter, Avidrone's Katana: 29.3 lb aircraft, 112.4 lb payload, 3.84:1. Single-rotor aircraft took two of the three podium places. Low disk loading beat compact disk area. {{vf#summary}}

## Scoring and other DLC-1 rules

- Score: maximum payload weight ÷ aircraft weight including power sources; ties go to the fastest time (5.1, 5.2). {{rules#5}}
- Payload: Barbell Standard cast iron Olympic plates, 2.5 to 45 lb, largest combinations, co-located at one point, unmodified (4.1, 4.3, 4.4, 4.6). {{rules#4}}
- Two 90-minute flight windows with unlimited successful attempts (5.3, 5.4). {{rules#5}}
- Pilot with an FAA Part 107 certificate (2.1); Remote ID (3.4); heavier than air (3.7). {{rules#2}} {{rules#3}}
- Kill switch (6.2); FAA DroneZone registration (6.4). {{rules#6}}
- DARPA holds the Part 107 waiver for operations above 55 lb, distributed to selected teams (3.5). {{rules#3}}

Full text: {{rules}} · [rules PDF](sources/darpa-dlc-1-rules.pdf)
