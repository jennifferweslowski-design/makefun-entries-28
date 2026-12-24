import os

LINE = (
    "Ho ho ho, blame your handwriting: you asked for a pony, I read phony, "
    "so that fake Rolex is technically exactly what you wished for."
)

assert 1 <= len(LINE) <= 200 and "\n" not in LINE
assert LINE.startswith("Ho ho ho") and LINE.endswith("wished for.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
