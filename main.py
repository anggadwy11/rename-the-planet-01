import pathlib

# Rename the Planet — one funny new name for a planet in our solar system,
# plus the why, in a single line under 200 characters.
# Chosen from 10 candidates: Uranus alone rolls around the Sun on its side
# (a 98-degree tilt), so the why fits no other planet — and everyone knows
# hitting snooze and never getting up. That is a Monday Morning. The laugh
# comes from the idea, not a pun on the name Uranus, it reads cold with no
# slang to decode, and the sting lands on the last word. 129 chars: inside
# the 1-200 gate, written with no trailing newline.
TEXT = "Uranus is now Monday Morning \u2014 the only planet that orbits on its side, like it hit snooze 4 billion years ago and never got up."

pathlib.Path("/output/entry.txt").parent.mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
