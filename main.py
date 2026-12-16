import random

CELLS_TO_DELETE = {
    'easy': 35,
    'medium': 40,
    'hard': 45,
}

def is_valid(grid, i, j, num):
    # If num already exists in row, return False
    for col in range(9):
        if grid[i][col] == num:
            return False
    
    # If num already exists in column, return False
    for row in range(9):
        if grid[row][j] == num:
            return False
    
    # If num already exists in 3x3, return False
    x = i - (i % 3)
    y = j - (j % 3) 

    for dx in range(3):
        for dy in range(3):
            if grid[x + dx][y + dy] == num:
                return False

    return True

def fill_solution(grid, pos, should_shuffle):
    if pos == 81:
        return True

    r, c = pos // 9, pos % 9

    if grid[r][c] != 0:
        return fill_solution(grid, pos + 1, should_shuffle)

    nums = list(range(1, 10))
    if should_shuffle:
        random.shuffle(nums)

    for num in nums:
        if is_valid(grid, r, c, num):
            grid[r][c] = num
        
            if fill_solution(grid, pos + 1, should_shuffle):
                return True

            grid[r][c] = 0
    
    return False

# Create a Sudoku puzzle

# 1. Need to randomise cells
# 2. Need to make sure solution is unique
# 3. We need to remove cells so that user can fill in

# A. Generate a valid Sudoku solution
# B. Remove cells 
# B1. While removing cells, we only remove cells that are non-unique

def count_solutions(grid, pos):
    if pos == 81:
        return 1

    r, c = pos // 9, pos % 9

    if grid[r][c] != 0:
        return count_solutions(grid, pos + 1)

    total = 0
    for num in range(1, 10):
        if is_valid(grid, r, c, num):
            grid[r][c] = num
            total += count_solutions(grid, pos + 1)
            grid[r][c] = 0

            if total > 1:
                return total

    return total

def has_unique_solution(grid):
    board = [row[:] for row in grid]
    return count_solutions(board, 0) == 1

def poke_holes(grid, count):
    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)

    puzzle = [row[:] for row in grid]

    while len(cells) > 0 and count > 0:
        r, c = cells.pop()

        # Check if this cell has a unique solution
        # We delete this cell, and then check all num from 1 - 9
        saved = puzzle[r][c]
        puzzle[r][c] = 0

        # If only one match, then we leave the cell deleted
        # Else we restore the cell
        if has_unique_solution(puzzle):
            # Leave it deleted
            count -= 1
        else:
            # Restore the cell
            puzzle[r][c] = saved
    
    return puzzle

def create_puzzle(level):
    solution = [[0 for _ in range(9)] for _ in range(9)]
    fill_solution(solution, 0, should_shuffle=True)

    cells_to_delete = CELLS_TO_DELETE[level] 
    puzzle = poke_holes(solution, cells_to_delete)
    return puzzle

def pretty_print(board):
    print("    1 2 3   4 5 6   7 8 9")
    print("  ╔═══════╦═══════╦═══════╗")

    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("  ╠═══════╬═══════╬═══════╣")

        row_label = chr(ord('A') + r)
        row_str = [f"{row_label} ║"]

        for c in range(9):
            if c % 3 == 0 and c != 0:
                row_str.append("║")
            val = str(board[r][c])
            row_str.append("·" if val in ("0", ".") else val)

        row_str.append("║")
        print(" ".join(row_str))

    print("  ╚═══════╩═══════╩═══════╝")


pretty_print(create_puzzle("hard"))
