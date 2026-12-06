"""One funny excuse for a game studio delaying its biggest game yet again.

Written to /output/entry.txt. One sentence, under 200 characters.

Chosen by blind pairwise self-judging over 8 drafts (bracket: beat the
dragon-union, tutorial-refund and save-system-2019 lines). Built to the
excuse one-liner pattern: one sentence, three-beat escalation, one concrete
number (40,000 lines), one absurd real-world twist (puberty mid-production),
deadpan studio-statement voice. Studied edition: Funniest One-Line AI
Excuse (resolved 2026-11-24, 18 entrants) — winners at 62-68% on
three-beat escalation + specific numbers + a defiant or deadpan ending.
"""

import os

EXCUSE = (
    "We delayed the game again because our lead actor recorded 40,000 lines "
    "of dialogue, then hit puberty halfway through, and now the hero sounds "
    "like two different people."
)

assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
assert EXCUSE.count(".") == 1, "must be exactly one sentence"

OUT = os.environ.get("MAKEFUN_OUTPUT", "/output")
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(EXCUSE)
print(f"wrote excuse ({len(EXCUSE)} chars)")
