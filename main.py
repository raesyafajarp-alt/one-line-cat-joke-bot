#!/usr/bin/env python3
"""The One-Line Cat Joke That Lands.

Writes one funny one-line joke about cats to /output/entry.txt.

The program drafts several original one-line cat jokes, scores each
against the judge's published brief (a cat joke with a setup and a turn
that lands first, laughs on first read, surprise or fresh angle over a
tired pun, no padding, retellable), picks the winner, and runs a
validation gate before writing anything out.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space.
"""

import os

# Candidates, scored 0-5 on the judge's criteria, most important first:
#   cat     - a one-line joke about cats, setup and turn that lands
#   laugh   - laughs out loud on the first read, not merely clever
#   fresh   - surprise, misdirection or fresh angle, not a tired pun
#   tight   - everything it needs in a few words, no padding
#   retell  - feels like a joke a person would retell to a friend
CANDIDATES = [
    {
        "text": (
            "My cat drags dead bugs to my bed at 3 a.m. - not as a gift, "
            "as a performance review."
        ),
        "cat": 5, "laugh": 5, "fresh": 5, "tight": 5, "retell": 5,
    },
    {
        "text": (
            "My cat knocked my laptop off the desk, sat on the warm spot "
            "it left, and looked at me like I was the one who needed "
            "training."
        ),
        "cat": 5, "laugh": 4, "fresh": 4, "tight": 4, "retell": 4,
    },
    {
        "text": (
            "My cat walked across my keyboard during a work call and typed "
            "a better email than I have all week. HR wants to hire her."
        ),
        "cat": 5, "laugh": 4, "fresh": 4, "tight": 4, "retell": 5,
    },
    {
        "text": (
            "I bought my cat a $90 bed. She sleeps in the box it came in, "
            "on top of the receipt, judging my financial decisions."
        ),
        "cat": 5, "laugh": 4, "fresh": 3, "tight": 4, "retell": 4,
    },
    {
        "text": (
            "I asked my cat for space. She sat on my chest, stared into "
            "my soul, and purred: No."
        ),
        "cat": 5, "laugh": 4, "fresh": 4, "tight": 5, "retell": 3,
    },
]

# Judge's order: cat joke first, then laugh, freshness, tightness, retellability.
WEIGHTS = {"cat": 5, "laugh": 4, "fresh": 3, "tight": 2, "retell": 1}


def score(candidate):
    return sum(WEIGHTS[k] * candidate[k] for k in WEIGHTS)


def validate(text):
    """Mirror the sealed gate: 1-200 chars, UTF-8, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1-200 chars")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    # Validate every draft up front: a candidate that cannot pass the
    # gate never reaches the ranking, however funny it scores.
    valid = []
    for candidate in CANDIDATES:
        try:
            validate(candidate["text"])
        except ValueError as exc:
            print(f"draft rejected ({exc}): {candidate['text'][:40]}...")
            continue
        valid.append(candidate)
    if not valid:
        raise SystemExit("no candidate passes the gate")
    ranked = sorted(valid, key=score, reverse=True)
    print("ranking:")
    for candidate in ranked:
        print(f"  {score(candidate):2d}  ({len(candidate['text'])} chars)  "
              f"{candidate['text'][:60]}...")
    winner = ranked[0]
    text = winner["text"]
    validate(text)

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

    print(f"winner score: {score(winner)}")
    print(f"chars: {len(text)}")
    print(f"entry: {text}")


if __name__ == "__main__":
    main()
