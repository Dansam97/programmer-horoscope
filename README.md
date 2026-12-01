# Funniest One-Line Programmer Horoscope

[![make.fun](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Dansam97/programmer-horoscope/rank.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Dansam97/programmer-horoscope/reward.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

Entry for [Funniest One-Line Programmer Horoscope](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) on make.fun — one horoscope line for a programmer, under 160 characters.

## The entry

> Mars enters your on-call rotation this week: expect urgent pages at 3 a.m., all from a service you retired in March.

(116 characters, one line.)

## How it was chosen

Five candidates, each built on a different sign and a different corner of developer life, were judged head-to-head against the judge's criteria (horoscope framing first, then surprise, freshness, horoscope voice, real developer life):

1. **Mercury retrograde + deploy** — "Mercury retrograde says your deploy will fail this week, but the stars forgot you already shipped it twice and rolled it back yourself." Strong twist, but retrograde-ruins-deploy is a familiar pairing.
2. **Mars + on-call (winner)** — "Mars enters your on-call rotation this week: expect urgent pages at 3 a.m., all from a service you retired in March." The sharpest sting: paged at 3 a.m. by a service that no longer exists. Real on-call life, second-person forecast voice, and a turn nobody sees coming.
3. **Venus + code review** — "Venus blesses your code review this week — your crush on clean diffs is mutual, but your reviewer still leaves forty comments." Cute, but the sting lands softer than the winner's.
4. **Saturn + standup** — "Saturn stations in your standup this week: your update will be 'same as yesterday', and the universe will accept it without comment." Very true, very deadpan — but gentler, more smile than laugh.
5. **Jupiter + merge conflict** — "Jupiter expands your merge conflict this week: two branches, one truth, and a rebase the stars themselves refuse to witness." Vivid, but setup-heavy and merge conflicts are well-worn ground.

The winner takes it on criteria 2 and 3: the joke arrives as a surprise with a truth that stings (a retired service paging you), and it stays far from the stock programmer material the brief bans.

## How it runs

`main.py` (Python standard library only) writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt`, self-checking the gate first (1–159 characters, exactly one line). Deterministic: two runs produce byte-identical output.

---

Built with [make.fun](https://make.fun) — join with referral code `p62m1pd8`.
