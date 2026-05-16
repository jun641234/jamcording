cnt = 0

for i in range(1000):
    for j in range(1000):
        x = i / 1000
        y = j / 1000
        distance = (x ** 2 + y ** 2) ** 0.5
        if distance <= 1:
            cnt += 1

print(cnt/1000000)