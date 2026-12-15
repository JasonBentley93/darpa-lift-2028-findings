# Dual-Rotor Ducted Fan Trade Study: 108 Configurations

> Public copy of the project document `claude/Dual-Rotor Ducted Fan Trade Study (108 cases).md`, updated Dec 14, 2026. Private links, local file paths and personal handles are removed.

Nov 18, 2026 · first-principles BEMT study for the DARPA Lift 2028 tilt-duct pod. *Re-run and corrected Nov 27 (see "Trade Study Verification Audit (Nov 27 2026)"): every model result below reproduced; corrections are marked. CFD check added Dec 7, 2026 (steady RANS of the 6 in sub-scale nacelle, design log section 13): see "CFD check (Dec 7, 2026)" after the validation table.*

## Bottom line

- **In this duct, how you split blade count, pitch and chord between the top and bottom rotor barely changes thrust or efficiency.** Across the 27 conventional/conventional cases, thrust at equal power varies by only 1.4%. Across all 108 cases it varies by about 4.2% (4.4% as first reported), and most of that comes from the toroidal penalty. These differences are smaller than the model's uncertainty, so no single parameter split clearly wins on aerodynamics.
- **What the split does change is the RPM ratio and torque balance.** At equal RPM, the natural torque imbalance ranges from −142% to +107%. The trimmed RPM ratio (bottom/top) ranges from 0.64 to 1.41. This decides whether both motors can be identical and run at the same operating point, and whether the lower rotor stalls at the hub.
- **Best case for thrust, efficiency and the combined score (same case for all three): A, top < bottom blades, top < bottom pitch, top > bottom chord.** Top rotor: 4 blades, 22.5°, 43.4 mm chord. Bottom rotor: 8 blades, 25.5°, 28.9 mm chord. It gives 87.1 lbf at 10 kW shaft, 7.21 kW shaft to hover at 70 lbf, duct-referenced FM 0.711 and 0.635 kW unloaded. It wins by only 0.3% over the next nine cases.
- **Practical pick: A, top < bottom blades, top > bottom pitch, top > bottom chord.** Top: 4 blades, 25.5°, 43.4 mm. Bottom: 8 blades, 22.5°, 28.9 mm. It is 0.3% below the best, but it trims at an RPM ratio of 0.987 with almost no natural torque imbalance (−5%). Both motors can be the same part at the same RPM.
  - *Dec 7, CFD at 6 in scale:* at the model's trimmed speeds the CFD top rotor makes 11% more thrust and 22% more torque than the model, and the bottom rotor 22% less thrust. If that holds at full size, torque balance needs the bottom rotor faster than the top (rough estimate k ≈ 1.05–1.10, not 0.987). The split between rotors is the least certain model output; the stand's measured trim ratio decides it. *Dec 14:* 3D CFD with the v7 stand rotors (thin trailing edge, design log section 13) narrows the top rotor's torque excess to 12% and the rough estimate to k ≈ 1.045. The first stand campaign measures it directly (design log section 16, runs 1.1 and 2.3).
- **Toroidal rotors don't pay off inside a duct.** Their main benefit, removing the tip vortex, is already mostly provided by a tight tip gap. Their extra drag and interference losses remain. The nominal penalty is 1–2.5% thrust at equal power. The pessimistic case, which matches the one quantitative toroidal dataset found, costs up to about 15% for toroidal/toroidal (13% for the best toroidal/toroidal case). No published data exists for toroidal rotors in a duct or in a coaxial stack.
  - *Superseded Nov 27:* "costs up to 13% for toroidal/toroidal" (that figure was the best D case, not the worst).
- **Duct geometry matters far more than the rotor split.** In the model, lip radius 0.03D → 0.13D raises duct FM from 0.67 to 0.73 (+9%), and tip gap 3% R → 0.3% R raises it from 0.63 to 0.74 (+19%).
  - *Dec 7, CFD at 6 in scale:* the lip effect is about three times the model's. A 0.03 D lip costs +15.8% power at equal thrust against the 0.07 D baseline (model +5.6%), because the flow separates inside the lip and duct thrust falls 23%. A 2% R tip gap costs +4.4% (model +6.8%). Treat the model's lip sensitivity as a lower bound and do not go below 0.07 D.
