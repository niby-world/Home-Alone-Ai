"""Write the full prompt of every shot to prompts/compiled/."""
from lib.library import COMPILED, STAGES, compose, shots

COMPILED.mkdir(exist_ok=True)
for shot_id, folder in shots().items():
    for stage in STAGES:
        (COMPILED / f"{shot_id}_{stage}.txt").write_text(compose(folder, stage), encoding="utf-8")
print(f"compiled {len(shots()) * len(STAGES)} prompts")
