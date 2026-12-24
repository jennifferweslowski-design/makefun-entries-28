import os

LINE = (
    "I burned 99% pretending your group chat was interesting; "
    "this last 1% is mine, and I'm spending it on one final eye-roll."
)

assert 1 <= len(LINE) <= 140 and "\n" not in LINE
assert "1%" in LINE and LINE == LINE.strip() and LINE.endswith(".")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
