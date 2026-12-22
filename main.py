import os

# Construction notes:
# - The printer speaks in first person throughout and confesses on
#   purpose: it swallowed page 12 of a 214-page thesis, no accident.
# - Specific detail carries the scene: page 12 of 214, the label
#   "the office printer, 3B", 9 years of service, 41,000 pages.
# - Hinge (2026-12-22 research audit): "swallowed" reads as a paper
#   jam until "on purpose" re-reads it as a protest; "I have a name"
#   turns the malfunction into a worker demanding to be named.
# - The punchline lands in the final clause and the funniest word is
#   physically last: the name itself, Gerald. No trailing qualifier.

ENTRY = "I swallowed page 12 of your 214-page thesis on purpose: it called me 'the office printer, 3B,' and after 9 years and 41,000 pages, I have a name \u2014 it's Gerald."
MAX_CHARS = 160


def check_entry(text=ENTRY):
    """Self-check: one line, within the 160-char cap, no outer quotes."""
    assert text.strip(), "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"{len(text)} chars exceeds {MAX_CHARS}"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert not text.startswith(('"', "'")), "must not open with a quote"
    assert text.endswith("."), "must end with the punchline, no trailing notes"
    return len(text)


def deliver(text=ENTRY):
    """Write the exact entry text to /output/entry.txt, tolerating OSError."""
    check_entry(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    except OSError:
        pass
    return text


def main():
    print(deliver())


if __name__ == "__main__":
    main()
