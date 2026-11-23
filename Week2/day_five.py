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

import json

with open("week2/json_data.json", "r") as f:
    first_student_name = json.loads(f.read())["students"][1]["age"]

print(first_student_name)
print(type(first_student_name))

