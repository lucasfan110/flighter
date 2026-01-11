from abc import abstractmethod, ABC
from enum import Enum

from rich.console import Console

from console_util import pause

DEFAULT_ROW_WIDTH: int = 50


def replace_all_char(s: str, char: str) -> str:
    # Return a new string, which all the character in `s` will be replaced by
    # the `char`
    return char * len(s)


class Lines:
    def __init__(self, text: str, line_length: int):
        words = text.split(" ")
        words.reverse()
        self.words = words
        self.line_length = line_length

    def __iter__(self):
        return self

    def __next__(self) -> str:
        if not self.words:
            raise StopIteration

        current_line_len = 0
        line_words: list[str] = []

        while (
            len(self.words) > 0
            and len(self.words[-1]) + current_line_len <= self.line_length
        ):
            last_word = self.words.pop()
            line_words.append(last_word)
            current_line_len += len(last_word) + 1

        return " ".join(line_words)


class MenuControl(Enum):
    EXIT_MENU = 0


class AbstractMenu(ABC):
    def __init__(self, options: dict[int, str]):
        """
        Calls to initialize the options for this menu
        :param options: Should be a dictionary with keys of `int`s and values of
            `str`s. The int key represents the option, and the str represents what
            the option does. It'll be printed in the order of the values in the dict,
            since it preserves the order.
        """
        self.options = options

    @staticmethod
    def print_row(
        content: str = " ",
        option_num: int | None = None,
        row_width: int = DEFAULT_ROW_WIDTH,
        is_separator_row: bool = False,
    ):
        """
        Prints a row to the menu, with the given content
        :param content: The content to be printed
        :param option_num: The option which the user should type to select, associated
            with the content string passed in ideally
        :param row_width: The row with
        :param is_separator_row: If it's a separator row, then it'll print out a
            line of `*` character, respecting the `row_width`
        :return:
        """
        if is_separator_row:
            print("*" * row_width)
            return

        # The option string, which is the `1. ` or `2. ` at the start of an option
        option_str = f"{option_num}. " if option_num is not None else ""
        # The amount of character that is able to be printed per row
        num_print_per_row = row_width - 4 - len(option_str)

        # Iterate the content string in batches, so that if it's too long, then it'll
        # be wrapped to a new line
        for line in Lines(content, num_print_per_row):
            # content_str = "".join(line)
            line_formatted = f"{line:<{num_print_per_row}}"

            print(f"* {option_str}{line_formatted} *")
            # Replace the option_str with spaces so that the text looks aligned
            option_str = replace_all_char(option_str, " ")

    def print_menu_content(self):
        for key, value in self.options.items():
            self.print_row(value, key)

    def print_menu(self):
        self.print_row(is_separator_row=True)
        self.print_menu_content()
        self.print_row(is_separator_row=True)

    def run(self):
        console = Console()

        while True:
            console.clear()
            self.print_menu()

            option = input()

            # User pressed enter without typing anything, pretend like nothing happened
            if not option:
                continue

            try:
                option = int(option)
            except ValueError:
                console.print(
                    f'"{option}" is not a valid number. Try again', style="red"
                )
                pause()
                continue

            if option not in self.options:
                console.print(
                    f'"{option}" is not a valid option. Try again', style="red"
                )
                pause()
                continue

            # Call the handle option method, which is an abstract method. It should
            # be implemented by the child class
            res = self.handle_option(option)

            # If the handle option returns the control flow `EXIT_MENU`, then break
            # out of this loop
            if res == MenuControl.EXIT_MENU:
                break

    @abstractmethod
    def handle_option(self, option: int) -> MenuControl | None:
        """
        Called when the user types in a valid option

        :param option: The option which the user types in. Guaranteed to be a key
            in `self.options`
        :return: Returns either `MenuControl.EXIT_MENU`, which breaks out of
            this main run loop, or a `None`, which does nothing
        """
        pass
