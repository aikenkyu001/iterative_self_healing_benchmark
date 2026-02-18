import collections

def labyrinth_pathfinder(labyrinth, start_coords, end_coords):
    max_rows = len(labyrinth) - 1
    max_cols = len(labyrinth[0]) - 1

    def search_path(current_coords, visited_set):
        if current_coords == end_coords:
            return True
        elif tuple(current_coords) in visited_set:
            return False
        elif not labyrinth[current_coords[0]][current_coords[1]]:
            return False

        new_visited_set = visited_set | {tuple(current_coords)}
        for neighbor in get_neighbors(current_coords, max_rows, max_cols):
            if search_path(neighbor, new_visited_set):
                return True
        return False

    def get_neighbors(coords, max_rows, max_cols):
        row, col = coords
        neighbors = [
            (row - 1, col), (row + 1, col),
            (row, col - 1), (row, col + 1)
        ]
        return [(r, c) for r, c in neighbors if 0 <= r <= max_rows and 0 <= c <= max_cols]

    return search_path(start_coords, set())