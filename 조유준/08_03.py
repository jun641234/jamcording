import random as rd
r = rd.randrange(1,4)

if r == 1:
    computer = "가위"

if r == 2:
    computer = "바위"

if r == 3:
    computer = "보"

player = input("무엇을 낼까요? : ")
print(f"컴퓨터는 {computer}을 냈습니다.")

if player == "가위":
    if computer == "가위":
        print("무승부!")
    if computer == "바위":
        print("컴퓨터 승!")
    if computer == "보":
        print("플레이어 승!")

if player == "바위":
    if computer == "가위":
        print("플레이어 승!")
    if computer == "바위":
        print("무승부!")
    if computer == "보":
        print("컴퓨터 승!")

if player == "보":
    if computer == "가위":
        print("컴퓨터 승!")
    if computer == "바위":
        print("플레이어 승!")
    if computer == "보":
        print("무승부!")