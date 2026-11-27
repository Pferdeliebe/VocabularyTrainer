import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

class logger:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(logging.INFO)

        self.dir_log_entries = Path(__file__).parent.parent / "log_entries"
        self.dir_log_entries.mkdir(exist_ok=True)

        self.console_handler = logging.StreamHandler()
        self.file_handler = RotatingFileHandler(self.dir_log_entries/"vocabulary_trainer_logging.log",
                                                maxBytes=10000,
                                                backupCount=5,
                                                delay=True)

        self.formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

        self.console_handler.setFormatter(self.formatter)
        self.file_handler.setFormatter(self.formatter)

        if not self.logger.handlers:
            self.logger.addHandler(self.console_handler)
            self.logger.addHandler(self.file_handler)