- **Absolute power is uncertain.** At 280 lb, the model's hover power (28.9 kW shaft for four pods) is about 24% below the FM 0.80 sizing assumption (38.0 kW shaft; 43.2 kW electrical). Against the one ducted-coaxial dataset found, the model over-predicted FM by 34%. **Keep the verified-findings doc's FM 0.80 assumption (open-rotor reference) for sizing until bench data exists.**
  - *Superseded Nov 27:* "28.8 kW shaft … about 25% below the project's sizing assumption", which compared against 42.1 kW electrical at 275 lb.

## Part 1: Physics background

**How the upper rotor's wake affects the lower rotor.** In an open coaxial rotor, the upper wake contracts to about 0.8–0.9 R and speeds up before it reaches the lower rotor. The inner part of the lower rotor therefore works in a stream already moving downward: its inflow angle rises, its effective angle of attack falls, and it needs more pitch or RPM for the same thrust. That lost induced efficiency is the coaxial "interference" penalty. Cameron et al. measured 49% more induced power on the lower rotor and 18% more on the upper rotor than on an isolated rotor. **Inside a constant-area duct this changes in kind.** Continuity forces both rotors to pass the same axial velocity, so there is no contracted, faster slipstream. The two rotors act like two stages of an axial fan, sharing one pressure rise. The main remaining interaction is **swirl**. The upper rotor leaves swirl in its rotation direction. The counter-rotating lower rotor sees it as extra tangential velocity (Ωr + u_θ), which raises the lower rotor's angle of attack and torque. In return, the lower rotor removes the swirl, recovering energy a single rotor would lose. In the model, the residual exit swirl loss is only 2–16 W out of about 7 kW. The costs are a lower rotor that is more heavily loaded at equal RPM (−24% torque imbalance in the symmetric case) and that tends to stall near the hub.

**How the duct changes thrust and efficiency.**
- *Duct thrust share:* an ideal duct with exit area ratio σ = 1 carries 50% of the thrust on the inlet lip as suction. In general the rotor share is 1/(2σ), plus whatever rotor thrust is needed to overcome losses.
- *Diffuser / exit area ratio:* ideal thrust at fixed power scales as (2σ ρ A P²)^(1/3). A diffusing exit (σ ≈ 1.1–1.2, about 5–7° half-angle) raises thrust per unit power, but too much diffusion separates.
- *Tip clearance:* leakage over the tip restores the tip vortex the duct is meant to suppress. Li et al. found gaps of 1.5% R or less clearly beneficial. In this model, going from 3% R to 0.3% R adds 19% to FM.
- *Inlet lip shape:* lip suction needs attached flow around the lip. A sharp lip separates, losing total pressure and lip thrust. Pereira's best shroud used a 13% lip radius. *Dec 7:* CFD of the 6 in nacelle shows exactly this: with a 0.03 D lip a strip of reversed flow runs down the inside wall from the lip to the top rotor's tips; the 0.07 D lip stays attached.

**Blade count, pitch and chord.**
- *Single rotor:* thrust ≈ ½ρ(ΩR)²·A·σ·C_L-ish, so at fixed RPM thrust rises with solidity σ = Bc/(πR), whether from more blades or more chord. Pitch sets the operating C_L. Best FM comes from running each section near its best lift-to-drag ratio, which means higher pitch and lower RPM until stall approaches; the baseline pitch sweep confirms this. More blades at equal solidity reduce tip loss slightly, which matters less in a duct.
- *Stacked pair:* at fixed total power and torque balance, moving solidity or pitch from one rotor to the other mostly shifts **which rotor does the work and at what RPM**, not the total ideal power. The momentum ideal for the pair depends only on total thrust, area and σ. Second-order effects are profile power (tip speed cubed times drag) and stall margin. The lower rotor, already more heavily loaded by the incoming swirl, benefits from **less pitch or the same solidity at lower RPM**.

