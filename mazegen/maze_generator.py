import random
from mazegen.grid import Grid
from mazegen.cell import Cell
from typing import List, Union, Iterator
from typing import Tuple

yield_type = Iterator[List[List[Cell]]]
coor_type = Tuple[int, int]


class MazeGenerator:
    """
    Generates mazes using different algorithms.

    Supports perfect maze generation using depth-first search and
    imperfect maze generation by removing additional walls.
    """

    def __init__(self, height: int, width: int) -> None:
        """
        Initialize the maze generator.

        Args:
            height (int): Height of the maze.
            width (int): Width of the maze.
        """
        self.grid: Grid = Grid(height, width)
        self.height = height
        self.width = width

    def destroy_walls(self, curr: coor_type,
                      neigh: coor_type, direction: str) -> None:
        """
        Remove walls between two adjacent cells.

        Args:
            curr (coor_type): Current cell coordinate.
            neigh (coor_type): Neighbor cell coordinate.
            direction (str): Direction from current to neighbor
                ('N', 'S', 'E', 'W').
        """
        height = self.height
        width = self.width

        if height >= 9 and width >= 9:
            check_curr = Cell.check_if_42(curr[0], curr[1], height, width)
            check_neigh = Cell.check_if_42(neigh[0], neigh[1], height, width)
            if check_curr or check_neigh:
                return

        if direction == 'N':
            self.grid.grid[curr[0]][curr[1]].north = False
            self.grid.grid[neigh[0]][neigh[1]].sud = False
        if direction == 'S':
            self.grid.grid[curr[0]][curr[1]].sud = False
            self.grid.grid[neigh[0]][neigh[1]].north = False
        if direction == 'W':
            self.grid.grid[curr[0]][curr[1]].west = False
            self.grid.grid[neigh[0]][neigh[1]].east = False
        if direction == 'E':
            self.grid.grid[curr[0]][curr[1]].east = False
            self.grid.grid[neigh[0]][neigh[1]].west = False

    def parent_coor(self, curr: coor_type, direc: str) -> Tuple[int, int, str]:
        """
        Get the parent cell coordinate based on direction.

        Args:
            curr (coor_type): Current cell coordinate.
            direc (str): Direction from parent to current cell.
        Returns:
            Tuple[int, int, str]: Parent cell coordinate and opposite direction
        """
        y, x = curr
        if direc == "N":
            return (y + 1, x, "S")
        elif direc == "S":
            return (y - 1, x, "N")
        elif direc == "W":
            return (y, x + 1, "E")
        else:
            return (y, x - 1, "W")

    def generate_maze_prim(self, seed: Union[int, None]) -> yield_type:
        """
        Generate a maze using Prim's algorithm.

        Expands the maze by randomly selecting frontier cells and
        connecting them to an already visited neighboring cell.

        Args:
            seed (Union[int, None]): Random seed for reproducibility.

        Yields:
            Iterator[List[List[Cell]]]: Intermediate states of the maze grid.
        """
        random.seed(seed)
        start = (0, random.randint(0, self.width - 1))
        y, x = start
        visisted = [start]
        neighbors = self.grid.grid[y][x].get_neighbors(self.grid.grid, y, x,
                                                       self.height, self.width)
        frontiers = neighbors
        while frontiers:
            self.grid.grid[y][x].content = "    "
            get_cell = random.choices(frontiers)
            cell_idx = frontiers.index(get_cell[0])
            y, x, direc = frontiers.pop(cell_idx)
            start = (y, x)
            parent = self.parent_coor(start, direc)
            self.destroy_walls(start, (parent[0], parent[1]), parent[2])
            yield self.grid.grid
            visisted.append(start)
            neighbors = self.grid.grid[y][x].get_neighbors(self.grid.grid, y,
                                                           x, self.height,
                                                           self.width)
            if neighbors:
                frontier_coor = [(f[0], f[1]) for f in frontiers]
                for neighbor in neighbors:
                    coor = (neighbor[0], neighbor[1])
                    if coor not in visisted and coor not in frontier_coor:
                        frontiers.append(neighbor)
        self.grid.grid[y][x].content = "    "

    def generate_perfect_maze(self, entry: coor_type, e_xit: coor_type,
                              seed: Union[int, None]) -> yield_type:
        """
        Generate a perfect maze using depth-first search.

        A perfect maze has exactly one path between any two cells.

        Args:
            entry (coor_type): Entry coordinate.
            e_xit (coor_type): Exit coordinate.
            seed (Union[int, None]): Random seed for reproducibility.

        Yields:
            Iterator[List[List[Cell]]]: Intermediate states of the maze grid.
        """
        height = self.height
        width = self.width
        random.seed(seed)
        stack: List[coor_type] = []
        x = 0
        y = 0
        while True:
            neighbors: List[Tuple[int, int, str]] = []
            cell = self.grid.grid[y][x]
            if not cell.visited:
                cell.visited = True
                if not cell.check_if_entry_exit(y, x, entry, e_xit):
                    if height >= 9 and width >= 9:
                        if not Cell.check_if_42(y, x, height, width):
                            cell.content = "   "
                    else:
                        cell.content = "    "
                stack.append((y, x))
            neighbors = cell.get_neighbors(self.grid.grid, y, x, height, width)
            if not neighbors:
                stack.pop(-1)
                if not stack:
                    break
                y, x = stack[-1]
            else:
                path = random.choice(neighbors)
                self.destroy_walls((y, x), (path[0], path[1]), path[2])
                yield self.grid.grid
                y, x, _ = path

    def generate_unperfect_maze(self,
                                seed: Union[int, None]) -> Iterator[Grid]:
        """
        Generate an imperfect maze by removing additional walls.

        This introduces loops and multiple paths in the maze.

        Args:
            seed (Union[int, None]): Random seed for reproducibility.

        Yields:
            Iterator[Grid]: Intermediate states of the maze grid.
        """
        height = self.height
        width = self.width

        random.seed(seed)
        removable_walls: List[Tuple[Tuple[int, int], str]] = []
        for y in range(height):
            for x in range(width):
                if self.grid.grid[y][x].count_walls() > 2:
                    if self.grid.grid[y][x].east:
                        if x < width - 1:
                            removable_walls.append(((y, x), 'E'))
                    if self.grid.grid[y][x].sud:
                        if y < height - 1:
                            removable_walls.append(((y, x), 'S'))
        for cell in removable_walls:
            current, direction = cell
            if direction == 'E':
                neighbor = (current[0], current[1] + 1)
            else:
                neighbor = (current[0] + 1, current[1])
            self.destroy_walls(current, neighbor, direction)
            yield self.grid
