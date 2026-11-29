arr = list(map(int, input().split()))
count = [0] * 10        # 0 ~ 9번 방 생성

for i in arr:
    if i == 0:   
        break
    count[i // 10] += 1

for i in range(1, 10):
    print(f"{i} - {count[i]}")