import logging

# Настройка логирования (только в файл)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('refrigerator.log', encoding='utf-8')
    ]
)

# ==================== КЛАССЫ ====================

class Item:
    def __init__(self, name: str):
        self.name = name

    def __repr__(self):
        return self.name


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


class Storage:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self._items = []
        self.logger = logging.getLogger(f"{__name__}.Storage")

    def add(self, item: Item) -> bool:
        if len(self._items) >= self.capacity:
            self.logger.warning(f"Попытка добавить '{item.name}' в полный холодильник")
            return False
        self._items.append(item)
        self.logger.debug(f"Предмет '{item.name}' добавлен (теперь {len(self._items)}/{self.capacity})")
        return True

    def remove(self, item_name: str):
        for i, item in enumerate(self._items):
            if item.name == item_name:
                removed = self._items.pop(i)
                self.logger.debug(f"Предмет '{item_name}' удалён (осталось {len(self._items)}/{self.capacity})")
                return removed
        self.logger.warning(f"Попытка удалить отсутствующий предмет '{item_name}'")
        return None

    def get_items(self):
        return self._items.copy()

    def is_full(self) -> bool:
        return len(self._items) >= self.capacity


class Refrigerator:
    def __init__(self, capacity: int):
        self.door = Door()
        self.storage = Storage(capacity)
        self.logger = logging.getLogger(f"{__name__}.Refrigerator")

    def open(self):
        self.door.open()

    def close(self):
        self.door.close()

    def add(self, item: Item) -> str:
        if not self.door.is_open():
            self.logger.warning(f"Попытка добавить '{item.name}' при закрытой двери")
            return "Дверь закрыта. Откройте холодильник."
        if self.storage.is_full():
            self.logger.warning(f"Попытка добавить '{item.name}' в полный холодильник")
            return "Холодильник полон. Нельзя добавить еще что-то."
        self.storage.add(item)
        self.logger.info(f"Предмет '{item.name}' добавлен в холодильник")
        return f"{item.name} добавлен в холодильник."

    def remove(self, item_name: str) -> str:
        if not self.door.is_open():
            self.logger.warning(f"Попытка удалить '{item_name}' при закрытой двери")
            return "Дверь закрыта. Откройте холодильник."
        removed = self.storage.remove(item_name)
        if removed:
            self.logger.info(f"Предмет '{item_name}' удалён из холодильника")
            return f"{removed.name} удалён из холодильника."
        self.logger.warning(f"Попытка удалить отсутствующий предмет '{item_name}'")
        return f"{item_name} нет в холодильнике."

    def show_contents(self) -> str:
        if not self.door.is_open():
            self.logger.debug("Попытка просмотра содержимого при закрытой двери")
            return "Дверь закрыта. Откройте холодильник, чтобы увидеть содержимое."
        items = self.storage.get_items()
        if not items:
            self.logger.debug("Просмотр содержимого пустого холодильника")
            return "Холодильник пуст."
        self.logger.debug(f"Просмотр содержимого: {', '.join(str(i) for i in items)}")
        return "В холодильнике: " + ", ".join(str(item) for item in items)


# ==================== ФУНКЦИЯ ВВОДА С ОГРАНИЧЕНИЕМ ====================

def get_valid_item_name(prompt: str) -> str:
    while True:
        name = input(f"{prompt} (максимум 20 символов): ").strip()
        if not name:
            print("Название не может быть пустым. Попробуйте снова.")
        elif len(name) > 20:
            print(f"Ошибка: название слишком длинное (введено {len(name)} символов). Максимум 20 символов. Попробуйте снова.")
        else:
            return name


# ==================== МЕНЮ И ЗАПУСК ====================

def print_menu():
    print("\n" + "="*40)
    print("УПРАВЛЕНИЕ ХОЛОДИЛЬНИКОМ")
    print("="*40)
    print("1. Открыть дверь")
    print("2. Закрыть дверь")
    print("3. Положить предмет")
    print("4. Достать предмет")
    print("5. Показать содержимое")
    print("6. Выйти")
    print("-"*40)


if __name__ == "__main__":
    fridge = Refrigerator(capacity=5)
    print("У тебя есть холодильник! Его вместимость 5 предметов.")

    while True:
        print_menu()
        choice = input("Выберите действие (1-6): ")

        if choice == "1":
            fridge.open()
        elif choice == "2":
            fridge.close()
        elif choice == "3":
            name = get_valid_item_name("Введите название предмета")
            result = fridge.add(Item(name))
            print(result)
        elif choice == "4":
            if not fridge.door.is_open():
                print("Дверь закрыта. Откройте холодильник.")
            else:
                name = get_valid_item_name("Введите название предмета")
                result = fridge.remove(name)
                print(result)
        elif choice == "5":
            print(fridge.show_contents())
        elif choice == "6":
            print("До свидания!")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")