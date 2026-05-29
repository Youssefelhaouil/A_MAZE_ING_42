from typing import Tuple, List, Dict, Optional, Any
from mazegen.cell import Cell
from mazegen.grid import Grid
import time
from curses import window

coor_type = Tuple[int, int]


class PathFinder:
    """Utility class that provides pathfinding for a maze grid.

    This class implements a Breadth-First Search (BFS) algorithm to find the
    shortest path between two coordinates in a maze. It also provides
    visualization utilities using curses.
    """

    @staticmethod
    def bfs_algo(entry: coor_type, exit_: coor_type,
                 cells: List[List[Cell]]) -> Optional[Dict[str, Any]]:
        """Perform Breadth-First Search (BFS) to find a path in the maze.

        Args:
            entry (coor_type): Starting coordinate (row, column).
            exit_ (coor_type): Target coordinate (row, column).
            cells (List[List[Cell]]): 2D grid of Cell representing the maze.

        Returns:
            Optional[Dict[str, Any]]: A dictionary containing:
                - "path": List of coordinates representing the shortest path.
                - "visited": List of visited coordinates in traversal order.
                - "solution": String representation of the path directions.
            Returns None if no path is found.

        Raises:
            ValueError: If no path can be found from entry to exit_.
        """

        frontier: List[coor_type] = [entry]
        visited: List[coor_type] = [entry]
        parent: Dict[coor_type, Optional[coor_type]] = {entry: None}

        while len(frontier):
            curr_cell: Optional[coor_type] = frontier.pop(0)

            if curr_cell == exit_:
                path: List[coor_type] = []
                while curr_cell is not None:
                    path.insert(0, curr_cell)
                    curr_cell = parent[curr_cell]

                solution = PathFinder.get_path_string(path)
                return {
                    "path": path,
                    "visited": visited,
                    "solution": solution
                }
            if curr_cell:
                y, x = curr_cell
            directions = ["north", "sud", "west", "east"]
            cell = cells[y][x]
            walls = [cell.north, cell.sud, cell.west, cell.east]
            for direction, isopen in zip(directions, walls):
                if isopen:
                    continue
                if direction == "north":
                    neighbor_coor = (y - 1, x)
                elif direction == "sud":
                    neighbor_coor = (y + 1, x)
                elif direction == "east":
                    neighbor_coor = (y, x + 1)
                elif direction == "west":
                    neighbor_coor = (y, x - 1)
                nei_y, nei_x = neighbor_coor
                if 0 <= nei_y < len(cells) and 0 <= nei_x <= len(cells[0]):
                    if neighbor_coor not in visited:
                        frontier.append(neighbor_coor)
                        visited.append(neighbor_coor)
                        parent[neighbor_coor] = curr_cell

        raise ValueError("PathFinder: cannot find a path")

    @staticmethod
    def get_path_string(path_coordinates: List[coor_type]) -> str:
        """Convert a list of path coordinates into a direction string.

        Args:
            path_coordinates (List[coor_type]): Ordered list of coordinates
                representing the path.
            entry (coor_type): Starting coordinate.
            exit_ (coor_type): Target coordinate.

        Returns:
            str: A string of directions using:
                - "N" for north
                - "S" for south
                - "E" for east
                - "W" for west
        """
        result = []

        for i in range(len(path_coordinates) - 1):
            y1, x1 = path_coordinates[i]
            y2, x2 = path_coordinates[i + 1]

            if y2 == y1 - 1:
                result.append("N")
            elif y2 == y1 + 1:
                result.append("S")
            elif x2 == x1 + 1:
                result.append("E")
            elif x2 == x1 - 1:
                result.append("W")

        return "".join(result)

    @staticmethod
    def animate_path(stdscr: window, ent: coor_type, ex: coor_type,
                     grid: Grid, is_animate: bool) -> str:
        """Animate the BFS path traversal in the terminal using curses.

        Args:
            stdscr (window): Curses window object used for rendering.
            ent (coor_type): Entry coordinate (row, column).
            ex (coor_type): Exit coordinate (row, column).
            grid (Grid): Grid object containing the maze cells.
            is_animate (bool): Whether to animate non-path visited cells.

        Returns:
            str: Direction string representing the shortest path.
        """

        cells = grid.grid
        result = PathFinder.bfs_algo(ent, ex, cells)

        if result:
            path = result["path"]
            visited = result["visited"]

        for coor in visited:
            if coor in path:
                cells[coor[0]][coor[1]].content = " ● "
                cells[coor[0]][coor[1]].color = 3
            elif coor not in path and is_animate:
                cells[coor[0]][coor[1]].content = " ● "
                cells[coor[0]][coor[1]].color = 2

            stdscr.erase()
            grid.display_grid(stdscr, ent, ex)
            stdscr.refresh()
            if not is_animate:
                time.sleep(0.009)

        for coor in visited[::-1]:
            if coor not in path:
                cells[coor[0]][coor[1]].content = "   "
                cells[coor[0]][coor[1]].color = 0
            stdscr.erase()
            grid.display_grid(stdscr, ent, ex)
            stdscr.refresh()
            time.sleep(0.001)
        return PathFinder.get_path_string(path)

    @staticmethod
    def add_pacman_effect(stdscr: window, ent: coor_type,
                          ex: coor_type, grid: Grid) -> None:
        """Animate the shortest path using a Pac-Man styled character.

        Args:
            stdscr (window): Curses window object used for rendering.
            ent (coor_type): Entry coordinate (row, column).
            ex (coor_type): Exit coordinate (row, column).
            grid (Grid): Grid object containing the maze cells.

        Returns:
            None
        """
        character = {
            "E": " ᗧ ",
            "W": " ᗤ ",
            "N": " ᗢ ",
            "S": " ᗣ "
        }
        prev = None
        cells = grid.grid
        result = PathFinder.bfs_algo(ent, ex, cells)
        if result:
            path, _, solution = result.values()

        for i in range(len(solution)):
            y, x = path[i]
            direction = solution[i]

            if prev:
                py, px = prev
                cells[py][px].content = "   "
                cells[py][px].color = 0

            cells[y][x].content = character[direction]
            cells[y][x].color = 4

            stdscr.erase()
            grid.display_grid(stdscr, ent, ex)
            stdscr.refresh()
            time.sleep(0.1)

            prev = (y, x)

        if prev:
            py, px = prev
            cells[py][px].content = "    "

        stdscr.erase()
        grid.display_grid(stdscr, ent, ex)
        stdscr.refresh()
