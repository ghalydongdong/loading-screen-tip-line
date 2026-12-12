import os

ENTRY = (
    "Tip: You cannot defeat the laundry basket; it respawns overnight, "
    "so save your energy for the inbox boss."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
