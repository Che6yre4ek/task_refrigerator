import logging
from abc import ABC, abstractmethod
from .item import Item

class Shelf(ABC):
    @abstractmethod
    def add(self, item):
        pass

    @abstractmethod
    def remove(self, item_name, quantity=1):
        pass

    @abstractmethod
    def get_items(self):
        pass

    @abstractmethod
    def get_free_space(self) -> int:
        pass


class RegularShelf(Shelf):
    def __init__(self, capacity: int, name: str = "Полка"):
        self.capacity = capacity          # максимальное количество штук на полке
        self.name = name
        self._items = []                  # список предметов (каждый со своим количеством)
        self.logger = logging.getLogger(f"{__name__}.{name}")

    def add(self, item: Item) -> bool:
        # Считаем, сколько штук уже занято
        total_occupied = sum(existing.quantity for existing in self._items)

        # Если предмет уже есть на полке
        for existing in self._items:
            if existing.name == item.name:
                if total_occupied + item.quantity <= self.capacity:
                    existing.add_quantity(item.quantity)
                    self.logger.debug(f"Добавлено {item.quantity} '{item.name}' на {self.name} (теперь {existing.quantity})")
                    return True
                else:
                    self.logger.warning(f"Не хватает места на {self.name} для {item.quantity} '{item.name}'")
                    return False

        # Если предмета нет на полке
        if total_occupied + item.quantity <= self.capacity:
            self._items.append(item)
            self.logger.debug(f"Предмет '{item.name}' добавлен на {self.name} (количество: {item.quantity})")
            return True
        else:
            self.logger.warning(f"Не хватает места на {self.name} для нового предмета '{item.name}'")
            return False

    def remove(self, item_name: str, quantity: int = 1):
        for i, existing in enumerate(self._items):
            if existing.name == item_name:
                if existing.quantity > quantity:
                    existing.remove_quantity(quantity)
                    self.logger.debug(f"Удалено {quantity} '{item_name}' с {self.name} (осталось {existing.quantity})")
                    return existing
                else:
                    removed = self._items.pop(i)
                    self.logger.debug(f"Предмет '{item_name}' полностью удалён с {self.name} (было {removed.quantity})")
                    return removed
        self.logger.warning(f"Попытка удалить отсутствующий предмет '{item_name}' с {self.name}")
        return None

    def get_items(self):
        return self._items.copy()

    def get_free_space(self) -> int:
        occupied = sum(existing.quantity for existing in self._items)
        return self.capacity - occupied

    def __repr__(self):
        return f"{self.name} (свободно {self.get_free_space()}/{self.capacity} штук)"