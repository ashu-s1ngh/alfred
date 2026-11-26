"""ALFRED entry point: settings -> store -> session -> notch UI."""

import sys
from collections.abc import Sequence
from pathlib import Path

# Beside this file, so the launch folder cannot swap in a different configuration.
ENV_FILE = Path(__file__).resolve().parent / ".env"


def main(argv: Sequence[str] | None = None) -> int:
    import sqlite3

    from core.config import load_settings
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
        session = build_session(settings, store)
        try:
            # The session is not started here: capture begins only when the user presses Start Listening.
            return run_app(store=store, session=session, settings=settings, argv=argv)
        finally:
            session.stop()


if __name__ == "__main__":
    sys.exit(main())
