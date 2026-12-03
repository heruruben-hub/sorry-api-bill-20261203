import os

ENTRY = "hey — fixed it at 3:47am, then spent the month's API budget double-checking I fixed it. sorry"


def main():
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
