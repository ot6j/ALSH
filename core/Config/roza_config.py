# Configuration loader: prefer environment variables on hosted deployments.
import os

ENV = os.environ.get("ENV", "").strip().lower() in {"1", "true", "yes", "on"}

if ENV or not os.path.exists("config.py"):
    from sample_config import Config  # noqa: F401
else:
    from config import Development as Config  # noqa: F401
