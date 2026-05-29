import curses
from curses import wrapper, window
from mazegen import MazeGenerator, Cell, PathFinder, Grid
from output_generator import OutputGenerator
from parsing import Config
from typing import Dict, Tuple, Any, cast
import sys
import time


class Main:
    """
    Main controller class for the maze application.

    Handles initialization, rendering, user input, maze generation,
    animation, and output file creation.
    """

    @staticmethod
    def display_banner(stdscr: window) -> None:
        """
        Display the startup banner in the center of the screen.

        Args:
            stdscr (window): Curses window used for rendering.
        """

        banner = """
     █████╗       ███╗   ███╗ █████╗ ███████╗███████╗    ██╗███╗   ██╗ ██████╗
    ██╔══██╗      ████╗ ████║██╔══██╗╚══███╔╝██╔════╝    ██║████╗  ██║██╔════╝
    ███████║█████╗██╔████╔██║███████║  ███╔╝ █████╗█████╗██║██╔██╗ ██║██║  ███╗
    ██╔══██║╚════╝██║╚██╔╝██║██╔══██║ ███╔╝  ██╔══╝╚════╝██║██║╚██╗██║██║   ██║
    ██║  ██║      ██║ ╚═╝ ██║██║  ██║███████╗███████╗    ██║██║ ╚████║╚██████╔╝
    ╚═╝  ╚═╝      ╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝    ╚═╝╚═╝  ╚═══╝ ╚═════╝
                            Youssef EL HAOUIL X Oualid ATIYA
    """.strip("\n")

        max_y, max_x = stdscr.getmaxyx()
        lines = banner.split('\n')
        banner_height = len(lines)
        banner_width = len(lines[2])

        start_y = (max_y - banner_height) // 2
        start_x = (max_x - banner_width) // 2

        for i in range(banner_height):
            stdscr.addstr(start_y + i, start_x, lines[i], curses.color_pair(4))
            time.sleep(0.3)
            stdscr.refresh()

        stdscr.refresh()
        time.sleep(1)
        stdscr.erase()

    @staticmethod
    def process_maze(stdscr: window, regenerate: bool,
                     data: Dict[str, Any]) -> Grid:
        """
        Generate and display a maze based on configuration data.

        Args:
            stdscr (window): Curses window used for rendering.
            regenerate (bool): Whether to regenerate without animation.
            data (Dict[str, Any]): Parsed configuration data.

        Returns:
            Grid: Generated maze grid.
        """

        generator = MazeGenerator(data['height'], data['width'])
        entry: Tuple[int, int] = data["entry"]
        exit_: Tuple[int, int] = data["exit"]
        seed = data["seed"]
        algo = data["algorithm"]
        if algo == "dfs":
            perfect_maze = generator.generate_perfect_maze(entry, exit_, seed)
        elif algo == "prim":
            perfect_maze = generator.generate_maze_prim(seed)
        if regenerate:
            for _ in perfect_maze:
                continue

        for _ in perfect_maze:
            stdscr.erase()
            generator.grid.display_grid(stdscr, entry, exit_)
            stdscr.refresh()
            time.sleep(0.01)

        if not data['perfect']:

            unperfect_maze = generator.generate_unperfect_maze(seed)
            for _ in unperfect_maze:
                stdscr.erase()
                generator.grid.display_grid(stdscr, exit_, entry)
                stdscr.refresh()

        stdscr.erase()
        generator.grid.display_grid(stdscr, entry, exit_)
        stdscr.refresh()
        return generator.grid

    @staticmethod
    def generate_output(maze: Any, height: int, width: int, file_name: str,
                        path_solution: str, entry: Tuple[int, int],
                        exit_: Tuple[int, int]) -> None:
        """
        Generate and write the maze output file.

        Args:
            maze (Any): Maze grid data.
            height (int): Maze height.
            width (int): Maze width.
            file_name (str): Output file name.
            path_solution (str): Solution path string.
            entry (Tuple[int, int]): Entry coordinate.
            exit_ (Tuple[int, int]): Exit coordinate.
        """

        output = OutputGenerator.maze_hex(maze, height, width, path_solution,
                                          entry, exit_)
        file = file_name
        with open(file, "w") as f:
            f.write(output)

    @staticmethod
    def handle_keys(stdscr: window, data: Dict[str, Any],
                    maze: Grid) -> None:
        """
        Handle user keyboard input during runtime.

        Args:
            stdscr (window): Curses window used for rendering.
            data (Dict[str, Any]): Parsed configuration data.
            maze (Grid): Current maze grid.
        """

        is_changed = False
        last_maze = maze
        is_path_exit = True
        height: int = data["height"]
        width: int = data["width"]
        entry: Tuple[int, int] = data["entry"]
        exit_: Tuple[int, int] = data["exit"]
        output_file: str = data["output_file"]

        while True:
            key = stdscr.getch()
            if key == ord('4'):
                break
            if key == ord('2'):
                if is_path_exit:
                    PathFinder.add_pacman_effect(stdscr, entry, exit_,
                                                 last_maze)
                    is_path_exit = False
                else:
                    PathFinder.animate_path(stdscr, entry, exit_, maze, False)
                    is_path_exit = True
            if key == ord('1'):
                maze = Main.process_maze(stdscr, True, data)
                path_solution = PathFinder.animate_path(stdscr, entry, exit_,
                                                        maze, True)
                is_path_exit = True
                Main.generate_output(maze.grid, height, width, output_file,
                                     path_solution, entry, exit_)
                last_maze = maze
            if key == ord('3'):
                if is_changed:
                    curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)
                    curses.init_pair(4, curses.COLOR_CYAN, curses.COLOR_BLACK)
                    is_changed = False
                else:
                    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
                    curses.init_pair(4, curses.COLOR_MAGENTA,
                                     curses.COLOR_BLACK)
                    is_changed = True
                stdscr.refresh()

    @staticmethod
    def main(stdscr: window) -> None:
        """
        Main application loop.

        Initializes curses, parses configuration, generates the maze,
        animates the solution, and handles user interaction.

        Args:
            stdscr (window): Curses window provided by wrapper.
        """
        curses.curs_set(0)
        curses.start_color()
        curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
        curses.init_pair(3, curses.COLOR_GREEN, curses.COLOR_BLACK)
        curses.init_pair(4, curses.COLOR_CYAN, curses.COLOR_BLACK)

        if len(sys.argv) == 2:
            file_name = sys.argv[1]
            config = Config()
            data = config.get_data(file_name)
        else:
            raise ValueError("must enter exactly one argument")
        height: int = cast(int, data["height"])
        width: int = cast(int, data["width"])
        entry: Tuple[int, int] = cast(Tuple[int, int], data["entry"])
        exit_: Tuple[int, int] = cast(Tuple[int, int], data["exit"])
        output_file: str = str(data["output_file"])

        if height >= 9 and width >= 9:
            if (Cell.check_if_42(exit_[0], exit_[1], height, width) or
                    Cell.check_if_42(entry[0], entry[1], height, width)):
                raise ValueError("Exit and Entry should not be on 42 Pattern")
        Main.display_banner(stdscr)
        maze = Main.process_maze(stdscr, False, data)
        path_solution = PathFinder.animate_path(stdscr, entry, exit_, maze,
                                                True)
        Main.generate_output(maze.grid, height, width, output_file,
                             path_solution, entry, exit_)

        Main.handle_keys(stdscr, data, maze)


try:
    wrapper(Main.main)
except curses.error:
    print("The Screen Too Small.")
except Exception as e:
    print(f"ERROR: {e}")
except KeyboardInterrupt:
    print("goodbye.")
