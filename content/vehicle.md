# Vehicle Concept

## Layout

- Quad tilt-duct eVTOL: four ducted-fan pods in a quadcopter layout. {{brief#vehicle-concept}}
- Takeoff and landing: pods point vertically and the aircraft flies as a quadcopter. {{brief#vehicle-concept}}
- Cruise: pods rotate 90° so thrust points along the direction of travel. {{brief#vehicle-concept}}
- Lifting pylons: the arms that attach the pods are airfoils and act as wings in cruise. {{brief#vehicle-concept}}
- Each pod: two counter-rotating rotors in a 20.5 in duct, one motor per rotor. {{log#2}} {{motor#revision-2}}

> [conflict] **Pylon lift is not analyzed.** The brief has the pylons carrying lift in cruise. No document analyzes them; the sizing uses a separate 2 m² wing and a tail {{vf#diameter-sweep-mass-budget}}.

## Does it close under 55 lb? {{!course}} {{!gross}}

| Case (20.5 in ducted) | Aircraft mass | Against the 55 lb cap |
|---|---|---|
| Verified-findings baseline, straight course | 69.5 lb | 14.5 lb over |
| With the proposed C8030-160KV motors | about 74.6 lb | about 19.6 lb over |

Source: {{vf#diameter-sweep-mass-budget}} {{motor#revision-2}} {{log#10}}

**The concept doesn't close as configured.** With corrected numbers, the four-pod ducted coaxial tilt-duct comes out at about 69–70 lb at its best diameters (17–20.5 in), against a 55 lb limit. That's about 14 lb over. Even on the conversations' own numbers it's about 9 lb over. The agentic conversation's 47 lb for pods plus battery left 8 lb for the rest of the aircraft, but the chat conversation had already estimated that the wing, frame, tilt system, payload mount and avionics need about 16.8 lb. {{vf#summary}}

**What closes on paper:** Four open (unducted) tilt rotors of 32–40 in, with a 2 m² wing and a faired payload, come to about 54 lb, roughly at the limit. Ducts cost about 5–6 kg of structure, and at this size the hover efficiency they add doesn't pay for that. {{vf#summary}} {{motor#bench-decision-gate}}

### Closure scenarios {{!course}}

| Scenario | Aircraft total | Margin |
| --- | --- | --- |
| Conversations' own figures (agentic T13 pods + battery 47.0 lb, plus chat T9 rest-of-aircraft 16.8 lb) | 63.8 lb | −8.8 lb |
| Corrected baseline (above) | 69.5 lb | −14.5 lb |
| Bare plates, no fairing | 72.0 lb | −17.0 lb |
| Silicon-anode pack, 300 Wh/kg at 3 kW/kg (power-limited) | 86.2 lb | −31.2 lb |
| Silicon-anode pack, 375 Wh/kg at 3.75 kW/kg | 79.4 lb | −24.4 lb |
| Motors at U15 II torque density (10.3 N·m/kg) | 71.9 lb | −16.9 lb |
| Single rotor + stator per duct (4 motors, 4 ESCs) | 67.4 lb | −12.4 lb |
| Single rotor, 10% reserve, 6.5 kg rest of aircraft (aggressive) | 64.9 lb | −9.9 lb |
| **Four open tilt rotors, 28 in (disk loading 16.1)** | 55.3 lb | −0.3 lb |
| **Four open tilt rotors, 32–40 in (disk loading 7.9–12.3)** | 53.9–54.2 lb | **+0.8 to +1.1 lb** |

The open-rotor rows use FM 0.72, propeller efficiency 0.80 in cruise, the same wing and rest-of-aircraft mass, and about 22 N·m motors, which is above the U15 II's 18 N·m. They are rough, but the gap they show is about 15 lb. For the ducted design, high-energy cells don't help because the hover power peak sets pack mass. *All rows assume the straight course.*

Source: {{vf#closure-scenarios}}

## Duct diameter: power and energy {{!course}} {{!fm}} {{!gross}}

```chart
{"type":"line","title":"Peak hover power (electrical) by duct diameter","x":{"column":"Dia.","label":"Duct diameter (in)"},"y":{"label":"Peak hover power (kW)","unit":"kW"},"series":[{"column":"Peak hover","name":"Peak hover power"}],"table":"next"}
```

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

Source: {{vf#diameter-sweep-power}}

## Duct diameter: mass budget {{!course}}

```chart
{"type":"line","title":"Aircraft mass by duct diameter","x":{"column":"Dia.","label":"Duct diameter (in)"},"y":{"label":"Aircraft mass (lb)","unit":"lb","min":50},"series":[{"column":"Aircraft total","name":"Aircraft total"}],"ref":{"value":55,"label":"55 lb cap"},"table":"next"}
```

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

- **Best ducted range: 17–20 in**, where it is flat at about 69 lb. Below about 17 in, battery power sets pack size and grows fast. Above about 21 in, duct mass grows fast.
- **Hard floor near 14 in** stands, now set by battery power and wiring current rather than motor mass.
- **Comparison:** the agentic T13 had 47.0 lb for pods plus battery at 20.5 in. This model gives 53.1 lb, mostly from thicker ducts, ESC and wiring.
- **This budget assumes the straight course (Nov 27; lane figures revised Dec 2).** On the reused lane, the rough speed-profile check gives about 8 kWh before reserve and about 10 kWh with the 20% reserve {{log#12}}. At 210 Wh/kg that is about 46 kg of battery, against 7.9 kg here. Even the original 24-leg estimate (3.25 kWh loaded) implied over 20 kg. The check is quasi-steady (no transition dynamics, no edgewise duct losses), so run a proper mission simulation before drawing a final conclusion. On this estimate, though, no ducted tilt-duct closes on a reused lane, and energy rather than peak power sizes the battery. *Superseded Dec 2:* about 7.5 kWh, about 9 kWh with reserve and about 43 kg, at a 26 kW average that was also applied to the unloaded leg.

Source: {{vf#diameter-sweep-mass-budget}}. Duct structural mass, ESC mass and wiring mass were not re-checked {{audit#not-re-checked}}.

## Transition {{!course}} {{!fm}} {{!gross}}

```chart
{"type":"line","title":"Power through transition, accelerating to 80 mph","x":{"column":"Speed","label":"Speed (mph)"},"y":{"label":"Power (kW)","unit":"kW","min":0},"series":[{"column":"Corrected, 1.2 m²","name":"1.2 m² wing"},{"column":"Corrected, 2.0 m²","name":"2.0 m² wing"}],"table":"next"}
```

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

Source: {{vf#transition-power-schedule}}

## Wing and cruise {{!course}} {{!gross}}

80 mph, 275 lb, 20.5 in ducts.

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

Source: {{vf#wing-and-cruise}}

## Duct and nozzle geometry

| Feature | Conclusion | Status |
| --- | --- | --- |
| Convergent (compressing) exit in hover | Cuts thrust at fixed power. Ideal thrust ∝ (2σ·A·P²)^(1/3) falls as σ drops below 1 | Correct |
| Diffusing exit | σ ≈ 1.08–1.18 (5–7° half-angle) gives about 1.29–1.33× ideal | Correct; real gains lower |
| Lip thrust share | About 30–50% of total in hover (ideal duct: 50%) | Correct range |
| Lip radius | r/D ≈ 0.06–0.08 is a sensible hover/cruise compromise | Correct, but the duct section must be about 0.09 D thick to hold it (see correction 15). *Dec 7:* CFD of the 6 in nacelle: a 0.03 D lip separates and costs about 16% power at equal thrust (model 5.6%); don't go below about 0.07 D without test data {{log#13}} |
| Tip gap | Under about 1% of radius (about 2 mm at 18–20 in) | Correct; printed shells need a stiff band at the rotor plane |
| Variable trailing edge | Possible, but adds mass and complexity | Low priority given the mass deficit |

Source: {{vf#duct-and-nozzle-geometry}}

## Rotor architecture thrust ratios

Thrust per assembly relative to a single open rotor of the same diameter, static (hover).

| Architecture | Equal power: original | Equal power: corrected | Double power: original | Double power: corrected | Notes |
| --- | --- | --- | --- | --- | --- |
| 1. Single open rotor | 1.00 | 1.00 | 1.00 | 1.00 | FM about 0.65–0.72 |
| 2. Coaxial open | 1.10–1.15 | 1.00–1.07 | 1.55–1.65 | 1.45–1.58 | Swirl recovery offset by interference; ideal limit 1.587 |
| 3. Single ducted | 1.18–1.26 | 1.10–1.26 | 1.20–1.28 | Same as equal power (one motor) | Ideal (2σ)^(1/3): 1.26 at σ = 1, 1.30 at σ = 1.1 |
| 4. Ducted coaxial | 1.28–1.36 | 1.10–1.30 | 1.95–2.15 | 1.70–1.95 | Ideal limit about 2.0 at σ = 1 |

The catch: these ratios are at equal **diameter**. At equal **mass**, an open rotor only about 1.1× larger (about 23 in versus a 20.5 in duct, using this doc's FM 0.80 ducted and 0.72 open) matches the duct's hover power without the duct structure. Against an ideal duct the factor would be about 1.4–1.5×. That's why the open-rotor variant closes and the ducted one doesn't.

Source: {{vf#rotor-architecture}} {{audit#corrections}}

## NASA reference and scaling {{!fm}} {{!gross}}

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

Source: {{vf#nasa-reference}}

## Component data checked

| Component | Source data | Conversation assumption | Verdict |
| --- | --- | --- | --- |
| T-Motor U15 II KV80 | 1,740 g with cables; 1,932 W max continuous; 143 A for 180 s; 8,580 W test point at 60 V; 36.5 kg thrust; 18 N·m | 5–5.7 kW/kg (T12), then 7.5 kW/kg in the model | Data matches T12; the 7.5 kW/kg model figure is optimistic |
| T-Motor V200A 14S ESC | 243 g bare, 470 g with cables; 100 A continuous; 200 A peak (page says both 3 s and <10 s); 6–14S | 0.24–0.27 kg each, 30 kW/kg | Mass is right. At 20.5 in each ESC carries about 121 A for about 20 s, above its continuous rating, so it needs testing or a larger unit |
| High-power cells (Rincell RC50T, 21700) | 100 A continuous, 150 A pulse, >265 Wh/kg at cell level | Pack at 200 Wh/kg and 6 kW/kg | Plausible but at the upper end; pulse duration not stated |
| High-energy packs (silicon-anode, 2026) | 300–375 Wh/kg at pack level, but only 8–10C (about 3–3.75 kW/kg) | "Use 350+ Wh/kg cells" (T3) | Power-limited for this hover peak, so no gain for ducted fans on the straight course. On a lane course, where energy sizes the pack, they come back into play |

Source: {{vf#component-data}}

> [conflict] **U15 II winding.** The verified findings and the motor study's first candidate table quote the U15 II as KV80 {{vf#component-data}} {{motor#3}}; the motor study's current comparison and the design log use KV100 at 24S {{motor#stock-candidates}} {{log#10}}.

## Recommendations

1. **Get the 2028 course geometry first.** Lane width and lap structure decide whether a wing helps at all. If the 100 ft lane carries over, drop wing-borne cruise and optimize for low disk loading and efficient flight at 30–50 mph, as the 2026 winner did. On that course the loaded leg is about 48 turns and roughly 8 kWh, so energy, not peak power, sizes the battery, and the ducted design is far over the cap on this estimate.
2. **If the course allows long straights, re-baseline to open tilt rotors (about 32–40 in, four rotors)** or a single-rotor-plus-stator duct, and run a component-level mass budget. The four-pod ducted coaxial design is about 14 lb over.
3. **Size the wing at about 2.0–2.5 m²**, cruise at 75–80 mph, and budget 3–4 kg for it.
4. **Fair the payload.** About 0.4 kg of fairing saves about 1.5 kg of battery.
5. **Battery choice:** high-power tabless cells at about 200–210 Wh/kg beat high-energy cells on the straight course. Ask suppliers for 20–30 s pulse data at the peak hover current.
6. **Test early:** weigh one printed duct section, run a thrust stand with a real motor and rotor (FM, torque, ESC temperature over 20 s and, for the lane case, about 15 min), and measure the plate stack's drag.

Source: {{vf#recommendations}}

## Model assumptions behind these figures {{!fm}} {{!course}} {{!gross}}

- Sea-level standard air. At about 5,000 ft density altitude, hover power rises about 8%.
- Hover FM 0.80 for ducted coaxial (relative to an ideal open rotor), 0.72 for open rotors; drivetrain efficiency 0.88; cruise propulsive efficiency 0.65 (ducted) or 0.80 (open).
- Drag area: wing CD0 0.010 × S; fuselage and booms 0.025 m²; ducts about 0.035 m² at 20.5 in; payload 0.03 m² faired or 0.08 m² bare; aspect ratio 9; e = 0.8.
- Mission: 3 s pop, 18 s running climb to 80 mph and 150 ft, 7.6 nm cruise, 15.5 s of equivalent hover to land, unloaded takeoff and landing (45 s at 55 lb), 2 nm at 65 mph unloaded, 20% reserve.
- Gross weight 275 lb (220 lb minimum payload + 55 lb). The pod studies use 280 lb (225 lb payload).
- Control margin 15% on motors, ESCs and wiring; battery sized for 1.10 × hover power.

Source: {{vf#model-assumptions}}
