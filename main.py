import logging
import os
from models import Refrigerator, Item
from utils.validators import get_valid_item_name, get_valid_quantity, choose_capacity

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/refrigerator.log', encoding='utf-8')
    ]
)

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
    logger = logging.getLogger(__name__)
    logger.info("Программа запущена")

    shelves = choose_capacity()
    fridge = Refrigerator(shelves)

    total_capacity = sum(s.capacity for s in shelves)
    print(f"Холодильник создан! Общая вместимость: {total_capacity} разных предметов.")

    while True:
        print_menu()
        choice = input("Выберите действие (1-6): ")

        if choice == "1":
            fridge.open()
        elif choice == "2":
            fridge.close()
        elif choice == "3":
            if not fridge.door.is_open():
                print("Дверь закрыта. Откройте холодильник.")
            else:
                name = get_valid_item_name("Введите название предмета")
                qty = get_valid_quantity("Введите количество: ")
                result = fridge.add(Item(name, qty))
                print(result)
        elif choice == "4":
            if not fridge.door.is_open():
                print("Дверь закрыта. Откройте холодильник.")
            else:
                name = input("Введите название предмета: ")
                qty = get_valid_quantity("Сколько достать? ")
                result = fridge.remove(name, qty)
                print(result)
        elif choice == "5":
            print(fridge.show_contents())
        elif choice == "6":
            logger.info("Программа завершена пользователем")
            print("До свидания!")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")