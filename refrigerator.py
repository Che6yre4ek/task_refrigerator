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

    def is_open(self) -> bool:
        return self._is_open

class Storage:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self._items = []

    def add(self, item: Item) -> bool:
        if len(self._items) >= self.capacity:
            return False
        self._items.append(item)
        return True

    def remove(self, item_name: str):
        for i, item in enumerate(self._items):
            if item.name == item_name:
                return self._items.pop(i)
        return None

    def get_items(self):
        return self._items.copy()

    def is_full(self) -> bool:
        return len(self._items) >= self.capacity

class Refrigerator:
    def __init__(self, capacity: int):
        self.door = Door()
        self.storage = Storage(capacity)

    def open(self):
        self.door.open()

    def close(self):
        self.door.close()

    def add(self, item: Item) -> str:
        if not self.door.is_open():
            return "Дверь закрыта. Откройте холодильник."
        if self.storage.is_full():
            return "Холодильник полон. Нельзя добавить еще что-то."
        self.storage.add(item)
        return f"{item.name} добавлен в холодильник."

    def remove(self, item_name: str) -> str:
        if not self.door.is_open():
            return "Дверь закрыта. Откройте холодильник."
        removed = self.storage.remove(item_name)
        if removed:
            return f"{removed.name} удалён из холодильника."
        return f"{item_name} нет в холодильнике."

    def show_contents(self) -> str:
        if not self.door.is_open():
            return "Дверь закрыта. Откройте холодильник, чтобы увидеть содержимое."
        items = self.storage.get_items()
        if not items:
            return "Холодильник пуст."
        return "В холодильнике: " + ", ".join(str(item) for item in items)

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
            name = input("Введите название предмета: ")
            result = fridge.add(Item(name))
            print(result)

        elif choice == "4":
            if not fridge.door.is_open():
                print("Дверь закрыта. Откройте холодильник.")
            else:
                name = input("Введите название предмета: ")
                result = fridge.remove(name)
                print(result)

        elif choice == "5":
            print(fridge.show_contents())

        elif choice == "6":
            print("До свидания!")
            break

        else:
            print("Неверный ввод. Попробуйте снова.")