"""Лабораторная работа № 12 — исключения, файлы и сериализация объектов."""

from pathlib import Path

DATA_FILE = Path("data.txt")
HELLO_FILE = Path("hello.txt")


def demonstrate_division():
    """Задания 1–2: ловим неверный ввод и деление на ноль."""
    print("Задание 1–2. Обработка исключений")
    try:
        # Детерминированные тестовые значения, чтобы программа не зависала в CI.
        first = int("10")
        second = int("2")
        print("Результат деления:", first / second)
    except ValueError:
        print("Введено не число!")
    except ZeroDivisionError:
        print("На ноль делить нельзя!")
    finally:
        print("Программа завершена.")

    # Отдельно проверяем обе ошибочные ситуации.
    for raw_value in ("не число", "0"):
        try:
            divisor = int(raw_value)
            print(10 / divisor)
        except ValueError:
            print("Введено не число!")
        except ZeroDivisionError:
            print("На ноль делить нельзя!")


def demonstrate_text_files():
    """Задания 3–4: запись, чтение, подсчёт строк и дозапись."""
    print("\nЗадания 3–4. Работа с файлами")
    with HELLO_FILE.open("w", encoding="utf-8") as file:
        file.write("Привет\n")
        file.write("Как дела?\n")
        file.write("Пока\n")

    with HELLO_FILE.open("r", encoding="utf-8") as file:
        lines = file.read().splitlines()
    print("Содержимое:", lines)
    print("Строк в файле:", len(lines))

    with HELLO_FILE.open("a", encoding="utf-8") as file:
        file.write("Ещё одна строка\n")

    with HELLO_FILE.open("r", encoding="utf-8") as file:
        print("После дозаписи:")
        print(file.read(), end="")


class Streamer:
    """Объект стримера, сохраняемый в текстовую строку."""

    def __init__(self, nickname, subscribers, donates):
        self.nickname = nickname
        self.subscribers = subscribers
        self.donates = donates

    def to_line(self):
        # Донаты — одно поле, числа внутри него разделены запятыми.
        donates_text = ",".join(str(value) for value in self.donates)
        return f"{self.nickname};{self.subscribers};{donates_text}"


def streamer_from_line(line):
    """Создаёт Streamer из строки формата nickname;subscribers;donates."""
    nickname, subscribers_text, donates_text = line.strip().split(";")
    if donates_text == "":
        donates = []
    else:
        donates = [int(value) for value in donates_text.split(",")]
    return Streamer(nickname, int(subscribers_text), donates)


def save_to_file(objects, filename):
    """Задание 6: сохраняет каждый объект отдельной строкой."""
    with open(filename, "w", encoding="utf-8") as file:
        for obj in objects:
            file.write(obj.to_line() + "\n")


def load_from_file(filename):
    """Задание 6: загружает список, безопасно обрабатывая ошибки."""
    objects = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    objects.append(streamer_from_line(line))
    except FileNotFoundError:
        print("Файл не найден, начинаем с пустого списка.")
    except ValueError:
        print("Ошибка в формате данных.")
    return objects


def print_streamer(streamer):
    print(f"Стример: {streamer.nickname}")
    print(f"Подписчики: {streamer.subscribers}")
    total = sum(streamer.donates)
    average = total / len(streamer.donates) if streamer.donates else 0
    print(f"Всего донатов: {total}")
    print(f"Средний донат: {average:.1f}")


def main():
    demonstrate_division()
    demonstrate_text_files()

    print("\nЗадания 5–7. Сохранение и загрузка объектов")
    streamers = [
        Streamer("GolubKin", 1200, [100, 250, 300]),
        Streamer("FrostMiron", 850, [50, 150]),
        Streamer("ShadowStorm", 1500, [500, 200, 100]),
    ]
    # Круговой тест: объект -> строка -> новый объект.
    restored = streamer_from_line(streamers[0].to_line())
    assert restored.nickname == streamers[0].nickname
    assert restored.donates == streamers[0].donates

    save_to_file(streamers, DATA_FILE)
    streamers = []
    streamers = load_from_file(DATA_FILE)
    for streamer in streamers:
        print_streamer(streamer)

    # Дополнительная проверка обработки отсутствующего файла.
    missing = load_from_file("file_that_does_not_exist.txt")
    assert missing == []


if __name__ == "__main__":
    main()
