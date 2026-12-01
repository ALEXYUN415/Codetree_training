count = [0, 0, 0, 0]

for _ in range(3):
    a, b = input().split()
    b = int(b)

    if a == "Y" and b >= 37:
        count[0] += 1
    elif a == "N" and b >= 37:
        count[1] += 1 
    elif a == "Y":
        count[2] += 1  
    else:
        count[3] += 1

print(*count, end=" ")
if count[0] >= 2:
    print("E")