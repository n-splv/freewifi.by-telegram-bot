from Modules import bot
from Modules.Loggers import ErrLog
from Modules.scheduled_healthcheck import send_healthcheck_alerts
from config import CPO_USERID, DIR_USERID

ALERT_RECIPIENTS = {CPO_USERID, DIR_USERID}


@bot.message_handler(
    commands=["alerts"],
    func=lambda m: m.from_user.id in ALERT_RECIPIENTS,
)
@ErrLog
def alerts(m):
    send_healthcheck_alerts(m.from_user.id, notify_if_empty=True)
