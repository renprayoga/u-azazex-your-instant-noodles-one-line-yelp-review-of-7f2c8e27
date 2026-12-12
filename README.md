# Your Instant Noodles' One-Line Yelp Review of Your Life Choices

[![make.fun · u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/renprayoga/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/leaderboard)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/renprayoga/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27):
a program that prints one line of at most 199 characters — a Yelp-style
review spoken by a single pack of instant noodles about the person who
boiled it at 2am instead of going to bed.

## The line

> ★★☆☆☆ Boiled at 2:07am, seasoning torn open with his teeth because his hands never left the keyboard, deadline at nine: I was ready in three minutes; he's been 'almost done' since midnight.

189 characters, one line. The rating is folded into the voice, the
detail belongs to that particular night (2:07am, seasoning torn open
with his teeth, hands never off the keyboard, a deadline at nine), and
the turn lands on the one thing the packet can honestly boast about:
it was ready in three minutes, and he still is not.

## How it works

`main.py` writes the line to `/output/entry.txt` (no trailing newline,
so the gate counts exactly the 189 characters) and also prints it to
stdout. It asserts the line is one line of 1–199 characters before
writing. No network, no dependencies, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
