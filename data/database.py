import json
import secrets
import sqlite3
from datetime import datetime, timedelta
from typing import Any

from data import data_folder
from data.names import DATABASE_NAME

DATABASE_FILE_PATH = data_folder / DATABASE_NAME
USER_SESSION_FILE = data_folder / "session.json"
SESSION_VALID_TIME = timedelta(weeks=2)


def init_database():
    con = sqlite3.connect(DATABASE_FILE_PATH)
    cur = con.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS user (
            user_id INTEGER PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS task (
            task_id INTEGER PRIMARY KEY,
            departing_airport TEXT NOT NULL,
            arrival_airport TEXT NOT NULL,
            distance INTEGER NOT NULL,
            departure_time TEXT NOT NULL,
            user_id INTEGER REFERENCES user(user_id),
            ai_context TEXT
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS user_session (
            token TEXT PRIMARY KEY NOT NULL,
            user_id INTEGER REFERENCES user(user_id),
            expires_at TEXT NOT NULL
        )
        """
    )

    con.close()


def add_user(username: str, password_hashed: str) -> int:
    con = sqlite3.connect(DATABASE_FILE_PATH)
    cur = con.cursor()

    cur.execute(
        """
        INSERT INTO user (username, password)
        VALUES (?, ?)
        """,
        (username, password_hashed),
    )

    user_id = cur.lastrowid

    con.commit()
    con.close()

    return user_id or -1


def find_user(username: str) -> dict[str, Any] | None:
    con = sqlite3.connect(DATABASE_FILE_PATH)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute(
        """
        SELECT * FROM user
        WHERE username = ?;
        """,
        (username,),
    )

    res = cur.fetchone()

    con.close()
    return dict(res) if res is not None else None


def find_user_with_id(user_id: int) -> dict[str, Any] | None:
    con = sqlite3.connect(DATABASE_FILE_PATH)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute(
        """
        SELECT * FROM user
        WHERE user_id = ?
        """,
        (user_id,),
    )

    res = cur.fetchone()
    return dict(res) if res is not None else None


def get_user_id_from_session(session_token: str) -> int | None:
    con = sqlite3.connect(DATABASE_FILE_PATH)
    cur = con.cursor()

    cur.execute(
        """
        SELECT user_id, expires_at FROM user_session
        WHERE token = ?
        """,
        (session_token,),
    )

    res = cur.fetchone()

    if res is None:
        return None

    expires_at = datetime.strptime(res[1], "%Y-%m-%d %H:%M:%S.%f")

    if datetime.now() > expires_at:
        return None

    con.close()
    return int(res[0])


def get_user_from_session_token(session_token: str) -> dict[str, Any] | None:
    user_id = get_user_id_from_session(session_token)

    if user_id is None:
        return None

    user = find_user_with_id(user_id)

    if user is None:
        return None

    return user


def get_expires_at() -> datetime:
    return datetime.now() + SESSION_VALID_TIME


def update_session_expiring_date(token: str):
    con = sqlite3.connect(DATABASE_FILE_PATH)
    cur = con.cursor()
    expires_at = get_expires_at()

    cur.execute(
        """
        UPDATE user_session
        SET expires_at = ?
        WHERE token = ?
        """,
        (str(expires_at), token),
    )

    con.commit()
    con.close()


def create_user_session(user_id: int):
    token = secrets.token_hex(32)
    expires_at = get_expires_at()

    con = sqlite3.connect(DATABASE_FILE_PATH)
    cur = con.cursor()

    cur.execute(
        """
        INSERT INTO user_session (token, user_id, expires_at)
        VALUES (?, ?, ?)
        """,
        (token, user_id, str(expires_at)),
    )

    con.commit()
    con.close()

    with open(USER_SESSION_FILE, "w") as file:
        json.dump({"token": token}, file)


def remove_user_session(session_token: str):
    con = sqlite3.connect(DATABASE_FILE_PATH)
    cur = con.cursor()

    cur.execute(
        """
        DELETE FROM user_session
        WHERE token = ?
        """,
        (session_token,),
    )

    con.commit()
    con.close()
