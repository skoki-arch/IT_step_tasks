import re
# 5.1
print("დავალება 5.1")

my_list = []
while True:
    value = input("შეიყვანეთ რიცხვი შემდეგ ინტერვალი შემდეგ a,r მოქმედების შესასრულებლად. ან e პროგრამიდან გამოსასვლელად: ")

    if value == "e":
        print(*my_list)
        break
    else:
        splited_value = value.split(" ")
        if len(splited_value) != 2:
            print("შეყვანილი ტექსტი არასწორი ფორმატითაა") 
        else:
            if splited_value[1] == "a":
                my_list.append(splited_value[0])
            elif splited_value[1] == "r":
                my_list.remove(splited_value[0])
            else:
                print("შეყვანილი ტექსტი არასწორი ფორმატითაა")

 # 5.2
print("დავალება 5.2")

my_list_1 = [43, '22', 12, 66, 210, ["hi"]]
print(my_list_1.index(210))
my_list_1.append("hello")
my_list_1.remove(my_list_1[2])
print(my_list_1)

my_llist_2 = my_list_1.copy()
my_llist_2.clear()

print(my_list_1)
print(my_llist_2)

 # 5.2
print("დავალება 5.3")
tel_number = input("tel:")
pattern = r"\(\d{3}\) \d{3}-\d{3}"

rstring = re.fullmatch(pattern, tel_number)
if rstring == None:
    print("Invalid format")
else:
    print(rstring)