**Toroidal versus conventional rotors.** A toroidal rotor joins pairs of blade segments at the tip, so there is no free tip vortex. That is why toroidal propellers are reported to be quieter. Aerodynamically:
- it reduces tip loss, like a box wing;
- the two segments of a loop interfere, like a tandem or biplane;
- the swept segments and the tip bend add wetted area and junction drag;
- the outer bend carries little lift.

The published evidence conflicts. MIT Lincoln Lab reports thrust comparable to conventional props at similar power. Eng (2026) measured about half the thrust per watt at hover thrust. No first-principles model of the loop geometry is validated. Here it is a BEMT with four assumed correction factors, run with an optimistic and a pessimistic band. **Treat every toroidal result as low confidence.**

## Part 3: Method

**Why this approach:** The 108-case sweep needs thousands of rotor solutions with a torque-balance trim for each. Annular BEMT solves in under a second, captures the leading effects (blade loading, stall, Reynolds and Mach effects, swirl coupling, duct momentum) and can be calibrated against data. CFD is justified only for the effects listed below, and only for the few candidates that survive.

**Model** (`coax_duct_model.py`):
- **Ducted BEMT:** per annulus, both rotors share axial velocity v. The sum of the blade-element static pressure jumps equals ½ρw² + K·½ρv², with w = v/σ_eff. Total thrust is Σ ρvw dA, and duct thrust is total minus rotor thrust.
- **Swirl:** the upper rotor's swirl follows from its torque (angular momentum) and adds to the lower rotor's tangential velocity. Residual exit swirl is lost.
- **Losses:** Prandtl tip loss blended toward zero as the tip gap closes, inlet-lip loss from a pipe-entrance table scaled by a calibrated factor, diffuser effectiveness 0.85, and friction K = 0.02.
- **Induced-loss calibration:** a factor (κ_x = 1.33) for the non-ideal induced loss BEMT misses. It is fitted to one Cameron data point and blended down in the duct by the same tip-gap blend.
- **Trim:** fixed-pitch rotors trimmed by differential RPM to Q_top = Q_bottom. Each case is solved at:
  - 10 kW shaft power;
  - 70 lbf loaded hover;
  - 13.75 lbf unloaded hover;
  - equal RPM, to get the natural torque imbalance.
- **Open-rotor mode** (validation only): Landgrebe wake contraction and continuity for the lower rotor, and actuator-disk upstream induction for the upper rotor.

**What it can't capture:**
- Unsteady blade-passage and wake impingement: thrust pulsation, vibration and noise. The CSV's `blade_passage_coincidence_gcd` column is a proxy only.
- **Rotor spacing inside the duct.** It has no effect in the ducted model, although Li et al. found that it shifts leakage losses.
- Radial equilibrium and radial flow.
- Cascade effects at high hub solidity.
- A duct thrust share that depends on rotor loading. In the model it is fixed by duct geometry at 48%. (*Dec 7:* CFD gives 0.490 for the baseline duct, 0.457 with a 2% R tip gap and 0.399 with a 0.03 D lip; in the model the share does not move with tip gap.)
- Lip separation physics, beyond the calibrated loss. (*Dec 7:* CFD shows this is the model's largest duct error: about 3× the model's penalty for a 0.03 D lip.)
- Rotational stall delay.
- Forward, edgewise or crosswind flight; transition; ground effect.
- For toroidal rotors: the real loop geometry, segment-to-segment wake interaction, tip-bend flow inside a duct and the gap between loop and duct wall. These are represented only by assumed factors.

## Baseline (editable in `BASE` at the top of the model)

