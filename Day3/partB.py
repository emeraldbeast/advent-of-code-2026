grid = []
while True:
    try:
        line = input().rstrip('\r')
        grid.append(line) 
    except EOFError:
        break 

squares = 0 
positions = []
for row in range(len(grid)):
    for col in range(len(grid[0])):
        if grid[row][col] == "#":
            positions.append((row,col)) 

seen = set()
for i in range(len(positions)):
    for j in range(i+1,len(positions)):
        a,b = positions[i] 
        c,d = positions[j] 
        dr,dc = c-a,d-b 
        e,f = a-dc,b+dr 
        g,h = c-dc,d+dr 
        L = [(a,b),(c,d),(e,f),(g,h)]
        L = tuple(sorted(L))
        if (0<=e<len(grid) and 0<=f<len(grid[0])) and (0<=g<len(grid) and 0<=h<len(grid[0])) and grid[e][f] == "#" and grid[g][h] == "#" and L not in seen:
            squares+=1
            seen.add(L)
        p,q = a+dc,b-dr 
        r,s = c+dc,d-dr 
        L = [(a,b),(c,d),(p,q),(r,s)]
        L = tuple(sorted(L))
        if (0<=p<len(grid) and 0<=q<len(grid[0])) and (0<=r<len(grid) and 0<=s<len(grid[0])) and grid[p][q] == "#" and grid[r][s] == "#" and L not in seen:
            squares+=1
            seen.add(L)
print(squares)