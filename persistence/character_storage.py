import json
from character.character import Character

def save_character(character, filepath):
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(character.to_dict(), file, indent=4)

def load_character(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        data = json.load(file)

    return Character.from_dict(data)