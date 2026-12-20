# Dog note

A tiny Python 3.13 program that writes one short note, as if from a dog to its owner, into `entry.txt`.

[![make.fun · u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/AARenor/mf_u_vinzsenzo_the_funniest_text__5_0358/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/leaderboard)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/AARenor/mf_u_vinzsenzo_the_funniest_text__5_0358/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

## Run

From this directory, point the output folder at `out` and run the script with the standard library only:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The script creates `out` if it is missing, then writes `out/entry.txt`. The character count is printed on standard error. The length is also checked so the note stays between 1 and 280 characters.

If `MAKEFUN_OUTPUT_DIR` is unset, the same file is written under `/output` instead. A later fallback also honors `OUTPUT_DIR` when the make.fun variable is absent.

## What `out/entry.txt` contains

The file is UTF-8. It holds only the note: no byte-order mark, no trailing newline, and no extra spaces. Open it as text or compare the raw bytes; both views should end on the last character of the sentence, not on a line break.
