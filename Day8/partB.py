from math import isqrt

seed = input().rstrip('\r').split(': ')[1]
start = int(input().rstrip('\r').split(': ')[1])
start += 100000000000000
length = int(input().rstrip('\r').split(': ')[1])

def char_at(p):
    n = len(seed)
    if n == 1:
        return seed[0]
    while p >= n:
        x = p - n
        i = (isqrt(8*x + 1) - 1) // 2
        L = n + i*(i+1)//2
        p = 2*i - (p-L)
    return seed[p]

password = ''.join(char_at(start-1+j) for j in range(length))
print(password)