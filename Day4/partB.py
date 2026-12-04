ans = 0 
final = ""
while True:
    try:
        barcode = input().rstrip('\r')
        final += barcode 
    except EOFError:
        for length in range(1,len(final)+1):
            check = ['?' for _ in range(length)] 
            for index in range(len(final)):
                place = index % length 
                if final[index] == "?": continue
                if check[place] == "?":
                    check[place] = final[index] 
                elif check[place] != final[index]:
                    break 
            else:
                print(length)
                break 
        break 