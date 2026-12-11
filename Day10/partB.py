from collections import deque 
import heapq 
def solve(grid):
    robots = []
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == "@":
                robots.append((row,col))
    q = deque([])
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == "S":
                q.append((row,col,0))
    seen = set()
    dist = {}
    while q:
        sr,sc,steps = q.popleft() 
        if (sr,sc) in seen: continue
        seen.add((sr,sc)) 
        dist[(sr,sc)] = steps 
        if (sr-1>=0) and grid[sr-1][sc]!='#' and (sr-1,sc) not in seen:
            q.append((sr-1,sc,steps+1))
        if (sr+1<len(grid)) and grid[sr+1][sc]!='#' and (sr+1,sc) not in seen:
            q.append((sr+1,sc,steps+1))
        if (sc-1>=0) and grid[sr][sc-1]!='#' and (sr,sc-1) not in seen:
            q.append((sr,sc-1,steps+1))
        if (sc+1<len(grid[0])) and grid[sr][sc+1]!='#' and (sr,sc+1) not in seen:
            q.append((sr,sc+1,steps+1))
    for robot in robots:
        if robot not in dist: return 0 
    start = tuple(robots)
    best = {start:0}
    pq = [(max(dist[p] for p in start),0,start)]
    instructions = 0 
    while pq:
        f,negsteps,state = heapq.heappop(pq) 
        steps = -negsteps 
        if steps > best[state]: continue
        if all(grid[sr][sc] == "S" for sr,sc in state):
            instructions = steps 
            break 
        for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            new = []
            for sr,sc in state:
                if (0<=sr+dr<len(grid)) and (0<=sc+dc<len(grid[0])) and grid[sr+dr][sc+dc]!='#':
                    new.append((sr+dr,sc+dc))
                else:
                    new.append((sr,sc))
            new = tuple(new)
            if new == state: continue
            if steps+1 < best.get(new,float('inf')):
                best[new] = steps+1 
                heapq.heappush(pq,(steps+1+max(dist[p] for p in new),-(steps+1),new))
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