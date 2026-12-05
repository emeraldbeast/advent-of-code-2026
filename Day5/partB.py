import sys 
sys.setrecursionlimit(2*10**5)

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
def dfs(value):
    if value in seen:
        return 
    seen.add(value)

    for button in buttons:
        new_value = apply(value,button) 
        if new_value > 9999:
            new_value = value 
        dfs(new_value)
dfs(0) 
ans = 0 
for number in seen:
    ans += number 
print(ans)