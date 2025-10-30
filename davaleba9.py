int_list = [10,20,30,40]
gl_str = "Global"

# 9.1
print("დავალება 9.1")

def addelement(val):
    global int_list

    int_list.append(val)

val = int(input("შეიყვანეთ რიცხვი: "))
addelement(val)
print(int_list)

# 9.2
print("დავალება 9.2")

def calcsum(intlist):
    s = 0
    for i in intlist:
        s +=i
    return s
    
list2 = [100, 20, 30, 50, 5323, 3321, 22, 56, 700, 90, 10]
print(calcsum(list2))

# 9.3
print("დავალება 9.3")

def func2():
    gl_str = "local"

    return gl_str

print(func2())

# 9.4
print("დავალება 9.4")

def calc_sum_of_digits(num):
    if num // 10 == 0:
        return num
    else:
        return num % 10 + calc_sum_of_digits((num - num % 10)//10)

print(calc_sum_of_digits(124))

# 9.5
print("დავალება 9.5")

def reverse_str(strval):
    if len(strval) == 1:
        return strval
    else:
        
        return strval[-1] + reverse_str(strval[0:-1])
        

strval = input("შეიყვანეთ ტექსტი: ")
print(reverse_str(strval))
