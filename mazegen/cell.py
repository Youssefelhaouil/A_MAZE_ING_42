import curses
from curses import window
from typing import Tuple, List, Optional


class Cell:
    """
    Represents a single cell in a maze grid.

    Each cell maintains information about its walls, display content,
    color, and visitation state, and provides rendering helpers.
    """

    def __init__(self, west: bool = True, north: bool = True,
                 east: bool = True, sud: bool = True,
                 content: str = '████', color: int = 1) -> None:
        """
        Initialize a maze cell.

        Args:
            west (bool): Whether the west wall exists.
            north (bool): Whether the north wall exists.
            east (bool): Whether the east wall exists.
            sud (bool): Whether the south wall exists.
            content (str): Cell display content.
            color (int): Color pair index for curses rendering.
        """

        self.west = west
        self.north = north
        self.east = east
        self.sud = sud
        self.content = content
        self.color = color
        self.visited = False

    def get_corner_for_ne(self, east_cell: Optional['Cell'],
                          north_cell: Optional['Cell']) -> str:
        """
        Determine the northeast corner character for the cell.

        Args:
            east_cell (Optional[Cell]): Adjacent east cell.
            north_cell (Optional[Cell]): Adjacent north cell.

        Returns:
            str: Unicode character representing the corner.
        """

        up = north_cell.east if north_cell else False
        down = self.east
        left = self.north
        right = east_cell.north if east_cell else False

        return self.get_corner(left, right, up, down)

    def get_corner_for_nw(self, west_cell: Optional['Cell'],
                          north_cell: Optional['Cell']) -> str:
        """
        Determine the northwest corner character for the cell.

        Args:
            west_cell (Optional[Cell]): Adjacent west cell.
            north_cell (Optional[Cell]): Adjacent north cell.

        Returns:
            str: Unicode character representing the corner.
        """
        up = north_cell.west if north_cell else False
        down = self.west
        left = west_cell.north if west_cell else False
        right = self.north

        return self.get_corner(left, right, up, down)

    def get_corner_for_sw(self, west_cell: Optional['Cell'],
                          south_cell: Optional['Cell']) -> str:
        """
        Determine the southwest corner character for the cell.

        Args:
            west_cell (Optional[Cell]): Adjacent west cell.
            south_cell (Optional[Cell]): Adjacent south cell.

        Returns:
            str: Unicode character representing the corner.
        """

        up = self.west
        down = south_cell.west if south_cell else False
        left = west_cell.sud if west_cell else False
        right = self.sud

        return self.get_corner(left, right, up, down)

    def get_corner_for_se(self, east_cell: Optional['Cell'],
                          south_cell: Optional['Cell']) -> str:
        """
        Determine the southeast corner character for the cell.

        Args:
            east_cell (Optional[Cell]): Adjacent east cell.
            south_cell (Optional[Cell]): Adjacent south cell.

        Returns:
            str: Unicode character representing the corner.
        """

        up = self.east
        down = south_cell.east if south_cell else False
        left = self.sud
        right = east_cell.sud if east_cell else False

        return self.get_corner(left, right, up, down)

    def print_north(self, stdscr: window, y: int, x: int) -> None:
        """
        Render the north wall of the cell.

        Args:
            stdscr (window): Curses window used for rendering.
            y (int): Y screen coordinate.
            x (int): X screen coordinate.
        """
        if self.north:
            stdscr.addstr(y, x, "━━━━", curses.color_pair(1))

    def print_sud(self, stdscr: window, y: int, x: int) -> None:
        """
        Render the south wall of the cell.

        Args:
            stdscr (window): Curses window used for rendering.
            y (int): Y screen coordinate.
            x (int): X screen coordinate.
        """
        if self.sud:
            stdscr.addstr(y, x, "━━━━", curses.color_pair(1))

    def print_west(self, stdscr: window, y: int, x: int) -> None:
        """
        Render the west wall of the cell.

        Args:
            stdscr (window): Curses window used for rendering.
            y (int): Y screen coordinate.
            x (int): X screen coordinate.
        """
        if self.west:
            stdscr.addstr(y, x, "┃", curses.color_pair(1))

    def print_east(self, stdscr: window, y: int, x: int) -> None:
        """
        Render the east wall of the cell.

        Args:
            stdscr (window): Curses window used for rendering.
            y (int): Y screen coordinate.
            x (int): X screen coordinate.
        """
        if self.east:
            stdscr.addstr(y, x, "┃", curses.color_pair(1))

    def print_content(self, stdscr: window, y: int, x: int) -> None:
        """
        Render the cell content.

        Args:
            stdscr (window): Curses window used for rendering.
            y (int): Y screen coordinate.
            x (int): X screen coordinate.
        """
        stdscr.addstr(y, x, self.content, curses.color_pair(self.color))

    def print_char(self, stdscr: window, y: int, x: int, content: str,
                   color: int) -> None:
        """
        Render a single character at a specific position.

        Args:
            stdscr (window): Curses window used for rendering.
            y (int): Y screen coordinate.
            x (int): X screen coordinate.
            content (str): Character to render.
            color (int): Color pair index.
        """
        stdscr.addstr(y, x, content, curses.color_pair(color))

    @staticmethod
    def check_if_42(y: int, x: int, height: int, width: int) -> bool:
        """
        Check if a coordinate belongs to the decorative '42' pattern.

        Args:
            y (int): Y coordinate.
            x (int): X coordinate.
            height (int): Grid height.
            width (int): Grid width.

        Returns:
            bool: True if the coordinate is part of the pattern.
        """
        mid_y = height // 2
        mid_x = width // 2

        coordinateof_4 = [
            (mid_y, mid_x - 1), (mid_y, mid_x - 2), (mid_y, mid_x - 3),
            (mid_y - 1, mid_x - 3), (mid_y - 2, mid_x - 3),
            (mid_y + 1, mid_x - 1), (mid_y + 2, mid_x - 1)
        ]
        coordinateof_2 = [
            (mid_y, mid_x + 1), (mid_y, mid_x + 2), (mid_y, mid_x + 3),
            (mid_y + 1, mid_x + 1), (mid_y + 2, mid_x + 1),
            (mid_y + 2, mid_x + 2), (mid_y + 2, mid_x + 3),
            (mid_y - 1, mid_x + 3), (mid_y - 2, mid_x + 3),
            (mid_y - 2, mid_x + 2), (mid_y - 2, mid_x + 1)
        ]

        if ((y, x) in coordinateof_4) or ((y, x) in coordinateof_2):
            return True
        return False

    def check_if_entry_exit(self, y: int, x: int, entry: Tuple[int, int],
                            e_xit: Tuple[int, int]) -> bool:
        """
        Check and mark the entry or exit cell.

        Args:
            y (int): Y coordinate.
            x (int): X coordinate.
            entry (Tuple[int, int]): Entry coordinate.
            e_xit (Tuple[int, int]): Exit coordinate.

        Returns:
            bool: True if the cell is entry or exit.
        """

        if y == entry[0] and x == entry[1]:
            self.content = "██"
            self.color = 2
            return True
        elif y == e_xit[0] and e_xit[1] == x:
            self.content = "██"
            self.color = 3
            return True
        return False

    def count_walls(self) -> int:
        """
        Count the number of walls surrounding the cell.

        Returns:
            int: Number of existing walls.
        """
        count = 0
        if self.north:
            count += 1
        if self.sud:
            count += 1
        if self.east:
            count += 1
        if self.west:
            count += 1
        return count

    def add_neighbor(self, maze: List[List['Cell']],
                     list: List[Tuple[int, int, str]], coordinate:
                     Tuple[int, int, str], height: int, width: int) -> None:
        """
        Add a valid neighbor cell to the neighbor list.

        Args:
            maze (List[List[Cell]]): Maze grid.
            list (List[Tuple[int, int, str]]): Neighbor list to append to.
            coordinate (Tuple[int, int, str]): Neighbor coordinate.
            height (int): Grid height.
            width (int): Grid width.
        """
        y, x, _ = coordinate
        if 0 <= y <= height - 1 and 0 <= x <= width - 1:
            if not maze[y][x].visited:
                if height >= 9 and width >= 9:
                    if Cell.check_if_42(y, x, height, width):
                        return
                list.append(coordinate)

    def get_neighbors(self, maze: List[List['Cell']], y: int, x: int,
                      height: int, width: int) -> List[Tuple[int, int, str]]:
        """
        Retrieve all valid neighboring cells.

        Args:
            maze (List[List[Cell]]): Maze grid.
            y (int): Current Y coordinate.
            x (int): Current X coordinate.
            height (int): Grid height.
            width (int): Grid width.

        Returns:
            List[Tuple[int, int, str]]: List of neighbor coordinates.
        """

        neighbors: List[Tuple[int, int, str]] = []
        self.add_neighbor(maze, neighbors, (y + 1, x, 'S'), height, width)
        self.add_neighbor(maze, neighbors, (y - 1, x, 'N'), height, width)
        self.add_neighbor(maze, neighbors, (y, x + 1, 'E'), height, width)
        self.add_neighbor(maze, neighbors, (y, x - 1, 'W'), height, width)
        return neighbors

    @staticmethod
    def get_corner(left: bool, right: bool, up: bool, down: bool) -> str:
        """
        Determine the appropriate corner character based on wall presence.

        Args:
            left (bool): Left wall exists.
            right (bool): Right wall exists.
            up (bool): Upper wall exists.
            down (bool): Lower wall exists.

        Returns:
            str: Unicode character representing the corner.
        """
        if up and down and left and right:
            return '╋'
        elif up and down and left and not right:
            return '┫'
        elif up and down and not left and right:
            return '┣'
        elif up and not down and left and right:
            return '┻'
        elif not up and down and left and right:
            return '┳'
        elif up and down and not left and not right:
            return '┃'
        elif not up and not down and left and right:
            return '━'
        elif up and not down and left and not right:
            return '┛'
        elif up and not down and not left and right:
            return '┗'
        elif not up and down and left and not right:
            return '┓'
        elif not up and down and not left and right:
            return '┏'
        elif up and not down and not left and not right:
            return '┃'
        elif not up and down and not left and not right:
            return '┃'
        elif not up and not down and left and not right:
            return '━'
        elif not up and not down and not left and right:
            return '━'
        return ' '
