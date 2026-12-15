#!/usr/bin/env python3
"""Entry for make.fun bounty "Lock the Character, Lock the Look"
(slug: u-jackxyz72-lock-the-character-lock-the-look-5384e976).

Writes one reusable AI video formula (998 characters; limit 1,000)
to /output/entry.txt, prints it to stdout, and mirrors it to
$MAKEFUN_OUTPUT_DIR/output.txt when provided. Deterministic.

Run:  python3 main.py
"""

import os

FORMULA_LINES = [
    '1. LOCK SHEET (paste verbatim every prompt, never paraphrase): "[Name], [age/build], [hair], [facial mark], [signature prop], [outfit+accent], [3 palette hexes], [head:body ratio]". Refs: front/side/back + 4 expressions.',
    '2. SHOT: [lock sheet]+[action]+[camera size/angle/lens]+[lighting]+[style]. Negative: "different person, changed hair/outfit, warped face, text".',
    '3. CONTINUITY: fixed seed; reference images (or LoRA) every shot; chain by frames: end each segment on a saved frame, start next from it, never a description; wardrobe/props/background locked.',
    '4. VOICE: one profile (age/accent/pace/pitch) cloned once, reused all lines; dialogue first, cut to it, lip-sync after picture lock; ambience bed + theme, -16 LUFS.',
    '5. QC: 3 frames/segment vs invariants (mark, hair, outfit, prop, palette); upscale/interpolate last; H.264 CRF 16-18.',
    '6. FIXES: drift -> raise reference weight, shorten shot; flicker -> lower motion; voice shift -> same profile, never re-clone mid-film. Approve per segment',
]

FORMULA = "\n".join(FORMULA_LINES)

# The brief caps entries at 1,000 characters; fail loudly in local
# testing rather than silently shipping an over-limit formula.
assert len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars, over the 1,000 limit"


def write_formula(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA + "\n")


def main() -> None:
    try:
        write_formula("/output/entry.txt")
    except OSError:
        pass
    print(FORMULA)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        try:
            write_formula(os.path.join(output_dir, "output.txt"))
        except OSError:
            pass


if __name__ == "__main__":
    main()
