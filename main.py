"""Write the one-line late-to-work excuse to /output/entry.txt."""

import os

LINE = (
    "I wasn't late, I was early for tomorrow's stand-up, and I brought "
    "today's excuses as supporting documentation."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
