from logic import BargeSimulator


def run_simulation_from_text(input_data_str):
    lines = [line.strip() for line in input_data_str.strip().split('\n') if line.strip()]
    if not lines:
        return "Error"

    meta_parts = lines[0].split()
    if len(meta_parts) != 3:
        return "Error"

    try:
        n_docks = int(meta_parts[0])
        k_holds = int(meta_parts[1])
        p_max_barrels = int(meta_parts[2])
    except ValueError:
        return "Error"

    if not (1 <= n_docks <= 100000 and 1 <= k_holds <= 100000 and 1 <= p_max_barrels <= 100000):
        return "Error"

    if len(lines) - 1 != n_docks:
        return "Error"

    simulator = BargeSimulator(n_docks, k_holds, p_max_barrels)

    for i in range(1, n_docks + 1):
        parts = lines[i].split()
        if len(parts) != 3:
            return "Error"

        op_type = parts[0]
        try:
            hold_index = int(parts[1])
            fuel_type = int(parts[2])
        except ValueError:
            return "Error"

        success = simulator.process_operation(op_type, hold_index, fuel_type)
        if not success:
            return "Error"

    if not simulator.check_final_state():
        return "Error"

    return simulator.get_max_barrels()


def show_menu():
    print("\n" + "=" * 50)
    print(" ГЛАВНОЕ МЕНЮ ПРОГРАММЫ \"БАРЖА\"")
    print("=" * 50)
    print("1. Запустить готовый тестовый пример из задания")
    print("2. Ввести данные вручную в консоль")
    print("3. Справка по работе программы и структурам данных")
    print("4. Выйти из программы")
    print("=" * 50)


def main():
    while True:
        show_menu()
        user_input = input("Выберите пункт меню (1-4): ").strip()

        if user_input == '1':
            sample_data = """6 1 2
+ 1 1
+ 1 2
- 1 2
- 1 1
+ 1 3
- 1 3"""
            print("\n--- Запуск тестового примера из условия ---")
            print("Входные данные:")
            print(sample_data)
            print("-" * 35)
            result = run_simulation_from_text(sample_data)
            print(f"Выходные данные симуляции: {result}")
            input("\nНажмите Enter...")

        elif user_input == '2':
            print("\n--- Ручной ввод данных ---")
            print("Введите первую строку: N K P")

            try:
                meta = input("Ввод (N K P): ").strip()
                if not meta:
                    print("Ошибка: пустой ввод.")
                    continue
                parts = meta.split()
                if len(parts) != 3:
                    print("Ошибка: нужно 3 параметра.")
                    continue

                n_docks = int(parts[0])
                lines_list = [meta]

                print(f"Введите {n_docks} строк:")
                for idx in range(n_docks):
                    op_line = input(f"Док {idx + 1}: ").strip()
                    lines_list.append(op_line)

                full_input = "\n".join(lines_list)
                result = run_simulation_from_text(full_input)
                print(f"\nРезультат: {result}")

            except ValueError:
                print("\nОшибка: неверный формат!")
            except Exception as e:
                print(f"\nОшибка: {e}")

            input("\nНажмите Enter...")

        elif user_input == '3':
            print("\n--- Информационная справка ---")
            print("Программа симулирует логистику баржи.")
            print("Реализован собственный класс Stack на базе динамических узлов Node.")
            input("\nНажмите Enter...")

        elif user_input == '4':
            print("\nЗавершение работы программы.")
            break
        else:
            print("\nОшибка!")
            input("Нажмите Enter...")


if __name__ == '__main__':
    main()