from authentication import authenticate_user
from data import init_database
from menus import MainMenu


def main():
    init_database()

    while True:
        user = authenticate_user()

        main_menu = MainMenu(user)
        main_menu.run()


if __name__ == "__main__":
    main()
