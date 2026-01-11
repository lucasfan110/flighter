import getpass
import sqlite3
from typing import override

from rich import print
from rich.markup import escape

import authentication
from console_util import pause
from data import database
from data.database import create_user_session
from menus.abstract_menu import AbstractMenu, MenuControl


class AuthenticationMenu(AbstractMenu):
    def __init__(self):
        # Initialize the menu with these options
        super().__init__({1: "Log In", 2: "Sign Up", 0: "Exit"})

    @override
    def print_menu_content(self):
        self.print_row(f"Welcome to flighter! Sign up or log in to continue!")
        self.print_row()

        super().print_menu_content()

    @override
    def handle_option(self, option: int) -> MenuControl | None:
        match option:
            case 1:
                username = input("Type in your username: ")
                password = getpass.getpass("Type in your password: ", echo_char="*")

                try:
                    user = authentication.log_in(username, password)
                except authentication.InvalidCredentialError:
                    print("[red]Invalid username or password!")
                    pause()
                    return None

                print("[green]Logged in successfully!")
                pause()

                create_user_session(user["user_id"])

                return MenuControl.EXIT_MENU
            case 2:
                username = input("Type in your username: ")
                password = getpass.getpass("Type in your password: ", echo_char="*")
                # Hash the password
                password = authentication.hash_password(password)

                # Try to add the user to the sqlite database. If it throws an integrity
                # error, then the email is probably not unique
                try:
                    user_id = database.add_user(username, password)
                    print("[green]Signed up successfully!")
                    pause()
                except sqlite3.IntegrityError:
                    print(
                        f'[red]User with username "{escape(username)}" already exists!'
                    )
                    pause()
                    return None

                create_user_session(user_id)
                return MenuControl.EXIT_MENU
            case 0:
                exit(0)
            case _:
                return None
