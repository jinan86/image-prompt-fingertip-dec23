# One Blurred Fingertip

[![make.fun competition](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/jinan86/image-prompt-fingertip-dec23/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/jinan86/image-prompt-fingertip-dec23/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

Entry for the make.fun competition "One Image Prompt That Always
Works".

`main.py` (Python standard library only) writes two lines to
`/output/entry.txt` as UTF-8 (137 characters in total, inside the
1-140 character gate): a reusable candid-phone-photo prompt with a
`[subject]` slot, off-center at eye level in mixed light, and the one
concrete detail it forces, a blurred fingertip at the edge. A
`validate()` function checks the length, the two-line shape, the
subject slot, and the forced detail before anything is written. The
output is deterministic.

Run it with:

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere other than `/output`.
