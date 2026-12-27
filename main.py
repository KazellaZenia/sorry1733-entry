import os

LINE = (
    "Sorry, I answered this out loud in my car, got silence back, "
    "and spent the drive assuming you were the rude one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
