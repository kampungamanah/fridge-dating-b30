"""Choose the fridge's dating-profile line by counted evidence.

The brief rewards a punchline first, then specific and surprising
fridge observations, then a convincing appliance voice.  Each draft
below is therefore scored on numbered contents (jars, meals, ages),
named foods, a closing turn, and a penalty once it drifts past the
dense 85-character neighbourhood.  The gate allows 1-200 characters;
the winner lands at 88 with four numbered specifics.
"""

import os
import re

# (line, closing-turn tag) -- order is deliberately not ranked.
DRAFTS = [
    ("He buys spinach weekly, eats it never: 3 mustards, 0 meals, "
     "mystery tub since March. Finish him.", "finish"),
    ("6 jars of sauce, no actual food, greens liquefying since Tuesday: "
     "swipe right if you cook, swipe left if you also just collect "
     "condiments.", "swipe"),
    ("3 mustards, 0 meals, spinach dead 9 days, mystery tub 8 months: "
     "my longest relationship.", "relationship"),
    ("Single. Fridge contains 3 mustards, expired milk, and leftovers "
     "from a date in March. He is still hopeful.", "hopeful"),
    ("Emotionally available, culinarily not: 3 mustards, spinach dead "
     "9 days, 1 mystery tub from March — looking for someone who'll "
     "finish what I start.", "finish"),
    ("Looking for love: 3 mustards, 0 meals, spinach dead 9 days, "
     "mystery tub 8 months and counting.", "counting"),
    ("Mystery tub: 8 months. Last relationship: 2. Plus 3 mustards, "
     "spinach dead 9 days — I commit, just not to people.", "commit"),
    ("Seeking someone who finishes things: spinach dead 9 days, "
     "3 mustards, 0 meals, mystery tub since March.", "finish"),
]

PANTRY_WORDS = frozenset(
    ["mustard", "spinach", "tub", "milk", "sauce", "greens",
     "leftovers", "meals"]
)
DENSE_LIMIT = 85
GATE_LIMIT = 200


def numbered_specifics(text):
    """Count the checkable numbers: counts and ages a judge can see."""
    return len(re.findall(r"\d+", text))


def judge_score(entry):
    text, turn = entry
    lowered = text.lower()
    foods_named = sum(1 for word in PANTRY_WORDS if word in lowered)
    points = numbered_specifics(text) * 10
    points += foods_named * 4
    points += 12 if turn in lowered else 0
    points -= max(0, len(text) - DENSE_LIMIT) * 0.35
    return points


def pick_winner():
    # Deterministic: fixed drafts, fixed weights, stable tie order.
    return max(DRAFTS, key=judge_score)[0]


def main():
    line = pick_winner()
    if not 1 <= len(line) <= GATE_LIMIT or not line.strip():
        raise ValueError("entry outside the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(line)
    print(line)
    print(f"{len(line)} chars | {numbered_specifics(line)} numbered "
          f"specifics | {len(DRAFTS)} candidates scored")


if __name__ == "__main__":
    main()
