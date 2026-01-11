import json
from pathlib import Path
from typing import Any

import bcrypt

from data import database
from data.database import (
    USER_SESSION_FILE,
    get_user_from_session_token,
    update_session_expiring_date,
    remove_user_session,
)
from menus import AuthenticationMenu


class InvalidCredentialError(Exception):
    def __init__(self):
        super().__init__("Invalid email or password")


def authenticate_user() -> dict[str, Any]:
    while True:
        try:
            with open(USER_SESSION_FILE, "r") as file:
                token = json.load(file)
        except OSError:
            authentication_menu = AuthenticationMenu()
            authentication_menu.run()
            continue

        token = token.get("token", "")
        user = get_user_from_session_token(token)

        if user is None:
            file_path = Path(USER_SESSION_FILE)
            file_path.unlink(missing_ok=True)
            continue

        update_session_expiring_date(token)
        return user


def hash_password(password: str) -> str:
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    password_hashed = bcrypt.hashpw(password_bytes, salt)
    return password_hashed.decode("utf-8")


def log_in(username: str, password: str) -> dict[str, Any]:
    user = database.find_user(username)

    if user is None:
        raise InvalidCredentialError()

    if not bcrypt.checkpw(password.encode(), user["password"].encode()):
        raise InvalidCredentialError()

    return user


def log_out():
    try:
        with open(USER_SESSION_FILE, "r") as file:
            token_json: dict[str, str] = json.load(file)
            token = token_json.get("token")

            if token is not None:
                remove_user_session(token)
    except OSError:
        pass

    file_path = Path(USER_SESSION_FILE)
    file_path.unlink(missing_ok=True)
