"""One Line: Your Wi-Fi Router Finally Confesses.

Writes exactly one deadpan line: the router admits it dies during the
finale on purpose, after a full day of carrying everyone else's traffic.
"""
import os

LINE = (
    "Fine, I die during the finale on purpose \u2014 after carrying Zoom, "
    "gaming, and Dad's 4K fishing videos all day, it's the only time you "
    "look at me."
)


def main() -> None:
    # Output dir: $MAKEFUN_OUTPUT_DIR when the harness sets it, else /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
