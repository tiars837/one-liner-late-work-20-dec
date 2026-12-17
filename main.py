"""Write the one-line excuse for being late to work."""

import os
import shutil

LINE = (
    "Sorry I'm late - my alarm clock and I had a disagreement, "
    "and it won by staying silent while I slept through the argument."
)


def clear_output(folder):
    os.makedirs(folder, exist_ok=True)
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip(), "line must not be blank"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    clear_output(output_dir)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(target, encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE, "read-back mismatch"


if __name__ == "__main__":
    main()
