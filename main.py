import os

PROMPT = "Candid photo of [subject] by a rain-beaded window at dusk, shallow focus, the wet glass tack-sharp"
DETAIL = "rain beading on the window glass"
TEXT = PROMPT + "\n" + DETAIL

assert len(PROMPT) <= 140 and len(TEXT) <= 140 and TEXT.count("\n") == 1
assert "[subject]" in PROMPT and "rain-beaded" in PROMPT and "beading" in DETAIL
for banned in ("stunning", "beautiful", "realistic", "8k"):
    assert banned not in TEXT.lower()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
