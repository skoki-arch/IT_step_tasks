#2.1
print("დავალება 2.1")

num_list = [44, 23, 11, 8, 20, 56, 33, 55]

val = int(input("input value:"))

if val in num_list:
    print("The number in list")
else:
    print("The number not in list")

#2.2
print("დავალება 2.2")

val = int(input("input number:"))

print("The number is even" if val%2==0 else "The number is odd")

#2.4
print("დავალება 2.4")
num_list = [44, 23, 11, 8, 20, 56, 33, 55]

val = int(input("input number:"))
if val > num_list[2] and val < num_list[-1]:
    print("More than list elements")
elif val == num_list[5]:
    print("equal")
else:
    print("None of the conditions were met")
