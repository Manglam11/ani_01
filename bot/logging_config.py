import logging
import os

LOG_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "bot.log")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

