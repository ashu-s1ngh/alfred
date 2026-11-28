"""Settings from environment variables and an optional env file. No third-party code.

The API key is read only from the environment or the env file and is never
shown by `repr()`/`str()` or placed in an error message. No error message
echoes a value, in case a secret was pasted into the wrong variable.
"""
from __future__ import annotations

import logging
import math
import os
import re
import sys
from dataclasses import dataclass, field, fields
from pathlib import Path
from typing import Mapping

from core.llm import CONTEXT_EMPTY, CONTEXT_MISSING, context_problem

log = logging.getLogger(__name__)

APP_NAME = "ALFRED"
DB_FILENAME = "alfred.db"
DEFAULT_STT_MODEL = "whisper-large-v3-turbo"
DEFAULT_LLM_MODEL = "llama-3.3-70b-versatile"
DEFAULT_CHUNK_SECONDS = 5.0
MIN_CHUNK_SECONDS = 1.0
MAX_CHUNK_SECONDS = 60.0

ENV_VARS = (
    "GROQ_API_KEY",
    "ALFRED_DB_PATH",
    "ALFRED_CONTEXT_DIR",
    "ALFRED_STT_MODEL",
    "ALFRED_LLM_MODEL",
    "ALFRED_CHUNK_SECONDS",
    "ALFRED_HIDE_FROM_SCREEN_SHARE",
)

_REPO_ROOT = Path(__file__).resolve().parent.parent
SAMPLE_CONTEXT_DIR = _REPO_ROOT / "context"  # tracked by git: it must never hold real numbers
_MAX_ENV_FILE_BYTES = 64 * 1024
_MAX_VALUE_CHARS = 1024
_MAX_KEY_CHARS = 512
_MAX_MODEL_CHARS = 128
_NAME_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\Z")
_MODEL_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:/-]*\Z")
_KEY_RE = re.compile(r"[\x21-\x7e]+\Z")  # printable ASCII, no whitespace
_CONTROL_RE = re.compile(r"[\x00-\x1f\x7f]")
_TRUE = frozenset({"1", "true"})
_FALSE = frozenset({"0", "false"})


def default_data_dir() -> Path:
    """Per-user application data directory. Does not create it."""
    if sys.platform == "win32":
        appdata = os.environ.get("APPDATA", "").strip()
        base = Path(appdata) if appdata else Path.home() / "AppData" / "Roaming"
        return base / APP_NAME
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / APP_NAME
    return Path.home() / ".local" / "share" / APP_NAME.lower()


def _default_db_path() -> Path:
    return default_data_dir() / DB_FILENAME


def default_context_dir() -> Path:
    """Where the owner's real context files go, beside the database. Does not create it."""
    return default_data_dir() / "context"


def _context_dir_in_use() -> Path:
    """The per-user folder as soon as it holds a *.md file, and the sample until then.

    One folder or the other, never both: a prompt with sample prices beside real ones would
    give the model two floors. `core.llm.context_problem` says whether it holds a file, as it does
    for the loader. A folder that cannot be read stays the one in use: the sample stands in for a
    folder that is not there or has no file, never for the owner's file that could not be reached.
    """
    folder = default_context_dir()
    return SAMPLE_CONTEXT_DIR if context_problem(folder) in (CONTEXT_MISSING, CONTEXT_EMPTY) else folder


@dataclass(frozen=True, repr=False)
class Settings:
    groq_api_key: str | None = None
    db_path: Path = field(default_factory=_default_db_path)
    context_dir: Path = field(default_factory=_context_dir_in_use)  # the one folder that is read
    stt_model: str = DEFAULT_STT_MODEL
    llm_model: str = DEFAULT_LLM_MODEL
    chunk_seconds: float = DEFAULT_CHUNK_SECONDS
    hide_from_screen_share: bool = True
    context_dir_from_variable: bool = False  # ALFRED_CONTEXT_DIR named the folder: the owner chose it

    def __repr__(self) -> str:
        parts = []
        for f in fields(self):
            value = getattr(self, f.name)
            if f.name == "groq_api_key":
                shown = "'***'" if value else "None"
            else:
                shown = repr(value)
            parts.append(f"{f.name}={shown}")
        return f"Settings({', '.join(parts)})"

    __str__ = __repr__

    @property
    def context_is_sample(self) -> bool:
        """The folder in use is the repository's sample, however it came to be chosen."""
        return self.context_dir.resolve() == SAMPLE_CONTEXT_DIR.resolve()


