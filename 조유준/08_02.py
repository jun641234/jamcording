import random as rd

win = 0

for i in range(1000):
    car = rd.randrange(1,4)
    select = rd.randrange(1,4)
    blank = rd.randrange(1,4)

    while blank == car or blank == select:
        blank = rd.randrange(1,4)

    change = 6 - select - blank

    if change == car:
        win += 1


print(win)