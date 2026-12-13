import os

# One line, at most 199 characters: a healer reviews her player.

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Party healer here: my player hoards 99 elixirs "
    "\u201cfor later,\u201d watches me bleed out beside them, then rage-quits "
    "because I \u201cdidn\u2019t heal.\u201d Later was now. "
    "Would not adventure again."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    text = LINE.strip()
    assert 1 <= len(text) <= 199
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
