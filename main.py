import os

# Three-word outage alert with parenthetical reason.
ENTRY = "Cache Cleared Itself (and took production's memory of every login with it)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
