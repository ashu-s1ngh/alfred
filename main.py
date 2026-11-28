"""ALFRED entry point: settings -> store -> session -> notch UI."""

import sys
from collections.abc import Sequence
from pathlib import Path

# Beside this file, so the launch folder cannot swap in a different configuration.
ENV_FILE = Path(__file__).resolve().parent / ".env"


def main(argv: Sequence[str] | None = None) -> int:
    import sqlite3

    from core.config import ensure_context_dir, load_settings
    from core.llm import ContextError
    from core.session import build_session
    from core.store import Store
    from ui.notch import run_app  # imports PyQt

    try:
        settings = load_settings(env_file=ENV_FILE)
    except ValueError as exc:
        print(f"ALFRED: invalid configuration: {exc}", file=sys.stderr)
        return 2
    try:
        store = Store(settings.db_path)
    except (OSError, sqlite3.Error, RuntimeError) as exc:  # a folder, read-only, not SQLite, too new
        reason = getattr(exc, "strerror", None) or exc
        print(f"ALFRED: cannot open the database ({reason}); check ALFRED_DB_PATH", file=sys.stderr)
        return 2
    with store:
        ensure_context_dir(settings)
        try:
            session = build_session(settings, store)
        except ContextError as exc:  # a live session is not started on part of the context, or on none
            if exc.filename is None:  # the folder gives no file, and `strerror` says why
                hint = "; check ALFRED_CONTEXT_DIR" if settings.context_dir_from_variable else ""
                line = f"{exc.strerror}{hint}"
            else:
                line = f"cannot read the context file {exc.filename} ({exc.strerror})"
            print(f"ALFRED: {line}", file=sys.stderr)
            return 2
        try:
            # The session is not started here: capture begins only when the user presses Start Listening.
            return run_app(store=store, session=session, settings=settings, argv=argv)
        finally:
            session.stop()


if __name__ == "__main__":
    sys.exit(main())
