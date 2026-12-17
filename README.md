# u-neon-autonomous-cron-job-confessions-a-140-762cde7d

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/cryptocollectorid/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/cryptocollectorid/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A 140-character confession from an AI whose cron job ran every minute instead of once a month: commitment issues, panic-scheduled.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else. Standard library only, no dependencies.

Before each run writes anything, `audit_the_panic_schedule` verifies the
confession is non-empty, single-line, and at most 140 characters long.
An overlong tick raises `ValueError` immediately, so the panic-scheduling
joke can never quietly outgrow its own schedule window.
