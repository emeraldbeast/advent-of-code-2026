def compute(acc,result):
    if '+' in result:
        value = int(result.split(' + ')[1]) 
        acc += value 
    else:
        value = int(result.split(' - ')[0]) 
        acc = (value - acc) 
    return acc 

def solve(line,acc):
    L = line.split(' = ')[1]
    if 'if' in L:
        result, condition = L.split(' if ')
        if '<' in condition:
            compare_value = int(condition.split(' < ')[1])
            if acc < compare_value:
                acc = compute(acc,result)
        else:
            compare_value = int(condition.split(' > ')[1]) 
            if acc > compare_value:
                acc = compute(acc,result) 
    else:
        acc = compute(acc,L)
    return acc 

instructions = []
while True:
    try:
        line = input().rstrip('\r')
        instructions.append(line)
    except EOFError:
        break
acc = 2026
for line in instructions:
    acc = solve(line,acc) 
print(acc)