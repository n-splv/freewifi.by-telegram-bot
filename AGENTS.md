This project was coded by me when I learned Python. It reinvents a lot of wheels (eg ORM, state machine), but it works surprisingly stable in production, and I don't have the capacity for a refactor.
We would need to introduce some minor improvements, so let's keep them compatible with current architecture and only propose the design changes if they are obvious and small / fast for me to approve.

# Production

The live bot is `/home/wifi/projects/freewifi/FreewifiBot` on host `freewifi`. That checkout is branch `debugging-with-user-signals` (two extra commits on top of `master`). Merge `origin/master` into that branch. Do not check out `master` on the server.

`app/config.py` is committed (alert window, CPO/DIR user ids, webhook host). `app/credentials.py` is gitignored (`BOT_TOKEN`, `PROD_DB`). Copy from `app/credentials.py.example` if missing.

Compose mounts `FreewifiBot/app` and `gunicorn.conf.py` into the container, plus `logs` and `databases`. After the first recreate with those mounts, code and `config.py` deploys are `git pull` / merge in `FreewifiBot`. Rebuild the `telegram-bot` image only when `requirements.txt` or the Dockerfile change. Recreate only the `telegram-bot` service.

# Webhook boot and the restart policy

`app/FreewifiBot.py` calls `bot.remove_webhook()` and `bot.set_webhook(...)` at import time. `remove_webhook()` is `setWebhook` with an empty `url=`. If `api.telegram.org:443` times out (15s), gunicorn reports `Worker failed to boot` and exits.

The compose service is `restart: unless-stopped` (changed 2026-12-15 in `freewifi-docker`; it was `restart: no`, which left a failed boot `Exited`). Docker retries with a growing backoff, and since each attempt costs at least the 15s timeout, a long Telegram outage shows as a flapping container rather than a stopped one. `restart-notifier` still restarts `freewifi-telegram-bot-1` at midnight UTC and once on its own startup.

After any `docker compose up` / recreate of `telegram-bot`, confirm the container is still `Up` and `logs/server.log` has `Webhook set`. A timeout is a Telegram reachability blip, not a bad `credentials.py`. From the bot image, IPv6 to `api.telegram.org` may fail with `Cannot assign requested address`; IPv4 works.
