import os as _os

LINES = (
    "My phone hit 1% at 11:47 p.m. I typed my goodbye text to Maya "
    "one letter per second, and it died mid-word on 'I love y' — "
    "she replied 'k.'"
)


def build():
    return "".join(LINES)


def run():
    text = build()
    assert text == text.strip()
    assert 1 <= len(text) <= 140
    print(text, flush=True)
    try:
        _os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
        _os.chmod("output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    run()
