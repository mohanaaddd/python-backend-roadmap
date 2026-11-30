# pip install pyfiglet
# pip install termcolor

# from pyfiglet import figlet_format
# import termcolor

# print(termcolor.colored(figlet_format("Mohanad"), color="red"))


# Virtual Environments

# mkdir envs && cd envs

# python -m venv ai

# python -m venv pen

# activating ai
# .\ai\Scripts\Activate.ps1

# removing an env
# Remove-Item -Recurse -Force AI

# where my python code runs from
# where.exe python


# import ascii_train

# print(ascii_train.train("Honda"))


## in ai env

# import requests

# JSON

# import json

# # dumping data into a file

# myDict = {"students": [{"name": "Mohanad", "age": 21}, {"name": "Ahmed", "age": 22}]}

# json_string = json.dumps(myDict, indent=2)

# with open("week2/json_data.json", "w") as f:
#     f.write(json_string)


# loading data from a file

# import json

# with open("week2/json_data.json", "r") as f:
#     first_student_name = json.loads(f.read())["students"][1]["age"]

# print(first_student_name)
# print(type(first_student_name))


# import json

# myDict = {
#     "students": [
#         {"name": "Mohanad", "age": 21, "major": "CS"},
#         {"name": "Ahmed", "age": 20, "major": "IS"},
#     ]
# }

# json_string = json.dumps(myDict, indent=2)

# with open("data_from_day_five.json", "w") as f:

#     f.write(json_string)

# import json

# with open("data_from_day_five.json", "r") as f:
#     print(json.loads(f.read())["students"])


# API TUT & JSON LOADS, DUMPS

# import requests
# import json

# base_url = "https://pokeapi.co/api/v2/pokemon/"


# def get_pokemon_data(name):
#     url = f"{base_url}{name}"
#     return requests.get(url).json()


# pokemon_name = "pikachu"
# pokemon_data = get_pokemon_data(pokemon_name)

# myList = ["name", "id", "weight", "height"]

# myDict = dict()

# for key in myList:
#     myDict[key] = pokemon_data[key]


# with open("pokemon_data.json", "w") as f:
#     f.write(json.dumps(myDict, indent=4))


# with open("pokemon_data.json", "r") as f:
#     loaded = json.load(f)
#     print(f"Name : {loaded['name']}")
#     print(f"Height : {loaded['height']}")
#     print(f"Weight : {loaded['weight']}")
#     print(f"Id : {loaded['id']}")


# DRILLS

# # 1 - dump a dict to a file
# import json

# myDict = {
#     "students": [
#         {"name": "Mohanad", "age": 21, "major": "CS"},
#         {"name": "Ahmed", "age": 20, "major": "IS"},
#     ]
# }


# with open("drill1.json", "w") as f:
#     f.write(json.dumps(myDict, indent=4))

# # 2 -  load it back

# # import json

# # with open("drill1.json", "r") as f:
# #     print(json.loads(f.read())["students"][0]["name"])

# # 3 -  update one field

# import json

# with open("drill1.json", "r") as f:
#     loaded = json.loads(f.read())
# loaded["students"][0]["name"] = "HABIB ALBY Y3MMM"

# with open("drill1.json", "w") as f:
#     f.write(json.dumps(loaded, indent=4))


# 4 -  handle a missing file
# import json

# try:
#     with open("nope.json", "r") as f:

#         loaded = json.loads(f.read())
# except FileNotFoundError:
#     print("File is Not Found")
# except:
#     print("Something Went Wrong")
# else:
#     print(loaded)


# 5 - pretty-print with indent

# import json

# with open("drill1.json", "r") as f:
#     loaded = json.loads(f.read())

# print(json.dumps(loaded, indent=2, sort_keys=True))


# 6 - merge two JSON files.
import json

with open("a.json", "r") as f:
    a_loaded = json.loads(f.read())

with open("b.json", "r") as f:
    b_loaded = json.loads(f.read())

merged = a_loaded.copy()
merged.update(b_loaded)
print(merged)

with open("merged.json", "w") as f:
    f.write(json.dumps(merged, indent=4))
