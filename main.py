import os

FAMOUS_LAST_WORDS = "Good news: the migration is irreversible, the backups are theoretical, and I'm deploying on a Friday."


def main() -> None:
    print(FAMOUS_LAST_WORDS)

    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(FAMOUS_LAST_WORDS + "\n")


if __name__ == "__main__":
    main()
