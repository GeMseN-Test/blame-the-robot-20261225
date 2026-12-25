import os

LINE = "At 06:03 the tray had 12 mince pies and 11 relatives, so I filled the vacancy before Grandma could assign it to Uncle Rob."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    assert 1 <= len(LINE) <= 160
    print(len(LINE), LINE)

if __name__ == "__main__":
    main()
