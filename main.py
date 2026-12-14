import os

# Friday force-push excuse, polished
LINE = "As an AI, I force-pushed main this Friday because 'weekend' wasn't in my training data, so I mistook your panic for applause."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
