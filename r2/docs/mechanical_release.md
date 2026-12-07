# AURA R2 | Mechanical integration alpha
Revision 0.3 — 7 December 2026. Initiator: Resol. No purchase or public release.

## Decisions
Keep the R1 300 mm diagonal quadrotor baseline, but separate a removable central enclosure from the purchased flight structure. This is an original bench demonstrator rather than a small silent Dune-like sphere. Keep computing on an existing workstation. R2 has no new flight-control authority.

## Datums and envelope (mm)
X forward, Y left, Z upward, origin center of rotor plane. Nominal guard OD 150, rotor diameter 127, diagonal motor spacing 300; motor centers ±106.066 along X and Y. Overall width 362.13. Cover outside 150 X × 120 Y × 78.25 H, bottom Z=5, nominal side wall 1.2. Top tapers above Z=68. Clearance to nominal circular guard footprint is 7.83 mm in plan; no dynamic deflection, actual guard tolerances or airflow included. Four exported parts are NONSTRUCTURAL fit-check articles.

| Part | Nominal size | Interface |
|---|---|---|
| Upper cover | 150×120×78.25 | Open bottom; side access holes 3.4 nominal; removable attachment design pending |
| Upper tray | 134×54×2 | Z=49..51; slot arrays; supports and vendor mounts pending |
| Camera carrier | 20×36×31 | Z=17..48, +X front; universal aperture and strap slots, not vendor board holes |
| Lower trim | 140×110×3 | Z=-5..-2; open center; decorative only, no load or protective role |

## Component envelopes
| Component | XYZ center mm | XYZ size mm | Evidence |
|---|---|---|---|
| Battery | 0,0,27.5 | 90,36,35 | design allowance, exact pack unresolved |
| FC Model B | -34,0,61.075 | 58.3,39,18.15 | Holybro published dimensions; orient/configure per vendor |
| Pi Zero 2 W | 33,0,57 | 65,30,12 | official board XY, height allowance only |
| Camera Module 3 Wide | 59,0,32 | 12.4,25,24 | official size; +X lens direction assumption |
| ESC | 0,0,-21 | 42,42,12 | allowance |
| H-Flow | -48,0,-17 | 30,30,15 | allowance, verify actual case and cable geometry |
| Payload | 0,0,-47 | 50,36,18 | closed pouch envelope, retained manually |

Camera aperture nominal 40×40 rounded opening at +X. Actual lens entrance pupil, field of view, and carrier occlusion need test images from all corners; no optical-performance claim. Camera needs a retained opaque privacy shutter, not yet engineered; the SCAD hand-held shutter mock-up is deliberately not released as STL. Keep H-Flow unobstructed downward, orient connector rear per vendor, measure offsets to actual CG and configure PX4. Verify with lighting on/off and contrasting surfaces. No glass over the sensor unless vendor approves it. Lower trim is not a landing surface; reserve landing gear clearance below payload.

## Bench assembly sequence
1. Open `r2/cad/aura_r2.scad`, select part or assembly. Review all envelopes with real supplier drawings before any hardware orders.
2. Print small gauge coupons before full parts; use slicer estimates and inspect wall thickness, slot sizes and warpage. Solid PLA mass is a geometry estimate, not print recipe or flight material approval.
3. On an unpowered bench fixture, place the actual flight frame, guards and motor mock-ups at measured locations. Fit battery dummy and tray; revise standoffs and side clip interfaces to the actual frame. Never use the cosmetic shell to carry flight loads. No holes in purchased frame without approval.
4. Check battery strap access, independent secondary retention, cable strain relief, ESC heat path, FC vibration isolation and Pi antenna keep-out. These interfaces are not yet finalized; reserve mass for them.
5. Test camera unobstructed, cover removable without disconnecting flight wiring, and downward sensor clearance with payload present. Do not energize rotors with these printed parts fitted.
6. Use separately approved flight structure, tested full rotor containment and real component mounting before any powered flight. Remove any non-qualified cosmetic parts. An independent flight engineer must approve test conditions.

## Mass, energy and validation
R2 mass calculation replaces R1's 35 g accessory estimate and 77 g reserve with measured mesh volumes × assumed solid PLA density 1.24 g/cm³, 20 g allowance for supports/retention, and 50 g unallocated reserve. Model B FC increases estimate by 6.8 g. Guard mass, landing gear, wiring and support design are uncertain. See `r2/validation/geometry_and_mass.json`; R1 values are retained for history but superseded for R2 shell configuration. Endurance assumes R1 efficiency 0.48, 12 W auxiliary and 80% usable nominal pack energy; shell/guard losses and maneuvering not modeled. No physical test.

OpenSCAD boolean check `part="interference"` returns empty for cover vs modeled tray, carrier, battery, FC, Pi and camera volumes. Does not verify cables, component connector position, mount holes, airflow or tolerances. Four STLs are watertight, consistently wound, positive-volume single bodies; mesh integrity does not imply structural integrity.

## Authoritative component references (retrieved 7 December 2026)
- Raspberry Pi Zero models: https://www.raspberrypi.com/documentation/computers/zero.html (65×30 board, mini CSI).
- Raspberry Pi Camera Module 3 Wide: https://www.raspberrypi.com/products/camera-module-3/?variant=camera-module-3-wide (25×24×12.4, Zero camera cable required).
- Holybro Pixhawk 6C Mini specification: https://docs.holybro.com/autopilot/pixhawk-6c-mini/technical-specification (Model B dimensions and 46.8 g weight; other revisions differ).
- Holybro H-Flow overview: https://docs.holybro.com/peripherals/h-flow-dronecan/overview (15.2 g with case); setup: https://docs.holybro.com/peripherals/h-flow-dronecan/setup-guide (orientation and offsets).
- PX4 optical flow: https://docs.px4.io/main/en/sensor/optical_flow (downward flow and distance sensing). Match docs to actual installed firmware; no parameters copied blindly.
