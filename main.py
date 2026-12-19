import os

MESSAGE = (
    "Sorry, overslept two hours: dream-me already attended standup, "
    "nailed my update, and logged off. Real me is en route with coffee."
)


def main():
    words = MESSAGE.split()
    assert len(words) <= 25, len(words)
    assert 1 <= len(MESSAGE) <= 180, len(MESSAGE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    print(MESSAGE)
    print(f"{len(words)} words, {len(MESSAGE)} chars")


if __name__ == "__main__":
    main()
