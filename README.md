*This project has been created as part of the 42 curriculum by yoel-hao, oatiya.*

## Description

A-Maze-ing is a Python-based maze generator that creates randomly generated mazes with configurable parameters. The project implements maze generation algorithms to produce perfect mazes (with exactly one path between entrance and exit) or imperfect mazes with multiple solutions and Path finding solution.

The generator outputs maze data in a hexadecimal format where each cell's walls are encoded as a single hex digit, making it easy to store and share mazes. The project also includes visual representation capabilities, allowing users to see their generated mazes in the terminal using ASCII art.

## Instructions

1. Install project dependencies:
```bash
make install
```

2. Execute the main script:
```bash
make run
```

3. Run in debug mode with pdb:
```bash
make debug
```

4. Remove temporary files and caches:
```bash
make clean
```

5. Run flake8 and mypy type checking:
```bash
make lint
```

## Configuration File Format

The configuration file uses a simple `KEY=VALUE` format with one parameter per line. Lines starting with `#` are treated as comments.

### Required Parameters

| Key | Description | Example |
|-----|-------------|---------|
| `WIDTH` | Maze width (number of cells) | `WIDTH=20` |
| `HEIGHT` | Maze height (number of cells) | `HEIGHT=15` |
| `ENTRY` | Entry coordinates (x,y) | `ENTRY=0,0` |
| `EXIT` | Exit coordinates (x,y) | `EXIT=19,14` |
| `OUTPUT_FILE` | Output filename | `OUTPUT_FILE=maze.txt` |
| `PERFECT` | Generate perfect maze (True/False) | `PERFECT=True` |
| `SEED`| Random seed for reproducibility | `SEED=10`|
| `ALGORITHM` | chosen algorithm | `ALGORITHM=PRIM`|

### Example Configuration File

```
# Maze Configuration
WIDTH=20
HEIGHT=15

# Entry and Exit points
ENTRY=0,0
EXIT=19,14

# Output settings
OUTPUT_FILE=maze.txt

# For
PERFECT=True

# seed for reproducibility
SEED=42

# chosen algorith
ALGORITHM = dfs
```

### Output File Format

The generated maze is stored using hexadecimal encoding where each cell's walls are represented by a single hex digit (0-F).

## Maze Generation Algorithm

### Algorithm Choice: DFS

The project uses the **DFS** algorithm (also known as Depth-First Search maze generation).

### Why This Algorithm?

1. **Guarantees Perfect Mazes**: DFS naturally creates mazes with exactly one path between any two points, making it ideal for the PERFECT maze requirement.
2. **Simple Implementation**: The algorithm is straightforward to implement and understand, using a stack-based approach that mirrors the call stack in recursion.

### How It Works

1. Start at a random cell and mark it as visited
2. While the Stack isn't empty:
   - Choose a random unvisited neighbor
   - Remove the wall between current cell and chosen neighbor
3. Backtrack when no unvisited neighbors remain
4. Continue until all cells are visited

---

### Bonus Algorithm: Prim's Algorithm

As a bonus feature, the project also implements **Prim's Algorithm** for maze generation, offering an alternative to DFS with different maze characteristics.

#### Why Prim's Algorithm?

1. **Uniform Randomness**: Creates mazes with more evenly distributed branching compared to DFS's long corridors.
2. **Shorter Dead Ends**: Produces mazes with generally shorter dead-end passages, creating a different solving experience.
3. **Perfect Mazes**: Like DFS, guarantees exactly one path between any two points.
4. **Visual Variety**: Generates mazes that look distinctly different from DFS mazes, with more interconnected passages.

#### How Prim's Algorithm Works

1. Start with a grid where all cells have walls
2. Pick a random starting cell and mark it as part of the maze
3. Add all walls of the starting cell to a frontier list
4. While the frontier list is not empty:
   - Pick a random wall from the frontier
   - If the cell on the opposite side isn't in the maze yet:
     - Remove the wall
     - Mark the new cell as part of the maze
     - Add the new cell's walls to the frontier
   - Remove the wall from the frontier
5. Continue until the frontier is empty (all cells are connected)

#### Usage Example

