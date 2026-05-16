k = int(input("몇 번째 쌍둥이소수를 찾을까요?"))
twins = 0
n = 2

while True:
    flag = 0
    cnt = 0

    for i in range(1, n + 1):
       if n % i ==0:
            cnt += 1
    if cnt == 2:
        flag += 1

    cnt = 0
    for i in range(1, n + 3):
        if (n + 2)%i == 0:
            cnt += 1
        if cnt == 2:
            flag += 1

    if flag == 2:
        twins += 1

    if twins == k:
        print(n, n + 2)
        break

    n += 1