import os

LINE = (
    "At midnight I open the fridge, close it, and reopen it like a loading "
    "screen, offended the cheese hasn't respawned as cake."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
