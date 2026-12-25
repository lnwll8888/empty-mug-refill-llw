import os

LINE = (
    "It's 3pm, I'm empty, and the kettle just offered me a job "
    "\u2014 refill me before I accept and start telling it your "
    "meeting secrets."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
