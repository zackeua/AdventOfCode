import sys


def generate_password(seed, password_start, password_length):
    password = [c for c in seed]

    n = 0
    while len(password) < password_start + password_length:
        extension = password[n : 2 * n + 1][::-1]
        # print(extension)
        password.extend(extension)
        n += 1

    return "".join(password[password_start - 1 : password_start - 1 + password_length])


def main():
    with open(sys.argv[1], "r") as f:
        data = f.readlines()
        data = [elem.strip().split(": ") for elem in data]
        seed = data[0][1]
        password_start = int(data[1][1])
        password_length = int(data[2][1])

    result = generate_password(seed, password_start, password_length)
    print(result)


if __name__ == "__main__":
    main()