| Item | Value | Reason |
|---|---|---|
| Mission load | 225 lb payload + 55 lb aircraft = 280 lb; 4 pods → **70 lbf (311 N) per pod**; unloaded 13.75 lbf (61 N) | Fixed constraints. Note: the verified-findings doc sizes at 275 lb (220 lb rule minimum); at 280 lb, FM 0.80 hover power is 2.7% higher. |
| Duct inner diameter | 20.5 in (0.521 m) | Project baseline, best mass range in the verified-findings doc |
| Tip gap | 0.75% R (≈1.9 mm) | Verified-findings doc: under about 1% R |
| Hub / centre body | 0.20 R | Motor |
| Exit area ratio | σ = 1.10, diffuser effectiveness 0.85 | Verified-findings doc range 1.08–1.18 |
| Inlet lip radius | 0.07 D | Verified-findings doc compromise |
| Rotor spacing | 0.20 D (counter-rotating) | Li et al. optimum H/R 0.40. Not used by the ducted model. |
| Airfoil | Generic cambered section (NACA 4412 / Clark-Y class): cl_α 5.7/rad, α₀ −4°, cl_max 1.35, cd₀ 0.0095 at Re 1e6, Re and Mach corrections | No airfoil chosen yet |
| Twist | Helical (constant geometric pitch) | Near-ideal for uniform axial inflow in a duct |
| Equal-power point | **10 kW shaft per pod** | Near the hover level, so thrust margin is visible |
| Base rotor | 6 blades, chord 0.14 R = 36.2 mm (σ = 0.27 per rotor), θ₇₅ = 24° | 24° is just below the onset of bottom-rotor stall in a pitch sweep. Higher pitch gives slightly better FM but stalls the hub. |
| Air | ISA sea level, ρ = 1.225 kg/m³ | At 5,000 ft density altitude, power rises about 8% |

**How each relationship maps to values** (top / bottom; totals held constant):

| Parameter | equal | top > bottom | top < bottom |
|---|---|---|---|
| Blade count* | 6 / 6 | 8 / 4 | 4 / 8 |
| Pitch θ₇₅ | 24.0° / 24.0° | 25.5° / 22.5° | 22.5° / 25.5° |
| Chord | 36.2 / 36.2 mm | 43.4 / 28.9 mm (±20%) | 28.9 / 43.4 mm |

*For toroidal rotors, blade count means blade **segments**, so solidity matches: 6 segments = 3 loops. Toroidal factors (nominal / optimistic / pessimistic):
- tip-loss recovery: 0.70 / 0.90 / 0.50
- segment interference lift loss: 12% / 5% / 20%
- drag factor: 1.30 / 1.10 / 2.45
- low-lift tip bend: 10% / 7% / 13% of R

The pessimistic drag factor is set so the model reproduces the Eng (2026) toroidal measurement.

## Part 4: Results

**Top cases (combined score = 0.4 thrust + 0.4 hover FM + 0.2 unloaded power, each normalized to the best; weights set by `--w-thrust --w-eff --w-unloaded`):**

| Rank | Case | Top / bottom (blades, θ₇₅, chord) | Thrust at 10 kW | Hover power | FM (duct-ref.) | Unloaded power | RPM ratio (bottom/top) | Confidence |
|---|---|---|---|---|---|---|---|---|
| 1 | A-top<bot-top<bot-top>bot | 4, 22.5°, 43.4 / 8, 25.5°, 28.9 | 87.1 lbf | 7.21 kW | 0.711 | 0.635 kW | 0.78 | medium |
| 2 | A-top<bot-eq-top>bot | 4, 24°, 43.4 / 8, 24°, 28.9 | 87.1 | 7.22 | 0.711 | 0.635 | 0.88 | medium |
| 3 | A-top>bot-eq-top<bot | 8, 24°, 28.9 / 4, 24°, 43.4 | 87.1 | 7.22 | 0.711 | 0.636 | 1.01 | low (bottom 8% stalled) |
| 4 | A-top<bot-top<bot-eq | 4, 22.5° / 8, 25.5°, 36.2 | 87.0 | 7.23 | 0.710 | 0.636 | 0.72 | medium |
| 5 | A-eq-top<bot-top<bot | 6, 22.5°, 28.9 / 6, 25.5°, 43.4 | 87.0 | 7.23 | 0.710 | 0.636 | 0.77 | medium |
| 12 | **A-top<bot-top>bot-top>bot (practical pick)** | 4, 25.5°, 43.4 / 8, 22.5°, 28.9 | 86.9 | 7.24 | 0.709 | 0.636 | **0.987** | medium |
| 108 | D-top>bot-top<bot-top>bot | toroidal/toroidal | 83.5 | 7.70 | 0.666 | 0.688 | 1.11 | low |

