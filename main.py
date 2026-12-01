#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty
'Defend Your Weirdest Food Combo in One Line' to the output
directory.

The program scores a shortlist of candidate defenses against the
judge's published brief (names the pairing and argues why it works,
persuasion from flavor/texture/temperature, wit, originality,
one tight sentence) and writes the best-scoring line to entry.txt.
Output dir comes from MAKEFUN_OUTPUT_DIR, default /output.
"""

import os

# Gate: entry.txt must be UTF-8 text of 1 to 199 characters.
CANDIDATES = [
    "Fries in a milkshake are the perfect crime: hot salt meets cold sweet, and the fry is just the getaway car.",
    "Pickles in a milkshake work because the brine cuts the sweet like a plot twist — salty, cold, and weirdly refreshing.",
    "Peanut butter and pickles is the sandwich that proves opposites attract — creamy meets crunch, sweet meets sour, and your taste buds ask for a second date.",
    "Cereal with orange juice is breakfast refusing to choose a side — the citrus wakes the milk up, and suddenly your bowl tastes like a sunrise with opinions.",
    "Ketchup on scrambled eggs is just the eggs admitting they were boring until the tomato showed up with a passport and a plan.",
]

# Concrete reasons a pairing works: flavor, texture, temperature, contrast.
REASON_WORDS = ("salt", "sweet", "hot", "cold", "crunch", "creamy", "brine", "citrus")


def score(line: str) -> int:
    """Score one candidate against the judge's brief, highest first."""
    points = 0
    reasons = sum(1 for word in REASON_WORDS if word in line.lower())
    points += min(reasons, 3)  # a concrete reason the pairing works
    if "hot" in line.lower() and "cold" in line.lower():
        points += 1  # temperature contrast: the pairing argues itself
    if ":" in line or "—" in line:
        points += 1  # the defense turns on a vivid image
    if any(word in line for word in ("perfect crime", "plot twist", "second date", "sunrise", "passport")):
        points += 2  # wit: the case is made with a surprise
    if line.count(".") == 1:
        points += 1  # one tight sentence, no wasted words
    if len(line) <= 130:
        points += 1  # short enough to land in one bite
    points -= max(0, len(line) - 150) // 25  # overlong lines lose a point
    return points


def best_line() -> str:
    """Pick the highest-scoring candidate (first wins ties)."""
    return max(CANDIDATES, key=score)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = best_line()
    # The sealed scorer's gate: entry.txt must be 1 to 199 characters.
    assert 1 <= len(line) <= 199, f"entry is {len(line)} chars, outside the 1-199 gate"
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Diagnostics on stderr only: stdout stays clean for the harness.
    # The winner argues with temperature and salt-sweet contrast, and
    # the getaway-car image carries the joke in one sentence.
    print(f"wrote {len(line)} chars: {line}", file=__import__("sys").stderr)


if __name__ == "__main__":
    main()
