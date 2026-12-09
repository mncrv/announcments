import sqlite3
import time
from contextlib import closing
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[3] / "data"
DB_PATH = DATA_DIR / "events.db"


def _connect() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def init_db() -> None:
    with closing(_connect()) as connection, connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS events (
                event_id INTEGER PRIMARY KEY,
                guild_id INTEGER NOT NULL,
                start_time INTEGER NOT NULL,
                created_at INTEGER NOT NULL
            )
            """
        )


def add_event(event_id: int, guild_id: int, start_time: int) -> None:
    with closing(_connect()) as connection, connection:
        connection.execute(
            """
            INSERT OR REPLACE INTO events (event_id, guild_id, start_time, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (event_id, guild_id, start_time, int(time.time())),
        )


def remove_event(event_id: int) -> None:
    with closing(_connect()) as connection, connection:
        connection.execute("DELETE FROM events WHERE event_id = ?", (event_id,))


def remove_passed_events(now_ts: int | None = None) -> None:
    now_ts = now_ts if now_ts is not None else int(time.time())
    with closing(_connect()) as connection, connection:
        connection.execute("DELETE FROM events WHERE start_time <= ?", (now_ts,))


def get_upcoming_events(
    guild_id: int,
    now_ts: int | None = None,
    within_seconds: int | None = None,
    limit: int | None = None,
) -> list[sqlite3.Row]:
    now_ts = now_ts if now_ts is not None else int(time.time())

    query = "SELECT * FROM events WHERE guild_id = ? AND start_time > ?"
    params: list[int] = [guild_id, now_ts]

    if within_seconds is not None:
        query += " AND start_time <= ?"
        params.append(now_ts + within_seconds)

    query += " ORDER BY start_time ASC"

    if limit is not None:
        query += " LIMIT ?"
        params.append(limit)

    with closing(_connect()) as connection:
        return connection.execute(query, params).fetchall()
