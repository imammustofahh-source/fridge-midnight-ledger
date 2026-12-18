"""Still Looked Like a Bunch — one-line entry for The Fridge at Midnight."""

import os

LINE = (
    "At 12:17 a.m., I ate Mom's last four grapes from the fridge, "
    "then rearranged the stems so it still looked like a bunch."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
