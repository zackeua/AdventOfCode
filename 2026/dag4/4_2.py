import sys
import itertools


class Color:
    def __init__(self, c):
        self.possible_colors = ["r", "o", "y", "g", "b", "v"]
        if type(c) is list:
            self.possible_colors = [e for e in c]
        elif c != "?":
            self.possible_colors = [c]

    def is_possible(self):
        return len(self.possible_colors) > 0

    def overlap(self, other):
        shared = [c for c in self.possible_colors if c in other.possible_colors]
        c = Color(shared)
        return c

    def __repr__(self):
        return "(" + ", ".join(self.possible_colors) + ")"


def main():
    with open(sys.argv[1], "r") as f:
        data = f.readlines()
        data = [elem.strip() for elem in data]
        data = ["".join(data)]
        total = 0
        for elem in data:
            for instruction_length, _ in enumerate(elem, 1):
                barcode = [Color("?") for _ in range(instruction_length)]

                valid_config = True
                for colors in itertools.batched(elem, instruction_length):
                    if not valid_config:
                        continue
                    colors = [Color(c) for c in colors]
                    for i, (b, c) in enumerate(zip(barcode, colors)):
                        barcode[i] = b.overlap(c)
                    if any(not b.is_possible() for b in barcode):
                        valid_config = False
                if all(b.is_possible() for b in barcode):
                    total += instruction_length
                    break

        print(total)


if __name__ == "__main__":
    main()
