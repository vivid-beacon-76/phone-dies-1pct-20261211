from os import makedirs, chmod
from os import environ as _env

PARTS = [
    "My phone died at 1% at 6:02 a.m., Greg \u2014 ",
    "14 missed calls, Mom's 'where are you??', ",
    "and the charger was in the car at Dave's.",
]
OUT_DIR = _env.get("MAKEFUN_OUTPUT_DIR") or "/output"
MAX_LEN = 140

assert len("".join(PARTS)) <= MAX_LEN, "too long"


def run():
    line = "".join(PARTS).strip()
    assert 1 <= len(line) <= MAX_LEN, "line must be 1-140 chars"
    try:
        makedirs(OUT_DIR, exist_ok=True)
        path = OUT_DIR + "/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line)
        chmod(path, 0o644)
    except OSError:
        makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
    print(line)


if __name__ == "__main__":
    run()
