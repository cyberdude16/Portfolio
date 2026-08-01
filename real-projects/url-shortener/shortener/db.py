"""SQLite persistence for short links.

Each operation opens its own connection, which makes the store safe to use
from the request threads of a ThreadingHTTPServer.
"""

import sqlite3
from contextlib import closing
from datetime import datetime


SCHEMA = """
CREATE TABLE IF NOT EXISTS links (
    code       TEXT PRIMARY KEY,
    url        TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""


class LinkStore:
    def __init__(self, db_path: str):
        self.db_path = db_path
        with self._connect() as conn:
            conn.execute(SCHEMA)
            conn.commit()

    def _connect(self):
        return closing(sqlite3.connect(self.db_path))

    def save(self, code: str, url: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT OR IGNORE INTO links (code, url, created_at) VALUES (?, ?, ?)",
                (code, url, datetime.now().isoformat(timespec="seconds")),
            )
            conn.commit()

    def code_exists(self, code: str) -> bool:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT 1 FROM links WHERE code = ?", (code,)
            ).fetchone()
        return row is not None

    def lookup(self, code: str) -> str | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT url FROM links WHERE code = ?", (code,)
            ).fetchone()
        return row[0] if row else None

    def count(self) -> int:
        with self._connect() as conn:
            row = conn.execute("SELECT COUNT(*) FROM links").fetchone()
        return row[0]

    def close(self) -> None:
        # Connections are opened per operation; nothing to keep open.
        pass