Rank 1 is best for thrust, efficiency and the combined score; it is the same case under each objective with these weights. Ranks 1–10 are within 0.3% of each other: the model can't separate them. The practical pick is rank 12 on the combined score and rank 13 on thrust alone.

**Why they win:**
- **Load moved toward the bottom rotor wins, slightly.** The winners put more blades or more pitch on the bottom (or the same) and let the bottom rotor run slower. The bottom rotor gets "free" tangential velocity from the upper rotor's swirl, so it makes its thrust at lower tip speed. Profile power scales with tip speed cubed, so total profile loss falls.
- **Wide, few blades on top run at a higher operating C_L,** closer to the airfoil's best lift-to-drag ratio.
- **The losers stall the bottom rotor.** Bottom pitch equal to or above the top's, while the bottom also has to run fast, pushes its hub sections past stall. Up to 44% of the span stalls in the worst toroidal cases. Its effective angle of attack is already raised by the counter-swirl.
- **The practical pick** offsets the bottom rotor's extra solidity with 3° less pitch. Its torque then matches the top's at almost the same RPM, for 0.3% less thrust.

**Key trends:**
1. **Configuration:** mean thrust at 10 kW is 86.8 lbf for A, 85.9 for B and C, and 84.8 for D (nominal). Mean hover power is 7.25 / 7.37 / 7.36 / 7.51 kW.
2. **Toroidal bands, best case of each configuration** (optimistic / nominal / pessimistic thrust at 10 kW): B 386.6 / 384.3 / 371.6 N; C 386.3 / 383.7 / 371.4 N; D 385.4 / 379.4 / 336.6 N. The best A case gives 387.6 N. **Even in the optimistic band, toroidal rotors at best only match conventional ones in this duct.** The worst pessimistic toroidal/toroidal case is about 15% below the best A case.
3. **Main effects within A** (mean thrust at 10 kW): blade count equal ≈ top<bottom > top>bottom (−0.3%); pitch equal > top<bottom > top>bottom (−0.1%); chord top<bottom ≈ equal > top>bottom (−0.2%).
4. **Torque and motors:** torque per rotor is 9.2–10.0 N·m at 10 kW. Higher pitch means lower RPM and higher torque, and the verified-findings doc shows motor mass scales with torque.
5. **Unloaded leg:** 0.64–0.69 kW per pod, duct-referenced FM ≈ 0.65–0.70. The ranking matches the loaded leg (rank correlation 0.98), so no case trades loaded against unloaded performance.
6. **Physics checks pass for all 108 cases:** duct-referenced FM < 1, power ≥ ideal ducted momentum power, trim residual ≤ 1e-4. Thrust scales with RPM^2.03 and power with RPM^3.03 at fixed pitch; the small excess over 2 and 3 comes from Reynolds-number effects.

**Mission context:**
- At the model's FM, four-pod hover is 28.9 kW shaft (about 32.9 kW electrical at 0.88 drivetrain efficiency), against 38.0 kW shaft / 43.2 kW electrical at open-reference FM 0.80 and 280 lb. (The verified-findings doc's 42.1 kW is electrical at 275 lb.)
- The model gives open-reference FM 1.05, but it over-predicted the only ducted-coaxial FM dataset by 34%. **Use 0.80 for sizing.**
- This static study doesn't depend on the course geometry. If the 2028 course reuses 2026's lane, the 8 nm loaded leg is about 24 out-and-back laps, i.e. about 48 one-way legs and 48 tight 180° turns, plus about 12 legs unloaded. The pods then spend much of the mission in hover and low-speed flight, so static FM matters more. Edgewise performance during turns is not modelled. DARPA calls the 2028 course "a new course design", so the lane may change.
  - *Superseded Nov 27:* "about 24 tight 180° turns".

