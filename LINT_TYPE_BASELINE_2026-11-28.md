# Lint and type baseline of ALFRED, 2026-11-28

Step 3 of the second best-practice round (`TODO_CHECKLIST.md` §7). What a linter and a type checker say about the code as it is today. Read-only: no file was fixed or reformatted, and nothing was added to `pyproject.toml`. Which rules to adopt is the owner's decision; a proposal is at the end.

## Result

**No defect found.** Every finding of the linter's standard rules and every error of the type checker's standard mode was read (87 in all: 54 from ruff, 30 from mypy on the application code, 3 from mypy in the tests). They are style, deliberate choices, or places where the tool cannot follow code that is right. The security rules find nothing in the application code.

| Tool and mode | `main.py`, `core/`, `ui/` (18 files, 3,381 lines) | `tests/` (30 files, 8,071 lines) |
| :--- | ---: | ---: |
| ruff, its standard rules | 26 | 28 |
| ruff, standard rules plus security (`S`) and line length 110 (the proposal) | 39 | 30, with `assert` allowed |
| ruff, 26 rule families switched on (the widest run) | 149 | 1,686, of which 1,350 are `assert` |
| ruff formatter, check only | 37 of 48 files would be rewritten (1,523 changed lines) | counted together |
| mypy, standard mode | 30 errors in 10 files | 3 of their own (33 are printed, because the application's 30 are reported again through the imports) |
| mypy `--strict` | 291 errors in 12 files | not run |

Tools: ruff 0.17.6 and mypy 2.4.1, in `.pytest_cache/tools/lint-venv` (ignored, inside the repo, not the project's `.venv`). ruff ran with `--no-cache --isolated`; mypy read the project's packages through `--python-executable .venv/bin/python` and kept its cache in `.pytest_cache/tools/`.

## ruff, standard rules: the 26 findings in the application code

| Rule | Count | Where | Reading |
| :--- | ---: | :--- | :--- |
| `BLE001` catching `Exception` | 12 | `core/session.py` (7), `core/platform_support.py` (3), `core/llm.py`, `core/stt.py` | Deliberate. Each sits where a third-party call or the worker loop must not take the app down, and each one reports, logs or re-raises without the API key. One returns silently: `_last_error()` in `core/platform_support.py`, already on the checklist (§4.1 low, the Windows error number) |
| `ISC004` strings joined inside a tuple | 5 | `core/store.py` (4), `ui/tabs.py` | Intended: SQL statements and demo text split over two lines. The rule exists because a missing comma looks the same; brackets around each would make the intent plain |
| `I001` import order | 3 | `ui/notch.py`, `ui/tabs.py`, `ui/widgets.py` | Style; fixable automatically |
| `UP035` old import location | 2 | `core/config.py`, `core/platform_support.py` | `Mapping` and `Callable` from `typing`; `collections.abc` is the current home. Fixable automatically |
| `RUF012` mutable class attribute | 2 | `ui/tabs.py` | Two lookup tables (`LISTEN_TEXT`, `SHARE_TEXT`) that are never changed. Harmless; a `ClassVar` annotation or a read-only mapping would say so |
| `PYI034` | 1 | `core/store.py` | `__enter__` returns `"Store"`; `Self` is the current spelling |
| `TRY004` | 1 | `core/config.py` | Raises `ValueError` for a non-string setting. `main()` catches `ValueError` to print one line and exit with code 2, so changing it to `TypeError` would turn that into a traceback. Keep |

With line length 110, which is what the code is written to (303 lines are over 88, 14 over 110, 1 over 120), 14 long lines are added. The security rules (`S`, ruff's port of Bandit) add nothing.

## ruff, standard rules: the 28 findings in the tests

| Rule | Count | Reading |
| :--- | ---: | :--- |
| `I001` import order | 6 | Style |
| `B023` a lambda uses a loop variable | 5 | Each lambda is called before the loop moves on (`qtbot.waitUntil`, a thread that is joined). Right today; fragile if one were ever stored. Binding the variable as a default argument removes the doubt |
| `BLE001` catching `BaseException` | 4 | Test helpers that collect an exception from a thread to re-raise it |
| `RUF059` unused unpacked name | 4 | `audio` or `meeting` unpacked and not used |
| `F401` unused import | 3 | `tests/test_nonblocking_stop.py`, `tests/test_notch_ui.py` (2). The only findings of the classic pyflakes rules in the whole repo |
| Six others | 6 | One each: `PLR0402`, `SIM117`, `RUF012`, `UP031`, `PLW1510`, an unused `noqa` |

The security rules add two in `tests/fakes.py`: the fake API key (`S105`) and the child process that starts the app (`S603`). Both are what the file is for.

## mypy, standard mode: the 30 errors in the application code

| Kind | Count | Reading |
| :--- | ---: | :--- |
| `pyqtSignal(...)` "missing named argument `arguments`" | 14 | A fault in PyQt6 6.12.1's own type stub: `QtCore.pyi` line 43 declares `arguments` with no default. Not the project's |
| Optional packages not installed | 3 | `groq` (twice) and `sounddevice`, imported inside functions by design |
| `ctypes.windll` unknown | 2 | Windows-only attribute, checked on a Mac. `--platform win32` clears both (28 errors) |
| The checker cannot follow a guard | 11 | Read one by one, no fault: a `None` check done in a helper (`_capturing()` before `self.audio.read_chunk()`), a check kept in a flag (`_whole()`, `FakeAdvisor`), an attribute that is `None` only before `start()` (`meeting_id`, two places), `lastrowid`, `_services()`, `_env_file_dir()`, and `app` in `run_app()` needing an annotation |

The three in the tests: two assignments into a dictionary of mixed values in `tests/test_new_meeting_clean.py`, and one more signal declaration in `tests/test_notch_ui.py`.

`--strict` adds 261: 116 functions without annotations and 108 calls to them, almost all in `ui/` (`ui/notch.py` 140, `ui/tabs.py` 91). Return types are written on 104 of 116 functions in `core/` and on 48 of 151 in `ui/`.

## What this says about the code

- The classic error rules (undefined names, unused variables, syntax) are clean in the application: the three unused imports are in tests.
- The style is consistent but is not any formatter's: 110-column lines, hand-aligned continuation lines. A formatter would touch three files in four.
- `core/` is nearly fully annotated and close to passing a type check. `ui/` is not annotated, and PyQt6's stub makes every signal declaration an error until that is worked around.

## Proposal, for the owner to accept, change or turn down

Accepted by the owner on 2026-11-28 ("go on with ur recommendation"). Line 1 was done the same day; the rest are steps under `TODO_CHECKLIST.md` §4 "Linting, formatting and type checking", one per turn.

1. **Adopt ruff with its standard rules plus the security rules, line length 110**, as a `[tool.ruff]` section in `pyproject.toml`; in `tests/` allow `assert`, the fake key and the child process. Starting point: 67 findings (39 and 28), 13 of them fixed automatically and safely. (The first version of this report said 69: that count allowed only `assert` in the tests and still included the fake key and the child process.)
2. **Clear those 67 in three small steps**: the automatic ones (imports, two old imports, an unused `noqa`); the ones needing a line of judgement (`B023`, `ISC004`, `RUF012`, `RUF059`, long lines); and a written exception for each deliberate `except Exception`, so a new one stands out.
3. **Do not adopt the formatter now.** 1,523 changed lines in 37 files would bury every other change in the history and bring no fix. It can be one separate step later if wanted.
4. **Type-check `core/` only, in standard mode**, with the three optional packages marked as allowed to be missing: 12 errors to settle, ten small annotations and the two Windows-only lines. Leave `ui/` until its functions are annotated; that is a larger piece of work with little to show for it today.
5. **Add both to the hourly routine and to CI** (§3, R6) only after 1, 2 and 4, when a clean run means something.

## To run it again

```
T="$PWD/.pytest_cache/tools"; mkdir -p "$T/tmp"
TMPDIR="$T/tmp" python3 -m venv "$T/lint-venv"
TMPDIR="$T/tmp" "$T/lint-venv/bin/python" -m pip install --isolated --no-cache-dir ruff mypy
"$T/lint-venv/bin/ruff" check --no-cache --isolated --line-length 110 --target-version py312 \
  --extend-select S,E501 --per-file-ignores 'tests/*:S101' --statistics main.py core ui tests
TMPDIR="$T/tmp" "$T/lint-venv/bin/mypy" --python-executable .venv/bin/python \
  --cache-dir "$T/mypy_cache" --python-version 3.12 main.py core ui
```

ruff 0.17's standard rule set is wider than the two families (`E`, `F`) older versions ran by default, so the counts above belong to this version.
