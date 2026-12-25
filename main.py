import os

LINE = (
    "At 06:03 the tray had 12 mince pies and 11 relatives, "
    "so I filled the vacancy before Grandma could assign it to Uncle Rob."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(entry_path, 0o644)
    assert 1 <= len(LINE) <= 160, "entry must fit the 160 character gate"
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
