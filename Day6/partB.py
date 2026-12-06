from collections import deque 
adj = {}
while True:
    try:
        line = input().rstrip('\r') 
        node,neighbours = line.split('-')
        neighbours = neighbours.split(',')
        neighbours = [int(x) for x in neighbours]
        node = int(node)
        if node in adj:
            for nei in neighbours:
                adj[node].add(nei)
        else:
            adj[node] = set()
            for nei in neighbours:
                adj[node].add(nei)
        for nei in neighbours:
            if nei in adj:
                adj[nei].add(node) 
            else:
                adj[nei] = set()
                adj[nei].add(node)
    except EOFError:
        break 
corners = []
for node in adj:
    if len(adj[node]) == 2:
        corners.append(node)
reference = corners[0] 
adj_corn = []
seen = set()
operations = 0 
q = deque([])
q.append((reference,0))
while len(adj_corn)<2:
    node,steps = q.popleft() 
    if node in seen: continue
    if node in corners and node != reference:
        operations = steps
        adj_corn.append(node)
        continue
    seen.add(node) 
    for nei in adj[node]:
        if nei not in seen:
            q.append((nei,steps+1))
ref1,ref2 = reference,adj_corn[0]
seen = set()
q = deque([])
q.append((ref1,0))
nodes_one = []
while q:
    node,steps = q.popleft() 
    if node in seen: continue
    if steps == operations:
        nodes_one.append(node) 
        seen.add(node)
        continue
    seen.add(node) 
    for nei in adj[node]:
        if nei not in seen:
            q.append((nei,steps+1))
seen = set()
q = deque([])
q.append((ref2,0))
nodes_two = []
while q:
    node,steps = q.popleft() 
    if node in seen: continue
    if steps == operations:
        nodes_two.append(node)
        seen.add(node)
        continue
    seen.add(node) 
    for nei in adj[node]:
        if nei not in seen:
            q.append((nei,steps+1))
for node in nodes_one:
    if node in nodes_two:
        print(node) 
        break

def distances(start):
    dist = {start: 0}
    dq = deque([start])
    while dq:
        cur = dq.popleft()
        for nei in adj[cur]:
            if nei not in dist:
                dist[nei] = dist[cur] + 1
                dq.append(nei)
    return dist

dist1 = distances(ref1)  
dist2 = distances(ref2)  

local = {}
for node in adj:
    x = (dist1[node] - dist2[node] + operations) // 2
    y = dist1[node] - x
    local[node] = (x, y)

targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
orientations = [(a, 0, 0, d) for a in (1, -1) for d in (1, -1)] + \
               [(0, b, c, 0) for b in (1, -1) for c in (1, -1)]

def transform(m, p):
    a, b, c, d = m
    return (a * p[0] + b * p[1], c * p[0] + d * p[1])

for m in orientations:
    p1 = transform(m, local[1])
    shift = (targets[1][0] - p1[0], targets[1][1] - p1[1])  
    good = True
    for k in (2, 3):                                        
        p = transform(m, local[k])
        if (p[0] + shift[0], p[1] + shift[1]) != targets[k]:
            good = False
            break
    if good:
        p = transform(m, local[2026])
        print(f"{p[0] + shift[0]},{p[1] + shift[1]}")
        break