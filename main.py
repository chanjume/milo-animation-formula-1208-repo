#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern - scene-locked animation formula.

Writes the formula to /output/entry.txt (UTF-8, 1-1000 chars).
Stdlib only. One deterministic write: the same formula every run.
"""

import os

ENTRY = """MILO FORMULA \u2014 6 scenes, 60s, 24fps, 16:9.
LOCK: Milo = orange tabby, round face, green eyes, pink nose, white chest patch, white tail tip, head:body 1:2; seed 42 + same reference image every scene; copy the lock verbatim, never re-describe.
S1 rainy street, Milo lost. S2 he follows the lantern glow. S3 lantern hums, rain softens. S4 shelter under awning. S5 lantern lights his path home. S6 warm window, lantern beside him \u2014 once lit it never goes out.
SOUND: rain \u221218dB constant; lantern hum 220Hz \u221230dB; piano only S5\u2013S6.
CHAIN: storyboard \u2192 image gen (seed 42) \u2192 image-to-video 24fps \u2192 upscale \u2192 grade teal-orange, lantern 5600K.
CHECK: freeze S1 vs S6 \u2014 same cat, same hum, same light; if one drifts, regenerate that scene only, never the lock."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
