
import sys
import numpy as np

equations = []
names = set()

for raw in sys.stdin:
    line = raw.strip()
    if not line:
        continue

    target, rhs = line.split(" is ", 1)
    names.add(target)

    if rhs.startswith("at "):
        x, y = map(int, rhs[3:].split(","))
        equations.append(([(target, 1)], x, y))

    elif rhs.startswith("between "):
        a, b = rhs[len("between "):].split(" and ")
        names.update([a, b])

        equations.append((
            [(target, 2), (a, -1), (b, -1)],
            0, 0
        ))

    else:
        delta, base = rhs.split(" from ")
        dx, dy = map(int, delta.split(","))
        names.add(base)

        equations.append((
            [(target, 1), (base, -1)],
            dx, dy
        ))

names = sorted(names)
idx = {name: i for i, name in enumerate(names)}

A = np.zeros((len(equations), len(names)))
bx = np.zeros(len(equations))
by = np.zeros(len(equations))

for i, (terms, x, y) in enumerate(equations):
    for name, coefficient in terms:
        A[i, idx[name]] += coefficient

    bx[i] = x
    by[i] = y

sol_x = np.linalg.lstsq(A, bx, rcond=None)[0]
sol_y = np.linalg.lstsq(A, by, rcond=None)[0]

x = round(sol_x[idx["X"]])
y = round(sol_y[idx["X"]])

print(f"{x},{y}")
