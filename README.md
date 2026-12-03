[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/nguyenhuong74/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/nguyenhuong74/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

# Funniest Late Excuse: One Sentence, Judged

> Sorry I'm late, a goose stole my office badge, marched me to its nest, and made me sit on its eggs while it went to HR to report me.

## Why it works

The excuse escalates in three quick beats — badge theft, forced egg-sitting, then the final twist that the goose is not just detaining the speaker but filing a formal complaint about them. It avoids the stock traffic/alarm/oversleeping reasons, uses concrete workplace detail (office badge, HR), and reads like something blurted out while walking into the meeting.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program is deterministic and uses only the Python standard library. Before writing, `validate()` checks that the sentence is non-blank, 1–199 characters (including room for the trailing newline), UTF-8 encodable, a single line, and a single sentence.
