# Design — Your Cat's Honest Review of You

## The entry

One fixed line, written by `main.py` to `/output/entry.txt`:

> At 3am I bite his ankle under the duvet. He says ouch. I say nothing. The ankle was there. The hour was mine.

109 characters, UTF-8, one line, no trailing newline. No exclamation mark.

## Why this line

The judge weighs five criteria in strict order: (1) reads as an honest
review written by a cat judging its human; (2) how hard the twist lands;
(3) one concrete feline detail does the work; (4) tight single-line
writing; (5) freshness past can-opener and empty-bowl material.

- C1: the whole line is the cat's verdict on its person, first person,
  with a clear grievance (the human sleeps at 3am; the cat does not).
- C2: the comic idea is a reframe. A bite is an attack until the cat
  justifies it like property law: the ankle was there, the hour was mine.
  Two closing beats, each shorter than the last; the second is the punch.
- C3: the ankle under the duvet at 3am is the detail — specific,
  domestic, unmistakably feline. Move the bite to noon and the joke dies.
- C4: 109 characters, five short sentences, nothing wasted. "He says
  ouch. I say nothing." folds the setup into the punchline: the human
  complains, the cat declines to answer, then answers anyway.
- C5: an ankle bite is nowhere near can-opener or empty-bowl material,
  and no verified winner line uses a bite, a duvet, or a 3am grievance.

## How it was chosen

Ten candidates from the four brief lanes (food service, closed doors,
laptop-as-bed, 3am zoomies) played a pairwise round-robin under the five
criteria in strict order. C07 won 7-0; C06 ("...The doors are decorative.
So is he.") was runner-up at 6-1. One draft (C09, "Two stars: ...") was
cut before play for sharing the star-rating lead with the sibling comp's
entry; one (C04) was dropped for sitting on the banned empty-bowl
material. Full bracket and per-pair reasons: CANDIDATES.md.

## Why this lane, not the obvious ones

Resolved one-liner winners share one pattern: one specific mechanism, one
twist on the last beat, deadpan delivery — a cache dropping "not", a Moon
billed for a month it barely worked, a single word ("Separately") winning
a laugh-off. This line follows it: one familiar thing (the 3am zoomies)
redescribed with one precise detail (the ankle under the duvet), twist on
the last beat. The sibling comp built in parallel (cat reviewing the WFH
setup) took the video-call apology lane; this entry takes the 3am lane, so
the two share no wording, no lane, and no punchline.

## Determinism and the gate

`main.py` takes no input, reads no clock, has no branches and writes a
constant string, so every run is byte-identical. It asserts the gate
before writing: 1–120 characters, no leading or trailing whitespace, no
newline inside the line. The replay was run locally and the sha256 of
`/output/entry.txt` matched every time (see CHECK.md).

## What this entry is not

It does not copy any house fixed text: the anchors and rungs are sealed,
and the line shares no wording with any published house text or any
verified winner line. It does not address the judge, and it carries no
shock value.
