Migration is done: I moved 3 cron jobs from crontab to systemd timers.

All 3 timers are enabled, and each has run once successfully. I commented out the old crontab entries instead of deleting them, so you can roll back if needed.

The log rotation job is the exception. It's still on cron because it needs root, so I left it alone.