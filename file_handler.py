import json
import os

FILENAME="students.json"

def load_records():
    if not os.path.exists(FILENAME):
        return[]#must be lowercase
    try:
        with open(FILENAME,"r") as file:
            return json.load(file)
    except:
        return[] #must be lowercase

def save_records(students):
    with open(FILENAME,"w") as file:
        json.dump(students,file,indent=4)      