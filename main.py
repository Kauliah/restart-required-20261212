"""Restart Required to Update: The Honest One-Line Popup.

Why this line works:

Honesty first: most forced updates change nothing the user can see, so
the popup admits it outright -- the only visible difference will be a
redesigned icon. That confession is the sting every user has suspected
but never seen written down.

Worst-moment triple: it does not interrupt at a vague "bad time", it
confesses to choosing three specific disasters at once -- mid-
presentation, 47 tabs unsaved, and an upload stalled at 99%. Each
detail is painfully familiar on its own; stacked together, and owned
with a smug "yes, we picked", the timing becomes the joke.

Fake-choice buttons: [Now] versus [In 10 minutes, coward] offers no
real escape. One button ruins your work immediately, the other merely
postpones the ruin while insulting you for hesitating -- exactly how
real update dialogs feel, just said out loud.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Restart required to install updates: nothing you use will change "
    "but the icon, and yes, we picked mid-presentation, 47 tabs "
    "unsaved, upload at 99%. [Now] [In 10 minutes, coward]"
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
