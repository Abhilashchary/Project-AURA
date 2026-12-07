# AURA R2 — Open aerial AI companion
**Version 0.3 | 7 December 2026 | Initiative originator: Resol**

R2 adds a component-informed original removable enclosure, four watertight printable fit-check parts, revised mass/energy estimate, and a mechanical interface register. All R1 software, source files, documentation and tests remain included. R2 is a mechanical integration alpha, NOT a flight-ready or production release. No spending or public posting.

## New R2 entry points
- `r2/docs/mechanical_release.md` — design decisions, dimension register, bench assembly, source links.
- `r2/docs/R2_blueprint.pdf` — dimensioned layout and exploded assembly.
- `r2/cad/aura_r2.scad` — editable parametric CAD; four STL exports and rendered assemblies.
- `r2/models/check_geometry.py` — mesh and mass QA (requires trimesh and numpy).
- `r2/validation/geometry_and_mass.json` — reproducible results.
- `r2/docs/interface_register.csv` — remaining hardware interfaces and acceptance checks.

R2 mass budget 958.09 g, estimated hover 8.49 min; these supersede R1 values only for the proposed R2 shell configuration. All other R1 limitations remain. No autonomous physical flight, no validated containment, no finished attachment geometry or production qualification.

---

## R1 historical documentation

# AURA R1 — Open aerial AI companion
**Version 0.2 | 7 December 2026 | Initiative originator: Resol**

AURA R1 is an original system design for an indoor flying light and AI assistant. This release is an engineering alpha: a dimensioned mechanical layout, printable bench parts, component and harness specifications, reproducible mass/power calculations, working local assistant and 2-D follow simulator, optional unvalidated computer-vision tracking code, and validation plan. It uses commodity flight hardware, not invented physics. No money was spent or public repository created.

## Start here
1. Read `docs/engineering_spec.md`, `docs/build_manual.md`, and `docs/blueprint.pdf` (dimensioned drawing sheets).
2. Run `python3 models/budget.py` for the engineering budget.
3. From `software/`, run `python3 -m unittest discover -s tests -v` and `python3 -m aura.server`. Open http://127.0.0.1:8765. Standard library only; Python 3.10+.
4. Follow `software/README.md` for the optional local vision model, camera, voice and marker tracker.
5. Open `cad/aura.scad` in OpenSCAD; choose `part`. Use the exported STL parts as bench fit-check models only, not as flight-approved parts.
6. Review `hardware/bom.csv`, `hardware/wiring.csv`, `hardware/px4_checklist.md`, `validation/verification.csv`, and `docs/open_issues.md` before ordering or energizing hardware.

## Scope and limits
The main prototype has two stages: (A) a stationary assistant and simulator that can be exercised now on a laptop, and (B) a manually piloted, guarded research aircraft carrying the light/camera assembly. The autonomous controller is a simulation/bench implementation; the physical offboard interface is deliberately not connected to motor control. An experienced flight engineer must complete and validate the physical integration, safety-rated guarding, obstacle sensing, firmware configuration, thermal/EMI tests and charging system. The supplied CAD is not a certified structural design, and the flight targets are estimates. No flight tests, component purchase, manufacturing release, full patent clearance, or industry agreement have occurred.

`release/` contains a public project brief and a proposed contribution framework. Licensing remains a founder decision; no license grant or public publication is implied. External dependencies retain their own licenses. Do not market this as a Dune-licensed product.
