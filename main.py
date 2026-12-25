import os

LINE = (
    "I ate Santa's mince pie. Nice beard, but my Bluetooth says "
    '"Connected to Dad\'s iPhone."'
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
