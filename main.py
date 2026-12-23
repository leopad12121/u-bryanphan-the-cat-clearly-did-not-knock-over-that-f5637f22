"""Never Touched It — entry for "The Cat Clearly Did Not Knock Over That Mug".

The picture: a chubby orange tabby in a 3D animated-film render sits
calmly on a kitchen counter beside a blue coffee mug lying on its side,
coffee pooled around it and a trail of coffee paw prints leading away
from the spill toward the cat. The cat's cheeks are puffed as if it is
innocently whistling, eyes rolled up and away from the scene, paws
neatly folded — the classic "wasn't me" pose.

Why this candidate won: three concepts were generated (photorealistic
paw-print trail, 3D whistling render, flat illustration) and judged on
on-subject scene, instant storytelling, expression, composition and
craft. The whistling render had by far the biggest, most exaggerated
innocent expression, the cleanest composition, and a gag that reads at
thumbnail size; the photoreal version's expression was subtler and its
kitchen busier, and the flat illustration's face was too small and quiet.

This script copies the bundled entry.png (1024x1024, under 1 MiB) to
$MAKEFUN_OUTPUT_DIR/entry.png, defaulting to /output/entry.png.
"""

import os
import shutil
import sys

MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        header = f.read(len(PNG_SIGNATURE))
    assert header == PNG_SIGNATURE, "entry.png is not a PNG file"
    size = os.path.getsize(src)
    assert size <= MAX_BYTES, f"entry.png is {size} bytes, over the 1 MiB cap"

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
