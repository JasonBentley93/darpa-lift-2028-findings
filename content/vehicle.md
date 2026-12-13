# Vehicle Concept

The **vehicle concept** is a quad tilt-duct electric vertical-takeoff aircraft: a quadcopter whose four ducted fans tilt forward after takeoff so that it can cruise like an aeroplane.{{brief#vehicle-concept}} It was chosen to combine the vertical takeoff the rules require with efficient wing-borne flight over a long course. The sizing studies show, however, that in its ducted form it comes out well over the 55 lb weight limit, and that an open-rotor version is the one configuration that closes on paper.{{vf#summary}}

## Layout

The aircraft has four propulsion pods arranged at the corners of a quadcopter. For takeoff and landing the pods point straight up and the aircraft is flown like any multirotor, by changing the thrust of each pod. Once it has climbed clear, the pods rotate forward by 90°, so that their thrust pushes the aircraft along rather than holding it up.{{brief#vehicle-concept}}

The arms that hold the pods are shaped as airfoils, so that in forward flight they work as wings and take over the job of carrying the weight. That lets the fans throttle back to the much lower power needed for cruise.{{brief#vehicle-concept}} The sizing studies so far treat the lifting surface as a separate 2 m² wing with a small tail, because the pylons alone have not been analysed.{{vf#diameter-sweep-mass-budget}}

Each pod is a 20.5 in duct containing two counter-rotating rotors, each turned by its own motor.{{log#2}} The [pod propulsion baseline](#/pod-baseline) describes them in detail.

## Does it close under 55 lb?

The central question for the concept is whether the aircraft can be built within the 55 lb limit. On current estimates it cannot. The circuit design for the course DARPA described in November 2026, with the lightest battery that flies the whole circuit mission and a 2.75 m² wing, comes to about 85.5 lb, about 30.5 lb over; before those changes, with 20.5 in ducts, the chosen motors and a Li-ion battery, the design came to about 74.6 lb, about 19.6 lb over.{{log#15}}{{log#10}}{{!course}}{{>circuit-design#figures-compared}} The original mass budget, made before the motors were chosen, gave 69.5 lb; the difference is the motors, which weigh 8.92 kg against the 6.6 kg budgeted, adding about 5.1 lb.{{vf#diameter-sweep-mass-budget}}{{motor#revision-2}}

The overrun comes mainly from the cost of hovering at 280 lb. The ducts, motors, controllers and battery needed to hold that weight in the air take up most of the allowance, which leaves too little for the wing, frame, tilt mechanism, payload mount and electronics, which together need about 7.5 kg.{{vf#summary}}

An open-rotor version does much better. Four tilting rotors of 32–40 in without ducts come to about 54 lb, just under the limit. They avoid about 5–6 kg of duct structure, and because they spread the weight over a larger area they need less power to hover, so the hover efficiency a duct adds does not pay for its own weight at this size.{{vf#summary}}{{vf#closure-scenarios}}

| Version | Aircraft weight | Against the 55 lb limit |
|---|---|---|
| Ducted, 20.5 in, budgeted motors | 69.5 lb | 14.5 lb over |
| Ducted, with the chosen motors | about 74.6 lb | about 19.6 lb over |
| Circuit design CD-1: chosen motors, 2.75 m² wing, 11.6 kg Amprius SA88 battery | about 85.5 lb | about 30.5 lb over |
| Circuit design with a 7.9 kg Rincell battery, turn radius 250 m or more | about 77.4 lb | about 22.4 lb over |
| Ducted, one rotor and stator per duct | 67.4 lb | 12.4 lb over |
| Four open rotors, 32–40 in | 53.9–54.2 lb | about 1 lb under |

Source: {{vf#closure-scenarios}}{{motor#revision-2}}{{log#15}}

Higher-energy battery cells do not rescue the ducted design, because its pack is sized by the peak power needed to hover rather than by the energy stored, and high-energy cells deliver less power for their weight.{{vf#closure-scenarios}} The same holds for the semi-solid "solid-state" packs now on sale. The circuit design therefore uses silicon-anode Li-ion cells, the only ones found that are strong in both power and energy.{{log#15}}{{>circuit-design#battery}}

## Duct diameter: power and energy

Making the ducts larger spreads the weight over more area, which reduces the power needed to hover. Going from 14 in to 24 in ducts cuts the peak hover power from about 62 kW to 36 kW.{{vf#diameter-sweep-power}}{{!fm}} The energy for the whole mission barely changes, however, staying between 1.37 and 1.43 kWh from 14 to 24 in, because on a straight course most of the energy goes into cruise, which the duct size hardly affects.{{vf#diameter-sweep-power}}{{!course}} It is therefore the peak power, and the battery and motors needed to supply it, that separates the duct sizes.{{vf#diameter-sweep-power}}

At the chosen 20.5 in the aircraft needs about 42.1 kW from its battery to hover at 275 lb, or 43.2 kW at the 280 lb used in the pod studies.{{vf#nasa-reference}}{{log#2}}{{!gross}}

## Duct diameter: mass budget

Adding up every component for each duct size shows a broad minimum. Below about 17 in the battery must grow to deliver the extra hover power, and the weight rises quickly; above about 21 in the ducts themselves become the heaviest item. Between 17 and 20 in the total is almost flat at about 69 lb, still about 14 lb over the limit.{{vf#diameter-sweep-mass-budget}} These totals use the budgeted 6.6 kg of motors so that the sizes can be compared on the same basis; with the chosen motors every size is about 5.1 lb heavier, which puts the 20.5 in design at about 74.6 lb.{{log#10}}

```chart
{"type":"line","title":"Aircraft weight by duct diameter","x":{"column":"Dia.","label":"Duct diameter (in)"},"y":{"label":"Aircraft weight (lb)","unit":"lb","min":50},"series":[{"column":"Aircraft total","name":"Aircraft total"}],"ref":{"value":55,"label":"55 lb limit"},"table":"next"}
```

| Dia. | Peak hover power | Battery | Ducts and rotors | Aircraft total |
|---|---|---|---|---|
| 14 in | 61.6 kW | 11.3 kg | 3.5 kg | 72.1 lb |
| 16 in | 53.9 kW | 9.9 kg | 4.3 kg | 69.7 lb |
| 17.3 in | 49.9 kW | 9.1 kg | 4.8 kg | 69.0 lb |
| 18 in | 47.9 kW | 8.8 kg | 5.1 kg | 68.9 lb |
| 20 in | 43.1 kW | 7.9 kg | 6.1 kg | 69.0 lb |
| 20.5 in | 42.1 kW | 7.9 kg | 6.4 kg | 69.5 lb |
| 22 in | 39.2 kW | 7.9 kg | 7.3 kg | 71.5 lb |
| 24 in | 35.9 kW | 8.0 kg | 8.6 kg | 74.5 lb |

Source: {{vf#diameter-sweep-mass-budget}}{{vf#diameter-sweep-power}}

The budget assumes a straight course. On the 2026 lane the battery would have to store far more energy, about 46 kg of it, which no duct size can absorb.{{log#12}}{{>mission#energy-for-both-legs}}

## Transition

Transition is the phase between hovering and wing-borne flight. As the aircraft speeds up, the wing takes a growing share of the weight and the pods can tilt further forward. With a 2.0 m² wing, the ducts still carry nearly all the weight up to about 30 mph, the wing carries about half by 45 mph, and by 70 mph the aircraft is fully wing-borne and the pods are horizontal.{{vf#transition-power-schedule}}{{!fm}}

Power therefore stays close to hover power at first and then falls steeply, from about 45 kW at liftoff to about 15 kW at 60 mph. The whole acceleration to 80 mph uses only about 0.14 kWh.{{vf#transition-power-schedule}} An earlier estimate expected power to halve by 15 mph through "translational lift", but at this aircraft's high disk loading the effect is small, about 2% at 15 mph, so the saving comes almost entirely from the wing.{{vf#corrections-log}}

## Wing and cruise

The wing must be large enough to carry 275 lb at cruise speed without coming close to stalling. A 1.2 m² wing, as first proposed, would stall at about 77 mph, too close to the 80 mph cruise, so about 2.0–2.5 m² is needed.{{vf#wing-and-cruise}}{{!gross}}

With a 2.0 m² wing and a faired payload the aircraft cruises at a lift-to-drag ratio of about 9.5, needing about 8.1 kW at 80 mph. The best speed is 75–80 mph: below that the wing works too close to its stall, and above it drag rises quickly, while the energy for the 8 nautical miles changes little in between.{{vf#wing-and-cruise}}

Fairing the payload matters. An unfaired stack of weight plates adds so much drag that the lift-to-drag ratio falls to about 7.3; a light fairing of about 0.4 kg saves about 1.5 kg of battery.{{vf#wing-and-cruise}}{{vf#recommendations}}

## Duct and nozzle geometry

A duct improves hover efficiency because its rounded inlet lip is sucked forward by the air flowing into it, adding thrust, and because the wall stops air leaking around the blade tips.{{vf#duct-and-nozzle-geometry}} In an ideal duct the lip carries half of the total thrust, and in practice about 30–50%.{{vf#duct-and-nozzle-geometry}}

The exit is flared slightly so that the air leaves more slowly over a wider area, which gives more thrust for the same power; an exit about 8–18% larger than the duct throat, at a gentle 5–7° angle, is a good compromise.{{vf#duct-and-nozzle-geometry}} The lip radius is set at 6–8% of the duct diameter as a balance between hover, which favours a round lip, and cruise drag, which favours a thin one. Simulation later showed that a much sharper lip lets the flow separate and costs about 16% more power, so the lip is kept at 7% or more.{{log#13}} To hold that lip the duct wall has to be about 9% of the diameter thick, which makes the ducts about a quarter heavier than first estimated.{{vf#corrections-log}}

## Rotor architecture thrust ratios

Putting a second rotor in the same disk adds thrust for a given size, but not efficiency. At equal power an open coaxial pair gives only 0–7% more thrust than a single rotor, because the lower rotor works in the faster air from the upper one. Adding a duct raises the gain to 10–30%.{{vf#rotor-architecture}}

These figures compare rotors of the same diameter. Compared at equal weight, the picture changes: an open rotor only about 10% larger, about 23 in instead of 20.5 in, matches the ducted pod's hover power without any duct structure. This is the main reason the open-rotor version closes and the ducted one does not.{{vf#rotor-architecture}}{{audit#corrections}}

## NASA reference and scaling

The pod size comes from scaling down a NASA tilt-duct design study, a six-fan aircraft of about 7,100 lb with 85 in ducts. Keeping the same weight per unit of fan area, about 30 lb/ft², gives four 20.5 in ducts for a 275 lb aircraft.{{vf#nasa-reference}}

NASA's study assumed its fans would reach 76% of ideal efficiency in hover; this design assumes a similar 80%. On that basis the four pods need 42.1 kW at 275 lb, or 43.2 kW at 280 lb.{{vf#nasa-reference}}{{!fm}}{{!gross}} Four pods instead of six is reasonable at this size, but with only four, losing one during takeoff cannot be survived.{{vf#nasa-reference}}

## Component data checked

The sizing studies checked their component assumptions against manufacturers' data. The large T-Motor U15 II motor delivers about 4.9 kW/kg in its rated test, well below the 7.5 kW/kg first assumed, so motor weight was revised upward.{{vf#component-data}} A 200 A speed controller weighs what was budgeted, but at 20.5 in each one would carry about 121 A for 20 s, above its continuous rating.{{vf#component-data}} High-energy silicon-anode packs store 300–375 Wh/kg but deliver only about 3–3.75 kW/kg, so they cannot supply the hover peak of a ducted design; they become useful only on a course where energy, not power, sizes the battery.{{vf#component-data}}

## Recommendations

The sizing study's recommendations follow from these results:{{vf#recommendations}}

1. **Find out the 2028 course first**, because it decides whether a wing is worth carrying at all. On a narrow lane, a slow, low-disk-loading aircraft like the 2026 winner is the better shape.
2. **If the course has long straights, consider open tilt rotors of about 32–40 in** or a single rotor per duct, since the four-pod ducted design is about 14.5 lb over with the budgeted motors and about 19.6 lb over with the chosen ones.
3. **Size the wing at about 2.0–2.5 m²** and cruise at 75–80 mph.
4. **Fair the payload**, which saves more battery than the fairing weighs.
5. **Use high-power cells** at about 200–210 Wh/kg on a straight course.
6. **Test early**: weigh a printed duct section, run a motor and rotor on a thrust stand, and measure the drag of the payload stack.

## Model assumptions behind these figures

The vehicle figures assume sea-level standard air, a hover efficiency of 80% of ideal for the ducted fans and 72% for open rotors, and 88% efficiency from battery to shaft.{{vf#model-assumptions}}{{!fm}} The mission is modelled as a 3 s vertical lift-off, an 18 s climb to 80 mph and 150 ft, 7.6 nautical miles of cruise, a landing, and the 2 nautical mile unloaded leg at 65 mph, with a 20% energy reserve.{{vf#model-assumptions}}{{!course}} The gross weight is 275 lb, the rule-minimum payload plus the aircraft; the pod studies use 280 lb.{{vf#model-assumptions}}{{!gross}}
