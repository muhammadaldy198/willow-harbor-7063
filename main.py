import os

RULE = (
    "Please collect lunch at the beep, dear colleague: left inside, your "
    "soup drops the relay baton and the queue loses lunch by a lap."
)


def main():
    # Challenger class: abandoned soup drops the relay baton, 130 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