```python
from mazegen import MazeGenerator

# Generate maze using DFS (default)
generator = MazeGenerator(width, height)
dfs_maze = generator.generate_perfect_maze(entry, exit, seed)

# Generate maze using Prim's algorithm
prim_maze = generator.generate_perfect_maze_prim(entry, exit, seed)
```

---

## Pathfinding Algorithm

### Algorithm Choice: Breadth-First Search (BFS)

The project uses **Breadth-First Search** for finding the solution path from start to end.

### Why This Algorithm?

1. **Guarantees Shortest Path**: BFS explores all cells at distance k before exploring cells at distance k+1, ensuring the shortest path is always found.
2. **Perfect for Shortest Path**: BFS will efficiently find that unique path.
3. **Predictable Performance**: Runs in O(n) time where n is the number of cells, with consistent behavior regardless of maze complexity.

### How It Works

1. Start at the beginning cell and add it to a queue
2. Mark the start cell as visited
3. While the queue is not empty:
   - Dequeue the front cell
   - If it's the end cell, reconstruct and return the path
   - For each accessible neighbor (no wall between):
     - If unvisited, mark as visited, record parent, and enqueue
4. Reconstruct the path by backtracking from end to start using parent pointers

## Code Reusability

### Reusable Module: `mazegen`

The maze generation logic and path finding is packaged as a standalone, reusable Python module that can be installed via pip and imported into other projects.

### Package Installation

```bash
poetry install
```

### Basic Usage Example

```python
from mazegen import MazeGenerator

# Create a maze generator instance
generator = MazeGenerator(width, height)

# Generate a perfect maze
maze = generator.generate_perfect_maze(entry, exit, seed)

```

### What's Reusable

- **Core maze generation algorithms** - Can be imported and used independently
- **Pathfinding utilities** - Shortest path calculation using BFS
- **Visualization helpers** - rendering utilities


## Resources

#### Maze Generation Algorithms
- [Maze Generation Algorithm - Peer Learning With Students in 1337]

#### Path Finding Algo
- "Breadth First Search (BFS) in Python" by Learning Orbis : (https://www.youtube.com/watch?v=D14YK-0MtcQ)

#### Visualization
- [Python curses - Terminal Handling](https://www.youtube.com/watch?v=Db4oc8qc9RU&list=PLzMcBGfZo4-n2TONAOImWL4sgZsmyMBc8)

### AI Usage

AI tools were utilized in the following areas of this project:

#### Code Generation and Debugging
- **Docstrings**: AI helped format docstrings according to PEP 257 and Google style guidelines.
- **README Structure**: Used AI to organize and format this README file according to project requirements.


## Team and Project Management

### Team Members and Roles

| Member | Login | Responsibilities |
|--------|-------|------------------|
| Youssef EL HAOUIL | yoel-hao | Parsing, Path finding, Package reusability|
| Oualid ATIYA | oatiya | Maze Generation And Drawing maze using curses [Terminal] |

### Planning

#### Initial Plan

**Week 1:**
- Research maze generation algorithms
- Research Path Solution Algo
- Parse Config File
- Draw Grid of Closed Cell
- Implement core maze generation algorithm

**Week 2:**
- Add "42" pattern embedding
- Implement Maze Generation
- Implement PATH FINDING
- Display Maze With Path Finding
- Generate imperfect Maze

**Week 3:**
- Add Second algorithm
- Create reusable module and package
- Build Makefile
- Documentation and README

### What Worked Well

✅ **Clear Communication**: Regular stand-ups helped keep everyone aligned
✅ **Version Control**: Git workflow with feature branches prevented conflicts
✅ **Code Reviews**: Peer review caught bugs and improved code quality
✅ **Modular Design**: Separating generation logic from display made testing easier
✅ **Documentation**: Writing docs alongside code helped clarify requirements

### Areas for Improvement

📝 **Planning**: Planning for the whole project earlier before starting coding
📝 **Time Estimation**: Need better estimation for Project Time

### Tools Used

- **Version Control**: Git and GitHub for repository management
- **Development**: VSCode with Python extensions, PyCharm
- **Type Checking**: mypy for static type analysis
- **Linting**: flake8 for code style enforcement

