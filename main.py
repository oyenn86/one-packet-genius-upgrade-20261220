import os

SENTENCE = (
    "Crown the steaming bowl with a jammy six-minute egg, break its molten "
    "sunset-orange yolk into the broth, and toss until every slick strand "
    "glistens with silky, savory richness."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
