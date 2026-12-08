seed = list(input().rstrip('\r').split(': ')[1])
start = int(input().rstrip('\r').split(': ')[1])
length = int(input().rstrip('\r').split(': ')[1])

ptr = 0 
while len(seed)<2*start:
    copy_length = ptr + 1 
    copy_string = seed[ptr:ptr+copy_length][::-1]
    for j in copy_string:
        seed.append(j) 
    ptr += 1
password = seed[start-1:start-1+length]
print(''.join(password))