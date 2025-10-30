import os
import json

# დავალება 12.1
def createjsonfille(adress, filename):
    chess_players = [
        {'id': 19, 'name': 'Jobava', 'country': 'Georgia', 'rating': 2588, 'age': 41},
        {'id': 28, 'name': 'Caruana', 'country': 'USA', 'rating': 2781, 'age': 32},
        {'id': 35, 'name': 'Giri', 'country': 'Netherlands', 'rating': 2771, 'age': 30},
        {'id': 84, 'name': 'Carlsen', 'country': 'Norway', 'rating': 2864, 'age': 34},
        {'id': 118, 'name': 'Ding', 'country': 'China', 'rating': 2799, 'age': 32},
        {'id': 139, 'name': 'Karjakin', 'country': 'Russia', 'rating': 2747, 'age': 35},
        {'id': 258, 'name': 'Duda', 'country': 'Poland', 'rating': 2731, 'age': 31},
        {'id': 301, 'name': 'Vachier-Lagrave', 'country': 'France', 'rating': 2737, 'age': 34},
        {'id': 403, 'name': 'Nakamura', 'country': 'USA', 'rating': 2768, 'age': 36},
    ]
    # try:
    os.makedirs(adress, exist_ok=True)
    # except:
    #     print("ფოლდერი უკვე შექმნილია")

    fullname = os.path.join(adress, filename) #adress + "/" + filename + ".json"
    jsonf = json.dumps(chess_players, indent=2)

    with open(fullname, 'w') as f:
        f.write(jsonf)

createjsonfille("D:\Python\IT_step\JSON", "testj.json")

# დავალება 12.2
def readjsonfile(fullname):

    with open(fullname, 'r', encoding='utf-8') as f:
       jfile = json.load(f)
       print(jfile)

readjsonfile(r"D:\Python\IT_step\JSON\testj.json")

# დავალება 12.3 + 12.4
def addjson(chess_list):

    fullname = r"D:\Python\IT_step\JSON\testj.json"

    with open(fullname, 'r', encoding='utf-8') as f:
        jsonlst = json.load(f)
        # print(type(jfile))
    for dict in chess_list:
        jsonlst.append(dict)

    with open(fullname, 'w') as f:
        json.dump(jsonlst, f, indent=2)

new_list = [
  {'id': 568, 'name': 'Kasparov', 'country': 'Russia', 'rating': 2705, 'age': 56},
  {'id': 189, 'name': 'Karpov', 'country': 'Russia', 'rating': 2698, 'age': 59},
]
addjson(new_list)