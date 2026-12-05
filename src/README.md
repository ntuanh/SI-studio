# src/ — options for the command-line menu

```bash
pip install -r backend/requirements.txt      # + torch for Profile
# from the repo root:
python main.py                                 # menu
python main.py visualization path/to/result --case cut6 --window 5 95
python main.py profile_gflops --repeat 5
python main.py testbed                         # urban edge testbed, opens in the browser
```

## Adding an option

Create `src/<name>.py`. The root `main.py` finds it on its own: no registration needed.

```python
NAME = "My option"            # shown in the menu
DESCRIPTION = "What it does"
ORDER = 30                    # menu position (optional)

def run(argv: list[str]) -> int:
    from app.something import do_it   # real code lives in backend/
    do_it()
    return 0
```

Keep these files short. They only read arguments, call into `backend/`, and
print the result. Anything bigger goes in `backend/` (for example
`backend/app/reports/local.py` behind `visualization.py`), where the web UI
and the tests can use it too.

`_backend.py` puts `backend/` on the import path (`import app.…`) and loads
`backend/agent/*.py` scripts with `agent("name")`. Files starting with `_`
are helpers, not menu options.
