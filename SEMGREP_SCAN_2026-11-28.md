# Semgrep scan of ALFRED, 2026-11-28

Step 2 of the second best-practice round (`TODO_CHECKLIST.md` §7). A static scan of the application code for security faults and known bad patterns. The scan reads; no code was changed.

## Result

**No defect found.** 405 community rules over the 18 application files (`main.py`, `core/`, `ui/`) gave one finding, and reading the code shows it is a false positive. No secret was found in any tracked text file or in the tests.

| # | Rule | Where | Severity, confidence | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| S1 | `python.lang.security.audit.non-literal-import` (CWE-706) | `core/session.py:335`, `importlib.import_module(name)` in `_importable()` | Warning, low | **False positive.** The rule warns that untrusted input could choose the module. `_importable()` has two callers, both in `build_session()` on line 323, and both pass a literal: `"groq"` and `"sounddevice"`. Nothing from the environment, `.env`, the context folder, the transcript or the model reaches it. No change needed |

## What was run

Semgrep 1.187.0 (community edition, no login), installed in `.pytest_cache/tools/semgrep-venv`, an ignored folder inside the repo, and not in the project's `.venv`. Home folder, settings file, cache and temp folder were all pointed inside `.pytest_cache/tools/`; `--metrics=off` and `--disable-version-check` on every run. The rules are downloaded from the Semgrep registry at run time, so a scan needs the network; the code scanned stays on the machine.

| Run | Rule sets | Target | Rules run | Files | Findings |
| :--- | :--- | :--- | ---: | ---: | ---: |
| 1, as planned | `p/python`, `p/security-audit`, `p/secrets` | `main.py`, `core/`, `ui/` | 236 | 18 | 0 |
| 2, wider | `p/default`, `p/owasp-top-ten`, `p/bandit`, `p/sql-injection`, `p/command-injection` | `main.py`, `core/`, `ui/` | 405 | 18 | 1 (S1) |
| 3, whole repo | `p/secrets`, `p/python`, `p/security-audit` | every tracked file Semgrep reads | 243 | 33 | 0 |
| 4, tests | `p/secrets`, `p/default`, `p/bandit` | a copy of `tests/*.py` | 374 | 30 | 31, none a fault (below) |

Every run parsed about 100% of the lines and reported no scan error.

- **Run 3** covered the 18 application files plus the documents, `context/`, `design/code.html`, `.env.example`, `.gitignore`, `pyproject.toml` and the requirements files. Of the 64 tracked files it left out `design/screen.png` (a picture) and the 30 files of `tests/`, which Semgrep ignores by default.
- **Run 4** therefore scanned a copy of the tests placed outside a `tests/` folder (deleted afterwards). 30 findings are Bandit's B101, "assert used", one per test file, which is what a pytest suite is made of. One is B404, `import subprocess` in `tests/fakes.py`, used by `run_python()` to start the app in a child process with a fixed argument list. No secret: the fake key in `tests/fakes.py` is not flagged.

## Is a clean result worth anything? The scanner was tested first

A scan that finds nothing proves little until the scanner is shown to find something. A scratch file with seven faults was scanned with the same rule sets (`.pytest_cache/tools/seeded/bad.py`, not part of the repo):

| Seeded fault | Run 1 rule sets | Run 2 rule sets |
| :--- | :--- | :--- |
| `subprocess.call(cmd, shell=True)` | found | found |
| `eval(name)` | found | found |
| `pickle.loads(blob)` | found | found |
| SQL built with `%` | **missed** | found |
| SQL built with an f-string | **missed** | found |
| `requests.get(..., verify=False)` | found | found |
| `hashlib.md5(...)` | found | found |

The three rule sets first planned do not flag string-built SQL. That is why run 2 was added; with it all seven are found, and the application code is clean under the same rules.

## Checked by reading as well

The patterns these rules look for were searched for by hand in `main.py`, `core/` and `ui/`:

- No `subprocess`, `os.system`, `eval`, `exec`, `pickle`, `marshal`, `yaml`, `tempfile`, `hashlib`, `random`, `ssl`, `urllib` or `requests` in the application code.
- `core/store.py`: every SQL statement is a literal string. Values go in as `?` parameters through `_write()` and `_read()`, the migration statements are constants (`_MIGRATIONS`), and the file's only f-strings are error messages.
- Files are opened in three places: `.env` (`core/config.py:103`), a context file (`core/llm.py:62`) and an in-memory WAV buffer (`core/stt.py:36`). The database file is created with mode `0o600` (`core/store.py:127`).
- `ctypes` is used in `core/platform_support.py` for the Windows screen-share call only.

## What this scan cannot say

- **It matches patterns in one file at a time.** The community edition has no cross-file data-flow analysis; that needs a Semgrep login, as do the further registry rules its output advertises.
- **It knows nothing about this product.** The faults already on the checklist are logic and privacy faults (a meeting left open, the model's reply shown as raw JSON, context files with no size limit, loose permissions on an existing database). No general rule set finds those; the three earlier scans by reading did (§4.1 to §4.3).
- **It does not check dependencies** for known vulnerabilities. That is step 8.
- **Style, unused code and types** are step 3 (ruff and a type checker).

## To run it again

```
T="$PWD/.pytest_cache/tools"; mkdir -p "$T/tmp" "$T/home"
TMPDIR="$T/tmp" python3 -m venv "$T/semgrep-venv"
TMPDIR="$T/tmp" "$T/semgrep-venv/bin/python" -m pip install --isolated --no-cache-dir semgrep
HOME="$T/home" XDG_CONFIG_HOME="$T/home/.config" XDG_CACHE_HOME="$T/home/.cache" \
SEMGREP_SETTINGS_FILE="$T/home/settings.yml" TMPDIR="$T/tmp" \
"$T/semgrep-venv/bin/semgrep" scan --metrics=off --disable-version-check \
  --config p/default --config p/owasp-top-ten --config p/bandit \
  --config p/sql-injection --config p/command-injection main.py core ui
```

The tool folder is about 313 MB and can be deleted at any time; nothing in the project depends on it.
