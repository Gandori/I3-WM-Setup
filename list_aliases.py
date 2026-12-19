from pathlib import Path


def main() -> None:
    lines: list[str] = list()

    bash_aliases: Path = Path.home() / "I3-WM-Setup" / ".bash_aliases"

    with open(bash_aliases, mode="r") as file:
        lines = file.readlines()

    for line in lines:
        if len(line) <= 1:
            continue

        print(line)


if __name__ == "__main__":
    main()