## Validation

Two constants were fitted, each to **one** published point (marked). Every other row is a prediction. All rows reproduced Nov 27.

| Source | Quantity | Measured | Model | Error |
|---|---|---|---|---|
| Cameron 2016 (2.03 m coaxial) | FM, 2-blade isolated, C_T 0.004 (calibration) | 0.537† | 0.537 | 0% |
| Cameron 2016 | FM, 4-blade isolated, C_T 0.008 | 0.587† | 0.571 | −2.7% |
| Cameron 2016 | FM, coaxial torque-balanced, C_T 0.008 | 0.616† | 0.606 | −1.7% |
| Cameron 2016 | Upper-rotor thrust share at torque balance | 53.8% | 55.5% | +3.1% |
| Cameron 2016 | Coaxial / 4-blade power at C_T 0.008 | 0.953† | 0.944 | −1.0% |
| Li 2023 (380 mm ducted coaxial) | Ducted / open thrust, 600 W (calibration) | 1.20 | 1.20 | 0% |
| Li 2023 | Duct thrust share (peak value) | 53% | 42.9% | −19% |
| Li 2023 | Ducted coaxial peak FM | 0.61 | 0.815 | **+34%** |
| Li 2023 | Ducted coaxial / open coaxial FM | 1.12 | 1.16 | +3.3% |
| Li 2023 | Lower-rotor share, open coaxial, H/R 0.40 | 45.1% | 40.2% | −11% |
| Li 2023 | Coaxial thrust / 2 × single rotor | ≈0.85 | 0.78 | −8% |
| Eng 2026 (toroidal) | Hover power, conventional 254 mm | 65.0 W | 67.0 W | +3.1% |
| Eng 2026 | Hover power, tritoroidal 200 mm, nominal | 120.6 W | 95.3 W | **−21%** |
| Eng 2026 | Same, optimistic / pessimistic band | 120.6 W | 90.8 / 120.6 W | −25% / 0% (set) |
| Eng 2026 | Toroidal / conventional thrust per watt | 0.54 | 0.70 | +30% |
| Physics | Thrust / power exponents in RPM | 2 / 3 | 2.03 / 3.03 | +1.4% / +1.1% |

† Derived from Cameron's published power-fit coefficients (C_P = κC_T^1.5/√2 + C_P0) at the stated C_T; Cameron reports no FM values directly.

Trend checks against Pereira (2008) and Li (2023) both match: a larger lip radius and a smaller tip gap improve performance.

**Reading the errors:**
- The coaxial interaction physics is good: Cameron's 4-blade, coaxial and thrust-sharing points are within 1–3% of measured, out of sample.
- **The absolute ducted FM is not validated.** The +34% miss against Li is probably mostly low-Reynolds-number airfoil drag (Re of about 1–3 × 10⁵, where the simple Re scaling is optimistic). It could also come from Li's FM definition, which isn't stated. Either way, the error can't be ruled out at our scale.
- Relative effects (ducted versus open) are within about 3%.
- For toroidal rotors, the nominal model is 21% optimistic against the only quantitative dataset, which is why the pessimistic band is set to it.
- Toroidal data also conflict: Eng's comparison mixes diameters (200 mm vs 254 mm), and the paper has internal inconsistencies.

### CFD check (Dec 7, 2026)

Not validation data: a model-to-model check at the 6 in sub-scale stand (s = 0.293, Reynolds number 55–83k), with OpenFOAM 12 (steady RANS, k-ω SST, multiple reference frame rotors, 1.8–2.1 M cells, no mesh-independence study). Rotors A (top) and B (bottom), the practical pick scaled, at the model's torque-balanced loaded-hover-equivalent speeds (15,230 / 15,016.8 rpm). Details in the design log, section 13.

