"""Write one short make.fun entry and print its character count."""

import os
import sys

TEXT = (
    "Left on time. Got to the end of the road. Remembered I'd left the kettle "
    "on. Went back. It was off. Left again. Still not sure."
)


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
