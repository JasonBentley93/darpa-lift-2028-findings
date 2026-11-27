# Mission & Requirements

## The two legs

| Leg | Payload | Distance |
|---|---|---|
| Loaded | 225 lb | 8 nm (about 48,600 ft) |
| Unloaded | 0 lb | 2 nm |

Each leg is one flight without landing, and the vehicle has to meet both. Source: {{brief#mission-requirements}} {{audit#corrections}}

> [conflict] **Unloaded distance.** The project brief says 10 nm unloaded (about 60,800 ft) {{brief#mission-requirements}}. DARPA's 2028 preview gives 10 nm in total: 8 nm loaded plus 2 nm unloaded {{audit#corrections}} {{log#9}} {{motor#6}}. This site uses 2 nm. The 10 nm unloaded figure is superseded {{superseded 2026-11-27}}.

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

> [conflict] **Gross weight basis.** The verified findings size at 275 lb (220 lb minimum payload + 55 lb) {{vf#model-assumptions}}; the pod studies use 280 lb {{log#2}}. At FM 0.80, hover is 42.1 kW electrical at 275 lb, and 43.2 kW electrical (38.0 kW shaft) at 280 lb, +2.7% {{log#2}} {{!fm}}.

## Course

### Working assumption {{!course}}

- Corridor about 1,000 ft long × 150 ft high × 100 ft wide. {{brief#course}}
- Flown back and forth until the distance is covered: about 49 one-way legs loaded, each with a turnaround. {{brief#course}}
- Unloaded: about 12 legs at 2 nm {{log#9}}. The brief's 61 unloaded legs belong to the superseded 10 nm {{superseded 2026-11-27}}.

### 2026 course, for comparison

- 4 nm loaded (12 laps), payload deposit, then 1 nm unloaded (3 laps), in a 30-minute run window. {{vf#rules-baseline}}
- Lane 100 ft × 1,100 ft; green zone 60 × 1,060 ft; red zone 35 ft outside the lane ends the attempt. A lap is about 2,025 ft, out and back. {{vf#rules-baseline}}
- DARPA describes the 2028 course as "a new course design", so reuse of the 2026 lane is not certain. {{audit#corrections}}

> [conflict] **Course used in estimates.** The brief assumes a 1,000 ft corridor (about 49 loaded legs) {{brief#course}}. The energy estimates use either a straight course or a reused 2026 lane (about 48 loaded legs) {{vf#course-geometry-check}}. No document computes energy for the 1,000 ft corridor itself.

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

### Reused 2026 lane {{!course}}

| | Loaded, 8 nm | Unloaded, 2 nm |
|---|---|---|
| One-way legs and turns | about 48 | about 12 |
| Flight time | about 13.7 min | about 3.4 min |
| Energy at 26 kW average (rough) | about 6 kWh | about 1.5 kWh |

With 20% reserve: about 9 kWh, or about 43 kg of battery at 210 Wh/kg against 7.9 kg budgeted. Source: {{log#9}} {{audit#corrections}} {{vf#course-geometry-check}}

The 26 kW average is the weakest input. A proper mission re-run is open {{log#9}}.

### Course-geometry check {{!course}}

| Case | Loaded-leg energy | Notes |
| --- | --- | --- |
| Straight course, 8 nm at 80 mph (both conversations' assumption) | 0.93 kWh | Wing-borne nearly the whole way |
| 24 laps (about 48 legs) in a 100 × 1,100 ft lane, tilt-duct with 2 m² wing | **\~6 kWh (rough, Nov 27)** | Peaks around 72 mph per straight; 180° turns of about 15 m radius at about 25 mph on duct thrust; about 13.7 min loaded. *Superseded:* \~3.25 kWh and about 7.4 min, which counted 24 legs |
| Same lane, tilt-duct with no wing | Not re-run (was \~5.35 kWh on the 24-leg count; expect roughly double) | — |

Unloaded leg on the lane: about 12 legs, about 3.4 min, roughly 1.5 kWh at the same average power (rough).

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
