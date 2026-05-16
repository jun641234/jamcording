x = int(input())
cnt = 0

for i in range (1, x+1):
    while i > 0:
        y = i % 10
        if y == 3 or y == 6 or y == 9:
            cnt += 1
        i = i // 10

print(cnt)