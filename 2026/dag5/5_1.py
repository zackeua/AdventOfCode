import sys


def to_octal(number):
    result = ""

    while number != 0:
        result += f"{number % 8}"
        number //= 8
    if result == "":
        result = "0"

    return int(result[::-1])


def apply_button(button, time):
    match button:
        case ["[", num, "]"]:
            return time * 10 + int(num)
        case ["[", "*", num, "]"]:
            return time * int(num)
        case ["[", "/", num, "]"]:
            return time // int(num)
        case ["[", a, "-", ">", b, "]"]:
            return int(str(time).replace(a, b))
        case ["[", "o", "c", "t", "]"]:
            return to_octal(time)
        case ["[", "b", "k", "s", "p", "]"]:
            return time // 10
        case _:
            assert False, f"should not happen: {button}"


def update_time(current_time, buttons):
    possible_times = []
    for button in buttons:
        new_time = apply_button(button, current_time)
        if new_time not in possible_times:
            possible_times.append(new_time)
    return possible_times


def main():
    with open(sys.argv[1], "r") as f:
        data = f.readlines()[0].strip().split(" ")
        data = [[c for c in elem] for elem in data]
        buttons = data

        time = 0
        first = update_time(time, buttons)
        second = []
        for time in first:
            tmp = update_time(time, buttons)
            for t in tmp:
                if t not in second:
                    second.append(t)
        third = []
        for time in second:
            tmp = update_time(time, buttons)
            for t in tmp:
                if t not in third:
                    third.append(t)

        print(sum(third))


if __name__ == "__main__":
    main()