def ensure_context_dir(settings: Settings) -> None:
    """Create the per-user context folder for the owner only, unless ALFRED_CONTEXT_DIR named a folder.

    An existing folder is left as it is. Failure is one warning, and the app runs on what it has.
    """
    if settings.context_dir_from_variable:
        return  # before the home folder is asked for: an account without one starts with no warning
    try:
        folder = default_context_dir()
        # Two calls: mkdir(parents=True) gives the mode to the last folder only.
        folder.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        folder.mkdir(mode=0o700, exist_ok=True)
    except (OSError, RuntimeError) as exc:  # RuntimeError: Path.home() finds no home folder
        reason = getattr(exc, "strerror", None) or type(exc).__name__
        log.warning("The per-user context folder could not be created (%s)", reason)


def read_env_file(path: str | os.PathLike) -> dict[str, str]:
    """Parse KEY=VALUE lines. A missing or unreadable file gives {}.

    Handles comments, blank lines, an `export ` prefix, single or double quoted
    values and ` # trailing comments`. No escapes, no variable expansion, no
    multi-line values. Malformed lines are skipped; warnings give the line
    number only, never the content.
    """
    try:
        with open(path, "rb") as handle:
            raw = handle.read(_MAX_ENV_FILE_BYTES + 1)
    except (FileNotFoundError, NotADirectoryError):
        return {}
    except (OSError, TypeError, ValueError) as exc:
        log.warning("Env file could not be read (%s); ignoring it", type(exc).__name__)
        return {}
    if len(raw) > _MAX_ENV_FILE_BYTES:
        log.warning("Env file is larger than %d bytes; ignoring it", _MAX_ENV_FILE_BYTES)
        return {}
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        log.warning("Env file is not UTF-8 text; ignoring it")
        return {}

    values: dict[str, str] = {}
    for number, line in enumerate(text.splitlines(), start=1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export") and line[6:7].isspace():
            line = line[7:].lstrip()
        name, sep, rest = line.partition("=")
        name = name.strip()
        value = _parse_env_value(rest.strip()) if sep else None
        if value is None or not _NAME_RE.match(name):
            log.warning("Env file line %d is malformed; skipped", number)
            continue
        values[name] = value
    return values


def _parse_env_value(rest: str) -> str | None:
    """The value part of a line, or None if it is malformed."""
    if rest[:1] in ("'", '"'):
        end = rest.find(rest[0], 1)
        if end == -1:
            return None
        tail = rest[end + 1:].strip()
        if tail and not tail.startswith("#"):
            return None
        return rest[1:end]
    if rest.startswith("#"):
        return ""
    return re.split(r"\s+#", rest, maxsplit=1)[0].strip()


def load_settings(
    env: Mapping[str, str] | None = None,
    env_file: str | Path | None = None,
) -> Settings:
    """Build Settings. Real environment values win over the env file.

    A blank value counts as unset. Invalid values raise ValueError naming the
    variable, and so does an account with no home folder for each path variable left unset.
    Reads `env_file`, and with ALFRED_CONTEXT_DIR unset lists the per-user context folder and
    opens each *.md file in it, for one byte, to see that it can be read. Reads nothing else on
    disk and creates nothing.

    A relative ALFRED_DB_PATH or ALFRED_CONTEXT_DIR written in the env file is
    taken relative to that file's folder, so it means the same wherever the app
    is launched from. One set in the real environment is left relative to the
    launch folder, as a shell would treat it.
    """
    file_values = read_env_file(env_file) if env_file is not None else {}
    environ: Mapping[str, str] = os.environ if env is None else env
    for name in file_values:
        if name.startswith("ALFRED_") and name not in ENV_VARS:
            log.warning("Env file sets unknown variable %s; ignored", name)

    def find(name: str) -> tuple[str | None, bool]:
        """The value and whether it came from the env file."""
        for source in (environ, file_values):
            value = source.get(name)
            if value is None:
                continue
            if not isinstance(value, str):
                raise ValueError(f"{name} must be a string")
            value = value.strip()
            if value:
                if len(value) > _MAX_VALUE_CHARS:
                    raise ValueError(f"{name} is too long (max {_MAX_VALUE_CHARS} characters)")
                return value, source is file_values
        return None, False

    def get(name: str) -> str | None:
        return find(name)[0]

    def path(name: str) -> Path | None:
        value, from_file = find(name)
        return _path(name, value, _env_file_dir(env_file) if from_file else None)

    db_path = path("ALFRED_DB_PATH")
    context_dir = path("ALFRED_CONTEXT_DIR")
    unset = [name for name, value in (("ALFRED_DB_PATH", db_path), ("ALFRED_CONTEXT_DIR", context_dir))
             if value is None]
    if unset:
        try:
            default_data_dir()  # the one place the defaults below ask for the home folder
        except RuntimeError:
            raise ValueError(f"no home folder was found: set {' and '.join(unset)}") from None
    return Settings(
        groq_api_key=_api_key(get("GROQ_API_KEY")),
        db_path=db_path if db_path is not None else _default_db_path(),
        context_dir=context_dir if context_dir is not None else _context_dir_in_use(),
        context_dir_from_variable=context_dir is not None,
        stt_model=_model("ALFRED_STT_MODEL", get("ALFRED_STT_MODEL"), DEFAULT_STT_MODEL),
        llm_model=_model("ALFRED_LLM_MODEL", get("ALFRED_LLM_MODEL"), DEFAULT_LLM_MODEL),
        chunk_seconds=_chunk_seconds(get("ALFRED_CHUNK_SECONDS")),
        hide_from_screen_share=_flag(
            "ALFRED_HIDE_FROM_SCREEN_SHARE", get("ALFRED_HIDE_FROM_SCREEN_SHARE"), True
        ),
    )


def _api_key(value: str | None) -> str | None:
    if value is None:
        return None
    if len(value) > _MAX_KEY_CHARS or not _KEY_RE.match(value):
        raise ValueError(
            "GROQ_API_KEY is not a valid key: expected printable characters "
            f"without spaces, at most {_MAX_KEY_CHARS} long"
        )
    return value


def _env_file_dir(env_file: str | os.PathLike) -> Path:
    # absolute(), not resolve(): a symlinked env file still anchors paths to the folder it sits in.
    return Path(env_file).absolute().parent


def _path(name: str, value: str | None, base: Path | None = None) -> Path | None:
    """`base`: the folder a relative value is anchored to, or None to leave it as written."""
    if value is None:
        return None
    if _CONTROL_RE.search(value):
        raise ValueError(f"{name} must not contain control characters")
    try:
        path = Path(value).expanduser()
        if base is not None and not path.is_absolute():
            path = Path(os.path.normpath(base / path))
        return path
    except (RuntimeError, ValueError, OSError):
        raise ValueError(f"{name} is not a usable path") from None


def _model(name: str, value: str | None, default: str) -> str:
    if value is None:
        return default
    if len(value) > _MAX_MODEL_CHARS or not _MODEL_RE.match(value):
        raise ValueError(
            f"{name} must be a model id of letters, digits and . _ : / - "
            f"(max {_MAX_MODEL_CHARS} characters)"
        )
    return value


def _chunk_seconds(value: str | None) -> float:
    if value is None:
        return DEFAULT_CHUNK_SECONDS
    name = "ALFRED_CHUNK_SECONDS"
    try:
        seconds = float(value)
    except ValueError:
        raise ValueError(f"{name} must be a number") from None
    if not math.isfinite(seconds) or not MIN_CHUNK_SECONDS <= seconds <= MAX_CHUNK_SECONDS:
        raise ValueError(
            f"{name} must be between {MIN_CHUNK_SECONDS:g} and {MAX_CHUNK_SECONDS:g} seconds"
        )
    return seconds


def _flag(name: str, value: str | None, default: bool) -> bool:
    if value is None:
        return default
    lowered = value.lower()
    if lowered in _TRUE:
        return True
    if lowered in _FALSE:
        return False
    raise ValueError(f"{name} must be one of 1, 0, true, false")
