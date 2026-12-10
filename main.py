"""Entry for make.fun competition "The One-Sentence Dev Horror Story".

Writes a single original one-sentence developer horror story to
/output/entry.txt. Standard library only, fully deterministic.
"""

import os

STORY = (
    "On Friday evening I deployed to production, typed rm -rf on the wrong "
    "server, and watched our only database \u2014 the one with no backup "
    "\u2014 vanish before the first alert even fired."
)


def main() -> None:
    # Gate check, mirroring the competition's own gate: 1-200 chars,
    # not only whitespace, exactly one sentence.
    text = STORY.strip()
    assert 1 <= len(text) <= 200, f"story is {len(text)} chars, must be 1-200"
    assert text and not text.isspace()
    assert text.count(".") == 1 and text.endswith("."), "story must be one sentence"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
