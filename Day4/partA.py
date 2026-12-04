ans = 0 
while True:
    try:
        barcode = input().rstrip('\r')
        for length in range(1,len(barcode)+1):
            check = ['?' for _ in range(length)] 
            for index in range(len(barcode)):
                place = index % length 
                if barcode[index] == "?": continue
                if check[place] == "?":
                    check[place] = barcode[index] 
                elif check[place] != barcode[index]:
                    break 
            else:
                ans+=length 
                break 
    except EOFError:
        print(ans)
        break 