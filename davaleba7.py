# დავალება 7.1
print("დავალება 7.1")

text = input("შეიყვანეთ მიმდევრობა ინტერვალით დაშორებული: ")

my_set = set(text.split(" "))

print(my_set)

# დავალება 7.2
print("დავალება 7.2")

text = input("შეიყვანეთ მიმდევრობა ინტერვალით დაშორებული: ")

my_set = frozenset(text.split(" "))

print(my_set)


# დავალება 7.3
print("დავალება 7.3")

set1 = {1, 2, 3, "a", "b", "c"}
set2 = {"a", "b", 5, 6, 7}

print(tuple(set1.union(set2)))

# დავალება 7.4
print("დავალება 7.4")

text = input("შეიყვანეთ რიცხვები ინტერვალით დაშორებული: ")
int_list = text.split(" ")

t = tuple(map(int, int_list))

print(list(set(t)))

# დავალება 7.5
print("დავალება 7.5")

My_list = [("Gega", 24), ("Gaga", 21), ("Goga", 19), ("Giga", 27), ("Gagi", 11)]

for t in My_list:
    print(f"Name: {t[0]}, Age: {t[1]}")

# დავალება 7.6
print("დავალება 7.6")

list1 = ["Irakli", "Giorgi", "Nona", "Oto"]
list2 = ["Kato", "Levani", "Nino", "Dato", "Irakli", "Nemo"]

print(set(list1).intersection(set(list2)))

