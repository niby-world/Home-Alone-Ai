"""Find shots by any word in their files: python src/whereis.py feathers"""
import sys

from lib.library import ROOT, shots

if len(sys.argv) != 2:
    sys.exit(__doc__)
word = sys.argv[1].lower()
for shot_id, folder in shots().items():
    text = folder.name + " ".join(f.read_text(encoding="utf-8") for f in folder.glob("*.txt"))
    if word in text.lower():
        print(shot_id, folder.relative_to(ROOT).as_posix())
