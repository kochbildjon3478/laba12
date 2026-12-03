"""Лабораторная работа № 12. Исключения, файлы и сериализация."""

def task_1():
    print("Задание 1. Деление двух чисел")
    try:
        a = int(input("Введи первое число: "))
        b = int(input("Введи второе число: "))
        print("Результат:", a / b)
    except ValueError:
        print("Введено не число!")
    except ZeroDivisionError:
        print("На ноль делить нельзя!")


def task_2():
    print("\nЗадание 2. Деление 10 на число")
    try:
        x = int(input("Введи число: "))
        print("Результат:", 10 / x)
    except ValueError:
        print("Введено не число!")
    except ZeroDivisionError:
        print("На ноль делить нельзя!")
    finally:
        print("Программа завершена")


def task_3_and_4():
    print("\nЗадания 3 и 4. Работа с hello.txt")
    with open("hello.txt", "w", encoding="utf-8") as file:
        file.write("Привет\n")
        file.write("Как дела?\n")
        file.write("Пока\n")

    with open("hello.txt", "r", encoding="utf-8") as file:
        lines = file.read().split("\n")
    print(lines)
    real_lines = [line for line in lines if line != ""]
    print("Строк в файле:", len(real_lines))

    with open("hello.txt", "a", encoding="utf-8") as file:
        file.write("Ещё одна строка\n")

    with open("hello.txt", "r", encoding="utf-8") as file:
        print(file.read(), end="")


class Streamer:
    def __init__(self, nickname, subscribers, donates):
        self.nickname = nickname
        self.subscribers = subscribers
        self.donates = donates

    def to_line(self):
        donates_str = ",".join(str(donate) for donate in self.donates)
        return f"{self.nickname};{self.subscribers};{donates_str}"


def streamer_from_line(line):
    nickname, subscribers, donates_str = line.strip().split(";")
    if donates_str == "":
        donates = []
    else:
        donates = [int(donate) for donate in donates_str.split(",")]
    return Streamer(nickname, int(subscribers), donates)


def save_to_file(objects, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for obj in objects:
            file.write(obj.to_line() + "\n")


def load_from_file(filename):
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
    print("Стример:", streamer.nickname)
    print("Подписчики:", streamer.subscribers)
    total = sum(streamer.donates)
    average = total / len(streamer.donates) if streamer.donates else 0
    print("Всего донатов:", total)
    print("Средний донат:", average)


def main():
    task_1()
    task_2()
    task_3_and_4()

    print("\nЗадания 5–7. Сохранение и загрузка объектов")
    streamers = [
        Streamer("GolubKin", 1200, [500, 150]),
        Streamer("FrostMiron", 850, [50, 150]),
        Streamer("ShadowStorm", 1500, [500, 200, 100]),
    ]

    line = streamers[0].to_line()
    restored = streamer_from_line(line)
    print("Круговой тест:", restored.to_line() == line)

    save_to_file(streamers, "data.txt")
    streamers = []
    streamers = load_from_file("data.txt")

    for streamer in streamers:
        print_streamer(streamer)

    missing = load_from_file("file_that_does_not_exist.txt")
    print("Список при отсутствии файла:", missing)


if __name__ == "__main__":
    main()
