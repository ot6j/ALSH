import sys

from telethon.network.connection.tcpabridged import ConnectionTcpAbridged

from ..Config import Config
from .bothseesion import bothseesion
from .client import JmthonClient
from .logger import logging

LOGS = logging.getLogger("سورس علش")
__version__ = "2.10.6"

# Fail early with a clear message instead of attempting an invalid Telegram login.
_missing = []
if not Config.APP_ID:
    _missing.append("APP_ID")
if not Config.API_HASH:
    _missing.append("API_HASH")
if not Config.STRING_SESSION:
    _missing.append("STRING_SESSION")
if not Config.TG_BOT_TOKEN:
    _missing.append("TG_BOT_TOKEN")
if _missing:
    raise RuntimeError("متغيرات التشغيل المطلوبة غير مضبوطة: " + ", ".join(_missing))

loop = None

if Config.STRING_SESSION:
    session = bothseesion(Config.STRING_SESSION, LOGS)
else:
    session = "alsh"

try:
    sbb_b = JmthonClient(
        session=session,
        api_id=Config.APP_ID,
        api_hash=Config.API_HASH,
        loop=loop,
        app_version=__version__,
        connection=ConnectionTcpAbridged,
        auto_reconnect=True,
        connection_retries=None,
    )
except Exception as e:
    print(
        f"STRING_SESSION WRONG PLZ MAKE A NEW SESSION - {e}\n كود سيشن تيليثون الذي وضعته غير صالح"
    )
    sys.exit()

sbb_b.tgbot = tgbot = JmthonClient(
    session="alshTgbot",
    api_id=Config.APP_ID,
    api_hash=Config.API_HASH,
    loop=loop,
    app_version=__version__,
    connection=ConnectionTcpAbridged,
    auto_reconnect=True,
    connection_retries=None,
).start(bot_token=Config.TG_BOT_TOKEN)
