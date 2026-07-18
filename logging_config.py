import logging
from logging.handlers import RotatingFileHandler
from config import Config

def configure_logging(app):
    Config.LOG_DIR.mkdir(parents=True, exist_ok=True)
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    file_handler = RotatingFileHandler(Config.LOG_FILE, maxBytes=1_048_576, backupCount=5, encoding="utf-8")
    console_handler = logging.StreamHandler()
    for handler in (file_handler, console_handler):
        handler.setLevel(Config.LOG_LEVEL)
        handler.setFormatter(formatter)
    app.logger.handlers.clear()
    app.logger.setLevel(Config.LOG_LEVEL)
    app.logger.addHandler(file_handler)
    app.logger.addHandler(console_handler)
    app.logger.propagate = False
