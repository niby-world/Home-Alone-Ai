"""Check that every shot is complete and every @ref points at a real file."""
import sys

from lib.library import REF, ROOT, image_file, shots

problems = []
for shot_id, folder in shots().items():
    try:
        image_file(folder)
    except ValueError as err:
        problems.append(str(err))
    for name in ("motion.txt", "sound.txt", "takes.txt"):
        if not (folder / name).exists():
            problems.append(f"{shot_id}: missing {name}")
for path in (ROOT / "prompts").rglob("*.txt"):
    for ref in REF.findall(path.read_text(encoding="utf-8")):
        if not (ROOT / ref).is_file():
            problems.append(f"{path.relative_to(ROOT)}: broken ref {ref}")
print("\n".join(problems) or f"{len(shots())} shots, all good")
sys.exit(bool(problems))
