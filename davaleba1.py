#1.1
print("დავალება 1.1")
numb1 = int(input("input numb1:"))
numb2 = int(input("input numb2:"))

print("numb1 + numb1 = ", numb1 + numb2)
print("numb1 - numb1 = ", numb1 - numb2)
print("numb1 * numb1 = ", numb1 * numb2)
print("numb1 / numb1 = ", numb1 / numb2)
print("numb1 // numb1 = ", numb1 // numb2)

#1.2
print("დავალება 1.2")
diag1 = float(input("input diag1:"))
diag2 = float(input("input diag2:"))

print("რომბის ფართობია: ", diag1 * diag2 / 2)

#1.3
print("დავალება 1.3")
meter = float(input("შეიყვანეთ მეტრი:"))

print(meter * 100,"სანტიმეტრი")
print(meter * 10,"დეციმეტრი")
print(meter * 1000,"მილიმეტრი")
print(meter * 0.0006213711,"მილი")

#1.4
print("დავალება 1.4")
h = float(input("შეიყვანეთ სიმაღლე:"))
f = float(input("შეიყვანეთ ფუძე:"))

s = h * f / 2

print("სამკუთხედის ფართობია: ", s)

#1.5
print("დავალება 1.5")
Numb = int(input("შეიყვანეთ ორნიშნა რიცხვი:"))

print("ციფრთა ჯამია:", Numb // 10 + Numb %10)