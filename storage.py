import json
import os

def save_data(students, gradebook):
    data = {"students": students, "gradebook": gradebook}
    with open("data.json", "w") as f:
        json.dump(data, f)

def load_data():
    if os.path.exists("data.json"):
        with open("data.json", "r") as f:
            data = json.load(f)
            return data["students"], data["gradebook"]
    return [], {}
