import sys


def main():
    with open(sys.argv[1], "r") as f:
        data = f.readlines()
        data = [elem for elem in data[0] if elem != "\n"]

        # roygbvroygbvroygbv
        waypoints = "roygbvroygbv"
        steps = 0
        current_waypoint = "r"

        r_count = data.count("r")
        v_count = data.count("v")
        b_count = data.count("b")
        g_count = data.count("g")
        y_count = data.count("y")
        o_count = data.count("o")
        data = (
            "r" * r_count
            + "v" * v_count
            + "b" * b_count
            + "g" * g_count
            + "y" * y_count
            + "o" * o_count
        )
        for waypoint in data:
            c = waypoints.find(current_waypoint)
            s = waypoints[c + 1 :].find(waypoint) + 1
            steps += s
            current_waypoint = waypoint

        print(steps)


if __name__ == "__main__":
    main()
