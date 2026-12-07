# R3 Navigation and safety integration (simulation alpha)
New `software/aura/supervisor.py` is an independent, deterministic request generator. Unlike R1, it requires fresh obstacle readings in six directions, explicit target consent, and latches major faults. It issues no MAVLink, serial, motor or network commands. R1 browser demo retains its original policy; this new module is exercised separately by tests and the browser safety lab. No actual obstacle array exists.

## Sensor and authority interface
| Data | Proposed source | Verification |
|---|---|---|
| Pose and altitude | Flight controller IMU + H-Flow optical flow and range | Frame conventions, texture, light, drift, delay |
| Target range/bearing | Consenting user's fiducial marker + calibrated camera | Marker occlusion, false target, calibration and timestamp |
| Front/rear/left/right/above/below | Separate range or depth coverage; exact part not selected | Blind zones, reflectivity, field of view, invalid/stale data |
| Battery / pilot / link | Independent FC and RC link | Loss-of-link tests without propellers, independent operator override |

All readings are meters, seconds, degrees, percent; age measured against monotonic reception time after timestamp synchronization. No physical telemetry bridge is provided. Thresholds are simulation assumptions, not verified safe separation distances. A hold request alone cannot guarantee safe hover; a pilot and flight-controller fail-safe remain authoritative. No autonomous takeoff or landing near people.

## PX4 integration gates
1. Confirm actual firmware, calibrations, actuator mapping, RC and estimator health using vendor instructions on a motor-disabled test rig.
2. Run official PX4 SITL Gazebo example separately. Confirm installed version and supported vehicle. No SITL runtime was installed or executed in this release.
3. Implement a separately reviewed typed, rate-limited adapter and verify NED/body transforms, heartbeat and timeout behavior before hardware-in-loop. PX4 requires a continuous offboard proof-of-life stream above its documented minimum; no code in this repository sends one. Do not assume Position-mode collision prevention protects Offboard commands.
4. Verify fail-safe with independently authorized pilot and a controlled facility, no people in flight envelope. Never bypass arm checks or hardware protections.

References: https://docs.px4.io/main/en/flight_modes_mc/offboard ; https://docs.px4.io/main/en/sim_gazebo_gz/ ; https://docs.px4.io/v1.16/en/computer_vision/collision_prevention .
