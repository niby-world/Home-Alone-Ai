# Home Alone, but AI

An AI recreation of a certain Christmas movie by nipy.world, broken down into 47 shots across 12 sequences.

Every shot has its own folder with an image prompt, a motion prompt, a sound list and a log of what went wrong.

## Finding things

Begin with `START_HERE.txt`. Good luck.

If you give up:

```
python src/whereis.py feathers     # find a shot
python src/compose.py 10-040       # print its full prompt
python src/check.py                # check nothing is broken
```

Python 3.8 or newer, nothing to install.

## What's inside

| Folder | Contents |
| --- | --- |
| `prompts/` | Characters, sets, lenses, negatives and all the scenes |
| `reference/` | Light, color, house plan, traps, sound, continuity |
| `src/` | Scripts that find shots and assemble prompts |
| `docs/` | Guides, and several indexes |

## Is this real?

The AI video is real. The prompts, version numbers and take logs here are a reconstruction written for fun, with help from Claude, not the original working files.

Unofficial fan project, not affiliated with the film or its owners. The traps are cartoon stunts; don't try them.
