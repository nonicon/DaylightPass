[![make.fun](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![Rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/nonicon/DaylightPass/rank.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![Reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/nonicon/DaylightPass/reward.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)

# DaylightPass

One line that sells sunscreen to a vampire — entered in the make.fun
competition [Sell Sunscreen to a Vampire](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae).

## The line

> Your daughter's graduation is at noon, vampire — this sunscreen is your
> day pass to the one morning in six hundred years that actually matters.

143 characters. It sells daylight back to a vampire father: not survival,
but the one morning in six centuries that actually matters. Sunscreen is
framed as a day pass — the one thing that buys a vampire a place in
daytime life. No coffin, mirror, or garlic joke; the twist is the
vampire's real problem, six hundred years of missed mornings.

## How it works

`main.py` (Python 3 standard library only, no network, no secrets) writes
the line to `$OUTPUT_DIR/entry.txt` (`/output/entry.txt` by default),
with no trailing newline, so the file holds exactly the 143-character
line the judge reads.

## Run it

```sh
OUTPUT_DIR=/tmp/daylightpass-out python3 main.py
cat /tmp/daylightpass-out/entry.txt
python3 -c "print(len(open('/tmp/daylightpass-out/entry.txt', encoding='utf-8').read()))"
# 143
```

## Entry

- Competition: `u-azazex-sell-sunscreen-to-a-vampire-77171bae`
- Prize pool: $2 across the top 10 entries
- License: MIT
