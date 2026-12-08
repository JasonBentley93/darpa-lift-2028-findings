# Pod Propulsion Baseline

## Geometry and loads {{!gross}}

Per pod, 4 pods.

- Duct inner diameter 20.5 in (0.521 m); rotor tip radius R = 258.4 mm (tip gap 0.75% R ≈ 1.9 mm); hub 0.20 R = 51.7 mm.
- Exit area ratio σ = 1.10 (diffuser effectiveness 0.85); inlet lip radius 0.07 D; friction K = 0.02.
  - *Dec 7:* keep the lip at 0.07 D or larger: CFD of the 6 in nacelle gives +15.8% power at equal thrust for a 0.03 D lip (model +5.6%). {{log#2}} {{log#13}}
- Loads: 225 lb payload + 55 lb aircraft = 280 lb → **70 lbf (311 N) per pod loaded hover**, 13.75 lbf (61 N) unloaded.
  - *Nov 27:* the verified-findings doc sizes at 275 lb (220 lb rule minimum + 55 lb). The pod studies use 280 lb (225 lb mission payload). At 280 lb, FM 0.80 hover is 43.2 kW electrical (38.0 kW shaft), not 42.1 kW (+2.7%).
- Equal-power comparison point: **10 kW shaft per pod**. ISA sea level, ρ = 1.225 kg/m³.
- Generic cambered airfoil (NACA 4412 / Clark-Y class); helical twist (constant geometric pitch).

Source: {{log#2}}

- Motor (proposed, pending bench gate): Hobbywing C8030-160KV (Φ89.1 × 69.5 mm, 1,115 g, stock, 12S) on both rotors. Off-the-shelf only; no custom windings. {{log#2}} {{log#10}}

## Rotor pair {{!fm}} {{!res}}

### Candidate rotor pairs

| | Best case (rank 1) | Practical pick (rank 12 combined, rank 13 on thrust) |
|---|---|---|
| Top rotor | 4 blades, 22.5°, 43.4 mm chord | 4 blades, 25.5°, 43.4 mm chord |
| Bottom rotor | 8 blades, 25.5°, 28.9 mm chord | 8 blades, 22.5°, 28.9 mm chord |
| Top / bottom RPM at 10 kW | 5,475 / 4,292 (ratio 0.78) | 4,904 / 4,839 (ratio 0.99) |
| Thrust at 10 kW, rectangular blades | 87.14 lbf | 86.87 lbf |
| Hover power at 70 lbf | 7.21 kW | 7.24 kW |
| Why choose it | Top-ranked thrust and efficiency (by 0.3%, inside model uncertainty) | Both rotors at nearly the same RPM with balanced torque → identical motors at the same operating point |

Source: {{log#3}}

**Open decision:** carry forward the best case or the practical pick. With tapered blades the best case is slightly ahead on thrust and stress; its cost is mismatched motor speeds (top rotor 28% faster, about 56% of the shaft power). Both pairs are trimmed to equal torque, so both can use the same motor frame. The recommendation is the practical pick: one part number, and 0.3% is below model resolution. {{log#3}}

With the stock C8030-160KV at 12S, the best case's top rotor needs about 6,130 rpm at control peaks, about 41.8 V (3.5 V per cell), so it has little speed margin late in the pack. {{log#3}}

## Operating points, practical pick {{!fm}} {{!gross}}

| Point | Thrust per pod | Speed, top / bottom | Torque per rotor | Shaft power |
|---|---|---|---|---|
| Equal-power check, model | 86.87 lbf | 4,904 / 4,839 rpm | 9.2–10.0 N·m (range, all cases) | 10 kW per pod |
| Loaded hover, model | 70 lbf (311 N) | 4,410 / 4,349 rpm | 7.89 N·m | 7.24 kW per pod |
| Loaded hover, FM 0.80 | 70 lbf (311 N) | 4,410–4,830 rpm | 9.5–10.4 N·m | 9.51 kW per pod (4.8 kW per rotor) |
| Control peak 1.3× (assumed), FM 0.80 | 91 lbf | 5,020–5,500 rpm | 12.3–13.5 N·m | 7.1 kW per rotor |
| Unloaded hover, model | 13.75 lbf (61 N) | 1,968 rpm | 1.56 N·m | 0.636 kW per pod |
| Unloaded hover, FM 0.80 | 13.75 lbf (61 N) | 1,970–2,160 rpm | 1.9–2.0 N·m | 0.42 kW per rotor |

Source: {{log#3}} {{trade#part-4}} {{motor#per-rotor-requirements=requirements}} {{motor#method=method}} {{audit#reproduced}}

Four pods in loaded hover at 280 lb:

| Basis | Shaft | Electrical (0.88 drivetrain) |
|---|---|---|
| FM 0.80 (sizing) | 38.0 kW | 43.2 kW |
| BEMT model | 28.9 kW | 32.9 kW |

Source: {{log#3}} {{trade#part-4}} {{!fm}}

## What drives performance {{!res}} {{!fm}}

- Splitting blade count, pitch and chord between the top and bottom rotor changes thrust very little: 1.4% spread across the 27 conventional cases, 4.2–4.4% across all 108 (mostly the toroidal penalty). Ranks 1–10 are within 0.3%; the model cannot separate them.
- What the split does change is the RPM ratio and torque balance (trimmed bottom/top RPM ratio 0.64–1.41), which decides whether both motors can be identical.
- Toroidal rotors do not pay off inside a duct (−1 to −2.5% nominal, up to −15% pessimistic for the worst toroidal/toroidal case; −13% for the best one).
- Duct geometry matters far more than the rotor split: lip radius 0.03D → 0.13D raises duct FM 0.67 → 0.73; tip gap 3% → 0.3% R raises it 0.63 → 0.74.
  - *Dec 7, CFD at 6 in:* the lip effect is about 3× the model's; a 2% R gap costs +4.4% (model +6.8%); the top rotor carries more thrust and torque than the model says. Total thrust and power agree within about 4%, so FM 0.80 stays. [Details](#/test-stand/cfd-of-the-nacelle-dec-6-7). {{log#3}} {{log#13}}
- Absolute power is uncertain (model over-predicted the one ducted-coaxial FM dataset by 34%). **Keep the FM 0.80 (open-rotor reference) sizing assumption until bench data exists.**
  - Like-for-like at 280 lb: model hover 28.9 kW shaft for four pods vs 38.0 kW shaft at FM 0.80 (model 24% lower). Electrical at 0.88 drivetrain: 32.9 vs 43.2 kW.

Source: {{log#3}}

## Thrust and RPM

- Thrust is computed from angular velocity through blade-element theory: W² = v² + (Ωr ± u_θ)², dT = ½ρW²·B·c·(C_L cos φ − C_D sin φ) dr. At fixed pitch T ∝ Ω^2.03 and P ∝ Ω^3.03 (Reynolds effects make it slightly above 2 and 3).
- RPM is an output, not an input: the app fixes shaft power (P0) or thrust (70 / 13.75 lbf) and solves for RPM, then adjusts the bottom/top RPM ratio until the torques balance. Hand scaling at fixed pitch: T₂ ≈ T₁(RPM₂/RPM₁)², P₂ ≈ P₁(RPM₂/RPM₁)³.
- Offered but not built: a fixed-RPM mode in the app (enter RPM, read thrust and power).

Source: {{log#4}}

## Blade loads

- Centrifugal (pull-out) root stress for a constant-section blade: σ_cf = ρ_mat·Ω²·(R² − r_hub²)/2. It depends only on material, RPM and radius (not chord or blade count), and scales with tip speed squared: σ ≈ ½ρV_tip²(1 − (r_hub/R)²).
- Practical pick at 10 kW, solid carbon/epoxy (1,550 kg/m³), rectangular 12%-thick blades:
  - Tip speed ≈ 133 m/s, tip acceleration ≈ 6,950 g.
  - Root pull-out force per blade: top 2,030 N (456 lbf), bottom 880–900 N (197–202 lbf). The top rotor's 4 blades pull ≈ 1,800 lbf on the hub: the root fitting, hub and bolts are where this sizes parts.
  - Pull-out stress ≈ 13 MPa (glass/epoxy 16, 7075-T6 24, printed carbon-filled nylon 10). At 20% overspeed, ×1.44.
  - Flap bending from thrust is the larger blade stress: top 42 MPa, **bottom 73 MPa** (thin 3.5 mm blades). Torque (lag) bending 2–4 MPa.
    - *Nov 27:* section 6 lists 39 / 64 MPa for the same rectangular blade, and an independent hand estimate gives about 36 / 63 MPa. All are inside ±30%. Use the higher 42 / 73 MPa for sizing until FEA.
- Fatigue likely governs: ≈ 300,000 cycles per hour at ~4,900 RPM, plus blade-passing pulses and once-per-rev loads in crosswind and turns. Size for the worst RPM the motor and ESC can reach.
- *Nov 24:* with the proposed motor, the worst RPM is set by the ESC limits: set an rpm limit near 6,000 rpm (pull-out ×1.50 vs 4,904 rpm) and proof-test blades at 7,200–9,000 rpm (section 10).
- Toroidal blades would need their own structural analysis.
- Offered but not built: a "Structural loads" output group in Pod Explorer (material picker, thickness, overspeed and safety factors).

Source: {{log#5}}

> [conflict] **Flap bending.** §5 gives 42 / 73 MPa (top / bottom) {{log#5}}; the §6 table gives 39 / 64 MPa for the same rectangular blade {{log#6}}; an independent hand estimate gives about 36 / 63 MPa {{audit#corrections}}. All are inside ±30%. Use 42 / 73 MPa for sizing until FEA {{log#5}}.

## Blade shape {{!res}}

Same thrust-weighted solidity for every shape; ducted BEMT with chord varying along the span; solid carbon/epoxy. *Not rerun in the Nov 27 audit (code is in the source backup zip).*

| Practical pick, blade shape | Thrust at 10 kW | Hover power | Pull-out stress top / bottom (MPa) | Bending stress top / bottom (MPa) | Top blade mass |
|---|---|---|---|---|---|
| Rectangular, 12% thick | 86.87 lbf | 7.24 kW | 13.1 / 12.8 | 39 / 64 | 50 g |
| Taper 0.6, 12% thick | −0.2% | +0.3% | 7.6 / 7.3 | 15 / 24 | 62 g |
| Taper 0.4, 12% thick | −0.5% | +0.7% | 5.6 / 5.3 | 7.6 / 12 | 76 g |
| **Taper 0.6, thick root 16% → tip 9%** | −0.2% | +0.3% | 5.8 / 5.6 | 8.2 / 13 | 68 g |
| Rectangular, thick root 16% → 9% | 0% | 0% | 9.6 / 9.3 | 22 / 36 | 52 g |
| Rectangular, +3° pitch | +0.5% | −0.8% | 11.3 / 10.4 | 40 / 64 | 50 g |
| "Ideal" chord ∝ 1/r | −0.6% | +0.8% | 5.6 / 5.4 | 6.9 / 11 | 86 g |

| Best case, blade shape | Thrust at 10 kW | Hover power | Pull-out top / bottom (MPa) | Bending top / bottom (MPa) |
|---|---|---|---|---|
| Rectangular, 12% thick | 87.14 lbf | 7.208 kW | 16.3 / 10.0 | 44 / 57 |
| Taper 0.6, thick root 16% → 9% | 87.17 lbf | 7.202 kW | 7.3 / 4.4 | 9.2 / 11.7 |

Conclusions:
- In this duct, planform changes thrust by under 1% but cuts blade stress 3–8×. Taper and thickness taper are the stress levers; lower tip speed (more pitch, less RPM) is the only lever that added thrust, limited by bottom-rotor stall (8% of span at +3°).
- The open-rotor "ideal" shape does not help in the duct (the tight tip gap already removes most tip loss).
- **Recommended starting blade:** taper ≈ 0.6, 15–16% root thinning to 9–10% at the tip, optionally 1–2° more pitch.
- Watch hub crowding: at taper 0.4 the bottom rotor's 8 root chords (~50 mm each) exceed the hub circumference (325 mm). Stay near taper 0.6 with a filleted root. Thrust differences under ~1% are below model resolution; stress differences are reliable.
- Tapered blade dimensions (equal thrust-weighted solidity): top rotor root 60.1 mm → tip 36.0 mm; bottom rotor root 40.0 mm → tip 24.0 mm.

Source: {{log#6}}. This table was not rerun in the Nov 27 audit {{audit#not-re-checked}}. Rerun Dec 2 from the source backup: every practical-pick row matches {{log#12}}. The recommended tapered blade has lower stress but a higher root pull-out force: 2,305 N (518 lbf) per top blade at 10 kW against 2,030 N (456 lbf) for the rectangular blade, so the retention design should use about 520 lbf {{log#12}}.

> [conflict] **Best case versus practical pick.** Open item 1 trades motor matching against "0.6% thrust and lower top-rotor stress" for the best case {{log#9}}. The §6 tables show **higher** top-rotor stress for the best case: tapered pull-out 7.3 vs 5.8 MPa and bending 9.2 vs 8.2 MPa {{log#6}}.

> [conflict] **Size of the thrust edge.** Open item 1 quotes 0.6% {{log#9}}; §3 and the trade study quote 0.3% for rectangular blades {{log#3}} {{trade#bottom-line}}. Both are below the model's resolution {{!res}}.

## Motor and ESC

- Hobbywing C8030-160KV on both rotors, 12S; highest published torque 11.0 N·m at 7,032 rpm, 48 V, 201 A. Details on [Motor Selection](#/motor). {{log#10}}
- Thrust headroom 1.06–1.16× at FM 0.80 sizing, 1.39× at model FM. {{log#10}} {{!fm}}
- ESC (open): 12S (14S-rated part), about 150 A DC for minutes, about 170–200 A DC for seconds, rpm and current limiting, CAN telemetry. {{log#9}}

> [conflict] **Rotor spacing.** The baseline is 0.20 D {{trade#baseline}}; two C8030 motors back to back put the rotor planes about 0.28 D apart {{motor#revision-2}} {{log#10}}. The ducted model does not see spacing {{trade#part-3}}.

## Manufacturing

- **Flight blades (Dec 7): Bambu PPA-CF (carbon-filled polyphthalamide), FDM-printed on the team's Bambu Lab P1S, each blade with a metal root insert and a bonded carbon-rod spar.** Conditional on fatigue coupon tests of the printed material and the root joint, and a proof spin of every blade set at 7,200–9,000 rpm. Requirement: the best *printable* material, not the best overall; resin printing is not being explored for now. {{log#7}}
- Basis: practical pick, recommended tapered thick-root blade (taper 0.6, 16% → 9%), 10 kW per pod (about 4,900 rpm, tip speed about 133 m/s), solid section printed flat with filaments root to tip; spar and insert not included. Untwist is the centrifugal twisting moment against torsional stiffness; tip growth is ∫N/(EA) dr. Strength ratios use the along-filament strength. {{log#7}}

| Printable option | Where | Untwist top / bottom | Tip growth | Combined root stress / strength at 10 kW | At 9,000 rpm proof spin | Blades per aircraft (48) |
|---|---|---|---|---|---|---|
| **PPA-CF** | Bambu P1S (in-house) | **0.21° / 0.19°** | 0.06 mm | 0.08 / 0.11 | 0.26 / 0.37 | 1.76 kg |
| PET-CF | P1S | 0.55° / 0.49° | 0.15 mm | 0.18 / 0.24 | 0.60 / 0.84 | 1.82 kg |
| PETG HF (reference) | P1S | 1.42° / 1.27° | 0.40 mm | 0.39 / 0.53 | 1.31 / 1.82 (fails) | 1.80 kg |
| Continuous carbon in Onyx | Markforged (outside service) | 0.41° / 0.37° | 0.02 mm | 0.02 / 0.03 | 0.07 / 0.09 | 1.97 kg |
| Windform XT 2.0 (SLS CF-polyamide) | Service bureau | 0.25° / 0.22° | 0.07 mm | 0.15 / 0.21 | 0.50 / 0.71 | 1.55 kg |
| AlSi10Mg (laser powder bed) | Service bureau | 0.08° / 0.07° | 0.02 mm | 0.06 / 0.08 | 0.21 / 0.27 | 3.76 kg |
| Ti-6Al-4V (laser powder bed) | Service bureau | 0.07° / 0.07° | 0.02 mm | 0.03 / 0.03 | 0.10 / 0.12 | 6.24 kg |
| *Moulded carbon/epoxy, UD spar + ±45° skins (superseded choice)* | Moulded | 0.07° / 0.06° | 0.01 mm | — | — | 2.18 kg |

- Why PPA-CF: stiffest non-metal printable option (tip growth 0.06 mm is about 3% of the 1.9 mm tip gap), comfortable strength margins at 10 kW and at the proof spin, lighter than moulded carbon/epoxy (1.76 vs 2.18 kg of blades per aircraft), and printable in-house. Metal powder-bed blades are stiffer but 2–3.5× heavier; continuous carbon has the largest strength margin but twice the untwist. {{log#7}}
- Root pull-out with PPA-CF: about 2,190 N (490 lbf) per top blade and 950 N per bottom blade at 10 kW, inside the 520 lbf retention design value. {{log#7}} {{log#9}}
- Interlayer strength and fatigue life of printed PPA-CF at about 300,000 cycles per hour are not known, which is why the insert, spar, coupon tests and proof spins are conditions. Printing needs a hardened nozzle and hotend, an external spool (not the AMS) and a 0.4 mm nozzle. {{log#7}}
- {{superseded 2026-12-07}} Neither resin nor FDM printing is suitable for flight blades at this size and RPM.
- Resin (SLA/MSLA): best airfoil accuracy and surface; brittle, creeps, poor fatigue. Use for fit checks, low-speed aero tests, duct lips, fixtures, and for **printing moulds or master patterns**.
- FDM: anisotropic (weak between layers). Print blades flat so filaments run root to tip. Continuous carbon-fibre printing is the strongest printed option; carbon-filled nylon is acceptable for expendable full-RPM spin tests.
- {{superseded 2026-12-07}} **Flight blades: moulded carbon/epoxy**, using resin-printed moulds. Kept as the fallback if the PPA-CF blades fail the fatigue tests. {{log#7}}
- Spin-test safety: shielded, nobody in the rotor plane, proof-test every blade set at 1.2–1.5× the highest RPM it will see, check duct clearance after each run (1.9 mm tip gap).
- A 3-inch toothpick prop at 40,000 RPM sees about the same pull-out stress (15 MPa) as this rotor at 4,900 RPM, but small printed props do not test bending, fatigue or the size effect of flaws at this scale. (*Nov 27:* 15 MPa holds for carbon-filled nylon, ~1,200 kg/m³; carbon/epoxy at 1,550 kg/m³ gives about 20 MPa.)

Source: {{log#7}}

## CAD model

- Practical-pick **top rotor**: 4 blades, R 258.4 mm (diameter 516.8 mm), chord 59 → 36 mm, t/c 16% → 9%, pitch 25.5° at 75% R (56.8° root, 30.1° mid-span, 19.7° tip), NACA 4-digit sections (4% camber at 40%), stacked at quarter chord, CCW viewed from above, thrust toward +Z.
- One valid solid, 58.9 mm tall; exposed blade 68.8 g each in carbon/epoxy (matches the 68 g estimate).
- Hub is a placeholder: solid 51.7 mm radius × 58.9 mm cylinder with a 10 mm bore (≈ 770 g if solid carbon). It needs the motor's bolt pattern and shaft, and hollowing. *Nov 24, revision 2:* proposed motor is the Hobbywing C8030-160KV (Φ89.1 mm, 10 mm shaft; prop mount 4×M3 @ D20 + 8×M5 @ D30; motor mount 4×M5 @ D45; confirmed against Hobbywing's page Nov 27). It leaves about 7 mm of radial room inside the 103.4 mm hub. *Superseded:* U13 II (Φ100 mm, 15 mm shaft, 1.7 mm clearance).
- The macro builds a fixed solid: edit the parameters at its top and re-run.
  - Best-case top rotor: `THETA75 = 22.5`.
  - Practical-pick bottom rotor: `N_BLADES = 8`, `ROOT_CHORD = 40.0`, `TIP_CHORD = 24.0`, `THETA75 = 22.5`, `ROTATION = "CW"`.
  - Best-case bottom rotor: same but `THETA75 = 25.5`.

Source: {{log#8}} {{macro}}

> [conflict] **Root chord and pitch.** §8 lists chord 59 → 36 mm and 56.8° root pitch {{log#8}}; §6 and the macro give 60.1 mm root chord at the hub {{log#6}} {{macro}}. Note from building this site: 59.08 mm and 56.83° are the values at the first station the macro prints (r = 60.4 mm), not at the hub (51.7 mm).
