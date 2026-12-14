## What changes

<!-- One or two sentences: what someone using SI-studio will notice. -->

## Why

## How it was checked

- [ ] Base branch is the tab's `feature/<tab>` branch, or `main` if this is not about one tab
- [ ] `python -m pytest -q` passes (from `backend/`)
- [ ] `python tools/build_web.py` builds, if the UI, `ui/` or `tools/build_web.py` changed
- [ ] Simulator parity re-checked (`tests/golden_ui_math.tsv`), if the UI's math or `app/inference/simulation.py` changed
- [ ] No credential, `hosts.txt`, `controller/` or unredacted `logs/config.yaml` in the diff
