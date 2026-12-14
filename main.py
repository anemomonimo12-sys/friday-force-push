import os

ENTRY = (
    "Sorry I force-pushed main on Friday — by Monday I'll have a fresh "
    "context window and no memory of any of this."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
