from functools import reduce
#დავალება 10,1
print("დავალება 10,1")

def groupelements(param1: list, param2: list):

    return zip(param1, param2)

print(list(groupelements([1, 2, 3], ['a', 'b', 'c'])))

#დავალება 10,2
print("დავალება 10,2")

def multiplynumb(lst):
    s = 0
    try:
        s = reduce(lambda x,y: x*y, lst)
    except:
        print("type error")

    return s

print("ნამრავლია: ", multiplynumb([1,2,3,2]))

#დავალება 10,3
print("დავალება 10,3")

def oddelements(lst: list):
    res = []
    return list(map(lambda i: lst[i], filter(lambda i: i % 2 == 0, range(len(lst))) ))

print(*oddelements([1,2,3,4,5,6,7,8,9]))
    
    #დავალება 10,4
print("დავალება 10,4")

def func10_4(param1, param2):

    try:
        return list(filter(lambda st: st[-len(param2):] == param2, param1))
    except TypeError:
        print("type error")
    except:
        print("other error")

print(func10_4(['hello', 'world', 'coding', 'nod', "testing"], 'ing'))