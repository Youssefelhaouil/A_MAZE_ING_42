from typing import Tuple, List
from mazegen import Cell


class OutputGenerator:
    """
    Generates formatted output representations of a maze.
    """

    @staticmethod
    def maze_hex(maze: List[List[Cell]], height: int, width: int,
                 path_solution: str, entry: Tuple[int, int],
                 exit_: Tuple[int, int]) -> str:
        """
        Convert a maze into a hexadecimal string representation.

        Each cell is encoded into a single hexadecimal character based on
        the presence of walls in the four cardinal directions:
        - North: 1
        - East: 2
        - South: 4
        - West: 8

        Args:
            maze (List[List[Cell]]): 2D list representing the maze grid.
            height (int): Height of the maze.
            width (int): Width of the maze.
            path_solution (str): String representation of the solution path.
            entry (Tuple[int, int]): Entry coordinate (y, x).
            exit_ (Tuple[int, int]): Exit coordinate (y, x).

        Returns:
            str: Hexadecimal string representation of the maze and metadata.
        """

        output = ""
        for y in range(height):
            for x in range(width):
                hex_n = 0
                if maze[y][x].north:
                    hex_n += 1
                if maze[y][x].east:
                    hex_n += 2
                if maze[y][x].sud:
                    hex_n += 4
                if maze[y][x].west:
                    hex_n += 8
                output += format(hex_n, 'X')
            output += '\n'

        ent_str = f"{entry[0]},{entry[1]}"
        ex_str = f"{exit_[0]},{exit_[1]}"
        bottom_output = "\n".join([ent_str, ex_str, path_solution])

        return "\n".join([output, bottom_output])
