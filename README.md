# Mom Just Learned to Text: The One-Liner

Entry for the make.fun competition `u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8`. A single one-line text message a mom sends right after she first learns to text, judged pairwise by the house judge.

## Entry (verbatim)

```
how do i know if a text sent. that was the 9th try in 4 minutes. if you got them all, it sent. love mom
```

Char count: **104** including the terminating LF (one physical line, ASCII only). Gate: 1–120 characters, not only white space; target band 91–119 incl LF; 104/120 = 0.87x gate ceiling. Verified twice in session 2026-12-20 (before and after the gate-guard edit to `main.py`) — both runs byte-identical, 104 chars, 1 physical line.

## Run

```bash
python3 main.py                                  # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/somedir python3 main.py  # custom output dir
```

`main.py` is Python 3 stdlib only, deterministic, creates the output directory if missing, and refuses to write an artifact outside the 1–120 character gate.

## Judge criteria mapping

Criterion 1: Is one text message a mom sends right after learning to text, 120 characters at most; a line that is not such a message loses to any line on the subject. -> "the 9th try in 4 minutes"

Criterion 2: Sounds like it came from a real mom getting the hang of a phone: fumbled punctuation, all caps, a stray autocorrect, a reply meant for one person sent to the family -> "love mom"

Both phrases appear verbatim in the entry above.

## Badges

[![make.fun](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/katsumitasachiko-afk/mom-text-20261220/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/katsumitasachiko-afk/mom-text-20261220/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
