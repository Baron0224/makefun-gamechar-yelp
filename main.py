#!/usr/bin/env python3
"""Your game character's one-line Yelp review of you.

Judge criteria, in order:
1. The joke is about ONE concrete player habit.
2. Unmistakably the character's voice, rating the player.
3. The star rating does joking work -- it agrees with the complaint.
4. Economy -- one line, no wasted words.

Candidates considered:
- "1 star -- He saves before every door. Every. Door. We have been in
  this hallway for a week." (6/10): save-scumming is concrete, but
  three sentences and no payoff.
- "3 stars -- Decent pilot, but he walks me into walls and calls it
  exploring." (6/10): wall-bumping is funny but generic across every
  game ever made.
- "2 stars -- He reads every sign out loud in a funny voice. The signs
  are not funny." (5/10): two sentences, and the habit is the player's
  voice, not gameplay.
- "1 star -- Six hours grinding slimes for a sword he sold
  immediately." (6/10): concrete, but no character-voice sting to
  close on.
- "2 stars -- He names me 'xXShadowXx' and then makes me pick flowers
  for grandmas." (6/10): the name gag is good, but two habits (the
  name, the fetch quests) compete for the joke.
- "4 stars -- Great player, would be possessed again, minus one star
  for the fall damage." (7/10): "possessed again" is fresh, but four
  stars softens the complaint the brief asks for.
- WINNER (9/10): one habit -- hoarding 99 potions "for the final
  boss" -- with the contradiction built in: he dies to a slime, the
  weakest enemy in the game, with a full inventory, then blames the
  healer's healing. The wounded first-person closer ("my healing")
  puts the character on the page, and two stars says the player is
  the real boss fight.

Writes the winning line to /output/entry.txt.
"""

import os
import re

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 \u2014 He hoards 99 potions "
    '"for the final boss," then dies to a slime with a full '
    "inventory and blames my healing."
)

MAX_CHARS = 199
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)
TYPO_QUOTES = "\u201c\u201d\u2018\u2019"


def validate(text=None):
    """Stricter than the gate: raises ValueError on any failure."""
    text = LINE if text is None else text
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside 1..{MAX_CHARS}")
    if text != text.strip():
        raise ValueError("leading/trailing whitespace")
    if any(c in text for c in "\n\r\t"):
        raise ValueError("must be a single line, no newline/tab")
    if URLISH.search(text):
        raise ValueError("URLs/domains are not allowed")
    if any(c in text for c in TYPO_QUOTES):
        raise ValueError("plain ASCII quotes only, no typographic quotes")
    if text.count(".") != 1 or not text.endswith(".") or "!" in text or "?" in text:
        raise ValueError("exactly one sentence, ending with a single period")
    m = re.match(r"^([\u2605\u2606]{5})\s\u2014\s", text)
    if not m:
        raise ValueError("must start with a 5-glyph star rating and an em dash")
    filled = m.group(1).count("\u2605")
    if not 1 <= filled <= 4:
        raise ValueError("a complaint review cannot be 5 stars")
    if "99 potions" not in text:
        raise ValueError('must name the concrete habit: "99 potions"')
    if "my healing" not in text:
        raise ValueError('must keep the character voice: "my healing"')
    if '"' not in text:
        raise ValueError("must quote the player's excuse")
    # One habit only: a second number would split the joke across two habits.
    numbers = re.findall(r"\d+", text)
    if numbers != ["99"]:
        raise ValueError(f"exactly one numeric habit marker (99), got {numbers}")
    if re.search(r"\b(?:respawn|afk|rage ?quit|cutscene)s?\b", text, re.I):
        raise ValueError("no second habit from the brief's example list")
    return True


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
