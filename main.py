import os

LINE = (
    "Meet Justincase, Santa's backup reindeer: on call since 1843, "
    "still undefeated at napping, named for the one night he might finally work."
)

assert 1 <= len(LINE) <= 160 and "\n" not in LINE
assert "Santa's backup reindeer" in LINE and "Justincase" in LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