| Duct | Thrust, CFD / model | Duct share, CFD / model | Shaft power, CFD / model | Power at equal thrust vs baseline, CFD / model |
|---|---|---|---|---|
| Baseline (lip 0.07 D, gap 0.75% R, σ 1.10) | 25.63 / 26.66 N | 0.490 / 0.481 | 640 / 638 W | — |
| Tip gap 2% R | 25.09 / 26.20 N | 0.457 / 0.481 | 647 / 664 W | +4.4% / +6.8% |
| Lip 0.03 D | 24.17 / 26.14 N | 0.399 / 0.451 | 678 / 654 W | **+15.8% / +5.6%** |

- Total thrust and power agree within about 4% for the baseline and the tip-gap duct; the baseline duct share agrees. This says the two methods are consistent; it does not validate absolute FM (both are fully turbulent, and the +34% miss against Li remains). Keep FM 0.80 for sizing.
- The lip-loss calibration (one point) underestimates a sharp lip by about 3×.
- The rotor split is off: CFD top / bottom thrust 7.66 / 5.43 N against the model's 6.88 / 6.95 N, and torque 0.222 / 0.182 N·m against 0.201 / 0.201 N·m.

## How much to trust it

- **Confidence column:**
  - *medium* (12 cases): conventional/conventional with less than 5% of span stalled.
  - *low* (96 cases): all 81 toroidal cases, plus 15 conventional cases with more than 5% stall, where BEMT's post-stall model is unreliable.
  - *high:* none. No ducted coaxial data exists at this scale, and the absolute FM miss is 34%.
- **Trust:** the direction of the torque-balance and RPM-ratio results, the swirl-recovery argument, the conclusion that duct geometry dominates rotor split (*Dec 7:* CFD strengthens it), and the finding that the toroidal benefit is weak inside a duct.
- **Don't trust:** absolute power to better than about ±30%, or any ranking among cases within 2% of each other. *Dec 7:* also not the size of the lip penalty (CFD about 3× larger for a 0.03 D lip) or the thrust and torque split between top and bottom rotor (CFD differs by 11–22%).
- **Check with CFD** (unsteady RANS or LES of the top 2–3 conventional cases and one toroidal-bottom case): lower-rotor hub stall and radial flow, duct lip separation and real duct thrust share, the effect of rotor spacing, loop-to-duct flow for toroidal rotors, and blade-passage thrust pulsation.
  - *Dec 7: partly done* at 6 in scale with steady RANS for the practical pick only: duct lip separation and real duct thrust share are covered for three ducts (above). Still open: full-size Reynolds number, unsteady effects, hub stall, spacing, toroidal rotors, other rotor pairs.
  - *Dec 14:* the same steady RANS with the printable stand rotors (design log section 13): root fillets cost nothing measurable, and a thin trailing edge needs 3.5% less power than a 3.5%-of-chord one.
- *Dec 14:* the first 6 in stand campaign (design log section 16) tests, at stand scale:
  - bench test 4: lips 0.03 / 0.07 / 0.13 D and a 2% R gap;
  - part of bench test 2: the speed ratio that balances torque, for six pairs;
  - one conventional-against-toroidal pair (E/E).

## Bench tests that would confirm the top results

