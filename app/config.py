from credentials import BOT_TOKEN, PROD_DB, WEBHOOK_SECRET

CPO_USERID = 528139994
DIR_USERID = 241172305  # Pavel
# 867375817 Vladimir

BOT_DB = {"database": "databases/bot.db", "isolation_level": None}

CACHE_DB = {"database": "databases/cache.db", "isolation_level": None}

DAYS_OFFLINE_FOR_ALERT = 5

# For regular tg message
MAX_MESSAGE_TEXT_LENGTH = 4096

WEBHOOK_HOST = 'bot.freewifi.by'
WEBHOOK_PORT = 443
WEBHOOK_URL_BASE = f"https://{WEBHOOK_HOST}:{WEBHOOK_PORT}"
# The path is public: it appears in every nginx access log line. Telegram proves the
# request is its own with the secret in the X-Telegram-Bot-Api-Secret-Token header,
# which FreewifiBot.py checks, so the path itself carries nothing worth hiding.
WEBHOOK_URL_PATH = "/telegram/webhook/"

WP_DB = {"database": "databases/wp_proxy_entries.db", "isolation_level": None}
