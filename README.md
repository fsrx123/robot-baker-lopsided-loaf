# Half Balloon, Half Blanket

A tiny, earnest kitchen robot — cream and copper, crooked chef hat, flour
handprints pressed proudly into its round belly — stands on tiptoe on a
sunlit wooden counter, leaning sideways to counterbalance its masterpiece:
a sourdough loaf almost as big as the robot itself. One side of the loaf
has ballooned up huge, tall and golden-crusted; the other side has given
up entirely and drapes over the robot's arm like a wrinkled blanket. The
robot beams at the viewer, chest out, utterly convinced this is exactly
how bread is supposed to look.

The joke is one clean idea, readable at a glance: all that pride, half
that loaf. No text, no clutter — just a small baker, a big success, and
a collapsed other half, in warm morning kitchen light. The robot and
loaf fill the frame and sit against a softly blurred kitchen, so the
silhouette — tiptoe lean, ballooned crust, draped collapse — reads even
as a thumbnail.

## How to run

```sh
python3 main.py
```

This copies the bundled picture (`robot.jpg`, a 1024x1024 JPEG of about
211 KB) to `$MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to
`/output/entry.png`. Before writing, the program checks the file is a
whole JPEG, at most 1 MiB, and exactly 1024 by 1024 pixels, and refuses
to write anything if those checks fail. No dependencies beyond the
Python 3 standard library.

To write somewhere else for a quick look:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

A successful run prints one line, for example
`wrote /output/entry.png (215567 bytes, 1024x1024 JPEG)`, and the
written file is re-checked for size and dimensions before the program
reports success.

## Files

- `main.py` — validates and copies the picture to the output path.
- `robot.jpg` — the picture itself: the proud little robot and its
  half-balloon, half-blanket sourdough.

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/fsrx123/robot-baker-lopsided-loaf/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/fsrx123/robot-baker-lopsided-loaf/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
