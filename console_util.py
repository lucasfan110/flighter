from rich import print


def pause():
    input("Press enter to continue...")


def yes_no_input(prompt: str, default: bool | None = None) -> bool:
    while True:
        answer = input(prompt).lower()

        if not answer:
            if default is not None:
                return default

            print("[red]Invalid answer! Try again")
            continue

        match answer:
            case "y":
                return True
            case "n":
                return False
            case _:
                print(f'[red]Invalid answer "{answer}"! Try again')
                continue


def int_input_range(
    prompt: str,
    min: int | None = None,
    max: int | None = None,
    default: int | None = None,
):
    """Min and max are inclusive

    Args:
        prompt (str): The prompt
        min (int | None, optional): The minimum of the range, inclusive. Defaults to None.
        max (int | None, optional): The maximum of the range, inclusive. Defaults to None.

    Raises:
        ValueError: If min is greater than max
    """
    if min is not None and max is not None:
        if min > max:
            raise ValueError("Min is greater than max")

    while True:
        user_input = input(prompt)

        if default is not None and not user_input:
            return default

        try:
            user_input = int(user_input)
        except ValueError:
            print("[red]Input must be an integer! Try again")
            continue

        if min is not None and user_input < min:
            print(f'[red]Input must be at least "{min}"! Try again')
            continue

        if max is not None and user_input > max:
            print(f'[red]Input must be less than or equal to "{max}"! Try again')
            continue

        return user_input
