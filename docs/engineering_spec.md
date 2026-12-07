# AURA R1 — Engineering design specification
Revision 0.2 — proposed demonstrator, not production release.

## 1. Use case and design decision
Indoor, supervised research vehicle that illuminates a workspace, responds to spoken or typed questions, explains a consenting user's camera view and transports a manually attached lightweight item. It follows a consenting user wearing a printed fiducial in simulation and bench tests. No face identification, continuous recording, unsupervised pursuit, outdoor deployment, automatic pickup or face-level flight in R1. AI works while parked; continuous hover is not the default.

Baseline: X quadrotor with 5-inch propellers, nominal 300 mm diagonal motor spacing, purchased load-rated flight frame and separately validated propeller guards, standard independent PX4 flight controller. Four rotors are selected for demonstrated availability; helium needs approximately 1.18 m diameter for 900 g, and novel propulsion is not required for R1. A station (existing laptop and display) handles AI, speech and computing. The flying module carries a camera, light, small payload holder and navigation electronics. R1 prioritizes bench feasibility over compactness and silence. Real flight is loud, and rotor wash is unavoidable.

## 2. System boundaries
Air: battery -> power distribution -> 4 ESC/motors; power module -> PX4; separate regulated 5 V branch -> Pi and light. RC receiver -> PX4; downward flow/range sensor -> CAN; optional front camera -> Pi. RC commands and flight firmware own attitude and motor control. No LLM receives motor, arm, raw PWM or emergency-disarm authority. Air camera -> local station via authenticated isolated network, operator initiated. Station: browser UI, camera, optional local multimodal model, notes/calculator, follow simulator. Flight lab: QGroundControl, pilot and safety observer, netted test area. Station charging is manual using a compatible external balance charger. No automatic charging hardware in R1.

## 3. Requirements and acceptance targets
| ID | Target | Verification |
|---|---|---|
| R01 | 900 g maximum initial design budget including 30 g payload | Scale after assembly; re-run model |
| R02 | 300 mm diagonal rotor centers; 127 mm nominal props | Measure frame and clearance |
| R03 | >=2:1 total static thrust/weight at worst allowed battery voltage | Guarded stand, actual motor/prop/ESC/battery |
| R04 | >=8 min hover target with 20% energy reserve | Controlled hover logs; not yet achieved |
| R05 | 100–250 lumen nominal light source, dimmable on bench | Lux meter, thermal soak and glare review |
| R06 | 30 g manually loaded non-fragile payload, secondary retention | Static proof test 3x load; CG checks |
| R07 | Live camera preview, user-selected image sent to model | Browser webcam + optional local AI test |
| R08 | Typed or spoken requests and spoken replies | Browser capabilities; local model integration |
| R09 | Follow at 2 m nominal separation, speed <=0.35 m/s | Simulation tests and eventual instrumented test |
| R10 | Stale target, obstacle, link loss, low battery force non-follow state | Unit tests and later HIL fault injection |
| R11 | Camera consent, local-only default, no image persistence | Code audit and packet capture |
| R12 | Display/keyboard for complex tasks | Existing computer; no promise of full laptop replacement |
| R13 | Propeller isolation and RC takeover independent of AI | Physical inspection and witnessed fault tests |
| R14 | No person within flight test area until safety gates signed | Test procedure and observer |

## 4. Geometry and mass
CAD origin is at center of rotor plane. +X is front, +Y left, +Z up in mechanical drawings (not PX4 NED). Motors at (±106.066, ±106.066, 0) mm. Adjacent centers 212.13 mm; prop-tip gap 85.13 mm. Nominal guard OD 150 mm, ID 140 mm, radial clearance 6.5 mm, width envelope 362.13 mm; exact safe dynamic clearance depends on deflection and guard design. Guard rings in CAD are geometric keep-out surrogates only, not guarding. Central deck 100 x 72 x 3 mm, four slots centered x=±40, y=±26; slots nominal 10 x 3.4 mm along X. Match frame mounting points or revise adapter; never drill a carbon arm without manufacturer approval. Tray is bench fit-check part. Camera front mount is an adjustable flat mounting plate; actual hole pattern needs confirmation. LED annulus OD 70 ID 45 mm, open center; keep airflow and downward range sensor field unobstructed. Payload centered on vertical CG axis; removable pouch with positive closure and independent strap. No grabber. Design sketch height ~145 mm including guard and payload; actual hardware may differ.

