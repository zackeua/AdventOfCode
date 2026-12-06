import sys


def dijkstra(start, grid):
    # nodes = queue.Queue()
    # nodes.put(start)
    if type(start) is list:
        nodes = [n for n in start]
    else:
        nodes = [start]
    visited = []
    distance = {}
    for elem in nodes:
        distance[elem] = 0
    while len(nodes) > 0:
        current = nodes.pop(0)
        visited.append(current)
        d = distance[current]
        neighbors = grid[current]
        for n in neighbors:
            if n not in visited and n not in nodes:
                # nodes.put(n)
                nodes.append(n)
                distance[n] = d + 1
    return distance


def create_base_coordinates(grid):
    corners = [key for key in grid.keys() if len(grid[key]) == 2]
    edges = [key for key in grid.keys() if len(grid[key]) == 3]
    internal = [key for key in grid.keys() if len(grid[key]) == 4]

    distance_corner_1 = dijkstra(corners[0], grid)
    max_corner_value = max(distance_corner_1[key] for key in corners)
    real_corner = [
        key for key in corners[1:] if distance_corner_1[key] != max_corner_value
    ][0]
    imag_corner = [
        key for key in corners[1:] if distance_corner_1[key] != max_corner_value
    ][1]
    max_corner = [
        key for key in corners[1:] if distance_corner_1[key] == max_corner_value
    ][0]

    real_distance = distance_corner_1[real_corner]
    imag_distance = distance_corner_1[imag_corner]
    distances_from_real_corner = dijkstra(real_corner, grid)
    distances_from_imag_corner = dijkstra(real_corner, grid)

    coordinate_base = {}
    coordinate_base[corners[0]] = 0 + 0j
    # coordinate_base[real_corner] = real_distance + 0j
    # coordinate_base[imag_corner] = 0 + imag_distance * 1j
    # coordinate_base[max_corner] = real_distance + imag_distance * 1j

    directions = [1 + 0j, 0 + 1j]
    next = corners[0]
    for imag in range(imag_distance):
        current_edge = next
        neigh1, neigh2 = [
            key for key in grid[current_edge] if key not in coordinate_base
        ]
        coordinate_base[current_edge] = 0 + imag * 1j

        # 0 -- c -- R
        # |    |    |  c will be closer to R than a
        # |    |    |  d is closer to R than b etc.
        # a -- d -- f
        # |    |    |
        # |    |    |
        # b -- d -- g
        if distances_from_real_corner[neigh1] < distances_from_real_corner[neigh2]:
            # neigh2 is for 0 + 1j direction
            current = neigh1
            next_imag = neigh2
        else:
            # neigh1 is for 0 + 1j direction
            current = neigh2
            next_imag = neigh1

        for real in range(1, real_distance):
            # build row based on real_direction (1 + 0j)
            coordinate_base[current] = real + imag * 1j
            
            neigh1, neigh2 = [key for fey in grid[current]
            pass

        next = next_imag
    #     current_key, coordinate = to_add.pop()
    #     coordinate_base[current_key] = coordinate
    #     neighbours = [key for key in grid[current_key]]
    #     frontier = [n for n in neighbours if n not in coordinate_base]
    #     frontier.sort(lambda key: len(grid[key]))
    #     if len(frontier) == 1:
    #         if frontier[0] in coordinate_base.items():
    #         to_add.append((frontier[0], coordinate_base[current_key] + 1))
    #     if len(frontier) == 2:
    #         if
    #         n in frontier:
    #         if
    #         to_add.append((n, coordinate_base[current_key] + 1))
    #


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

        coordinates = {}
        coordinates[1] = 11 + 20j
        coordinates[2] = 10 + 22j
        coordinates[3] = 12 + 20j
        # input
        # coordinates[1] = 47 + 30j
        # coordinates[2] = 29 + 59j
        # coordinates[3] = 56 + 35j

        corner_keys = [key for key in grid.keys() if len(grid[key]) == 2]
        edge_keys = [key for key in grid.keys() if len(grid[key]) in [2, 3]]
        distances1 = dijkstra(1, grid)
        # distances2 = dijkstra(2, grid)
        # distances3 = dijkstra(3, grid)
        min_distance_key = corner_keys[0]
        for key in edge_keys:
            if distances1[key] < distances1[min_distance_key]:
                min_distance_key = key
        print(coordinates[1])
        print(min_distance_key, distances1[min_distance_key])

        min_distance_key = corner_keys[0]
        for key in corner_keys:
            if distances1[key] < distances1[min_distance_key]:
                min_distance_key = key
        print(min_distance_key, distances1[min_distance_key])
        print()

        create_base_coordinates(grid)


if __name__ == "__main__":
    main()
