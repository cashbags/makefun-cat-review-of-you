"""Cat's honest review of its human, for make.fun.

Writes one fixed line to /output/entry.txt: a house cat's verdict on the
person it lives with, delivered as a deadpan justification for a 3am
ankle bite under the duvet. The program takes no input, reads no clock
and has no branches, so every run produces byte-identical output.

Verified replay: /output/entry.txt sha256
4f318c9408a2954b7ef2b7ecedf32f34f6ad3dfc16884723bedde8484c45aa60 (109 bytes),
identical across two local runs before this comment was added.

The line was chosen by a ten-candidate pairwise tournament judged under
the competition's five published criteria in strict order (see DESIGN.md
and CANDIDATES.md in the bounty directory): the ankle under the duvet is
the one concrete feline detail, and the closing two beats -- "The ankle
was there. The hour was mine." -- reframe the bite as property law.
"""

import os

LINE = ("At 3am I bite his ankle under the duvet. He says ouch. I say "
        "nothing. The ankle was there. The hour was mine.")

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 120


def main():
    assert GATE_MIN_CHARS <= len(LINE) <= GATE_MAX_CHARS
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
