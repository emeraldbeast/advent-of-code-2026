from collections import Counter as C
ids = []
while True:
    try:
        id = int(input())
        ids.append(id)
    except EOFError:
        break 
D = C(ids) 
D = dict(sorted(D.items(), key = lambda x:x[1], reverse = True)) 
K = list(D.keys())
print(K[0]*K[1]*K[2])