import sys
# import queue


def dijkstra(start, grid):
    # nodes = queue.Queue()
    # nodes.put(start)
    if type(start) is not list:
        nodes = [start]
    else:
        nodes = [elem for elem in start]
    visited = []
    distance = {}
    for elem in nodes:
        distance[elem] = 0
    max_distance = 0
    # while not nodes.empty():
    while len(nodes) > 0:
        # current = nodes.get()
        current = nodes.pop(0)
        visited.append(current)
        d = distance[current]
        if d > max_distance:
            max_distance = d
        # print(max_distance)
        neighbors = grid[current]
        for n in neighbors:
            if n not in visited and n not in nodes:
                # nodes.put(n)
                nodes.append(n)
                distance[n] = d + 1
    return distance


def main():
    with open(sys.argv[1], "r") as f:
        data = f.readlines()
        data = [elem.strip().split("-") for elem in data]
        data = [(int(a), tuple(int(c) for c in b.split(","))) for (a, b) in data]
        grid = {}
        for key, elems in data:
            if key not in grid:
                grid[key] = []
            for elem in elems:
                if elem not in grid:
                    grid[elem] = []
                grid[key].append(elem)
                grid[elem].append(key)

        corner_keys = [key for key in grid.keys() if len(grid[key]) == 2]
        print(len(grid.keys()))

        distances = dijkstra(corner_keys, grid)
        # min_key = corner_keys[0]
        max_key = corner_keys[0]
        for key in grid.keys():
            if distances[key] > distances[max_key]:
                max_key = key
            # print(key, distances1[key])
        print(max_key)


if __name__ == "__main__":
    main()
