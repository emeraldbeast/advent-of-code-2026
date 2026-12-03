grid = []
while True:
    try:
        line = input().rstrip('\r')
        grid.append(line) 
    except EOFError:
        break 
squares = 0 
for row in range(len(grid)):
    for col in range(len(grid[0])):
        if grid[row][col] == ".": continue
        diff = 1 
        while col + diff < len(grid[0]) and row + diff < len(grid):
            if grid[row][col+diff] == "#" and grid[row+diff][col] == "#" and grid[row+diff][col+diff] == "#":
                squares += 1 
            diff += 1 
print(squares)