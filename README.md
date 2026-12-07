# Project AURA by Resol

[Open the illustrated design guide](https://project-aura-by-resol.humaneseed8.chatgpt.site) · [Contact the project](https://github.com/Abhilashchary/Project-AURA/issues)


A research prototype for a flying work light, camera and personal computer. Start with **site/index.html** for the illustrated design guide, **review/** for the current budget and test results, and **LICENSE.md** for reuse terms. For local operation follow the commands below. Earlier private-release notes are preserved as project history.

# Project AURA | v0.5-alpha engineering review

Start with [the review whitepaper](review/AURA-whitepaper.pdf), [the collaboration presentation](review/AURA-collaboration.pptx), and [physical validation gates](review/validation.csv). The revised aircraft budget is 1033.09 g. The files below document the inherited design. Use review/aircraft-bom.csv together with review/system-bom.csv for prototype planning. Purchase-level part numbers, harness pin assignments and structural release require hardware selection.

# Project AURA — Integrated engineering alpha v0.4
Initiative originator: Resol | Zero founder expenditure | 7 December 2026

An original research concept for an indoor aerial AI assistant: light, opt-in following, visual input, voice and digital tasks. This repository consolidates R1–R2 and preliminary R3–R10 deliverables. It is **not flight-ready, production-ready, or fully validated**. No physical parts purchased or remote repository created.

## Start here
- `r10/RELEASE_GATES.md`: final-alpha disposition and unresolved hardware gates.
- `r2/docs/R2_blueprint.pdf`, `r2/cad/`: editable mechanical concept, dimensioned drawings and printable unpowered fit-check parts.
- `hardware/`: preliminary BOM, wiring, and FC checklist. R2 enclosure mass estimate supersedes R1, but does not include new sensor/audio hardware.
- `software/`: working R1 browser demo and separate new R3–R5 simulation/test modules.
- `r3/`–`r9/`: navigation, computing, docking, propulsion, manufacturing, evidence and collaboration modules.
- `site/index.html`: offline project website; open in browser. Not published.
- `r10/R2_RELEASE_README.md`: previous release history.

## Run locally
```sh
cd software
python -m unittest discover -s tests -v
python -m aura.server
```
Open http://127.0.0.1:8765 . Optional vision model requires additional installation. New supervisor, dock and tasks are accessible in separate browser lab panels; not connected to the original 2D world or motors. `python r6/propulsion.py` from repo root reproduces the sensitivity table.

## Publication and storage
Private draft; no open-source license grant yet. Use a private repository while reviewing IP and safety. No secrets or personal recordings belong in Git. See `r10/GITHUB.md`. No paid services required for local artifacts.
