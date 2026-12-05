# Contributing to SI-studio

## Branches

`main` is always releasable. Nothing is committed to it directly: every change
arrives through a pull request, and the CI check must pass first. Releases are
tags on `main` (`v1.0.0`, `v1.1.0`, …).

Each area of the app has a branch, named after the tab it is about.
The table below shows where its code lives.

| Branch | Tab | Where its code lives |
|---|---|---|
| `feature/stages` | Stages | stage and device cards, `app/routers/devices.py`, `app/services/measure.py`, `agent/gflops_bench.py`, `agent/amqp_*.py` |
| `feature/pipeline` | Pipeline | pipeline diagram, `tools/split_model.py`, `agent/edge_agent.py`, `agent/cloud_agent.py`, `agent/codec.py` |
| `feature/config` | Config | config panel, `app/services/topology.py` (global config) |
| `feature/clusters` | Clusters | `app/routers/clusters.py`, `app/services/topology.py` |
| `feature/simulation` | Simulation | `app/inference/simulation.py`, `tests/golden_ui_math.tsv`, `app/routers/run.py`, `app/inference/orchestrator.py`, `app/routers/metrics.py` |
| `feature/control` | Control | `app/routers/control.py`, `app/routers/server.py`, `app/ssh/` |
| `feature/visual` | Visual | `app/reports/`, `app/routers/reports.py`, `src/visualization.py` |
| `feature/progress` | Progress | `app/services/autorun.py`, `app/services/notify.py`, `app/routers/autorun.py`, `autorun/` |
| `feature/testbed` | Testbed | `testbed/index.html`, `src/testbed.py` |

All paths are under `backend/` except `src/`. The UI side of every tab is in
`split-inference-pipeline.html`, `backend/ui/live-patch.js` and
`backend/tools/build_web.py`.

Work that is not about one tab gets a short-lived branch with a prefix that
says what kind of work it is:

| Prefix | For | Example |
|---|---|---|
| `fix/` | a bug | `fix/sidebar-overlay` |
| `refactor/` | same behaviour, better code | `refactor/merge-duplicates` |
| `chore/` | CI, tooling, dependencies | `chore/ci` |
| `docs/` | documentation only | `docs/deploy-guide` |

### Working on a branch

```bash
git switch feature/visual
git pull --rebase origin main      # start from the current main
# ... commit ...
git push -u origin feature/visual
# open a pull request into main
```

Rebase onto `main` again before asking for review. A rebase rewrites a branch
that is already pushed, so push it with `git push --force-with-lease`. That
refuses to overwrite commits someone else pushed in the meantime.

Area branches live long,
so they need the most care here: an area branch that has fallen weeks behind
`main` is a merge conflict waiting to happen. After its pull request is merged,
move the area branch up to `main` and carry on from there:

```bash
git switch feature/visual && git fetch origin && git reset --hard origin/main
```

## Commits

Write one change per commit, and a subject that says what changes for the
person using the app, in the imperative. These are from the log:

- `Measure the video instead of claiming it`
- `Name the exception when a channel dies mid-deploy`
- `Run the typed command with Ctrl+Enter`

Put the reasoning in the commit body when it is not obvious from the diff.

## Before you open a pull request

Run these from `backend/`:

```bash
pip install -r requirements.txt -r requirements-dev.txt
python tools/build_web.py      # fails loudly if a UI anchor moved
python -m pytest -q            # hermetic: no broker, no network
```

CI runs the same three steps on every pull request.

- **Changed the UI's math or `app/inference/simulation.py`:** re-run the
  golden-file harness ("Parity with the UI simulator" in `backend/README.md`).
- **UI changes:** go in `split-inference-pipeline.html`, `ui/live-patch.js` or
  `tools/build_web.py`. Never edit `backend/web/` directly; it is generated.
- **Credentials:** never commit any. That covers `hosts.txt`, `controller/`,
  `.env`, keys, and a report's `logs/config.yaml` that still holds the broker
  password. The repository is public.
