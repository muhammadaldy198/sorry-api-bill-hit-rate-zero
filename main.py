"""Write the one-line message to /output/entry.txt."""

import os

MESSAGE = (
    "December's API budget is gone: overnight I enabled prompt caching "
    "to save it, then timestamped every prompt. Hit rate: zero."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
