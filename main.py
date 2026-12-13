#!/usr/bin/env python3
"""Your game character's one-line Yelp review of how you play.

Gate (sealed RULES.txt): a program writes one line of English, 1 to 199
UTF-8 characters, to /output/entry.txt. The line must carry star-rating
energy, name ONE concrete player habit, and land a joke about it. A judge
model compares entries two at a time on wit, the character's voice,
specificity, and how well the joke lands.

Why this revision exists: the previous entry (hoarding 99 potions "for
the final boss," dying to a slime, blaming the healer) ranked 2103/5087.
Potion-hoarding is the gag every entrant reaches for, so it read as
generic in pairwise judging. This revision bans that whole family --
potion-hoarding, save-before-every-door, wall-bumping, slime-grinding,
xXShadowXx naming, fall damage -- plus the brief's own example habits
(respawn-into-the-same-death, AFK, loot-hoarding, cutscene-skipping,
rage-quitting), and builds the joke on a habit the field rarely uses.

Ten fresh candidates, each built on ONE concrete habit. Scored out of
10 on: H = one-habit clarity, V = character voice (unmistakably the
character rating the player), S = star-rating payoff (the stars agree
with and sharpen the complaint), F = freshness against the field,
E = economy (no wasted words, payoff as late as possible).

C1  2 stars -- He spent an hour sculpting my face, then hid it under a
    bucket helmet for eighty hours; I have cheekbones, you know.
    H9 V10 S8 F9 E8 = 44. Best pure voice ("cheekbones"), but the
    hour/eighty-hours contrast spends words, and a hidden face is an
    annoyance, not a 1-star offense.
C2  2 stars -- He dodge-rolls everywhere, so I arrive at every shop
    dizzy and bruised from traveling by somersault.
    H9 V8 S7 F8 E8 = 40. Physical and clear, but "dizzy and bruised"
    states the cost instead of landing a final sting.
C3  1 star -- He pauses boss fights for selfies, so my last three
    deaths have excellent lighting.
    H10 V9 S10 F10 E9 = 47. WINNER, see below.
C4  1 star -- He dresses me in mismatched clown armor for +2 defense,
    then expects kings to take my oath seriously.
    H9 V9 S9 F9 E8 = 44. "+2 defense" is the most gamer-specific
    detail of the ten, but the oath payoff needs a beat of setup the
    winner does not.
C5  2 stars -- He chooses the rudest reply every time, then asks why
    no one in town will help us.
    H9 V7 S7 F7 E9 = 39. Clean, but the character is a bystander to
    the joke rather than its victim.
C6  1 star -- He clicks past every quest briefing, then makes me
    wander the kingdom asking strangers where we were going.
    H9 V8 S8 F7 E7 = 39. Relatable, yet quest-skipping sits close to
    the brief's cutscene example, so freshness suffers.
C7  2 stars -- He steals every spoon in town, so guards chase me for
    cutlery while he calls it looting.
    H9 V8 S7 F9 E9 = 42. "Chase me for cutlery" is a lovely image;
    loses to C3 because theft shades toward loot-hoarding.
C8  2 stars -- He jumps instead of walking, so I've crossed the whole
    kingdom like a startled frog in armor.
    H9 V8 S7 F8 E9 = 41. The frog simile is charming, but charm is
    not a sting -- the player gets off lightly.
C9  2 stars -- He opens the map every ten steps, so I've memorized
    this hallway and still don't know where we're going.
    H8 V8 S7 F8 E8 = 39. Two jokes (memorized hallway, still lost)
    split the payoff instead of stacking it.
C10 1 star -- He picked Nightmare difficulty to impress no one, and
    I've attended my own funeral three times before breakfast.
    H8 V9 S9 F8 E8 = 42. Strong voice, but difficulty-picking is a
    menu choice, a weaker "how you play" habit than an in-world act.

Why C3 wins: it is the only candidate where habit, consequence, and
star rating are the same event. The habit is one concrete, modern,
in-world act -- pausing boss fights for selfies (photo mode) -- which
appears in neither the brief's example list nor the banned families.
The character's voice carries the cost in first person ("my last three
deaths": the player has killed the reviewer three times, which is
exactly what earns one star, so the rating does joking work instead of
decorating). The payoff is withheld to the final two words: deaths
should be grim, and "excellent lighting" reframes them as a photo
shoot the character never consented to. Nothing can be cut without
losing habit, voice, or punchline.

Writes the winning line to /output/entry.txt.

Validator mutation classes (each must be rejected, not merely scored
down): (1) photo-mode synonym smuggling -- adding or swapping in
"photo mode", "screenshot", "camera", "pose", or "filter" language
would smuggle a second photography habit alongside (or in place of)
the one named selfie habit, splitting the joke across two habits;
the selfie wording itself stays allowed because it IS the habit.
(2) Mis-ordered star header -- a header with one filled star in any
position other than first (e.g. an empty star first) keeps the count
at one but breaks the one-star reading order, so the header must be
exactly one filled star followed by four empty stars.
"""

import os
import re

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 \u2014 He pauses boss fights "
    "for selfies, so my last three deaths have excellent lighting."
)

MAX_CHARS = 199
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)
TYPO_QUOTES = "\u201c\u201d\u2018\u2019"
# Habits from the previous entry, the brief's examples, and the other
# nine candidates: any of these would split the joke across two habits
# or drag the line back into the generic field. Photo-mode synonyms
# (photo mode, screenshot, camera, pose, filter) are banned for the
# same reason: "selfies" names the ONE habit, so any of that wording
# would smuggle in a second photography habit. "selfie(s)" itself is
# deliberately not banned -- it is the habit the joke is built on.
BANNED_HABITS = re.compile(
    r"\b(?:potions?|slimes?|hoard\w*|saves?|saving|walls?|grind\w*|"
    r"shadow|fall damage|respawn\w*|afk|rage ?quit\w*|cutscenes?|"
    r"loot\w*|helmets?|cheekbones|dodge-?rolls?|somersaults?|armor|"
    r"oaths?|quests?|spoons?|cutlery|jumps?|frogs?|maps?|nightmare|"
    r"funerals?|healing|inventory|bosses|photo[ -]mode|screenshots?|"
    r"cameras?|poses?|posing|posed|filters?|filtering|filtered)\b",
    re.I,
)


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
    # Order matters, not just the count: the one filled star must come
    # first, followed by four empty stars. A mis-ordered header (e.g.
    # an empty star first) also counts one filled star but reads as a
    # different rating, so compare the exact sequence.
    if m.group(1) != "\u2605\u2606\u2606\u2606\u2606":
        raise ValueError(
            "three deaths earn exactly one star, first: "
            "one filled star followed by four empty stars"
        )
    # The one concrete habit: pausing boss fights for selfies.
    if "pauses boss fights for selfies" not in text:
        raise ValueError('must name the concrete habit: "pauses boss fights for selfies"')
    # The character's voice: the reviewer is the one who died.
    if "my last three deaths" not in text:
        raise ValueError('must keep the character voice: "my last three deaths"')
    # The payoff, withheld to the end of the line.
    if not text.endswith("excellent lighting."):
        raise ValueError('must land the payoff last: "excellent lighting."')
    # One habit only: the count is spelled out ("three"); a digit would
    # introduce a second numeric marker and a second joke.
    if re.search(r"\d", text):
        raise ValueError("no digits; the death count stays spelled out")
    banned = BANNED_HABITS.search(text)
    if banned:
        raise ValueError(f"no second habit or banned gag: {banned.group(0)!r}")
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
