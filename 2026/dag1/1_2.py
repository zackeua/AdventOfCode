import sys


def main():
    with open(sys.argv[1], "r") as f:
        data = f.readlines()
        data = [int(elem) for elem in data]
        counts = {}
        for elem in data:
            if elem not in counts:
                counts[elem] = 0
            counts[elem] += 1
        counts = [(value, count) for (value, count) in counts.items()]

        counts.sort(key=lambda e: e[1], reverse=False)

        total = counts[0][0] * counts[1][0] * counts[2][0]
        print(total)


if __name__ == "__main__":
    main()
