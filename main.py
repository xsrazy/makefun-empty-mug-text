"""Write the empty mug's 3 PM text message to /output/entry.txt.

The gate wants a single UTF-8 line of 1-160 characters, with no extra
trailing newline, so the text below is written exactly as-is.
"""

import os

TEXT = "You keep lifting me like coffee might have respawned. It hasn't. It's 3 PM. Refill."


def main():
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"entry text must be 1-160 characters, got {len(TEXT)}")
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("entry text must be a single line")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
