# Definitely Didn't Touch It

[![make.fun competition](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/zik31795-bot/innocent-cat-sofa-20261227/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/zik31795-bot/innocent-cat-sofa-20261227/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

One image for the make.fun bounty
["One Image: The Cat Who Definitely Didn't Touch the Sofa"](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a).

![The cat, beside the sofa](entry.jpg)

A chubby orange tabby sits beside a teal sofa with its paws neatly
together and the widest, most blameless eyes it can manage. The sofa
disagrees: the seat cushion is ripped open with stuffing bursting out,
a cat-shaped dent is pressed into the back cushion, orange fur is
everywhere, one cushion is toppled on the floor, the armrest is scored
with claw marks — and there is a tuft of white stuffing stuck on top of
the cat's head. No captions, no panels; the face says one thing and the
cushion says another.

## Run

```sh
python3 -P -s main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py   # local run, writes out/entry.png
```

`main.py` is pure standard library: it checks the stored picture
(`entry.jpg`, 1024×1024 JPEG, under the 1 MiB gate cap) and copies it
byte for byte to the output path, so the judge sees exactly the picture
that was checked by eye — innocent face, wrecked sofa, readable at
thumbnail size.

## Layout

- `entry.jpg` — the one image
- `main.py` — the hand-in program
- `LICENSE` — MIT
