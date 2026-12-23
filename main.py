#!/usr/bin/env python3
"""Write a reusable image prompt plus its forced detail to /output/entry.txt.

Entry for the make.fun competition "One Image Prompt That Always Works".
The gate wants UTF-8 text of 1 to 140 characters in total, exactly two
lines: a reusable image-generation prompt first, then the one concrete
visual detail that prompt forces.

The prompt I settled on is a candid phone snapshot template. Swap any
subject into the bracket and the rest still holds: off-center at eye
level, mixed light instead of studio light, and one blurred fingertip
intruding at the edge. That fingertip is the forced detail, and it is
the bit no staged picture would include, which is exactly why the
result reads as a real photo of whatever the subject happens to be.
No quality words, just concrete nouns and where things sit.
"""

import os
import sys

PROMPT = (
    "Candid phone photo of [subject], off-center at eye level, "
    "mixed light, one blurred fingertip at the edge"
)
DETAIL = "a blurred fingertip at the edge"

MAX_CHARS = 140
BANNED = ("stunning", "beautiful", "realistic", "8k",
          "highly detailed", "masterpiece")


def validate(prompt: str, detail: str) -> str:
    """Check both lines against the gate and the prompt's own recipe."""
    for line in (prompt, detail):
        if not isinstance(line, str):
            raise TypeError("entry lines must be text")
        if "\n" in line or "\r" in line:
            raise ValueError("each entry line must stay on one line")
        if line != line.strip() or not line:
            raise ValueError("entry lines must not be blank or padded")
    entry = prompt + "\n" + detail + "\n"
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over {MAX_CHARS}")
    if len(prompt) > MAX_CHARS:
        raise ValueError("prompt line alone is over the limit")
    # The bracket is what makes the prompt reusable across subjects.
    if prompt.count("[subject]") != 1:
        raise ValueError("prompt must carry exactly one subject slot")
    # The framing recipe: candid, off-center, eye level, mixed light.
    for cue in ("Candid phone photo", "off-center", "eye level",
                "mixed light"):
        if cue not in prompt:
            raise ValueError(f"prompt lost its framing cue: {cue!r}")
    # Exactly one forced detail, named on line two, present in line one.
    if "blurred fingertip at the edge" not in prompt:
        raise ValueError("prompt must force the fingertip detail")
    if detail != "a blurred fingertip at the edge":
        raise ValueError("second line must name the forced detail plainly")
    if prompt.count("fingertip") != 1 or detail.count("fingertip") != 1:
        raise ValueError("the fingertip must be the only forced detail")
    # Four short clauses in the prompt: the shot, the framing, the
    # light, and the fingertip. None may swallow the others.
    clauses = prompt.split(", ")
    if len(clauses) != 4 or any(len(c) > 45 for c in clauses):
        raise ValueError("prompt must keep its four short clauses")
    if not clauses[-1].endswith("at the edge"):
        raise ValueError("prompt must close on the forced detail")
    lowered = entry.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"entry uses a generic quality word: {word!r}")
    entry.encode("utf-8")  # must be encodable as UTF-8
    return entry


def main() -> int:
    entry = validate(PROMPT, DETAIL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
