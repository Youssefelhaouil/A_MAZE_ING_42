from mazegen.cell import Cell
from typing import List, Tuple, Optional
from curses import window
import curses


class Grid:
    """
    Represents a 2D grid of maze cells and handles display logic.
    """

    def __init__(self, height: int, width: int) -> None:
        """
        Initialize the grid with the given dimensions.

        Args:
            height (int): Height of the grid.
            width (int): Width of the grid.
        """
        self.width = width
        self.height = height
        self.grid: List[List[Cell]] = [[Cell() for _ in range(width)]
                                       for _ in range(height)]

    def display_row(self, stdscr: window, y: int, index_y: int,
                    entry: Tuple[int, int], e_xit: Tuple[int, int]) -> None:
        """
        Render a single row of the maze to the terminal.

        This method draws cell corners, walls, and content for one row
        of the grid, properly aligned and centered on the screen.

        Args:
            stdscr (window): Curses window used for rendering.
            y (int): Row index in the grid.
            index_y (int): Vertical screen position to start drawing.
            entry (Tuple[int, int]): Entry coordinate.
            e_xit (Tuple[int, int]): Exit coordinate.
        """

        _, max_x = stdscr.getmaxyx()
        index_x = (max_x // 2) - (self.width * 5 // 2)
        for x in range(self.width):
            west_cell: Optional[Cell] = None
            north_cell: Optional[Cell] = None
            east_cell: Optional[Cell] = None
            south_cell: Optional[Cell] = None
            if x > 0:
                west_cell = self.grid[y][x - 1]
            if y > 0:
                north_cell = self.grid[y - 1][x]
            if x < self.width - 1:
                east_cell = self.grid[y][x + 1]
            if y < self.height - 1:
                south_cell = self.grid[y + 1][x]
            cell = self.grid[y][x]
            nw = cell.get_corner_for_nw(west_cell, north_cell)
            ne = cell.get_corner_for_ne(east_cell, north_cell)
            sw = cell.get_corner_for_sw(west_cell, south_cell)
            se = cell.get_corner_for_se(east_cell, south_cell)
            if self.height >= 9 and self.width >= 9:
                if Cell.check_if_42(y, x, self.height, self.width):
                    cell.content = "████"
                    cell.color = 4
            cell.print_char(stdscr, index_y, index_x - 1, nw, 1)
            cell.print_north(stdscr, index_y, index_x)
            cell.print_char(stdscr, index_y, index_x + 4, ne, 1)

            cell.print_west(stdscr, index_y + 1, index_x - 1)
            if cell.check_if_entry_exit(y, x, entry, e_xit):
                cell.print_content(stdscr, index_y + 1, index_x + 1)
            else:
                cell.print_content(stdscr, index_y + 1, index_x)
            cell.print_east(stdscr, index_y + 1, index_x + 4)
            cell.print_char(stdscr, index_y + 2, index_x - 1, sw, 1)
            cell.print_sud(stdscr, index_y + 2, index_x)
            cell.print_char(stdscr, index_y + 2, index_x + 4, se, 1)
            index_x += 5

    def display_grid(self, stdscr: window, entry: Tuple[int, int],
                     e_xit: Tuple[int, int]) -> None:
        """
        Render the entire maze grid and menu options to the terminal.

        The maze is centered on the screen and followed by a control menu
        allowing user interaction.

        Args:
            stdscr (window): Curses window used for rendering.
            entry (Tuple[int, int]): Entry coordinate.
            e_xit (Tuple[int, int]): Exit coordinate.
        """

        max_y, max_x = stdscr.getmaxyx()
        index_y = (max_y // 2) - (self.height * 2 // 2)
        warning_y = index_y
        for y in range(self.height):
            self.display_row(stdscr, y, index_y, entry, e_xit)
            index_y += 2

        if self.height < 9 or self.width < 9:
            stdscr.addstr(warning_y - 1,
                          (max_x // 2) - (self.width * 5 // 2) + 1,
                          "Maze Too Small For 42 Pattern",
                          curses.color_pair(2))

        stdscr.addstr(index_y + 2, (max_x // 2 + 1) - (self.width * 5 // 2),
                      "=== Amazing ===")
        stdscr.addstr(index_y + 3, (max_x // 2 + 1) - (self.width * 5 // 2),
                      "1. Re-Generating a new maze")
        stdscr.addstr(index_y + 4, (max_x // 2 + 1) - (self.width * 5 // 2),
                      "2. Show/Hide path from entry to exist")
        stdscr.addstr(index_y + 5, (max_x // 2 + 1) - (self.width * 5 // 2),
                      "3. Rotate maze colors")
        stdscr.addstr(index_y + 6, (max_x // 2 + 1) - (self.width * 5 // 2),
                      "4. Quit")
        stdscr.addstr(index_y + 7, (max_x // 2 + 1) - (self.width * 5 // 2),
                      "Choice? (1-4): ")
