import random
import time

CELLS_TO_DELETE = {
    'easy': 35,
    'medium': 40,
    'hard': 45,
}
LEVELS = CELLS_TO_DELETE.keys() 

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
    return puzzle, solution

def pretty_print(board, lives):
    print("Lives left: " + "\u2665" * lives + "\u2661" * (3 - lives) + "\n")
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

def is_valid_answer(user_input):
    if user_input.strip().lower() in ["q", "quit"]:
        return True
    
    tokens = user_input.strip().split(" ")
    if len(tokens) != 2:
        return False

    coordinate, num = tokens
    if len(coordinate) != 2:
        return False
    if num not in map(lambda x: str(x), range(1, 10)):
        return False

    x, y = list(coordinate)
    if x.lower() not in [chr(ord('a') + offset) for offset in range(9)]:
        return False
    if y not in map(lambda x: str(x), range(1, 10)):
        return False

    return True

def parse_tokens(user_input):
    tokens = user_input.strip().split(" ")
    coordinate, num = tokens
    x, y = list(coordinate)
    r, c = ord(x.lower()) - ord('a'), int(y) - 1

    return r, c, int(num)

def play():
    level = input("Welcome to Sudoku! Please enter your desired challenge level: [easy, medium, hard] ").strip().lower()
    while level not in LEVELS:
        level = input("You have entered an invalid level. Please try again: [easy, medium, hard] ").strip().lower()

    lives = 3
    puzzle, solution = create_puzzle(level)
    filled = 81 - sum(row.count(0) for row in puzzle)

    print(f"Game starting... Level: {level.upper()}\n")
    start_time = time.perf_counter()

    while filled < 81 and lives > 0:
        pretty_print(puzzle, lives)
        s = input("Enter an answer in \"A7 3\" format: ")
        while not is_valid_answer(s):
            s = input("Enter an answer in \"A7 3\" format: ")
            
        if s in ["q", "quit"]:
            print("Thanks for playing! Quitting game... ")
            return

        x, y, num = parse_tokens(s)
        if puzzle[x][y] != 0:
            print("That cell is already filled in. Try another one!")
        elif solution[x][y] != num:
            print("Wrong answer, please try again!")
            lives -= 1
            print("You have lost 1 life! -\u2665")
        else:
            puzzle[x][y] = num
            filled += 1
        print()
        
    pretty_print(puzzle, lives)
    
    if lives == 0:
        print("Game over! Better luck next time!")
    else:
        print("Congratulations! You have beat the game!")
        print(f"Time taken: {time.perf_counter() - start_time:.2f}s")

if __name__ == "__main__":
    play()
