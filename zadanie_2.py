import functools
MAX_ABS_VALUE = 10 ** 6

def sort_list(func):
    """Декоратор, сортирующий список-результат функции по возрастанию.

    Вызывает исходную функцию ровно один раз с переданными *args и **kwargs.
    Если результат равен None, возвращает None без обработки.
    Сохраняет __name__ и __doc__ исходной функции.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if result is None:
            return None
        if not isinstance(result, list):
            return None

        for item in result:
            if isinstance(item, bool) or not isinstance(item, int):
                return None
            if abs(item) > MAX_ABS_VALUE:
                return None

        return sorted(result)

    return wrapper


@sort_list
def get_list(text):
    """Разбирает строку целых чисел через split() и возвращает список.

    Пустая строка -> [].
    Неверный тип аргумента, нецелое число или выход за |value| > 10**6 -> None.
    """
    if not isinstance(text, str):
        return None

    tokens = text.split()
    if not tokens:
        return []

    numbers = []
    for token in tokens:
        try:
            value = int(token)
        except ValueError:
            return None

        if abs(value) > MAX_ABS_VALUE:
            return None

        numbers.append(value)

    return numbers

def main() -> None:
    """Демонстрация работы get_list и декоратора sort_list."""
    print("=== Тест 1: Обычный случай и порядок элементов ===")
    res1 = get_list("5 1 4 2 3")
    print('get_list("5 1 4 2 3") ->', res1)

    print("\n=== Тест 2: Повторения и отрицательные числа ===")
    res2 = get_list("3 -5 3 0 -5 12")
    print('get_list("3 -5 3 0 -5 12") ->', res2)

    print("\n=== Тест 3: Пустая строка и строка из пробелов ===")
    print('get_list("") ->', get_list(""))
    print('get_list("   ") ->', get_list("   "))

    print("\n=== Тест 4: Ошибочные данные (возврат None) ===")
    for bad in ("10 abc 20", "1.5 2 3", "1000001 2", "9999999999", None, 123):
        print(f"get_list({bad!r}) -> {get_list(bad)}")

    print("\n=== Тест 5: Граничные значения ±10**6 ===")
    print('get_list("-1000000 1000000 0") ->', get_list("-1000000 1000000 0"))

    print("\n=== Тест 6: Позиционные и именованные аргументы ===")
    print("Позиционный вызов:", get_list("9 2 7"))
    print("Именованный вызов:", get_list(text="9 2 7"))

    print("\n=== Тест 7: Сохранение __name__ и __doc__ ===")
    print("__name__:", get_list.__name__)
    print("__doc__ :", get_list.__doc__.strip().splitlines()[0])

    print("\n=== Тест 8: Проверка ровно одного вызова исходной функции ===")
    calls = []

    def counted_get_list(t):
        calls.append(t)
        return get_list.__wrapped__(t)  
    decorated_counted = sort_list(counted_get_list)
    result8 = decorated_counted("4 1 3")
    print("Результат:", result8)
    print("Количество вызовов исходной функции:", len(calls), "(ожидается 1)")

    print("\n=== Тест 9: Неизменность исходного списка ===")
    original = [5, 2, 8]
    snapshot = original.copy()
    sorted_copy = sort_list(lambda: original)()
    print("Исходный список:", original, "| не изменился:", original == snapshot)
    print("Новый отсортированный список:", sorted_copy)

if __name__ == "__main__":
    main()