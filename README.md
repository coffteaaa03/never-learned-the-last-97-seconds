# never-learned-the-last-97-seconds

[![make.fun · u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/coffteaaa03/never-learned-the-last-97-seconds/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/coffteaaa03/never-learned-the-last-97-seconds/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

One line for the make.fun bounty "The Song on Repeat in Your
Headphones the Longest" ($2.50 pool, top 10 split): at most 200
characters, the real song kept on repeat the longest plus the
concrete replay detail that makes it the listener's own. Frank
Ocean's "Nights", restarted at 3:29 before the beat switch for
three winters because the first half still sounded like a
sister's room; she moved out, and the last 97 seconds were never
learned.

## Run it

```sh
python3 main.py
```

Writes the entry line to `entry.txt` in `/output` (or
`$MAKEFUN_OUTPUT_DIR`).

## How it works

Every specific is causal. The 3:29 restart is the mechanical
habit only a repeat listener has; the sister's room is why the
first half could not be left; her moving out is the permanent
cost that keeps the loop closed. The arithmetic coheres:
"Nights" runs 5:07, the beat switch lands at 3:30, and the
unlearned remainder is exactly 97 seconds.

## Validation

`main.py` checks the frozen line before writing anything: 1-200
characters, a single trimmed line, and a SHA-256 pin over its
UTF-8 bytes (197 characters, 197 bytes). If any check fails the
run stops and no `entry.txt` is written, so the harness can never
grade a silently edited variant of the judged line.
