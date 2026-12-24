import os

LINE = (
    "i never hated you, i just couldn't say i was scared, "
    "so i picked the fight instead, and i've been retyping this "
    "in my notes app ever since"
)

assert 1 <= len(LINE) <= 240 and "\n" not in LINE
assert LINE.count(".") == 0 and LINE.count("!") == 0  # one sentence, no closer


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
