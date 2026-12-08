# Quad tilt-duct heavy-lift drone

```infobox
{
  "title": "Quad tilt-duct heavy-lift drone",
  "image": "assets/img/cfd/duct_velocity_magnitude_D0_G2_L1.png",
  "caption": "CFD sections through three versions of the 6 in sub-scale propulsion pod",
  "sections": [
    {"head": "General", "rows": [
      ["Role", "Heavy-lift eVTOL drone"],
      ["Competition", "DARPA Lift Challenge 2028"],
      ["Status", "Design and sub-scale testing"],
      ["Configuration", "Quad tilt-duct, four ducted coaxial pods"]
    ]},
    {"head": "Mission", "rows": [
      ["Payload", "225 lb (102 kg)"],
      ["Loaded leg", "8 nmi"],
      ["Unloaded leg", "2 nmi"],
      ["Aircraft weight limit", "55 lb (24.9 kg)"]
    ]},
    {"head": "Propulsion", "rows": [
      ["Duct", "20.5 in (0.521 m) inner diameter"],
      ["Rotors per pod", "4-blade top, 8-blade bottom, counter-rotating"],
      ["Motors", "8 × Hobbywing C8030-160KV, 12S"],
      ["Hover power", "43.2 kW electrical"],
      ["Blades", "Printed PPA-CF, metal root insert"]
    ]},
    {"head": "Estimates", "rows": [
      ["Aircraft weight", "About 69.5 lb (31.5 kg)"],
      ["Mission energy", "1.37 kWh straight course; about 8 kWh on the 2026 lane"]
    ]}
  ]
}
```

