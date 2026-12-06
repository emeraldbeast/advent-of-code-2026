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