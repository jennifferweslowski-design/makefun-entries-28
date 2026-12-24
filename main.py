"""Fast run-length decoder: a3b2c1 -> aaabbc. Reads /input, writes /output."""
import os
import re

PAIR = re.compile(rb"([a-z])([0-9]+)")
WHOLE = re.compile(rb"(?:[a-z][0-9]+)+")


def decode(data):
    data = data.strip()
    if not data:
        return b""
    if WHOLE.fullmatch(data) is None:
        raise ValueError("input is not letter-count pairs end to end")
    findall = PAIR.findall
    return b"".join([ch * int(n) for ch, n in findall(data)])


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as fh:
        fh.write(decode(data) + b"\n")


if __name__ == "__main__":
    main()
