import tkinter as tk
from character.character import Character
from character.modifier import Modifier
from game_data.backgrounds import BACKGROUNDS
from ui.character_editor import CharacterEditor
from ui.character_sheet import CharacterSheet

class CharacterCreator:
    def __init__(self, parent):

        self.character = Character("Tic", "Goblin")

        self.left_frame = tk.Frame(parent) #left frame for character creation inputs
        self.left_frame.pack(side="left", fill="both", expand=True)

        self.right_frame = tk.Frame(parent) #right frame for character sheet display
        self.right_frame.pack(side="right", fill="both", expand=True)

        self.character_sheet = CharacterSheet(self.right_frame, self.character)
        self.character_editor = CharacterEditor(self.left_frame, self.character, self.character_sheet.refresh)