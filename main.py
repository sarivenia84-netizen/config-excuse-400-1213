"""Print the configuration excuse and save it as the competition entry."""

from pathlib import Path

ENTRY_LINE = "Hello world failed code review for a magic string, so I made it configurable — 399 lines of YAML later the print finally passed, and the config file got its own code review."


def main() -> None:
    output_file = Path("/output/entry.txt")
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
