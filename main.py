"""One Line, One Whole Story.

Writes one original one-line story to /output/entry.txt: someone in
it, something changing, and an ending that lands. The story is my own
invention for this bounty.
"""

import os

LINE = (
    "Mara kept her father\u2019s unsent letters in the attic for twenty years, "
    "and on the morning she finally burned them, the smoke spelled nothing "
    "at all \u2014 so she laughed, and started writing her own."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
