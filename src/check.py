"""Check that shots are complete, refs resolve and compiled prompts are up to date."""
import sys

from lib.library import COMPILED, REF, ROOT, SCENES, STAGES, compose, shots

FILES = ("image.txt", "motion.txt", "sound.txt", "takes.txt")
problems = []
for path in SCENES.rglob("*.txt"):
    for ref in REF.findall(path.read_text(encoding="utf-8")):
        if not (ROOT / ref).is_file():
            problems.append(f"{path.relative_to(ROOT)}: broken ref {ref}")
for shot_id, folder in shots().items():
    problems += [f"{shot_id}: missing {name}" for name in FILES if not (folder / name).is_file()]
if not problems:
    for shot_id, folder in shots().items():
        for stage in STAGES:
            built = COMPILED / f"{shot_id}_{stage}.txt"
            if not built.is_file() or built.read_text(encoding="utf-8") != compose(folder, stage):
                problems.append(f"{built.name}: out of date, run src/compile.py")
print("\n".join(problems) or f"{len(shots())} shots, all good")
sys.exit(bool(problems))
