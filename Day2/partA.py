program = input()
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