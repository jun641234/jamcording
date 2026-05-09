for i in range(0, 5):
    for j in range(0, 7):
        print(f"{(7*i)+(j+1)}", end=" ")
        if ((7*i)+(j+1)) >= 31:
            break
    print()