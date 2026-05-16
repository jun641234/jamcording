n = int(input("만드려는 금액을 입력하세요 : "))

w7 = n // 7
w17 = n // 17
w27 = n // 27

can = False

for x in range(0, w7 + 1):
    for y in range(0, w17 + 1):
        for z in range(0, w27 + 1):
            if x * 7 + y * 17 + z * 27 == n:
                can = True

if can == True:
    print("가능합니다.")
else:
    print("불가능합니다.")