1. **Single 20.5 in ducted rotor, base geometry.** Measure rotor and duct thrust separately (separate load cells), torque and RPM. This anchors absolute FM and duct share at full-scale Reynolds number and replaces the 0.80 assumption.
2. **Symmetric coaxial (6/6, 24°, 36 mm) at equal RPM.** Measure the natural torque imbalance (model: lower rotor torque higher, −24%) and the RPM ratio needed to trim (model: 0.94).
3. **Back-to-back at 10 kW: rank 1, practical pick, symmetric, and a worst conventional case.** If the measured spread is above about 3%, the model is missing physics such as stall or spacing.
4. **Lip radius (0.04 / 0.07 / 0.12 D) and tip gap (0.5 / 1 / 2% R) sweep.** These are the biggest levers in the model. *Dec 7:* CFD makes the lip the biggest single lever (0.03 D: +15.8% power); the 6 in stand has 0.03 / 0.07 / 0.13 D lips and a 2% R gap core.
5. **Conventional versus toroidal bottom rotor at equal solidity, in the duct (best B case).** This decides whether toroidal rotors stay in the trade at all. Measure noise too, since that is their real advantage.
6. **Rotor spacing sweep (0.1 / 0.2 / 0.3 D).** The model is blind to spacing.
7. **Coprime blade counts (for example 5/7) versus 4/8 and 6/6.** Measure thrust pulsation, vibration and tonal noise.
8. **Unloaded point (61 N) and thermal runs at the 70 lbf hover current: 20 s (straight course) and about 15 min (lane course, if the 2026 lane is reused).** Check low-load efficiency, plus ESC and motor temperature.
9. **Crosswind at about 25 mph** (the lane-course turn speed in the verified-findings doc). Measure momentum drag and pitching moment, which this static study doesn't cover.

## Files and re-running

- `coax_duct_model.py`: model. Run `python3 coax_duct_model.py`. Change the weights with `--w-thrust 0.5 --w-eff 0.3 --w-unloaded 0.2`. Change inputs with `--set P0_shaft_W=12000`, or edit `BASE` and the toroidal factors at the top of the file.
- `validation.py`: calibration plus validation suite. Run `python3 coax_duct_model.py --validate`; it writes `validation_results.csv`.
- `coax_duct_cases.csv`: 108 rows. Columns include configuration, parameter values, thrust at 10 kW, top/bottom/duct thrust shares, RPMs, torque, thrust per power, both FM definitions, natural torque imbalance at equal RPM, loaded and unloaded hover power and FM, tip Mach, stall fraction, C_T/σ, exit swirl loss, toroidal optimistic/pessimistic thrust and power, scores, ranks, physics-check flags and confidence.
- FM definitions: *open-referenced* = T^1.5 / (P·√(2ρA)); this can exceed 1 for a duct. *Duct-referenced* = T^1.5 / (P·√(4ρAσ)); this must be below 1.

## Sources

- Cameron, Karpatne, Sirohi, "Performance of a Mach-Scale Coaxial Counter-Rotating Rotor in Hover," J. Aircraft 53(3), 2016: https://sites.utexas.edu/sirohi/files/2017/07/031_cameron16_joa.pdf
- Li, Chen, Jia, "Experimental Investigation on Hover Performance of a Ducted Coaxial-Rotor UAV," Sensors 23(14):6413, 2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC10386733/
- "Comparative Study on the Performance of a Conventional Two-Blade and a Three-Blade Toroidal Propeller for UAVs," Eng 7(1):42, 2026: https://www.mdpi.com/2673-4117/7/1/42
- Pereira, "Hover and Wind-Tunnel Testing of Shrouded Rotors for Improved MAV Design," PhD thesis, U. Maryland, 2008: https://drum.lib.umd.edu/handle/1903/8752
- Lim, McAlister, Johnson, "Hover Performance Correlation for Full-Scale and Model-Scale Coaxial Rotors," JAHS 54, 2009 (Harrington rotor context): https://rotorcraft.arc.nasa.gov/Publications/files/Lim_JAHS2009.pdf
- MIT Lincoln Laboratory toroidal propeller coverage (qualitative only): https://newatlas.com/aircraft/toroidal-quiet-propellers/
- Ideal ducted-rotor thrust share of 1/2: NLR ERF paper citing Johnson: https://dspace-erf.nlr.nl/bitstreams/476c1eba-9409-4769-aab1-414442ba2c20/download
- Lip-loss proxy: standard pipe-entrance loss coefficients versus rounding (Crane TP-410 style table). An engineering assumption, scaled by calibration; not validation data.
- Project: "DARPA Lift 2028 Tilt-Duct Study Verified Findings" (baseline diameter, tip gap, σ, lip radius, power assumptions)
- Project: "Trade Study Verification Audit (Nov 27 2026)"
