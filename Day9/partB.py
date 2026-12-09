
import sys
from collections import deque

sys.setrecursionlimit(1000000)

# U, D, L, R = 1, 2, 4, 8

BITS = [1, 2, 4, 8]
OPP = [2, 1, 8, 4]

DR = [-1, 1, 0, 0]
DC = [0, 0, -1, 1]

PIPE_MASK = {
    '|': 1 | 2,
    '-': 4 | 8,
    'F': 2 | 8,
    '7': 2 | 4,
    'L': 1 | 8,
    'J': 1 | 4
}

MASK_PIPE = {v: k for k, v in PIPE_MASK.items()}
ALL_MASKS = list(PIPE_MASK.values())

PRINT_COST = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}


# --------------------------------------------------
# Read input
# --------------------------------------------------

grid = [
    list(line.strip())
    for line in sys.stdin
    if line.strip()
]

R = len(grid)
C = len(grid[0])


# --------------------------------------------------
# Assign an ID to every non-obstructed cell
# --------------------------------------------------

coords = []
idx = {}

for r in range(R):
    for c in range(C):
        if grid[r][c] != '#':
            idx[(r, c)] = len(coords)
            coords.append((r, c))

N = len(coords)


# --------------------------------------------------
# Build adjacency list
# Each entry: (direction, neighbouring_cell_id)
# --------------------------------------------------

adj = [[] for _ in range(N)]

for i, (r, c) in enumerate(coords):
    for d in range(4):
        nr = r + DR[d]
        nc = c + DC[d]

        if (nr, nc) in idx:
            adj[i].append((d, idx[(nr, nc)]))


# --------------------------------------------------
# Initialize possible pipe shapes for every cell
# --------------------------------------------------

domains = []

for i, (r, c) in enumerate(coords):

    if grid[r][c] == '.':
        possible = ALL_MASKS.copy()
    else:
        possible = [PIPE_MASK[grid[r][c]]]

    # A pipe cannot connect outside the board or into #
    valid_dirs = {d for d, j in adj[i]}

    possible = [
        mask for mask in possible
        if all(
            not (mask & BITS[d])
            for d in range(4)
            if d not in valid_dirs
        )
    ]

    domains.append(possible)


# --------------------------------------------------
# Constraint propagation
# --------------------------------------------------

def propagate(domains):

    while True:

        # ------------------------------------------
        # Local edge consistency
        # ------------------------------------------

        q = deque(range(N))
        inq = set(range(N))

        while q:

            i = q.popleft()
            inq.remove(i)

            old = domains[i]
            new = old

            for d, j in adj[i]:

                bit = BITS[d]
                opposite = OPP[d]

                # Neighbour must agree on the edge
                new = [
                    m for m in new
                    if any(
                        bool(m & bit) == bool(m2 & opposite)
                        for m2 in domains[j]
                    )
                ]

                if not new:
                    return False

            if len(new) != len(old):

                domains[i] = new

                # Neighbours must reconsider their possibilities
                for _, j in adj[i]:
                    if j not in inq:
                        q.append(j)
                        inq.add(j)

        # ------------------------------------------
        # DSU: construct forced connections
        # ------------------------------------------

        parent = list(range(N))
        sizes = [1] * N

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        forced_edges = set()

        for i in range(N):

            for d, j in adj[i]:

                # Count each edge only once
                if d not in (1, 3):
                    continue

                forced = (
                    all(m & BITS[d] for m in domains[i])
                    and
                    all(m & OPP[d] for m in domains[j])
                )

                if not forced:
                    continue

                forced_edges.add((i, d))

                a = find(i)
                b = find(j)

                if a == b:

                    # A smaller closed loop is invalid
                    if sizes[a] != N:
                        return False

                else:

                    parent[b] = a
                    sizes[a] += sizes[b]

        # ------------------------------------------
        # Eliminate edges creating smaller loops
        # ------------------------------------------

        changed = False

        for i in range(N):

            for d, j in adj[i]:

                if d not in (1, 3):
                    continue

                # Already selected edge
                if (i, d) in forced_edges:
                    continue

                a = find(i)
                b = find(j)

                # Different components: safe to connect
                if a != b:
                    continue

                # A full-board loop is allowed
                if sizes[a] == N:
                    continue

                bit = BITS[d]
                opposite = OPP[d]

                possible_i = any(m & bit for m in domains[i])
                possible_j = any(m & opposite for m in domains[j])

                if possible_i and possible_j:

                    # This edge would close a smaller loop
                    new_i = [
                        m for m in domains[i]
                        if not (m & bit)
                    ]

                    new_j = [
                        m for m in domains[j]
                        if not (m & opposite)
                    ]

                    if not new_i or not new_j:
                        return False

                    if len(new_i) != len(domains[i]):
                        domains[i] = new_i
                        changed = True

                    if len(new_j) != len(domains[j]):
                        domains[j] = new_j
                        changed = True

        if not changed:
            return True


# --------------------------------------------------
# Verify that the completed board is one loop
# --------------------------------------------------

def valid_solution(domains):

    parent = list(range(N))

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    edges = 0
    cycle = False

    for i in range(N):

        for d, j in adj[i]:

            if d not in (1, 3):
                continue

            if domains[i][0] & BITS[d]:

                edges += 1

                a = find(i)
                b = find(j)

                if a == b:
                    cycle = True
                else:
                    parent[a] = b

    return (
        edges == N
        and cycle
        and len({find(i) for i in range(N)}) == 1
    )


# --------------------------------------------------
# DFS + Backtracking
# --------------------------------------------------

def dfs(domains):

    if not propagate(domains):
        return None

    # Every cell has been assigned
    if all(len(d) == 1 for d in domains):

        if valid_solution(domains):
            return domains

        return None

    # Choose cell with minimum remaining possibilities
    best = None
    best_len = 10

    for i in range(N):

        if 1 < len(domains[i]) < best_len:
            best = i
            best_len = len(domains[i])

    if best is None:
        return None

    # Try every possible pipe shape
    for mask in domains[best]:

        new_domains = [d.copy() for d in domains]
        new_domains[best] = [mask]

        result = dfs(new_domains)

        if result is not None:
            return result

    return None


# --------------------------------------------------
# Solve
# --------------------------------------------------

solution = dfs([d.copy() for d in domains])

if solution is None:
    print("No solution found")
    sys.exit()


# --------------------------------------------------
# Reconstruct completed grid
# --------------------------------------------------

for i, (r, c) in enumerate(coords):
    grid[r][c] = MASK_PIPE[solution[i][0]]


# --------------------------------------------------
# Calculate printing cost
# --------------------------------------------------

cost = 0

for r in range(R):
    for c in range(C):

        ch = grid[r][c]

        if ch == '#':
            continue

        cost += PRINT_COST[ch] * (r + 1000 * c + 1)

print(cost)
