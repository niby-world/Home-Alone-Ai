"""Print the full prompt for a shot: python src/compose.py 04-010 [image|motion|sound]"""
import argparse

from lib.library import expand, image_file, shots

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("shot")
parser.add_argument("stage", nargs="?", default="image", choices=["image", "motion", "sound"])
args = parser.parse_args()

folder = shots().get(args.shot)
if folder is None:
    parser.error(f"no shot {args.shot}, try src/whereis.py")
path = image_file(folder) if args.stage == "image" else folder / f"{args.stage}.txt"
print(expand(path.read_text(encoding="utf-8")))
