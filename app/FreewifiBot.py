import hmac
from time import sleep

import requests
import telebot
import flask

import config
from Modules import bot
from Modules.Loggers import server
from Modules.scheduled_healthcheck import scheduler
# noinspection PyUnresolvedReferences
import Dialogues


app = flask.Flask(__name__)
scheduler.init_app(app)
scheduler.start()


@app.route(config.WEBHOOK_URL_PATH, methods=['POST'])
def webhook():
    secret = flask.request.headers.get('X-Telegram-Bot-Api-Secret-Token', '')
    if not hmac.compare_digest(secret, config.WEBHOOK_SECRET):
        server.warning('Rejected a webhook request with a missing or wrong secret')
        flask.abort(403)

    if flask.request.headers.get('content-type') == 'application/json':
        server.debug(f'Received {flask.request}')
        json_string = flask.request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return ''
    else:
        server.warning(f'Received request with no headers: {flask.request}')
        flask.abort(403)


bot.remove_webhook()

sleep(1)

# pyTelegramBotAPI 4.4.0 predates Bot API 6.1, so its set_webhook cannot send
# secret_token. Calling the API directly avoids upgrading the library.
_response = requests.post(
    f'https://api.telegram.org/bot{config.BOT_TOKEN}/setWebhook',
    json={
        'url': config.WEBHOOK_URL_BASE + config.WEBHOOK_URL_PATH,
        'secret_token': config.WEBHOOK_SECRET,
    },
    timeout=10,
)
if not _response.ok or not _response.json().get('ok'):
    # The description never contains the token; the request URL that does is not logged.
    server.error(
        f'setWebhook failed: HTTP {_response.status_code} '
        f'{_response.json().get("description") if _response.content else ""}'
    )

server.info(f'Webhook set: {bot.get_webhook_info()}')

import signal
import os
from debug import register_cache_dumper
from Modules import bot, UsersCache

@app.before_first_request
def _setup_signal_dumper() -> None:
    """
    Register the SIGUSR2 handler in *this* worker,
    dumping `UsersCache.states` and `bot` to /tmp/cache_dump.pkl.
    """
    register_cache_dumper({
        "states": UsersCache.states,
        "bot_handlers": bot.message_handlers,
    }, signal_type=signal.SIGUSR2)
    # confirmation log will go to gunicorn.errorlog
    print(f"[signal_dumper] registered in PID {os.getpid()}")


