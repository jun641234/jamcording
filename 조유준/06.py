DEBUG = True

n= int(input())
cnt = 0
for i in range(1, n + 1):
    if DEBUG:
        print(f"현재 i = {i}")
    if n%i == 0:
        if DEBUG:
            print(f"{i}는 {n}의 약수")
        cnt += 1
        if DEBUG:
            print(f"cnt = {cnt}")
print(cnt)