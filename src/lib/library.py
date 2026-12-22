"""Finds shots and expands @ref(path) lines in prompt files."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCENES = ROOT / "prompts" / "scenes"
REF = re.compile(r"@ref\(([^)]+)\)")


def shots():
    """Map of shot id (for example 04-010) to its folder."""
    found = {}
    for folder in sorted(SCENES.glob("act_*/seq_*/shot_*")):
        seq = folder.parent.name.split("_")[1]
        found[f"{seq}-{folder.name.split('_')[1]}"] = folder
    return found


def image_file(folder):
    files = list(folder.glob("image_v*.txt"))
    if len(files) != 1:
        raise ValueError(f"{folder}: expected one image prompt, found {len(files)}")
    return files[0]


def expand(text):
    """Replace every @ref(path) with the contents of that file."""
    return REF.sub(lambda m: (ROOT / m.group(1)).read_text(encoding="utf-8").strip(), text)
