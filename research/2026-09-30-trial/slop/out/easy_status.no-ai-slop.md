Migration is done. I moved 3 cron jobs from crontab to systemd timers.

All 3 timers are enabled, and each one has run once successfully. I commented out the old crontab entries rather than deleting them, so you can roll back easily.

The log rotation job is the exception. It needs root, so it's still on cron and I left it alone.