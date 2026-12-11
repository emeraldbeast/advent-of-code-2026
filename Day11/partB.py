from collections import defaultdict

INF = float('inf')

def compute(lo, hi, result):
    if '+' in result:
        value = int(result.split(' + ')[1])
        return lo + value, hi + value
    else:
        value = int(result.split(' - ')[0])
        return value - hi + 1, value - lo + 1

def add(events, lo, hi, cnt):
    if lo < hi:
        events[lo] += cnt
        events[hi] -= cnt

def solve(line, segs):
    L = line.split(' = ')[1]
    events = defaultdict(int)
    for lo, hi, cnt in segs:
        if 'if' in L:
            result, condition = L.split(' if ')
            if '<' in condition:
                compare_value = int(condition.split(' < ')[1])
                a, b = lo, min(hi, compare_value)
            else:
                compare_value = int(condition.split(' > ')[1])
                a, b = max(lo, compare_value + 1), hi
        else:
            result = L
            a, b = lo, hi
        if a >= b:
            add(events, lo, hi, cnt)
            continue
        add(events, lo, a, cnt)
        add(events, b, hi, cnt)
        new_lo, new_hi = compute(a, b, result)
        add(events, new_lo, new_hi, cnt)

    new_segs = []
    run = 0
    keys = sorted(events)
    for i in range(len(keys) - 1):
        run += events[keys[i]]
        if run:
            if new_segs and new_segs[-1][1] == keys[i] and new_segs[-1][2] == run:
                new_segs[-1] = (new_segs[-1][0], keys[i + 1], run)
            else:
                new_segs.append((keys[i], keys[i + 1], run))
    return new_segs

instructions = []
while True:
    try:
        line = input().rstrip('\r')
        instructions.append(line)
    except EOFError:
        break
segs = [(-INF, INF, 1)]
for line in instructions:
    segs = solve(line, segs)
ans = 0
for lo, hi, cnt in segs:
    if lo <= 2026 < hi:
        ans = cnt
print(ans)