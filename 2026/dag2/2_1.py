import sys


def main():
    with open(sys.argv[1], "r") as f:
        data = f.readlines()
        data = [elem for elem in data[0] if elem != "\n"]

        # roygbvroygbvroygbv
        waypoints = "roygbvroygbv"
        steps = 0
        current_waypoint = "r"
        for waypoint in data:
            c = waypoints.find(current_waypoint)
            s = waypoints[c + 1 :].find(waypoint) + 1
            steps += s
            current_waypoint = waypoint

        print(steps)


if __name__ == "__main__":
    main()
