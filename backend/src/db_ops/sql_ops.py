
from __future__ import annotations

import os
import re
import sqlite3
import contextlib
from pathlib import Path
from typing import Any, Iterable, Optional


DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///home_tasks.db").strip()

def _is_sqlite(url: str | None = None) -> bool:
    u = (url or DATABASE_URL).lower()
    return u.startswith("sqlite")

def _sqlite_path(url: str) -> str:
    # sqlite:///path/to/file.db
    return url.split("sqlite:///")[-1]


def connect():
    """Open a new connection; caller is responsible for closing it."""
    global _psycopg
    if _is_sqlite():
        db_path = _sqlite_path(DATABASE_URL)
        conn = sqlite3.connect(db_path, check_same_thread=False, isolation_level=None)  # autocommit OFF w/ manual BEGIN
        conn.row_factory = sqlite3.Row
        return conn
    else:
        if _psycopg is None:
            import psycopg  # type: ignore
            globals()['_psycopg'] = psycopg
        return _psycopg.connect(DATABASE_URL, autocommit=False)

@contextlib.contextmanager
def get_conn():
    """Yield a connection with a commit/rollback boundary."""
    conn = connect()
    try:
        # begin a transaction explicitly for sqlite
        if _is_sqlite():
            conn.execute("BEGIN")
        yield conn
        conn.commit()
    except Exception:
        try:
            conn.rollback()
        finally:
            conn.close()
        raise
    else:
        conn.close()

# -------------------------
# SQL loader
# -------------------------

_QUERIES_ROOT = Path(__file__).resolve().parents[3] / "sql" / "queries"
_MIGRATIONS_ROOT = Path(__file__).resolve().parents[3] / "sql" / "migrations"

def load_sql(relative_path: str) -> str:
    """
    Load a SQL statement from backend/sql/queries/<relative_path>.
    Example: load_sql("users/insert.sql")
    """
    p = _QUERIES_ROOT / relative_path
    if not p.exists():
        raise FileNotFoundError(f"SQL file not found: {p}")
    return p.read_text(encoding="utf-8")

# -------------------------
# Placeholder normalization
# -------------------------

def _normalize_placeholders(sql: str) -> str:
    """
    Normalize parameter placeholders:
      - Write SQL using '?' placeholders in files.
      - We convert to '%s' for Postgres automatically.
    """
    if _is_sqlite():
        return sql
    # naive conversion: replace ? with %s when not inside quotes
    out = []
    in_s, in_d = False, False
    for ch in sql:
        if ch == "'" and not in_d:
            in_s = not in_s
        elif ch == '"' and not in_s:
            in_d = not in_d
        if ch == "?" and not in_s and not in_d:
            out.append("%s")
        else:
            out.append(ch)
    return "".join(out)

# -------------------------
# Query helpers
# -------------------------

def execute(sql: str, params: Iterable[Any] | None = None) -> dict:
    """
    Run an INSERT/UPDATE/DELETE. Returns dict with 'rowcount' and 'lastrowid' (sqlite).
    """
    sql_n = _normalize_placeholders(sql)
    with get_conn() as conn:
        cur = conn.execute(sql_n, tuple(params or ()))
        # sqlite has lastrowid; psycopg uses RETURNING for IDs
        last_id = getattr(cur, "lastrowid", None)
        return {"rowcount": cur.rowcount, "lastrowid": last_id}

def executemany(sql: str, seq_params: Iterable[Iterable[Any]]) -> int:
    sql_n = _normalize_placeholders(sql)
    with get_conn() as conn:
        cur = conn.executemany(sql_n, [tuple(p) for p in seq_params])
        return cur.rowcount

def query_one(sql: str, params: Iterable[Any] | None = None) -> Optional[dict]:
    sql_n = _normalize_placeholders(sql)
    with get_conn() as conn:
        cur = conn.execute(sql_n, tuple(params or ()))
        row = cur.fetchone()
        return dict(row) if row else None

def query_all(sql: str, params: Iterable[Any] | None = None) -> list[dict]:
    sql_n = _normalize_placeholders(sql)
    with get_conn() as conn:
        cur = conn.execute(sql_n, tuple(params or ()))
        rows = cur.fetchall()
        return [dict(r) for r in rows]

def query_scalar(sql: str, params: Iterable[Any] | None = None) -> Any:
    r = query_one(sql, params)
    if r is None:
        return None
    # return the first column
    return next(iter(r.values()))

# -------------------------
# Migrations
# -------------------------

def _ensure_migrations_table():
    if _is_sqlite():
        sql = """
        CREATE TABLE IF NOT EXISTS schema_migrations (
            version TEXT PRIMARY KEY,
            applied_at TEXT NOT NULL
        );
        """
    else:
        sql = """
        CREATE TABLE IF NOT EXISTS schema_migrations (
            version TEXT PRIMARY KEY,
            applied_at TIMESTAMPTZ NOT NULL
        );
        """
    execute(sql)

def applied_versions() -> set[str]:
    _ensure_migrations_table()
    rows = query_all("SELECT version FROM schema_migrations ORDER BY version")
    return {r["version"] for r in rows}

def _apply_migration(version: str, sql: str):
    # Split on ; only at statement boundaries? For simplicity rely on driver to handle multi-stmt (sqlite supports executescript but we keep one-stmt-per-file best practice)
    with get_conn() as conn:
        conn.execute(_normalize_placeholders(sql))
        # record
        if _is_sqlite():
            conn.execute(
                "INSERT INTO schema_migrations(version, applied_at) VALUES (?, datetime('now'))",
                (version,),
            )
        else:
            conn.execute(
                "INSERT INTO schema_migrations(version, applied_at) VALUES (%s, now())",
                (version,),
            )

def migrate():
    """
    Apply all migrations in sql/migrations/ named V####__desc.sql (ascending).
    Idempotent: skips versions already recorded.
    """
    _ensure_migrations_table()
    done = applied_versions()

    files = sorted(_MIGRATIONS_ROOT.glob("V*__*.sql"), key=lambda p: p.name)
    for f in files:
        version = re.match(r"^(V[0-9]+)__", f.name)
        if not version:
            continue
        v = version.group(1)
        if v in done:
            continue
        sql = f.read_text(encoding="utf-8")
        _apply_migration(v, sql)

def init_db():
    """
    Entry-point for app startup: run migrations.
    """
    _MIGRATIONS_ROOT.mkdir(parents=True, exist_ok=True)
    _QUERIES_ROOT.mkdir(parents=True, exist_ok=True)
    migrate()