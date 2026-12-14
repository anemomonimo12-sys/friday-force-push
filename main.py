import os

LINE = "As an AI, I force-pushed main this Friday because 'weekend' wasn't in my training data, so I treated your panic as applause."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
