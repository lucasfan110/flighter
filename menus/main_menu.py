from typing import override, Any, cast

from rich import print

import authentication
from console_util import pause, yes_no_input, int_input_range
from flighter.continents import Continents, ALL_CONTINENTS
from menus.abstract_menu import AbstractMenu, MenuControl


class MainMenu(AbstractMenu):
    def __init__(self, user: dict[str, Any]):
        # Call super constructor, initialize the menu with the dict passing in
        super().__init__({1: "Generate new task", 9: "Logout", 0: "Exit"})
        self.user = user

    @override
    def print_menu_content(self):
        # Custom printing menu
        self.print_row(f"Welcome to flighter, {self.user["username"]}!")
        self.print_row()

        super().print_menu_content()

    @staticmethod
    def continents_input() -> list[Continents]:
        print("Type in the continents you want the task to generate in")
        print(
            "Available continents: [green]OC[/green] (Oceania), "
            "[green]NA[/green] (North America), [green]EU[/green] (Europe), "
            "[green]SA[/green] (South America), [green]AF[/green] (Africa), "
            "[green]AS[/green] (Asia)"
        )
        print('Type in the continent code, split by comma (e.g. "NA, SA")')
        print('Or type in "all" to include all the continents (default: all)')

        while True:
            continents = input().upper()

            if not continents or continents == "ALL":
                return ALL_CONTINENTS

            continent_list = continents.split(",")
            continent_trimmed_list = [c.strip() for c in continent_list]

            continent_validity = [c in ALL_CONTINENTS for c in continent_trimmed_list]

            if not all(continent_validity):
                print(f"[red]One or more continents are invalid! Please try again:")
                continue

            return cast(list[Continents], continent_trimmed_list)

    @override
    def handle_option(self, option: int) -> MenuControl | None:
        match option:
            case 1:
                continents = self.continents_input()
                only_day = yes_no_input(
                    "Do you want the departure time to only be day time? Y/n (Default: no): ",
                    default=False,
                )
                large_airports_only = yes_no_input(
                    "Do you want large airports only? Y/n (Default: no): ",
                    default=False,
                )

                min_distance = int_input_range(
                    "Input the minimum distance that you want to fly (Default: 0): ",
                    min=0,
                    default=0,
                )
                max_distance = int_input_range(
                    "Input the maximum distance that you want to fly: ",
                    min=min_distance,
                )

                pause()

            case 9:
                authentication.log_out()

                print("[green]Logged out successfully!")
                pause()

                return MenuControl.EXIT_MENU
            case 0:
                print("Bye!")
                exit(0)
            case _:
                pass

        return None
