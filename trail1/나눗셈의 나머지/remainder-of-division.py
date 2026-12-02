a, b = map(int, input().split())
count = [0] * 10

while a > 1:
    count[a % b] += 1
    a //= b

ans = 0
for c in count:
    ans += c ** 2

print(ans)