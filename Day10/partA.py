from collections import deque 
def solve(grid):
    robots = []
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == "@":
                robots.append((row,col))
    instructions = 0 
    for robot in robots:
        row,col = robot
        q = deque([])
        q.append((row,col,0)) 
        seen = set()
        while q:
            sr,sc,steps = q.popleft() 
            if (sr,sc) in seen: continue
            if grid[sr][sc] == "S":
                instructions += steps 
                break 
            seen.add((sr,sc)) 
            if (sr-1>=0) and grid[sr-1][sc]!='#' and (sr-1,sc) not in seen:
                q.append((sr-1,sc,steps+1))
            if (sr+1<len(grid)) and grid[sr+1][sc]!='#' and (sr+1,sc) not in seen:
                q.append((sr+1,sc,steps+1))
            if (sc-1>=0) and grid[sr][sc-1]!='#' and (sr,sc-1) not in seen:
                q.append((sr,sc-1,steps+1))
            if (sc+1<len(grid[0])) and grid[sr][sc+1]!='#' and (sr,sc+1) not in seen:
                q.append((sr,sc+1,steps+1))
    print(instructions)
    return instructions 

answer = 1 
grid = []
while True:
    try:
        line = input().rstrip('\r')
        if not line:
            answer *= solve(grid) 
            grid = []
        else:
            grid.append(line)
    except EOFError:
        answer *= solve(grid)
        print(answer)
        break 