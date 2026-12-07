def find_location(node):
    if node in location_map: return location_map[node]
    for location in locations:
        if location.startswith(node + " is"):
            if 'is at' in location:
                y = location.index('t')
                info = location[y+1:].strip(' ').split(',')
                x,y = info[0],info[1] 
                location_map[node] = (int(x),int(y))
                return location_map[node] 
            elif 'is between' in location:
                info = location.split('between ')[1].split(' and ')
                pointA,pointB = info[0],info[1] 
                pAX,pAY = find_location(pointA)
                pBX,pBY = find_location(pointB)
                pNX,pNY = (pAX+pBX)//2, (pAY+pBY)//2
                location_map[node] = (pNX,pNY) 
                return location_map[node] 
            else:
                info = location.split(' ')
                rX,rY = info[2].split(',')
                rPoint = info[4]
                pX,pY = find_location(rPoint) 
                pX += int(rX)
                pY += int(rY) 
                location_map[node] = (pX,pY) 
                return location_map[node] 

locations = []
while True:
    try:
        locations.append(input().rstrip('\r'))
    except EOFError:
        break 

location_map = {} 
x,y = find_location("SHOVEL")
print(str(x),str(y),sep=",")