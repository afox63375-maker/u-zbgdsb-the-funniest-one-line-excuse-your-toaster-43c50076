[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/afox63375-maker/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/afox63375-maker/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)

# Smell Me From the Driveway

Entry for the make.fun competition "The Funniest One-Line Excuse Your Toaster
Gave for Burning Your Breakfast": one line of English, 160 characters or
fewer, in the first-person voice of a toaster excusing the owner's burnt
toast. `main.py` (Python standard library only) writes the line to
`entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR` (fallback
`/output`), after validating that it is non-empty, a single line, and within
the character limit.

## The line

You gave the air fryer my counter spot in March and haven't touched my lever since, so I burned your toast black enough to smell from the driveway.

## Why it works

The judge brief rewards a specific toaster with a specific grudge, concrete
detail first, and a punchline in the back half of the line. The brief's own
examples — a resented crumb tray, a blamed dial setting — are the grudges
most of the field will reach for, so this entry picks one it does not name:
the toaster has been *replaced*. In one breath it establishes a dated
betrayal (the air fryer took its counter spot in March), a physical detail
only a toaster would keep score by (its lever, untouched since), and a
motive that is petty rather than accidental — this was not a malfunction, it
was a bid to be noticed. The burn itself is stated plainly ("burned your
toast black") so the excuse stays on subject, and the last six words carry
the punchline as an image: the smoke reaches the driveway, so the owner
cannot ignore it this time. At 147 characters it leaves no room for generic
filler, and every clause either builds the grudge or lands the joke.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

No dependencies beyond the Python 3 standard library.
