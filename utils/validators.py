def get_valid_item_name(prompt: str) -> str:
    while True:
        name = input(f"{prompt} (максимум 20 символов): ").strip()
        if not name:
            print("Название не может быть пустым. Попробуйте снова.")
        elif len(name) > 20:
            print(f"Ошибка: название слишком длинное (введено {len(name)} символов). Максимум 20 символов. Попробуйте снова.")
        else:
            return name


def get_valid_quantity(prompt: str) -> int:
    while True:
        try:
            qty = int(input(prompt))
            if qty <= 0:
                print("Количество должно быть больше 0. Попробуйте снова.")
            else:
                return qty
        except ValueError:
            print("Ошибка! Введите целое число.")


def choose_capacity():
    print("\nВыберите режим вместимости холодильника:")
    print("1. Стандартная (5 предметов, 1 полка)")
    print("2. Задать свою (количество полок и их вместимость)")
    choice = input("Ваш выбор (1 или 2): ")

    if choice == "2":
        from models.shelf import RegularShelf
        shelves = []
        num_shelves = get_valid_quantity("Сколько полок в холодильнике? ")
        for i in range(num_shelves):
            cap = get_valid_quantity(f"Вместимость полки {i+1} (сколько разных предметов поместится): ")
            shelves.append(RegularShelf(cap, f"Полка {i+1}"))
        return shelves
    else:
        from models.shelf import RegularShelf
        return [RegularShelf(5, "Основная полка")]