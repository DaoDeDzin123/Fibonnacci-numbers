def get_range(start: int, end: int) -> list:

    first = 0
    second = 1
    third = 1
    sequence = [0, 1, 1]
    result = []

    while(third < end):
        first = second
        second = third
        thirty = first + second
        sequence.append(third)

    for i in range(start, end + 1):
        if i in sequence:
            result.append(i)
        if i == 1:
            result.append(i)

    return result

if __name__ == "__main__":
    try:
        input_start = int(input("Введите начало диапазона: "))
        input_end = int(input("Введите конец диапазона: "))
        answer = get_range(input_start, input_end)

        if not answer:
            print("В заданном диапазоне нет чисел Фибоначчи")
        else:
            print("Ответ: ", answer)

    except TypeError:
        print("Введите число")

    except KeyboardInterrupt:
        pass

    except Exception as e:
        print("Что вы делаете? ", e)