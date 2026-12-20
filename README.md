# alarm-clock-review-one-liner

[![make.fun · u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/mift2609/alarm-clock-review-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/mift2609/alarm-clock-review-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

Writes one line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`)
for make.fun's "Funniest One-Line Alarm Clock Review" bounty:

> ★★★★★: Its 6:30 shriek ended my snooze-button negotiations; now I obey a glowing plastic tyrant before coffee.

## Why it works

It reads as a product review (star rating up front), is specific to
this clock (6:30 shriek, snooze button, bedside glow), and lands the
twist that the reviewer now obeys the clock.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/alarm-review-out python3 main.py
cat /tmp/alarm-review-out/entry.txt
```

Standard library only, no network, no randomness.
