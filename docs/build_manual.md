# Build and verification sequence — AURA R1
This is a research demonstrator, not a consumer assembly manual. Start with software and bench fit-checks. Physical integration requires qualified personnel and independently validated containment.

## A. Zero-cost digital build
1. Extract archive; run the README commands and inspect results. No paid API or hardware required for local simulation. Test each fault switch in UI and record result. If a suitable laptop is available, install local model and exercise camera input with a consented stationary scene.
2. Open CAD assembly, compare the dimensioned drawings. Adjust adapter holes only after receiving actual frame and component drawings. Print fit-check parts if a collaborator has access to a printer. Measure with calipers; do not use these parts for load-bearing flight.
3. Ask a collaborator to review BOM, wiring, battery and guard requirements. Record supplier, exact SKU, revision, datasheet, measured mass, dimensions, and max current for each part. Do not order from generic candidates until approved.

## B. Unpowered mechanical integration (lab)
1. Obtain a commercial frame with matching motor geometry and compatible, qualified containment, plus vendor-specified fasteners. Do not modify carbon arms or use unqualified printed guard rings. Check all clearances throughout expected deflection range. Do not proceed if containment is unresolved.
2. Fit battery cradle, avionics, camera, LED diffuser and accessory plate; ensure sensor field of view and airflow remain clear. Install strain relief and secondary battery retention. Retain a 30 g dummy payload in a closed pouch. Measure all-up mass and loaded/unloaded CG. Update model with measured values. No payload during first flight.
3. With battery disconnected and props absent, inspect every wire and connector against vendor pinouts. Check for shorts, continuity, insulation and correct polarity. Have a second person sign the inspection. Do not connect battery if any uncertainty exists.

## C. Bench electronics
1. Use current-limited bench power appropriate to approved electronics; test accessory rail before attaching Pi. Measure voltage, ripple, current and component temperature. Confirm LED current-limiting; verify camera operation and privacy controls.
2. Configure flight controller and RC separately using vendor instructions and `hardware/px4_checklist.md`. Calibrate sensors and verify actuator assignment without props. Confirm independent pilot override and prearm checks. Test all faults in appropriate SITL/HIL; included 2D simulator is not PX4 SITL.
3. Qualified laboratory staff measure static propulsion, thermal behavior and vibration with remote control on shielded rated stands. Verify thrust reserve and battery sag. Reassess mass/power if containment adds mass.

## D. Flight validation (blocked until B/C approved)
Qualified pilot and safety observer use an empty netted test area. No people or animals inside. Perform flight under independent RC control according to approved lab procedure. Record hover energy, noise, temperatures, estimator quality, handling and fault recovery. Stop on abnormal vibration, heating, power sag, loose parts or sensor failures. Do not test human following. Later engineering revision must develop physical offboard bridge, omnidirectional obstacle sensing, safe separation enforcement and containment verification before autonomous tests with a dummy target; human trials require separate safety approval.

## E. Production handoff (not yet available)
Complete component-specific CAD and tolerances, electronics schematics and layout if custom boards, validated harness drawings, structural analysis, acoustics, thermal analysis, manufacturing process, battery compliance, cybersecurity and usability review. Establish engineering change control, incoming QA, assembly fixtures, acceptance tests and regulatory review in each intended market. Automatic docking and object pickup are future modules.
