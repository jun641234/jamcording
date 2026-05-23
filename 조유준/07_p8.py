n = int(input("짝수 입력"))

for i in range(2, n + 1):
    flag = 0

    cnt  = 0
    for j in range(1, i + 1):
        if i % j == 0:
            cnt =+ 1
    if cnt == 2:
        flag += 1

    cnt = 0
    for j in range(1, n-i+1):
        if (n-1) % j == 0:
            cnt += 1
    if cnt == 2:
        flag += 1
        if flag == 2:
            print(f"{n} = {i} + {n-1}")
            break