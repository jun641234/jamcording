n = int(input())
cnt = 0

for x in range(1, n+1):
    for y in range(1, n+1):
        for z in range(1, n+1):
            if x != y and y != z and z != x:
                cnt += 1

print(cnt)