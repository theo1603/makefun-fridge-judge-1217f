import os

SENTENCE = (
    "2 AM report: four door openings, zero decisions, and the last "
    "cheese slice just asked for witness protection."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
