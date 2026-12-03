import sys


def main():
    with open(sys.argv[1], "r") as f:
        data = f.readlines()
        data = [elem.strip() for elem in data]

        total = 0
        for i, row in enumerate(data):
            for j, c in enumerate(row):
                if c == "#":
                    for k, cc in enumerate(row[j + 1 :]):
                        if cc == "#":
                            if i + k + 1 < len(data) and i + k + 1 < len(row):
                                corner0 = data[i][j] == "#"
                                corner1 = data[i][j + k + 1] == "#"
                                corner2 = data[i + k + 1][j] == "#"
                                corner3 = data[i + k + 1][j + k + 1] == "#"
                                if corner0 and corner1 and corner2 and corner3:
                                    total += 1
        print(total)


if __name__ == "__main__":
    main()
