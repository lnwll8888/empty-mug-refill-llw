"""Negotiating With the Kettle: a 3 PM refill text from an empty mug."""

LINE = (
    "3 PM. It's me, your mug. I'm empty, the kettle's right there, and I've "
    "been negotiating with it for an hour. Refill me before I start unionizing."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
