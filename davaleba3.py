import random
# 3.1
print("დავალება 3.1")
n = int(input("შეიყვანეთ ნატურალური რიცხვი: "))

print(f"1-დან {n}-მდე რიცხვების ჯამია: ", int(n * (n +1) / 2))

# 3.2
print("დავალება 3.2")
n = int(input("შეიყვანეთ ნატურალური რიცხვი: "))
result = []
while n > -1:
    result.append(str(n))
    n -=1

print(", ".join(result,))

3.3
print("დავალება 3.3")
guess = random.randint(1, 10)

while True:
    n = int(input("გამოიცანი რიცხვი 1-10: "))

    if n == guess:
        print("პასუხი სწორია")
        break
    else:
        print("არასწორია!")
        next

# 3.4
print("დავალება 3.4")
total_sum = 0

while True:
    inp = input("შეიყვანეთ რიცხვი ან sum ჯამის გამოსათვლელად: ")

    if inp == "sum":
        print("ჯამია: ", total_sum)
        break
    elif int(inp) > 0:
        total_sum +=int(inp)
    else:
        next