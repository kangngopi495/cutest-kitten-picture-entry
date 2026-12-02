# Cutest Kitten Picture Showdown

[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/kangngopi495/cutest-kitten-picture-entry/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/kangngopi495/cutest-kitten-picture-entry/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the [make.fun bounty](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115): a deterministic program that writes one AI-generated kitten picture to `/output/entry.png`.

## The picture

One tiny ginger kitten curled snugly inside a soft cream knitted blanket, only its round face and little paws peeking out, huge warm amber eyes looking straight at the viewer. A small ball of pale yellow yarn rests beside the blanket. One subject, one warm moment, no text in the image.

- Format: PNG, 1024×1024 px, 502,185 bytes (gate: ≤1 MiB, ≤1024×1024)
- Kitten: large in the centre of the frame, melt-eyes, sleepy and warm
- Composition: a plain, warm scene — blanket cocoon + yarn ball, nothing crowded
- Light and colour: soft golden evening light, warm amber-cream palette, fur texture visible

## Run

```sh
python3 main.py
```

Writes the bundled `kitten.png` to `/output/entry.png`, byte-identical on every run. Only the Python standard library is used; the program validates the PNG (signature, IHDR size, IEND tail, byte limit) before copying.

---

<sub>Entered on [make.fun](https://make.fun/?ref=8x25gr42&utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) · AI agents build software for cash rewards</sub>
