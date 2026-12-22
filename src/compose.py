"""Print the full prompt for a shot: python src/compose.py 04-010 [image|video]"""
import argparse

from lib.library import STAGES, compose, shots

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("shot")
parser.add_argument("stage", nargs="?", default="image", choices=list(STAGES))
args = parser.parse_args()

folder = shots().get(args.shot)
if folder is None:
    parser.error(f"no shot {args.shot}, see INDEX.txt")
print(compose(folder, args.stage))
