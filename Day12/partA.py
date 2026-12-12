import heapq
INF = float('inf')

def compute(grid):
    # door-to-door distances inside one mundane room: 0=left 1=right 2=top 3=bottom
    n = len(grid)
    mid = n // 2
    doors = [(mid, 0), (mid, n - 1), (0, mid), (n - 1, mid)]
    res = [[INF] * 4 for _ in range(4)]
    for a in range(4):
        if grid[doors[a][0]][doors[a][1]] != '.':
            continue
        dist = {doors[a]: 0}
        queue = [doors[a]]
        for (r, c) in queue:
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == '.' and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    queue.append((nr, nc))
        for b in range(4):
            if doors[b] in dist:
                res[a][b] = dist[doors[b]]
    return res

def solve(layout, prev):
    # one recursive expansion: n x n rooms, each room is a block with 4 doors (distances in prev)
    n = len(layout)
    mid = n // 2
    node = lambda r, c, d: (r * n + c) * 4 + d
    adj = [[] for _ in range(n * n * 4)]
    for r in range(n):
        for c in range(n):
            D = prev[layout[r][c]]
            for a in range(4):
                for b in range(4):
                    if a != b and D[a][b] < INF:
                        adj[node(r, c, a)].append((node(r, c, b), D[a][b]))
            if c + 1 < n:
                adj[node(r, c, 1)].append((node(r, c + 1, 0), 1))
                adj[node(r, c + 1, 0)].append((node(r, c, 1), 1))
            if r + 1 < n:
                adj[node(r, c, 3)].append((node(r + 1, c, 2), 1))
                adj[node(r + 1, c, 2)].append((node(r, c, 3), 1))
    ports = [node(mid, 0, 0), node(mid, n - 1, 1), node(0, mid, 2), node(n - 1, mid, 3)]
    res = [[INF] * 4 for _ in range(4)]
    for a in range(4):
        dist = {ports[a]: 0}
        pq = [(0, ports[a])]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in adj[u]:
                if d + w < dist.get(v, INF):
                    dist[v] = d + w
                    heapq.heappush(pq, (d + w, v))
        for b in range(4):
            res[a][b] = dist.get(ports[b], INF)
    return res

lines = []
while True:
    try:
        line = input().rstrip('\r')
        if line:
            lines.append(line)
    except EOFError:
        break

recursive = {}
mundane = {}
i = 0
while i < len(lines):
    if lines[i].startswith('Room'):
        name = lines[i].split('"')[1]
        size = len(lines[i + 1])
        recursive[name] = lines[i + 1:i + 1 + size]
        mundane[name] = lines[i + 1 + size:i + 1 + 2 * size]
        i += 1 + 2 * size
    else:
        i += 1

prev = {name: compute(mundane[name]) for name in mundane}
for _ in range(9):          # 1 initial deployment of T + 8 recursive expansions
    prev = {name: solve(recursive[name], prev) for name in recursive}
print(prev['T'][0][1])