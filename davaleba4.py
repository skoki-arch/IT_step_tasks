import base64
import re
# 4.1
print("დავალება 4.1")
str = input("შეიყვანეთ სტრიქონი: ")
bytes = str.encode("utf-8")
print(base64.encodebytes(bytes))

# 4.2
print("დავალება 4.2")
str = input("შეიყვანეთ სტრიქონი")

str = str.strip()
str = str.lower()
str = str.replace("funny", "python")
print(str)

# 4.3
print("დავალება 4.3")

str = input("შეიყვანეთ სტრიქონი: ")
print(str[:len(str)//2])

# 4.4
print("დავალება 4.4")
str = input("შეიყვანეთ სტრიქონი")
pattern = r"[A-Za-z0-9]+"
if re.search(pattern,str) :
    print("აკმაყოფილებს პირობებს")
else:
    print("არ აკმაყოფილებს პირობებს")

# 4.5
print("დავალება 4.5")
str = input("შეიყვანეთ სტრიქონი")
encodedstring = str.encode("utf-8")
print(encodedstring)
print(encodedstring.decode("utf-8"))