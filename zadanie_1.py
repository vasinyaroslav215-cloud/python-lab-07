import html
ALLOWED_TAGS = {"p", "h1", "div"}

def make_tag(tag):
    """Создаёт функцию-обёртку для указанного HTML-тега.

    Параметры:
        tag (str): имя тега, одно из "p", "h1", "div".

    Возвращает:
        function | None: функцию wrapper(text), либо None, если tag
        не является строкой или не входит в список допустимых.
    """
    # Проверка типа: tag должен быть строкой (bool не является допустимым)
    if not isinstance(tag, str) or tag not in ALLOWED_TAGS:
        return None

    def wrapper(text):
        """Оборачивает текст в парный тег с экранированием.

        Параметры:
            text (str): произвольный текст.

        Возвращает:
            str | None: строка с тегом или None, если text не строка.
        """
        if not isinstance(text, str):
            return None
        escaped = html.escape(text, quote=True)
        return f"<{tag}>{escaped}</{tag}>"

    return wrapper

def main() -> None:
    """Демонстрация работы фабрики make_tag и обработка ошибок."""
    print("=== Тест 1: Допустимые теги (обычный случай) ===")
    for tag_name in ("p", "h1", "div"):
        fn = make_tag(tag_name)
        print(f"make_tag({tag_name!r}) -> {fn('Привет, мир!')}")

    print("\n=== Тест 2: Экранирование спецсимволов ===")
    fn_p = make_tag("p")
    raw = '5 < 10 & "кавычки" > \'апостроф\''
    print("Исходный текст:", raw)
    print("Результат:", fn_p(raw))

    print("\n=== Тест 3: Пустой текст ===")
    print(fn_p(""))

    print("\n=== Тест 4: Неизвестный тег (возврат None) ===")
    for bad_tag in ("span", "P", "", None, 123):
        res = make_tag(bad_tag)
        print(f"make_tag({bad_tag!r}) -> {res}")

    print("\n=== Тест 5: Некорректный аргумент возвращаемой функции ===")
    print(fn_p(None))
    print(fn_p(123))
    print(fn_p(["текст"]))

    print("\n=== Тест 6: Независимость экземпляров замыканий ===")
    fn_h1 = make_tag("h1")
    fn_div = make_tag("div")
    print("p  ->", fn_p("один"))
    print("h1 ->", fn_h1("два"))
    print("div->", fn_div("три"))
    print("p  ->", fn_p("четыре"))

if __name__ == "__main__":
    main()