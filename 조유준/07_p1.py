x = int(input())

while  x > 1:
    for i in range(2, x+1):
        if x%i == 0:
            print(i, end = " ")
            x = x//i
            break