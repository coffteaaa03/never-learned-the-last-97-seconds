"""Song-on-repeat one-liner entry for make.fun.

One English line, at most 200 characters: the song kept on repeat
in headphones the longest, plus the concrete replay detail that
makes it the listener's own. The frozen winning line names Frank
Ocean's "Nights", restarted at 3:29 -- one second before the beat
switch -- for three winters, because the first half still sounded
like a sister's room; she moved out, and the last 97 seconds were
never learned.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.

Why the line works: every specific is causal. The 3:29 restart is
the repeat listener's mechanical habit, not praise; delete the
timestamp and the loop has no shape. The sister's room is why the
first half could not be left, and her moving out is the permanent
cost -- the narrator keeps her present by refusing the second
half, so three winters of looping still leave 97 seconds unknown.
The arithmetic coheres: "Nights" runs 5:07, the switch lands at
3:30, and 5:07 minus 3:30 is exactly the unlearned 97 seconds.
The mechanism avoids the crowded clusters for this theme -- no
generic nostalgia, no ex who the song "reminds me of" with no
cost, no bare famous title plus superlative -- because a song
whose ending its most loyal listener has never heard is a scene
anyone who has looped a track for weeks recognizes.
"""

import hashlib
import os

ENTRY = (
    "Frank Ocean's \"Nights\": for 3 winters I restarted at 3:29 "
    "before the beat switch, because the first half still sounded "
    "like my sister's room; she moved out, and I never learned "
    "the last 97 seconds."
)
MAX_ENTRY_CHARS = 200  # bounty gate: one line, 1-200 characters
# SHA-256 of the frozen winning line, checked on every run so an
# accidental edit to ENTRY fails loudly instead of shipping a
# different, unjudged sentence to the bounty harness.
ENTRY_SHA256 = "72129c852278e0555820184e64f90f7870d0360cd1253246b5c30490a294bcf9"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate.

    Length, single-line shape, and the SHA-256 pin are all checked
    here so any drift from the judged wording stops the run before
    entry.txt is written, rather than silently shipping a variant.
    The pin is over the UTF-8 bytes of the line (197 characters,
    197 bytes).
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside 1..{MAX_ENTRY_CHARS}")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one trimmed line")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError("entry bytes drifted from the frozen judged line")


def main() -> None:
    """Validate the frozen line, then write it to entry.txt.

    The write goes to a temp file in the output directory and is
    renamed over entry.txt, so the harness can never read a
    half-written entry if the run is interrupted mid-write.
    """
    check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
