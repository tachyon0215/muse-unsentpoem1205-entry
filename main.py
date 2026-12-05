"""Entry for make.fun: A Poem for the Last Message You Never Sent.

Writes one poem to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate (sealed scorer): UTF-8 text, 1 to 1000 characters, not only
white space. Note the description mentions 2000 characters, but the
sealed gate in competition.yaml caps the file at 1000, so this poem
stays well under 1000.

Candidates compared against the published judge brief, in order:
(1) a poem about the last message never sent, (2) how strongly it
makes the reader feel the unsent message rather than explaining it,
(3) imagery that carries the feeling, (4) rhythm and language,
(5) originality.

A (selected): a timestamped sequence of drafts typed and deleted
  between 2:03 and 2:26 a.m.; the feeling is carried by concrete
  details (a coat still hanging by the door, plums gone soft as
  apologies, words sitting in their blue room) and the message is
  never explained, only approached and withdrawn, until the unsent
  thing itself keeps a small light on in the speaker.
B (rejected): a free-verse apology to a mother built around a kettle
  and the line "you were right" -- it explains the message's content
  and its regret directly, so criterion (2) is weaker, and the
  sentiment is familiar (criterion 5).
C (rejected): a rhymed sonnet opening "Shall I compare thee to a
  text unsent" -- the borrowed Shakespeare frame dominates, the
  feeling is stated rather than carried, and the form forces filler
  lines, so criteria (2), (4) and (5) all trail A.
"""

import os

POEM = (
    "2:03 a.m.\n"
    "I type: I'm sorry I made a door of my silence\n"
    "and expected you to knock.\n"
    "Delete.\n"
    "\n"
    "2:11.\n"
    "I type: Your coat still hangs by the door.\n"
    "Winter keeps asking for you.\n"
    "Delete.\n"
    "\n"
    "2:19.\n"
    "I type: I saved you the last of the plums.\n"
    "They have gone soft as apologies.\n"
    "Delete.\n"
    "\n"
    "2:26.\n"
    "I type only: Come home \u2014\n"
    "and watch the words sit in their blue room,\n"
    "lit, breathing, going nowhere.\n"
    "\n"
    "Then I lock the phone face-down,\n"
    "and all night the unsent thing\n"
    "keeps its small light on in me."
)


def check(text: str) -> None:
    """Guard the sealed gate locally: UTF-8 text, 1..1000 chars."""
    assert 1 <= len(text) <= 1000, "entry must fit the 1000 character gate"
    assert text.strip(), "entry must not be blank"
    assert "Delete." in text and "Come home" in text, "theme anchors missing"


def main() -> None:
    check(POEM)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(POEM + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == POEM + "\n", "read-back differs from the poem"
    check(written.strip())


if __name__ == "__main__":
    main()
