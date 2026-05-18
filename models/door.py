import logging

class Door:
    def __init__(self):
        self._is_open = False
        self.logger = logging.getLogger(f"{__name__}.Door")

    def open(self):
        if self._is_open:
            self.logger.warning("Попытка открыть уже открытую дверь")
            print("Дверь уже открыта.")
        else:
            self._is_open = True
            self.logger.info("Дверь открыта")
            print("Дверь открыта.")

    def close(self):
        if not self._is_open:
            self.logger.warning("Попытка закрыть уже закрытую дверь")
            print("Дверь уже закрыта.")
        else:
            self._is_open = False
            self.logger.info("Дверь закрыта")
            print("Дверь закрыта.")

    def is_open(self) -> bool:
        return self._is_open