import logging


class LogUtils:

    def __init__(self, name="mdm_framework"):

        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)

    def info(self, msg):
        self.logger.info(msg)

    def error(self, msg):
        self.logger.error(msg)

    def warn(self, msg):
        self.logger.warning(msg)