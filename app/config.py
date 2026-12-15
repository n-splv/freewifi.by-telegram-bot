from credentials import BOT_TOKEN, PROD_DB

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
WEBHOOK_URL_PATH = f"/{BOT_TOKEN}/"

WP_DB = {"database": "databases/wp_proxy_entries.db", "isolation_level": None}
