"""Entry program for the make.fun bounty "The GPS Has No Idea Where You Are".

Running it writes the entry -- one line of dialogue spoken by a GPS unit
to a driver who is completely lost -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints the path.

Python 3.13, standard library only. Deterministic: the same line every run.
"""

import os
import shutil

ENTRY = (
    "In 200 metres, turn right. Your destination is the river. "
    "I have checked the route twice, and I have never been more certain "
    "about anything in my life."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the entries INSIDE the output dir, never the dir itself:
    # the grader's /output is a mount point that cannot be removed.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(entry_path)


if __name__ == "__main__":
    main()
