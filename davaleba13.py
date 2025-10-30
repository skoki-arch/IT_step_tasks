import os, csv
head = "id,name,age,grade,subject_name,mark"

def createcsvfile(adress, filename):

    os.makedirs(adress, exist_ok=True)
    fullname = os.path.join(adress, filename)

    with open(fullname, 'w', encoding='utf-8',newline='') as csvfile:
        wr = csv.writer(csvfile, delimiter=';')
        wr.writerow(head.split(","))
        wr.writerow([1,"shota",42,50,"math"])
        wr.writerow([2,"nino",30,20,"eng"])
        wr.writerow([3,"vano",42,10,"math"])
createcsvfile("D:\Python\IT_step\CSV", "test.csv")

# დავალება 13.1
def addline():
    inputedstr = input(f"შეიყვანეთ მონაცემები შემდეგი მიმდევრობით: {head} ")

    fullname = r"D:\Python\IT_step\CSV\test.csv"
    with open(fullname, 'a', encoding='utf-8') as csvfile:
        wr = csv.writer(csvfile, delimiter=';')
        wr.writerow(inputedstr.split(","))

addline()

# დავალება 13.2
def readstudent(name = ""):
     
    fullname = r"D:\Python\IT_step\CSV\test.csv"
    with open(fullname, 'r', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile, delimiter=';')
        
        if name == "":
            print(list(reader))
        else:
            isstudent = False
            for row in list(reader):

                if len(row) > 1 and row[1] == name:
                    print(*row)
                    isstudent = True
            if not isstudent:
                print("სტუდენტი არ მოიძებნა!")

readstudent("shota")             

# დავალება 13.3
def calcaverage():
    fullname = r"D:\Python\IT_step\CSV\test.csv"
    with open(fullname, 'r', encoding='utf-8',newline='') as csvfile:
        reader = csv.reader(csvfile, delimiter=';')
        head = next(reader)
       
        dict ={}
        counter = {}
        for row in reader:
            if dict.get(row[4]) is None:
                dict.update({row[4]: int(row[3])})
                counter.update({row[4]: 1})
            else:
                dict[row[4]] += int(row[3])
                counter[row[4]] += 1
            
        
        for key in dict:
            dict[key] = dict[key] / counter[key]

        print(dict)


calcaverage()

# დავალება 13.4
def updatestudent():
    inputedstring = input("შეიყვანეთ შემდეგი მონაცემები: id,subject_name,grade ")
    values = inputedstring.split(",")
    id = values[0]
    subject_name = values[1]
    grade = values[2]
    fullname = r"D:\Python\IT_step\CSV\test.csv"
    with open(fullname, 'r', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile, delimiter=';')
        studentlist = list(reader)

    for row in studentlist:
        if row[0] == id and row[4] == subject_name:
           row[3] = grade
       
    with open(fullname, 'w', encoding='utf-8') as csvfile:
        reader = csv.writer(csvfile, delimiter=';')
        reader.writerows(studentlist)   
    
updatestudent()