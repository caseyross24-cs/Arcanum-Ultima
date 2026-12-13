#git add .
#git commit -m "Add character backgrounds"
#git push
#python -m PyInstaller --onefile --windowed --name "Arcanum Ultima" --noconfirm main.py

from ui.main_window import start_window
from character.character import Character
from persistence.character_storage import (
    save_character,
    load_character
)

character = Character("Tic")
#character.set_race("goblin")

save_character(character, "tic.json")

loaded_character = load_character("tic.json")

print(loaded_character.name)
print(loaded_character.race_name)
print(loaded_character.attribute.attribute_points)
start_window()