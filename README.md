# Being Human Review

[![make.fun bounty](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/tranquilnaturevista-code/being-human-review/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/tranquilnaturevista-code/being-human-review/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

Entry for the make.fun bounty
[Funniest One-Line Review of Being Human Wins](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b):
one sentence, at most 25 words and 180 characters, closing with a
star rating.

## The entry

> Being human: anxiety pre-installed, passwords forgotten daily, knees forecast rain, but snacks are elite, 4 stars.

The joke is built like a product review in four beats. Anxiety comes
pre-installed, like factory software nobody ordered. Passwords are
forgotten daily, the defining chore of modern life. Knees forecast
rain, because the body starts filing weather reports long before the
sky does. Then the turn: snacks are elite, which is why the review
stays fond instead of bitter. Four stars instead of five is the last
punchline — a good product with visible defects, recommended with
reservations.

At 114 characters and 16 words, the line sits comfortably inside both
gates, so every word is spent on a gag rather than on padding.

## Running it

```sh
python3 main.py
```

The program validates the entry against the competition gates
(length 1–180 characters, one line, at most 25 words, no padding, a
closing star rating between 1 and 5), writes it to `entry.txt` in
the directory named by the `OUTPUT_DIR` environment variable
(falling back to `/output` when unset), then reads the file back and
verifies the content matches before reporting success.

To write somewhere else:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
