# Home Alone, but AI

An AI recreation of a certain Christmas movie by [nibys.world](https://nibys.world), broken down into 47 shots across 12 sequences.

Every shot has its own folder with an image prompt, a motion prompt, a sound list and a log of what went wrong.

## Start here

- **`INDEX.txt`** lists every folder and every shot.
- **`prompts/compiled/`** has the full prompts, ready to paste.
- **`docs/guides/how_a_shot_gets_made.txt`** explains the workflow.

```
python src/whereis.py feathers     # find a shot by keyword
python src/compose.py 10-040       # print its full image prompt
python src/compile.py              # rebuild all full prompts after an edit
python src/check.py                # check nothing is broken
```

Python 3.8 or newer, nothing to install.

## What's inside

| Folder | Contents |
| --- | --- |
| `prompts/` | Characters, sets, lenses, negatives and all the scenes |
| `reference/` | Light, color, house plan, traps, sound, continuity |
| `src/` | Scripts that find shots and assemble prompts |
| `docs/` | Workflow guides and lessons from failed experiments |

## Is this real?

The AI video is real. The prompts, version numbers and take logs here are a reconstruction written for fun, with help from Claude, not the original working files.

Unofficial fan project, not affiliated with the film or its owners. The traps are cartoon stunts; don't try them.
