#!/usr/bin/env python3
"""One line on next week: Bitcoin and AI agents.

The program builds a single punchy sentence that predicts what Bitcoin
and AI agents will do in the week ahead, then writes it to
/output/entry.txt, the file the make.fun gate reads.

How the line is built, in three beats:

1. A scene setter names the week and the size of the swarm.
2. An action makes the swarm do something self-defeating: the agents
   all try to outsmart each other on the same trade at the same time.
3. A deadpan twist names the only winner, and it is not an agent and
   not a human: it is the gas fee.

The generator assembles every combination of its scene setters, swarm
sizes, actions and twists into candidate lines, scores each one against
a small rubric, and keeps the best. The thesis behind the winning line:
when every agent front-runs the same trade, the fee collector is the
only party guaranteed to profit. There is no randomness and no clock
or network input anywhere, so two runs always write the same file.
"""

import os

# Beat 1: when it happens. The first opener is the plainest and wins
# the rubric's bonus for naming the week up front.
OPENERS = [
    "Next week,",
    "By this time next week,",
    "Seven days from now,",
]

# Beat 1, continued: how many agents are in on it. A concrete number
# beats a vague swarm, because a bold prediction commits to a scale.
SWARMS = [
    "40,000 AI agents",
    "ten thousand AI agents",
    "a swarm of AI agents",
]

# Beat 2: what the agents do. Each action is a way for a crowd of
# agents to trip over itself while trading Bitcoin.
ACTIONS = [
    "will front-run each other's front-running on Bitcoin",
    "will all pile into Bitcoin in the very same second",
    "will copy-trade each other's copy-trades on Bitcoin",
]

# Beat 3: the twist. Every punchline hands the profit to the one
# party that never has to predict anything: the fee itself.
PUNCHLINES = [
    "until the only winner is the gas fee.",
    "and the gas fee will be the only winner.",
    "leaving the gas fee as the only thing in profit.",
]

# The gate allows 1 to 280 characters; a punchy line stays well inside.
MIN_LENGTH = 1
MAX_LENGTH = 280
PUNCHY_LOW = 80
PUNCHY_HIGH = 180


def build_candidates():
    """Assemble every combination of the three beats into one line."""
    lines = []
    for opener in OPENERS:
        for swarm in SWARMS:
            for action in ACTIONS:
                for punchline in PUNCHLINES:
                    pieces = [opener, swarm, action, punchline]
                    lines.append(" ".join(pieces))
    return lines


def score(line):
    """Score one candidate against the judge's brief, most weight first.

    On subject first, then bold and specific, then funny by surprise,
    then punchy and clear. The weights below mirror that order.
    """
    points = 0
    lowered = line.lower()
    if "bitcoin" in lowered and "agent" in lowered:
        points += 3
    if any(ch.isdigit() for ch in line):
        points += 2
    if "only winner" in lowered:
        points += 2
    if line.endswith(".") and line.count(".") == 1:
        points += 2
    if PUNCHY_LOW <= len(line) <= PUNCHY_HIGH:
        points += 2
    if line.startswith("Next week"):
        points += 1
    return points


def pick_best(lines):
    """Keep the highest-scoring line; ties go to the earliest built."""
    best_line = None
    best_score = -1
    for line in lines:
        current = score(line)
        if current > best_score:
            best_line = line
            best_score = current
    return best_line, best_score


def validate(line):
    """Refuse to ship a line the gate would refuse."""
    text = line.strip()
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError("line is %d characters, gate allows 1-280" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if "bitcoin" not in text.lower() or "agent" not in text.lower():
        raise ValueError("line must name both Bitcoin and AI agents")
    return text


def main():
    candidates = build_candidates()
    line, points = pick_best(candidates)
    text = validate(line)
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("score=%d chars=%d" % (points, len(text)))
    print(text)


if __name__ == "__main__":
    main()
