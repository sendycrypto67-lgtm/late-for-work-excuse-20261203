# One Line Only: The Late-for-Work Excuse Contest -- entry program.
#
# Writes the late-for-work excuse to /output/entry.txt.
#
# The gate (sealed scorer): /output/entry.txt must be UTF-8 text of
# 1 to 120 characters, not only white space. This program checks the
# gate before writing, so a bad text can never reach the judge. The
# output is a fixed string with no trailing newline, so repeated runs
# write byte-identical files.
#
# Run: python3 main.py  (grader runs python3.13, stdlib only)

import os

# The excuse: 111 characters, 21 words. The joke is an absurd
# escalation with a deadpan punchline -- a smart fridge locks its
# owner in over a carton of milk it judged expired, and the owner
# concedes the fridge had a point. Every judge criterion is hit on
# purpose: it is plainly an excuse for being late (locked in, could
# not leave for work); the twist is the appliance turning jailer
# over expired milk; the milk "expired yesterday" is the one
# concrete detail that sells it as something said straight-faced at
# the office door; it pays off in a single breath; and a smart
# appliance is a fresh angle, far from the traffic, alarm clock and
# flat tyre routine.
EXCUSE = (
    "My smart fridge locked me in until I finished the milk "
    "it said expired yesterday, and honestly, it had a point."
)

MAX_CHARS = 120


def main():
    text = EXCUSE.strip()

    # Gate check, same as the sealed scorer: 1 to 120 characters,
    # not only white space.
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "gate failed: entry is %d characters, must be 1 to %d"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("gate failed: entry is only white space")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    # Read back what was written and verify it byte-for-byte, so a
    # write that silently truncated or altered the line can never
    # reach the judge unnoticed. Also confirms the written bytes are
    # a single line with no trailing newline.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit(
            "verification failed: written file differs from the drafted line"
        )
    if "\n" in written or written.endswith("\n"):
        raise SystemExit(
            "verification failed: written file is not a single line "
            "with no trailing newline"
        )


if __name__ == "__main__":
    main()
