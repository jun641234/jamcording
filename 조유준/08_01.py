import random as rd

cnt = 0
for i in range(1000000):
    r = rd.randrange(1,7)
    if r == 1:
        cnt += 1

p = cnt/1000000
print(f"{round(p*100, 2)}%")