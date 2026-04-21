class Item:
    def __init__(self, name: str):
        self.name = name

    def __repr__(self):
        return self.name


class Door:
    def __init__(self):
        self._is_open = False

    def open(self):
        if self._is_open:
            print("Дверь уже открыта.")
        else:
            self._is_open = True
            print("Дверь открыта.")

    def close(self):
        if not self._is_open:
            print("Дверь уже закрыта.")
        else:
            self._is_open = False
            print("Дверь закрыта.")

    def is_open(self):
        return self._is_open


class Storage:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self._items = []

    def add(self, item):
        if len(self._items) >= self.capacity:
            return False
        self._items.append(item)
        return True

    def remove(self, item_name):
        for i, item in enumerate(self._items):
            if item.name == item_name:
                return self._items.pop(i)
        return None

    def get_items(self):
        return self._items.copy()

    def is_full(self):
        return len(self._items) >= self.capacity


class Refrigerator:
    def __init__(self, capacity: int):
        self.door = Door()
        self.storage = Storage(capacity)

    def open(self):
        self.door.open()

    def close(self):
        self.door.close()

    def add(self, item):
        if not self.door.is_open():
            return "Дверь закрыта. Откройте холодильник."
        if self.storage.is_full():
            return "Холодильник полон."
        self.storage.add(item)
        return f"{item.name} добавлен."

    def remove(self, item_name):
        if not self.door.is_open():
            return "Дверь закрыта. Откройте холодильник."
        removed = self.storage.remove(item_name)
        if removed:
            return f"{removed.name} удалён."
        return f"{item_name} не найден."

    def show_contents(self):
        if not self.door.is_open():
            return "Дверь закрыта. Откройте холодильник."
        items = self.storage.get_items()
        if not items:
            return "Холодильник пуст."
        return "Внутри: " + ", ".join(str(i) for i in items)


def print_menu():
    print("\n1. Открыть дверь")
    print("2. Закрыть дверь")
    print("3. Положить предмет")
    print("4. Достать предмет")
    print("5. Показать содержимое")
    print("6. Выйти")


if __name__ == "__main__":
    fridge = Refrigerator(5)
    print("Холодильник готов (вместимость 5).")

    while True:
        print_menu()
        choice = input("Выбери действие: ")

        if choice == "1":
            fridge.open()
        elif choice == "2":
            fridge.close()
        elif choice == "3":
            name = input("Название предмета: ")
            print(fridge.add(Item(name)))
        elif choice == "4":
            if not fridge.door.is_open():
                print("Дверь закрыта.")
            else:
                name = input("Название предмета: ")
                print(fridge.remove(name))
        elif choice == "5":
            print(fridge.show_contents())
        elif choice == "6":
            print("Пока!")
            break
        else:
            print("Неверный ввод.")