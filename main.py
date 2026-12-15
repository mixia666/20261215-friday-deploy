import os

LINE = (
    "Deploying on Friday is my love language: nothing bonds a team "
    "like a 2 a.m. rollback and one shared cold pizza."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
