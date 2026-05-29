PYTHON = python3
FILE = a_maze_ing.py
CONFIG_FILE = config.txt
DEBUGGER = pdb

install:
	poetry install

run: 
	${PYTHON} ${FILE} ${CONFIG_FILE}

debug:
	${PYTHON} -m ${DEBUGGER} ${FILE} ${CONFIG_FILE}

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs