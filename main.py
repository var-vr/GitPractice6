"""Приложение для работы с двумерным массивом (меню, NumPy)."""
import sys

import numpy as np


def stub_item(ctx):
    print("Этот пункт меню пока не реализован.")


def ask_int(question, lo=None, hi=None):
    """Запрашивает целое число, пока пользователь не введёт корректное."""
    while True:
        raw = input(question).strip()
        try:
            item = int(raw)
        except ValueError:
            print("Нужно ввести целое число.")
            continue
        if lo is not None and item < lo:
            print(f"Число должно быть не меньше {lo}.")
            continue
        if hi is not None and item > hi:
            print(f"Число должно быть не больше {hi}.")
            continue
        return item


def matrix_ready(ctx):
    """Проверяет, что массив уже создан."""
    if ctx["matrix"] is None:
        print("Сначала создайте массив (пункты 1 и 2 главного меню).")
        return False
    return True


#   пункт 1: ввод размера
def menu_set_dims(ctx):
    n_rows = ask_int("Количество строк (высота): ", lo=1)
    n_cols = ask_int("Количество столбцов (ширина): ", lo=1)
    ctx["dims"] = (n_rows, n_cols)
    ctx["matrix"] = None  # старый массив больше не подходит по размеру
    print(f"Размер установлен: {n_rows} x {n_cols}. Теперь создайте массив.")


#   пункт 2: создание массива
def fill_by_hand(n_rows, n_cols):
    matrix = np.zeros((n_rows, n_cols), dtype=int)
    for i in range(n_rows):
        for j in range(n_cols):
            matrix[i, j] = ask_int(f"Элемент (строка {i + 1}, столбец {j + 1}): ")
    return matrix


def fill_random(n_rows, n_cols):
    return np.random.randint(-100, 101, size=(n_rows, n_cols))  # -100..100 включительно


def menu_fill(ctx):
    if ctx["dims"] is None:
        print("Сначала введите размер массива (пункт 1).")
        return
    n_rows, n_cols = ctx["dims"]
    while True:
        print("\n1. Вручную")
        print("2. Автоматически (случайные числа -100..100)")
        print("3. Назад")
        pick = input("Выберите способ: ").strip()
        if pick == "1":
            ctx["matrix"] = fill_by_hand(n_rows, n_cols)
            print("Массив создан.")
            return
        if pick == "2":
            ctx["matrix"] = fill_random(n_rows, n_cols)
            print("Массив создан.")
            return
        if pick == "3":
            return
        print("Нет такого пункта, попробуйте ещё раз.")


#  пункт 3: просмотр массива
def menu_show(ctx):
    if not matrix_ready(ctx):
        return
    print("------ Ваш массив: ------")
    for line in ctx["matrix"]:
        print(" ".join(f"{item:4d}" for item in line))
    print("-------------------------")


# пункт 4: функции обработки массива
def negative_indexes(ctx):
    matrix = ctx["matrix"]
    found = []
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            if matrix[i, j] < 0:
                found.append((i, j))
    if found:
        print("Индексы отрицательных элементов (строка, столбец):")
        for i, j in found:
            print(f"  [{i}][{j}] = {int(matrix[i, j])}")
    else:
        print("Отрицательных элементов нет.")

def odd_cross_sum(ctx):
    matrix = ctx["matrix"]
    n_rows, n_cols = matrix.shape
    total = 0
    count = 0
    for i in range(1, n_rows, 2):
        for j in range(1, n_cols, 2):
            total += int(matrix[i, j])
            count += 1
    if count:
        print(f"Сумма элементов на пересечении нечётных строк и столбцов: {total}")
    else:
        print("В массиве нет строк и столбцов с нечётными индексами одновременно.")

def max_row_sum(ctx):
    matrix = ctx["matrix"]
    line_sums = matrix.sum(axis=1)
    best = int(line_sums.argmax())
    print(f"Наибольшая сумма элементов ({int(line_sums[best])}) в строке {best + 1}:")
    print(" ".join(map(str, matrix[best])))

def max_col_sum(ctx):
    matrix = ctx["matrix"]
    col_sums = matrix.sum(axis=0)
    best = int(col_sums.argmax())
    print(f"Наибольшая сумма элементов ({int(col_sums[best])}) в столбце {best + 1}:")
    print(" ".join(str(int(matrix[i, best])) for i in range(matrix.shape[0])))

def positive_in_no_zero_rows(ctx):
    matrix = ctx["matrix"]
    total = 0
    used_rows = []
    skipped_rows = []
    for i in range(matrix.shape[0]):
        row = matrix[i]
        if np.any(row == 0):
            skipped_rows.append(i + 1)
            continue
        used_rows.append(i + 1)
        total += int(row[row > 0].sum())
    if used_rows:
        print(f"Сумма положительных элементов в строках без нулей: {total}")
        print("Учтены строки:", ", ".join(map(str, used_rows)))
    else:
        print("Нет строк, не содержащих нулей.")
    if skipped_rows:
        print("Пропущены строки с нулями:", ", ".join(map(str, skipped_rows)))


TASKS = {
    "1": ("Вывод индексов отрицательных элементов массива", negative_indexes),
    "2": ("Сумма элементов на пересечении строк и столбцов с нечётными индексами", odd_cross_sum),
    "3": ("Строка с максимальной суммой элементов", max_row_sum),
    "4": ("Столбец с максимальной суммой элементов", max_col_sum),
    "5": ("Сумма положительных элементов в строках, не содержащих нулей", positive_in_no_zero_rows),
}


def menu_tasks(ctx):
    """Подменю выполнения функций."""
    if not matrix_ready(ctx):
        return
    while True:
        print("\n--------- ФУНКЦИИ ---------")
        for num, (caption, _) in TASKS.items():
            print(f"{num}. {caption}")
        print("0. Назад")
        pick = input("Выберите функцию: ").strip()
        if pick == "0":
            return
        if pick in TASKS:
            TASKS[pick][1](ctx)
        else:
            print("Нет такого пункта, попробуйте ещё раз.")


#   пункт 5: выход
def menu_quit(ctx):
    print("Работа программы завершена.")
    sys.exit(0)


# MENU_HANDLERS = {
#     "1": menu_set_dims,
#     "2": menu_fill,
#     "3": menu_show,
#     "4": menu_tasks,
#     "5": menu_quit,
# }

# MENU_HANDLERS = {
#     "1": menu_tasks,
#     "2": menu_fill,
#     "3": menu_show,
#     "4": menu_tasks,
#     "5": menu_quit,
# }

MENU_HANDLERS = {
    "1": menu_set_dims,
    "2": menu_tasks,     
    "3": menu_show,
    "4": menu_tasks,
    "5": menu_quit,
}

def main():
    ctx = {"dims": None, "matrix": None}
    while True:
        print("\n------------------ МЕНЮ ------------------")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")
        pick = input("Выберите пункт меню: ").strip()
        if pick in MENU_HANDLERS:
            MENU_HANDLERS[pick](ctx)
        else:
            print("Нет такого пункта, попробуйте ещё раз.")


if __name__ == "__main__":
    main()