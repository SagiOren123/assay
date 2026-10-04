Migration done: 3 cron jobs moved from crontab to systemd timers.
- All 3 timers enabled; each ran once successfully.
- Old crontab entries commented out, not deleted. Easy rollback.
- Exception: log rotation job still on cron (needs root). Left alone.