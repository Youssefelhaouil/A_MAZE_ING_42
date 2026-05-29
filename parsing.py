from typing import Dict, List, Tuple, Union, Optional


value_type = Union[int, str, Tuple[int, int], bool, None]
data_dict = Dict[str, value_type]


class Config:
    """
    Handles reading and validating configuration data from a file.

    The configuration defines maze properties such as size, entry/exit points,
    output file, randomness seed, and whether the maze is perfect.
    """

    required_keys = ("height", "width",
                     "entry", "exit",
                     "output_file", "perfect", "seed", "algorithm")

    def get_data(self, file_name: str) -> data_dict:
        """
        Read, validate, and parse configuration data from a file.

        Args:
            file_name (str): Path to the configuration file.

        Returns:
            data_dict: A dictionary containing validated configuration values.

        Raises:
            ValueError: If configuration values are invalid.
            KeyError: If required keys are missing or duplicated.
        """
        file_data = self._read_data(file_name)
        valid_data = self._validate_data(file_data)
        self._validate_missing_key(valid_data)
        self._parse_entry_exit(valid_data)
        if (valid_data["algorithm"] == "prim"
                and valid_data["perfect"] is False):
            raise ValueError("Cannot Generate umperfect Maze With Prim")
        return valid_data

    def _read_data(self, file_name: str) -> List[str]:
        """
        Read all lines from the configuration file.

        Args:
            file_name (str): Path to the configuration file.

        Returns:
            List[str]: List of lines read from the file.
        """
        with open(file_name, "r") as f:
            file_content = f.readlines()
        return file_content

    def _validate_data(self, file_content: List[str]) -> data_dict:
        """
        Validate and parse raw configuration lines.

        Args:
            file_content (List[str]): Raw lines from the configuration file.

        Returns:
            data_dict: Dictionary of validated configuration values.

        Raises:
            ValueError: If a value has an invalid format.
            KeyError: If an invalid or duplicate key is found.
        """
        valid_data: data_dict = {}
        for content in file_content:
            if content.strip().startswith("#") or not content.strip():
                continue
            data = [c.strip() for c in content.lower().split("=", 1)]
            if len(data) != 2:
                raise ValueError("invalid data format format=(KEY=VALUE)")
            key, value = data
            if key not in Config.required_keys:
                raise KeyError(f"invalid key '{key}'")
            if key in valid_data.keys():
                raise KeyError(f"Duplicate key {key}")
            if key in ("height", "width"):
                mesure = self._validate_maze_size(data)
                valid_data.update(mesure)
            elif key in ("entry", "exit"):
                coordinate = self._parse_coordinate(value)
                valid_data.update({key: coordinate})
            elif key == "perfect":
                is_perfect = self._is_perfect(value)
                valid_data.update({key: is_perfect})
            elif key == "output_file":
                if not value.endswith(".txt"):
                    raise ValueError("invalid text format")
                valid_data.update({key: value})
            elif key == "seed":
                seed = self._parse_seed(value)
                valid_data.update({key: seed})
            elif key == "algorithm":
                if value != "dfs" and value != "prim":
                    raise ValueError("algorithm must be ('DFS' or 'PRIM')")
                valid_data.update({key: value})
        return valid_data

    def _parse_entry_exit(self, data: data_dict) -> None:
        """
        Validate entry and exit coordinates against maze dimensions.

        Args:
            data (data_dict): Validated configuration data.

        Raises:
            ValueError: If entry/exit coordinates are invalid or out of bounds.
        """
        entry = data.get("entry")
        exit_ = data.get("exit")
        if not isinstance(entry, tuple) or not isinstance(exit_, tuple):
            raise ValueError("entry and exit must be defined as coordinates")
        if entry == exit_:
            raise ValueError("entry and exit must be in different position")
        entry_y, entry_x = entry
        exit_y, exit_x = exit_

        width = data.get("width")
        height = data.get("height")
        if not isinstance(width, int):
            raise ValueError("width must be integers")
        elif not isinstance(height, int):
            raise ValueError("height must be integers")
        if entry_x > width - 1:
            raise ValueError("entry_x is out of bound")
        elif exit_x > width - 1:
            raise ValueError("exit_x is out of bound")
        if entry_y > height - 1:
            raise ValueError("exit_y is out of bound")
        elif exit_y > height - 1:
            raise ValueError("exit_y is out of bound")

    def _validate_maze_size(self, data: List[str]) -> Dict[str, int]:
        """
        Validate maze dimension values.

        Args:
            data (List[str]): A list containing key and value as strings.

        Returns:
            Dict[str, int]: Dictionary with validated maze dimension.

        Raises:
            ValueError: If the value is not a valid integer or is too small.
        """
        key, value = data
        try:
            value_int = int(value)
        except ValueError:
            raise ValueError(f"{key} must be an integer")
        if value_int < 3:
            raise ValueError(f"{key} is too small to create maze")
        return {key: value_int}

    def _parse_coordinate(self, coor: str) -> Tuple[int, int]:
        """
        Parse and validate a coordinate string.

        Args:
            coor (str): Coordinate string in the format "x,y".

        Returns:
            Tuple[int, int]: Parsed coordinate as (y, x).

        Raises:
            ValueError: If the coordinate format or values are invalid.
        """
        coordinate = coor.split(",", 1)
        if len(coordinate) != 2:
            raise ValueError("invalid coordinate format:x, y")
        x_str, y_str = coordinate
        try:
            x = int(x_str)
            y = int(y_str)
        except Exception:
            raise ValueError("coordinate must be in this format:int, int")
        if x < 0 or y < 0:
            raise ValueError("coordinate must be a Tuple of positive int")
        return y, x

    def _is_perfect(self, value: str) -> bool:
        """
        Parse and validate the 'perfect' maze flag.

        Args:
            value (str): String representation of a boolean.

        Returns:
            bool: True if perfect maze, False otherwise.

        Raises:
            ValueError: If the value is not a valid boolean string.
        """
        is_perfect = value.lower()
        if is_perfect == "true":
            return True
        elif is_perfect == "false":
            return False
        else:
            raise ValueError("perfect must be  [True | False]")

    def _parse_seed(self, value: str) -> Optional[int]:
        """
        Parse and validate the random seed value.

        Args:
            value (str): Seed value as a string.

        Returns:
            Optional[int]: Parsed seed or None.

        Raises:
            ValueError: If the seed is not an integer or None.
        """
        if value.lower() == "none":
            return None
        try:
            return int(value)
        except ValueError:
            raise ValueError("seed must be [integer | None]")

    def _validate_missing_key(self, data: data_dict) -> None:
        """
        Ensure all required configuration keys are present.

        Args:
            data (data_dict): Validated configuration data.

        Raises:
            KeyError: If any required keys are missing.
        """
        data_keys = set(data.keys())
        required_keys = set(Config.required_keys)
        diff = required_keys.difference(data_keys)
        if diff:
            raise KeyError(f"Missing keys: {diff}")
