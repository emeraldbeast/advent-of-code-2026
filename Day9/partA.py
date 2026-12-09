grid = []
while True:
    try:
        line = list(input().rstrip('\r'))
        grid.append(line) 
    except EOFError:
        break 
printing_costs = {'|' : 2, "-" : 3, "F" : 5, "7" : 7, "L" : 11, "J" : 13}
while True:
    modifications = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] != '.': continue
            up = row-1 >= 0 and grid[row-1][col] in '.|F7'
            down = row+1 < len(grid) and grid[row+1][col] in '.|LJ'
            left = col-1 >= 0 and grid[row][col-1] in '.-FL'
            right = col+1 < len(grid[0]) and grid[row][col+1] in '.-7J'

            must_up = row-1 >= 0 and grid[row-1][col] in '|F7'
            must_down = row+1 < len(grid) and grid[row+1][col] in '|LJ'
            must_left = col-1 >= 0 and grid[row][col-1] in '-FL'
            must_right = col+1 < len(grid[0]) and grid[row][col+1] in '-7J'

            neighbours = sum([up, down, left, right])
            forced = sum([must_up, must_down, must_left, must_right])
            if forced == 2:
                up, down, left, right = must_up, must_down, must_left, must_right
            elif neighbours != 2:
                continue
            modifications += 1
            if up and down:
                grid[row][col] = "|"
            elif left and right:
                grid[row][col] = "-"
            elif down and right:
                grid[row][col] = "F"
            elif down and left:
                grid[row][col] = "7"
            elif up and right:
                grid[row][col] = "L"
            elif up and left:
                grid[row][col] = "J"
    if modifications == 0:
        break
cost = 0 
for row in range(len(grid)):
    for col in range(len(grid[0])):
        if grid[row][col] == ".": continue
        if grid[row][col] == "#": continue
        y = (row+1000*col+1)*printing_costs[grid[row][col]]
        cost += y
print(cost)