Mass budget in hardware/bom.csv includes unallocated contingency. Actual CG target within 5 mm of center in horizontal axes (engineering target, not manufacturer limit). Verify loaded and unloaded. Battery must be strapped with independent secondary retention; no adhesive-only mount. Keep heavy components near rotor plane and center. No long hanging straps; payload should be rigidly retained.

## 5. Power and performance
4S 2200 mAh pack = 32.56 Wh nominal, 26.05 Wh usable at 80%. Four 127 mm rotor disks have total area 0.05067 m². Momentum-theory ideal induced power is T^(3/2)/sqrt(2*rho*A); actual power higher. `models/budget.py` uses assumed overall ideal-to-electrical factor 0.48, 12 W auxiliary load, rho 1.2 kg/m³. Model excludes maneuvering, guard losses beyond assumed factor, temperature, aging and voltage sag. Verify with current logger. 2:1 thrust reserve at 900 g requires >=450 gf measured per motor. ESC candidate 30 A/channel with matched motor/prop; pack, connector, wire and power module must be selected against measured continuous and transient current, not ESC label alone. Never use a pack near its theoretical C rating without manufacturer review.

## 6. Navigation and control
A 2D simulated world provides true pose and a conservative obstacle-distance observation. The controller accepts only explicit operator enable, fresh target, estimator health, link status, battery, and clearance; no AI outputs. It limits forward/reverse speed and heading correction, locks to one marker ID and emits HOLD on stale or invalid input, LAND request on low battery/link/estimator failure. In simulation LAND means stop/land-request flag, not a physical descent. Target range uses known printed marker side length and calibrated camera intrinsics; actual pose accuracy and false positives require validation. A single front marker is NOT collision avoidance. Physical follow is blocked until multi-direction sensing and a supervised flight safety integration are complete. PX4 must handle independent loss-of-offboard action, RC takeover, estimator/battery failsafe and geofence appropriate to the facility.

## 7. Software architecture
Browser -> localhost HTTP API -> deterministic tools or optional local Ollama vision model; no arbitrary shell, file execution or financial transactions. Speech recognition/synthesis through browser APIs where supported, with typed fallback (some browsers send speech to a provider). Camera explicit enable, snapshot only when asked, no automatic image recording. A Pi camera service provides authenticated single frames on an isolated LAN for bench integration. No network route from assistant to FC. See software README and security model. Local model may need several GB RAM/storage; model weights are not included. No paid API is required for the default demo.

## 8. Human factors and industrial design
Soft rounded white/silver enclosure around center module, warm/cool light diffuser, status LED distinct from illumination. Physical shutter on camera and power switch for accessory rail. Audible/visible states: parked, camera active, simulation active, fault. Provide tactile and visual control of microphone and camera. Full propeller containment (top/bottom access included) is a separate professionally engineered requirement for operation near people; thin CAD rings do not qualify. Protect children, pets, hair, loose clothing and fragile objects. R1 cannot safely follow a person around a normal home. Aim for a later buoyant/perching or quiet-propulsion variant rather than promising silent free flight.

## 9. Next revision gates
A: run software and fit checks. B: bench power, thermal and radio characterization; weigh real assembly. C: independently piloted flight with guards in empty netted area. D: closed-loop obstacle/estimator integration in SITL/HIL, then dummy target only. E: independent safety review and supervised human trials. F: design for manufacture, compliance, service and automated charging. All gates require named reviewers and recorded evidence.
