"""Print one line: the funniest excuse for Monday eating the alarm."""

import os

LINE = "My alarm rang, Monday swallowed it whole, then burped out a 9 a.m. meeting invite."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)  # the invite arrived with teeth marks


if __name__ == "__main__":
    main()
