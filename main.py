#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes - make.fun entry.

Writes one dry, witty patch note for Planet Earth v2.0 to /output/entry.txt.
"""

import os

ENTRY = "Deprecated gravity on wet staircases pending review; please hold the handrail until the rollback ships."
# 103 characters: inside the competition's 1-180 gate, single line, no trailing newline.
# Changelog voice, straight face: a deprecation nobody asked for, with a
# hold-the-handrail workaround while the rollback is pending.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
