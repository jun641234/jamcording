import random as rd
import time as t
for j in range(3,0,-1):
    print(j)
    t.sleep(1)
answer = ""
for i in range(10):
    n = rd.randrange(0, 26)

    alphabet = chr(ord ("a") + n)

    answer += alphabet

print(f"다음 문자열을 입력하세요 : {answer}")
t1 = t.time()
s = input()
t2 = t.time()
if s != answer:
    print("틀렸습니다!")
else:
    print(f"걸린 시간 : {t2 - t1}초")