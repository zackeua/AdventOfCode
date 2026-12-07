import sys


def parse_input(data):
    location_instructions = {}
    for instruction in data:
        i = instruction.split(" ")
        match i:
            case key, "is", "at", coordinate:
                x, y = coordinate.split(",")
                x, y = int(x), int(y)
                location_instructions[key] = x + y * 1j
            case key, "is", offset, "from", key2:
                x, y = offset.split(",")
                x, y = int(x), int(y)
                location_instructions[key] = ["is", x + y * 1j, "from", key2]
            case key, "is", "between", key2, "and", key3:
                location_instructions[key] = ["is", "between", key2, "and", key3]

    return location_instructions


def search(key, instructions):
    # print(f"calling serach with key: {key}")
    match instructions[key]:
        case "is", offset, "from", key2:
            key2_result = search(key2, instructions)
            instructions[key] = key2_result + offset
            return instructions[key]
        case "is", "between", key2, "and", key3:
            key2_result = search(key2, instructions)
            key3_result = search(key3, instructions)
            real = (int(key2_result.real) + int(key3_result.real)) // 2
            imag = (int(key2_result.imag) + int(key3_result.imag)) // 2
            instructions[key] = real + imag * 1j
            return instructions[key]
        case number:
            return number
    print(instructions)


def main():
    with open(sys.argv[1], "r") as f:
        data = f.readlines()
        data = [elem.strip() for elem in data]

        instructions = parse_input(data)

        location = search("SHOVEL", instructions)

        result = f"{int(location.real)},{int(location.imag)}"
        print(result)


if __name__ == "__main__":
    main()
