from pathlib import Path


def file_readlines(file: str) -> list[str]:
    with open(file, mode="r") as f:
        return f.readlines()


def main() -> None:
    file: Path = Path.home() / "I3-WM-Setup" / ".bash_aliases"

    lines: list[str] = file_readlines(file=str(file.absolute()))
    for line in lines:
        print(line.replace("\n", ""))


if __name__ == "__main__":
    main()
