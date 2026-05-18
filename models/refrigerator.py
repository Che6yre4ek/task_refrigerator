import logging
from .item import Item
from .door import Door

class Refrigerator:
    def __init__(self, shelves: list):
        self.door = Door()
        self.shelves = shelves
        self.logger = logging.getLogger(f"{__name__}.Refrigerator")

    def open(self):
        self.door.open()

    def close(self):
        self.door.close()

    def _find_item(self, item_name: str):
        """Находит полку и предмет по имени."""
        for shelf in self.shelves:
            for i, item in enumerate(shelf.get_items()):
                if item.name == item_name:
                    return shelf, item, i
        return None, None, None

    def add(self, item) -> str:
        """Добавляет предмет, распределяя его по полкам, если нужно."""
        if not self.door.is_open():
            self.logger.warning(f"Попытка добавить '{item.name}' при закрытой двери")
            return "Дверь закрыта. Откройте холодильник."

        remaining = item.quantity
        added = 0

        # 1. Сначала пытаемся добавить на полки, где уже есть такой предмет
        for shelf in self.shelves:
            if remaining <= 0:
                break
            for existing in shelf.get_items():
                if existing.name == item.name:
                    space = shelf.get_free_space()
                    if space > 0:
                        can_add = min(remaining, space)
                        if can_add > 0:
                            shelf.add(Item(item.name, can_add))
                            remaining -= can_add
                            added += can_add
                            break

        # 2. Если остались штуки – добавляем на любые полки со свободным местом
        for shelf in self.shelves:
            if remaining <= 0:
                break
            space = shelf.get_free_space()
            if space > 0:
                can_add = min(remaining, space)
                if can_add > 0:
                    shelf.add(Item(item.name, can_add))
                    remaining -= can_add
                    added += can_add

        if added > 0:
            self.logger.info(f"Добавлено {added} штук '{item.name}' в холодильник")
            if remaining > 0:
                return f"{item.name} (x{added}) добавлен в холодильник (не хватило места для {remaining} штук)."
            else:
                return f"{item.name} (x{added}) добавлен в холодильник."
        else:
            self.logger.warning(f"Нет свободного места для '{item.name}'")
            return "Нет свободного места ни на одной полке."

    def remove(self, item_name: str, quantity: int = 1) -> str:
        """Удаляет указанное количество предметов (сначала с первой полки, где есть)."""
        if not self.door.is_open():
            self.logger.warning(f"Попытка удалить '{item_name}' при закрытой двери")
            return "Дверь закрыта. Откройте холодильник."

        remaining = quantity
        removed_total = 0

        # Перебираем полки и удаляем, пока не наберём нужное количество
        for shelf in self.shelves:
            if remaining <= 0:
                break
            for existing in shelf.get_items():
                if existing.name == item_name:
                    if existing.quantity > remaining:
                        shelf.remove(item_name, remaining)
                        removed_total += remaining
                        remaining = 0
                        break
                    else:
                        qty = existing.quantity
                        shelf.remove(item_name, qty)
                        removed_total += qty
                        remaining -= qty
                        break  # переходим к следующей полке

        if removed_total > 0:
            self.logger.info(f"Удалено {removed_total} штук '{item_name}' из холодильника")
            if remaining > 0:
                return f"Удалено {removed_total} штук '{item_name}'. Ещё {remaining} штук не найдено."
            else:
                return f"Удалено {removed_total} штук '{item_name}'."
        else:
            self.logger.warning(f"Попытка удалить отсутствующий предмет '{item_name}'")
            return f"{item_name} нет в холодильнике."

    def show_contents(self) -> str:
        """Показывает содержимое всех полок."""
        if not self.door.is_open():
            self.logger.debug("Попытка просмотра содержимого при закрытой двери")
            return "Дверь закрыта. Откройте холодильник, чтобы увидеть содержимое."

        if not self.shelves:
            return "Холодильник пуст."

        result = []
        for shelf in self.shelves:
            items = shelf.get_items()
            if items:
                items_str = ", ".join(str(item) for item in items)
                result.append(f"{shelf.name}: {items_str}")
            else:
                result.append(f"{shelf.name}: пусто")
        return "\n".join(result)