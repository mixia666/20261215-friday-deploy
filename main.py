import os

# One self-contained line: the Friday deploy framed as affection, paid
# off with the rollback-and-cold-pizza weekend every deployer recognises.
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
