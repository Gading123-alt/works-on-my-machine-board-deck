"""Writes the works-on-my-machine excuse to the output entry file."""

import os

LINE = (
    "It works on my machine: I'm admin, the flag is on, and my database "
    "is three rows - test, test2, final_FINAL. At 9:00 a.m. your 40,000 "
    "users found row four was the whole company, live."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
