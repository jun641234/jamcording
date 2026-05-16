n = int(input("수를 입력하세요 : "))

for x in range(1, 7):
    for y in range(1, 7):
        for z in range(1, 7) :
            if x + y + z == n:
                print(x, y, z)