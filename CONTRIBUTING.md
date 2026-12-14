# Contributing to SI-studio

New here? [Contributing, step by step](README.md#contributing-step-by-step) in
the README walks you from forking the repository to a merged change. This file
is the reference behind it.

## Branches

| Branch | What it holds | Who writes to it |
|---|---|---|
| `main` | the version people run; releases are tags on it (`v1.0.0`, …) | pull requests only |
| `feature/<tab>` | the next work for one tab: `stages`, `pipeline`, `config`, `clusters`, `simulation`, `control`, `visual`, `progress`, `testbed` | pull requests only |
| your own branch | one change, in your fork | you |

- **A change to one tab** goes in a pull request into that tab's
  `feature/<tab>` branch.
- **Anything else** (a bug across tabs, docs, CI, dependencies) goes in a pull
  request into `main`.
- **Branches a maintainer opens in this repository** for work that is not
  about one tab start with `fix/`, `refactor/`, `chore/` or `docs/`.

The README's table maps each tab to its code and its tests.

## Every pull request

- **One change.** Two unrelated fixes are two pull requests.
- **Tests:** add or update a test that shows the change works.
- **Checks pass.** CI runs these three on every pull request; run them yourself
  first, from `backend/`:

  ```bash
  pip install -r requirements.txt -r requirements-dev.txt
  python tools/build_web.py      # fails loudly if a UI anchor moved
  python -m pytest -q            # hermetic: no broker, no network
  ```

- **Commit subjects** are one imperative sentence about what changes for the
  person using the app. From the log:
  - `Measure the video instead of claiming it`
  - `Name the exception when a channel dies mid-deploy`
  - `Run the typed command with Ctrl+Enter`

  Put the reasoning in the body when the diff does not make it obvious.
- **UI changes** go in `split-inference-pipeline.html`, `backend/ui/live-patch.js`
  or `backend/tools/build_web.py`, never in `backend/web/`, which is generated.
- **Simulator math:** a change to the UI's formulas or to
  `app/inference/simulation.py` changes both, and re-runs the golden-file
  harness ("Parity with the UI simulator" in `backend/README.md`).
- **No credentials, ever.** The repository is public. That rules out `.env`,
  `hosts.txt`, `controller/`, keys, and a report's `logs/config.yaml` that
  still holds the broker password.

## For maintainers

**Merging a contributor's pull request into a tab branch:** CI must be green.
Use **Squash and merge**. A contributor's branch can hold merge commits from
catching up with the tab (README, Step 10), and one commit per change keeps
the tab's history readable. Keep the subject in the style above.

**Shipping a tab:** open a pull request from `feature/<tab>` into `main`. Merge
it with **Create a merge commit**, not squash. A squash would leave the tab
branch's commits out of `main`'s history, and its next pull request would carry
them all again.

**Keeping tab branches current:** after `main` moves, merge it into each tab
branch:

```bash
git switch feature/visual && git pull
git merge origin/main
git push
```

Never rebase or force-push a tab branch: contributors' forks are built on it,
and rewriting it breaks every one of their branches.

**Releasing:** tag `main` (`git tag -a v1.1.0 -m "…" && git push origin v1.1.0`),
then publish the release on GitHub.
