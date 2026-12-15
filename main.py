"""Belle in a Jam Jar: one 30.0g inspired-by La Vie Est Belle recipe.

Original blend built only from the public note pyramid. Writes the recipe
to /output/entry.txt for the make.fun judge (gate: 1-800 characters).
"""
import os

ENTRY = """Belle in a Jam Jar - 30.0g inspired-by La Vie Est Belle (original, public notes only)
Weigh cosmetic fragrance oils into a clean 30ml spray bottle on a 0.1g scale, taring between adds:
Top: blackcurrant 0.6g, pear 0.9g. Heart: iris 0.6g, jasmine 0.9g, orange blossom 0.6g. Base: praline 0.9g, vanilla 0.6g, patchouli 0.3g, tonka bean 0.6g. Then perfumer's alcohol 24.0g (oils 6.0g + alcohol 24.0g = 30.0g total).
Add base first, then heart, then top, alcohol last; cap and shake 30 seconds. Macerate 14 days in a dark cupboard, shaking daily; rest 2 days unshaken, then spray. Pear-blackcurrant sparkles first, jasmine-iris softens it, and praline-tonka leaves the sweet trail.
Patch test first: spray once on your inner elbow, wait 24 hours, and do not wear it if skin reddens or itches."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
