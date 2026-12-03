import sys


def main():
    with open(sys.argv[1], "r") as f:
        data = f.readlines()
        data = [elem.strip() for elem in data]

        total = 0
        for i1, row1 in enumerate(data):
            for j1, c1 in enumerate(row1):
                if c1 == "#":
                    for i2, row2 in enumerate(data):
                        for j2, c2 in enumerate(row2):
                            if i1 == i2 and j1 == j2:
                                continue
                            if c2 == "#":
                                i_delta = i1 - i2
                                j_delta = j1 - j2
                                if (
                                    0 <= i2 - j_delta < len(data)
                                    and 0 <= j2 + i_delta < len(row2)
                                    and 0 <= i1 - j_delta < len(data)
                                    and 0 <= j1 + i_delta < len(row2)
                                ):
                                    corner0 = data[i1][j1] == "#"
                                    corner1 = data[i2][j2] == "#"
                                    corner2 = data[i2 - j_delta][j2 + i_delta] == "#"
                                    corner3 = data[i1 - j_delta][j1 + i_delta] == "#"
                                    if corner0 and corner1 and corner2 and corner3:
                                        total += 1
        print(total // 4)


if __name__ == "__main__":
    main()
