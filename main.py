# Madam Moiselle perfume recipe entry: one DIY "inspired by" recipe,
# written to the output file. The recipe recreates the scent from its
# public notes only — top orange, mandarin, bergamot, orange blossom;
# heart Turkish rose, jasmine, ylang ylang, mimosa; base patchouli,
# white musk, vanilla, vetiver, tonka, opoponax — with proportions in
# drops, maceration steps, and safety notes. The commercial formula is
# proprietary, so this is a recreation inspired by the public profile,
# not a claim of the original formula.
import os
import shutil
import sys

RECIPE = (
    "Madam Moiselle-inspired: 30ml jojoba, orange 6, mandarin 4, "
    "bergamot 3, orange blossom 2, Turkish rose 3, jasmine 2, "
    "ylang ylang 2, mimosa 1, patchouli 2, vetiver 1, tonka 1, "
    "vanilla 1, opoponax 1, white musk 1 drops. "
    "Macerate 4 wks, shake daily. Patch-test; dilute, never neat."
)

# Length gate: 1 to 280 characters, not only whitespace. The gate runs
# before any file is written, so a bad recipe fails loudly instead of
# producing an entry the scorer would refuse. The recipe is one fixed
# string, so the check also guards against an accidental edit pushing
# it past the gate.
if len(RECIPE) < 1 or len(RECIPE) > 280 or not RECIPE.strip():
    sys.exit(f"entry length {len(RECIPE)} is outside the 1-280 character gate")

output_dir = (
    os.environ.get("OUTPUT_DIR")
    or os.environ.get("MAKEFUN_OUTPUT_DIR")
    or os.environ.get("MF_OUTPUT_DIR")
    or "/output"
)

# Create the output directory if missing; never remove the directory
# itself, since the grader mounts it as a volume. Clear any previous
# outputs one entry at a time so the run stays deterministic.
os.makedirs(output_dir, exist_ok=True)
for name in os.listdir(output_dir):
    path = os.path.join(output_dir, name)
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(RECIPE)

print(f"wrote entry.txt ({len(RECIPE)} chars) to {output_dir}")
