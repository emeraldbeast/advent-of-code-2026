def modify(program):
    pattern = "roygbv" 
    ans = "" 
    ptr = 0
    ops = 0 
    while ops<6:
        if pattern[ptr] in program:
            c = program.count(pattern[ptr]) 
            ans+=(c*pattern[ptr]) 
        ptr-=1 
        if ptr<0:
            ptr+=6 
        ops+=1 
    return ans 

program = input()
program = modify(program)
pattern = "roygbv" 
ptr = 0 
ans = 0
for character in program:
    steps = 0 
    while pattern[ptr]!=character:
        ptr+=1 
        ptr%=6 
        steps+=1 
    if steps==0:
        steps = 6 
    ans+=steps 
print(ans)