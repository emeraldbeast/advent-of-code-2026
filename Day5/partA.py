def parse(button):
    return button[1:len(button)-1]

def apply(value, button):
    if button == "bksp":
        return value // 10
    elif button == "oct":
        return int(oct(value)[2:])
    elif button.startswith("*"):
        return value * int(button[1:])
    elif button.startswith("/"):
        return value // int(button[1:])
    elif "->" in button:
        a, b = map(int, button.split("->"))
        return int(str(value).replace(str(a), str(b)))
    else:
        return int(str(value) + button) if value != 0 else int(button)

def solve_one(button):
    return apply(0, button)

def solve_two(buttonA, buttonB):
    value = apply(0, buttonA)
    return apply(value, buttonB)

def solve_three(buttonA, buttonB, buttonC):
    value = apply(0, buttonA)
    value = apply(value, buttonB)
    return apply(value, buttonC)

buttons = input().rstrip('\r').split(' ')
seen = set()
seen.add(0) 
for i in range(len(buttons)):
    for j in range(len(buttons)):
        for k in range(len(buttons)):
            buttonA, buttonB, buttonC = parse(buttons[i]),parse(buttons[j]),parse(buttons[k])
            seen.add(solve_three(buttonA,buttonB,buttonC))
for i in range(len(buttons)):
    for j in range(len(buttons)):
        buttonA, buttonB, buttonC = parse(buttons[i]),parse(buttons[j]),parse(buttons[k])
        seen.add(solve_two(buttonA,buttonB))
for i in range(len(buttons)):
    buttonA = parse(buttons[i])
    seen.add(solve_one(buttonA))
ans = 0 
for number in seen:
    ans += number 
print(ans)


"""
Alternately, you could use DFS from Part B, and add the field of depth in the dfs
def parse(button):
    return button[1:len(button)-1]


def apply(value, button):
    if button == "bksp":
        return value // 10

    elif button == "oct":
        return int(oct(value)[2:])

    elif button.startswith("*"):
        return value * int(button[1:])

    elif button.startswith("/"):
        return value // int(button[1:])

    elif "->" in button:
        a, b = map(int, button.split("->"))
        return int(str(value).replace(str(a), str(b)))

    else:
        return int(str(value) + button) if value != 0 else int(button)


buttons = input().rstrip('\r').split(' ')
buttons = [parse(button) for button in buttons]

seen = set()

def dfs(value, depth):
    if value in seen or depth > 3:
        return

    seen.add(value)

    if depth == 3:
        return

    for button in buttons:
        new_value = apply(value, button)

        if new_value > 9999:
            new_value = value

        dfs(new_value, depth + 1)


dfs(0, 0)
print(sum(seen))
"""