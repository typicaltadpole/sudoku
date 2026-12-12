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

def fill_solution(grid, pos):
    if pos == 81:
        return True

    r, c = pos // 9, pos % 9

    if grid[r][c] != 0:
        return fill_solution(grid, pos + 1)

    for num in range(1, 10):
        if is_valid(grid, r, c, num):
            grid[r][c] = num
        
            if fill_solution(grid, pos + 1):
                return True

            grid[r][c] = 0
    
    return False

grid = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

fill_solution(grid, 0)

for row in grid:
    print(row)
