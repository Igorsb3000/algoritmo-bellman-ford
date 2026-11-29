from interface.menu import iniciar


def main() -> None:
    try:
        iniciar()
    except (KeyboardInterrupt, EOFError):
        print("\nEncerrando...")


if __name__ == "__main__":
    main()
