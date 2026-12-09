#!/usr/bin/env python3
"""Write one line that could only describe one particular cat.

The program keeps a small field notebook for Miso, builds candidate
one-liners from her markings, rituals and offences, then scores each
candidate the way the bounty is judged: an exact identifying detail
first, recognisably real cat behaviour next, and humour that grows out
of living with her. Stock cat language is penalised, so a generic line
cannot win just by being tidy.
"""

import os
import re
from pathlib import Path

# --- Field notebook -------------------------------------------------------
CAT = {
    "name": "Miso",
    "markings": "a grey tabby with one white sock and a nicked left ear",
    "short_markings": "grey tabby, one white sock, nicked left ear",
}

# Each ritual is (exact detail, behaviour, offence or comic turn).
OBSERVATIONS = [
    (
        "at 5:12 every morning",
        "screams at the rice cooker until it clicks",
        "then naps on my warm laundry like she paid the electric bill",
    ),
    (
        "whenever the kettle boils",
        "sits in the empty fruit bowl",
        "and slaps one grape onto the floor for the ants",
    ),
    (
        "at 11:47 each night",
        "drags my left slipper under the sofa",
        "then sleeps on the right one so I hop to the bathroom",
    ),
    (
        "every time I open the fridge",
        "appears inside the vegetable drawer",
        "holding a spring onion like a captured sword",
    ),
    (
        "on rainy afternoons",
        "watches the drainpipe for an hour",
        "then brings me one wet leaf as if it were rent",
    ),
    (
        "when the neighbour's motorbike starts",
        "freezes mid-lick with her tongue out",
        "then bites my ankle for laughing at her",
    ),
]

# Phrases any cat on the internet could wear. They cost points.
CLICHES = (
    "cute", "fluffy", "adorable", "boss of the house", "owns the house",
    "king", "queen", "zoomies", "ignores me", "judges me", "fur baby",
    "purrfect", "meow", "little monster", "my best friend",
)

# Concrete nouns and verbs that signal an observed cat, not a greeting card.
CONCRETE = (
    "rice cooker", "laundry", "slipper", "fruit bowl", "grape", "fridge",
    "spring onion", "drainpipe", "leaf", "motorbike", "ankle", "sofa",
    "screams", "drags", "slaps", "bites", "naps", "freezes",
)


def candidates():
    """Assemble one-liners in three shapes from the notebook."""
    lines = []
    for when, behaviour, turn in OBSERVATIONS:
        lines.append(
            f"{CAT['name']}, {CAT['markings']}, {when} {behaviour}, {turn}."
        )
        lines.append(
            f"{CAT['name']} ({CAT['short_markings']}) {behaviour} {when}, {turn}."
        )
    # A couple of deliberately plainer shapes, so the scorer has to earn
    # its pick rather than crown the only elaborate option.
    lines.append(f"{CAT['name']} is a cute fluffy cat who ignores me all day.")
    lines.append(
        f"{CAT['name']}, {CAT['markings']}, sleeps a lot and sometimes "
        "knocks things off the table."
    )
    return lines


def score(line):
    """Judge-shaped score: specificity, real behaviour, humour, form."""
    text = line.lower()
    points = 0.0

    # Specificity: an exact clock time or named ritual moment, and the
    # markings that separate this cat from every other grey tabby.
    if re.search(r"\b\d{1,2}:\d{2}\b", line):
        points += 4.0
    for marker in ("white sock", "nicked left ear", "grey tabby"):
        if marker in text:
            points += 1.5
    if CAT["name"].lower() in text:
        points += 1.0

    # Real behaviour: concrete household objects and observed verbs.
    points += 0.8 * sum(1 for word in CONCRETE if word in text)

    # Humour with a turn: a second clause that reframes the first.
    if ", then " in text or " like " in text or " as if " in text:
        points += 2.0
    if "electric bill" in text or "hop to the bathroom" in text:
        points += 1.5

    # Stock language and vagueness drag a line back to generic.
    points -= 3.0 * sum(1 for phrase in CLICHES if phrase in text)
    points -= 2.0 * sum(
        1 for vague in ("a lot", "sometimes", "things", "all day")
        if vague in text
    )

    # Form: one line inside the gate, long enough to carry the cat but
    # not padded. Length alone earns nothing beyond that band.
    if "\n" in line or not 1 <= len(line) <= 200:
        return float("-inf")
    if 100 <= len(line) <= 175:
        points += 2.0
    elif len(line) < 70:
        points -= 2.0
    return points


def main():
    # Equal scores go to the shorter line: the same cat in fewer
    # characters reads sharper, and size is the contest's own tie-break.
    ranked = sorted(candidates(), key=lambda line: (-score(line), len(line)))
    winner = ranked[0]
    assert 1 <= len(winner) <= 200 and "\n" not in winner

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    print(winner)
    print(f"({len(winner)} characters, score {score(winner):.1f})")


if __name__ == "__main__":
    main()
