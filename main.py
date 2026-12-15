"""Emit a single reusable image-prompt recipe for one invented face.

The recipe pins identity with measured facial proportions, then pins
medium, palette, and lighting, so every render reuses those two locks
word for word. Only the bracketed scene slots are meant to be swapped,
and a short checklist at the end catches drift before acceptance.
"""

import os

FORMULA = """PASTE FACE>STYLE>slots.
FACE Nadia,31: oval 3:4, soft jaw, high cheekbones; almond hazel eyes spacing 1.0 eye-widths, right 5% narrower, heavy lids; straight brows, right split by scar; long nose, narrow bridge, tip bent left; full lips, chipped tooth; tan skin, pores, 3-mole triangle left cheek; low hairline, black braid, silver strand right temple. Never younger/rounder.
STYLE+LIGHT: matte gouache, dry-brush, paper grain; sand/olive/brick/cream/brass; key left 40°, fill 1/3, warm rim right; medium contrast, 4600K, no blue/gloss.
TEMPLATE FACE+STYLE+{SCENE:pottery}{POSE:at wheel}{WARDROBE:olive apron}{CAMERA:50mm waist-up}{NEGATIVE:extra moles, plastic skin}. Slots only; recast=rewrite FACE.
SCENES: pottery, apron; night train, brick coat; rooftop, watering can. Always scar, moles, tooth, left key, palette.
CHECK fail=redo: eye shape/spacing 1.0 eye-widths? scar+moles+tooth, no likeness drift? light direction key left/rim right? palette creep? texture noise/matte? hands 5? age 31?
"""


def main() -> None:
    # Trim surrounding blank lines only; the recipe wording stays intact.
    recipe_text = FORMULA.strip()
    assert 1 <= len(recipe_text) <= 1000, len(recipe_text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(recipe_text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(recipe_text + "\n")


if __name__ == "__main__":
    main()
