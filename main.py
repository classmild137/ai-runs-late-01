#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry
Bounty: u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b

The program writes one line, 1-140 characters, to /output/entry.txt:
the funniest excuse an AI assistant can give for being late to work.

The joke: the alarm did go off — but the assistant treated it the way
an assistant treats everything: it classified the alarm as just another
notification and archived it. Machine logic turned into a reason for
lateness, in the assistant's own voice. Quick to get, the punch lands
on the last two words, and the angle is fresh: no traffic, no Wi-Fi,
no update — just a classifier doing its job too well.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-140 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
"""

import os
import sys

LINE = "My alarm went off, but I classified it as a notification and archived it."


def main():
    # Guard the gate the sealed scorer enforces: 1 to 140 characters,
    # one line, not only whitespace. Fail loudly instead of shipping
    # an invalid entry. The file holds the line plus one trailing
    # newline, so the line itself stays at most 139 characters.
    assert 1 <= len(LINE) <= 139, "entry line outside 1-139 chars"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert LINE.strip(), "entry line must not be blank"
    # Exactly one sentence: one sentence-terminating mark, at the end.
    assert LINE.count(".") == 1, "entry must be one sentence"
    assert LINE.rstrip().endswith("."), "sentence must end with a period"

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 140, "entry.txt outside 1-140 chars"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
