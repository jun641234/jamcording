import random as rd

bullet = rd.randrange(1,7)

while True:
    player1 = input("플레이어 1(발사/포기) : ")
    if player1 == "발사":
        bullet  -= 1
        if bullet == 0:
            print("플레이어 1 사망!")
            break
        else:
            print("방아쇠를 당겼지만 발사되지 않았습니다.")
    if player1 == "포기":
        print("플레이어 2 승리!")
        break
    
    player2 = input("플레이어 2(발사/포기) : ")
    if player2 == "발사":
        bullet  -= 1
        if bullet == 0:
            print("플레이어 2 사망!")
            break
        else:
            print("방아쇠를 당겼지만 발사되지 않았습니다.")
    if player2 == "포기":
        print("플레이어 1 승리!")
        break