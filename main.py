#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt (fallback ./entry.txt)."""

TEXT = (
    "I added a temporary debug endpoint for one afternoon; "
    "the load balancer adopted it as its health check, "
    "so removing my shortcut would declare every server dead."
)


def validate(text: str) -> str:
    text = text.strip()
    if not text:
        raise ValueError("entry must be non-empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    return text


def main() -> None:
    import os

    text = validate(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