The **quad tilt-duct heavy-lift drone** is a design for an entry in the DARPA Lift Challenge 2028, a competition scored on the ratio of payload to aircraft weight.{{>mission#scoring-and-other-dlc-1-rules}} The aircraft must carry a 225 lb payload over 8 nautical miles and then fly 2 nautical miles empty, while weighing 55 lb or less.{{>mission#the-two-legs}} It lifts off on four ducted fans pointing upward, tilts them forward for cruise, and uses its pylons as wings.{{>vehicle#layout}}

The design is at the analysis and sub-scale testing stage. Its estimated weight is about 69.5 lb, roughly 14 lb over the limit,{{>vehicle#does-it-close-under-55-lb}} and its energy need depends on the 2028 course, which DARPA has not yet published.{{>mission#course}}

## Background

DARPA's Lift Challenge rewards the highest payload-to-weight ratio over a set distance.{{>mission#scoring-and-other-dlc-1-rules}} The 2026 event was won by a conventional electric helicopter carrying 112.4 lb on a 29.3 lb airframe, a ratio of 3.84:1; no team reached 4:1.{{>mission#2026-results}} The 2028 event doubles the minimum payload to 220 lb and extends the course to 10 nautical miles, 8 loaded and 2 unloaded.{{>mission#rules-baseline}}

The team's design point is a 225 lb payload, for a gross weight of 280 lb and a hover thrust of 70 lbf (311 N) per pod.{{>mission#design-load-and-gross-weight}}{{!gross}}

## Design

### Layout

Four propulsion pods sit at the corners of a quadcopter layout. For takeoff and landing they point upward; in cruise they rotate 90° so their thrust points forward, and the airfoil-shaped pylons carry part of the weight.{{>vehicle#layout}} A wing of about 2.0–2.5 m² is needed to cruise at 75–80 mph.{{>vehicle#wing-and-cruise}}

### Propulsion pods

Each pod is a 20.5 in duct holding two counter-rotating rotors. The duct has a rounded inlet lip of 0.07 duct diameters, a slightly flared exit and a 1.9 mm gap at the blade tips.{{>pod-baseline#geometry-and-loads}}

A study of 108 rotor pairings found that splitting blade count, pitch and chord between the two rotors changes thrust by less than 1.4%.{{>rotor-trade#bottom-line}} The chosen pair, a 4-blade top rotor at 25.5° and an 8-blade bottom rotor at 22.5°, gives up 0.3% of thrust against the best case so that both rotors run at almost the same speed and torque on identical motors.{{>pod-baseline#rotor-pair}} Toroidal (looped) rotors were rejected because the duct already provides most of their benefit.{{>rotor-trade#bottom-line}}

The duct's shape matters far more than the rotors'. Tip gap and inlet lip are the largest levers on efficiency.{{>pod-baseline#what-drives-performance}} Simulation of a scale model showed that a sharp lip lets the flow separate and costs about 16% more power, so the lip is kept at 0.07 diameters or larger.{{>test-stand#cfd-of-the-nacelle-dec-6-7}}

### Motors

Both rotors in each pod use a Hobbywing C8030-160KV motor on a 12-cell battery bus.{{>motor#proposed-motor}} It is the strongest stock motor that fits inside the duct's centre body, with a maximum of 11.0 N·m against a hover need of 9.5–10.4 N·m per rotor.{{>motor#requirement-per-rotor}}{{!fm}} Eight of them weigh 8.9 kg, 2.3 kg more than the original budget.{{>motor#packaging-and-mass}}

### Blades

The blades taper to 60% of their root chord at the tip and thin from 16% to 9% of chord. The taper hardly changes thrust but cuts blade stress three- to eightfold.{{>pod-baseline#blade-shape}} Flight blades are printed in carbon-filled polyphthalamide (PPA-CF), each with a metal root insert and a bonded carbon spar; the 48 blades weigh 1.76 kg in total.{{>pod-baseline#manufacturing}}

## Performance

### Hover power

Hovering at 280 lb takes 38.0 kW at the rotor shafts, or 43.2 kW from the battery.{{>pod-baseline#operating-points-practical-pick}}{{!fm}} The rotor model predicts about a quarter less,{{>rotor-trade#bottom-line}} but over-predicted the only comparable published test by 34%.{{>rotor-trade#validation}}

### Energy and course

On a straight course the full mission needs 1.37 kWh, or 1.65 kWh with reserve.{{>vehicle#duct-diameter-power-and-energy}} If the 2026 lane is reused, the loaded leg becomes about 48 short legs with tight turns: energy rises to about 8 kWh and the battery to about 46 kg.{{>mission#energy-for-both-legs}}{{!course}} Each 15 m turn at 25 mph needs about 1.21 times hover thrust.{{>mission#energy-for-both-legs}}

### Weight

With ducts, motors, battery and a 7.5 kg remainder of aircraft, the design comes to about 69.5 lb at 20.5 in, or 74.6 lb with the chosen motors.{{>vehicle#duct-diameter-mass-budget}}{{>motor#packaging-and-mass}} The ducted layout is lightest between 17 and 20 in, at about 69 lb.{{>vehicle#duct-diameter-mass-budget}} Four open tilt rotors of 32–40 in come to about 54 lb, under the limit.{{>vehicle#does-it-close-under-55-lb}}

## Testing

### Sub-scale stand

A 6 in model of one pod (0.29 scale) runs at full-size tip speed on a static load-cell stand.{{>test-stand#scale-and-operating-points}} It is designed to compare 5 rotor designs in 25 pairings with 6 duct variants, 150 configurations in all,{{>test-stand#nacelle-and-duct-variants}} using two Hobbywing XRotor 2807 motors and printed rotors and ducts.{{>test-stand#motor-and-controller}}

### Simulation

Computational fluid dynamics (CFD) of the 6 in pod matched the rotor model's total thrust within 4% for the baseline duct.{{>test-stand#cfd-of-the-nacelle-dec-6-7}} It found the sharp-lip penalty about three times the model's (15.8% against 5.6%) and a larger share of the load on the top rotor.{{>rotor-trade#cfd-check-dec-7}}

![Flow at the inlet lip of three duct versions](assets/img/cfd/lip_axial_velocity_D0_G2_L1.png)

Flow at the inlet lip of the baseline duct (left), a wider tip gap (centre) and a sharp lip (right); red marks flow reversing along the sharp lip.{{>test-stand#cfd-images-dec-7}}

## Open questions

- The 2028 course geometry, which decides whether a wing helps and what sizes the battery.{{>open-items#decisions-waiting}}
- A full-size bench test of one ducted rotor, to measure hover efficiency and motor torque.{{>motor#bench-decision-gate}}
- The thrust margin needed for gusts and turns.{{>open-items#decisions-waiting}}
- Whether four open rotors should replace the ducts.{{>open-items#decisions-waiting}}

## See also

- [Mission and requirements](#/mission)
- [Vehicle concept](#/vehicle)
- [Pod propulsion baseline](#/pod-baseline)
- [Rotor trade study](#/rotor-trade)
- [Motor selection](#/motor)
- [Sub-scale test stand](#/test-stand)
- [Decision history](#/history)
- [Open items](#/open-items)
