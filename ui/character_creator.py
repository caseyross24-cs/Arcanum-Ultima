import tkinter as tk
from character.character import Character
from character.modifier import Modifier
from game_data.backgrounds import BACKGROUNDS
from ui.character_editor import CharacterEditor
from ui.character_sheet import CharacterSheet

class CharacterCreator:
    def __init__(self, parent):

        self.character = Character("Tic", "Goblin")

        # Configure main layout
        parent.grid_columnconfigure(0, weight=1, uniform="panel")
        parent.grid_columnconfigure(1, weight=1, uniform="panel")
        parent.grid_rowconfigure(0, weight=1)

        # Character editor
        self.left_frame = tk.Frame(parent, highlightbackground="black", highlightthickness=2)
        self.left_frame.grid(row=0, column=0, sticky="nsew")

        # Character sheet
        self.right_frame = tk.Frame(parent, highlightbackground="black", highlightthickness=2)
        self.right_frame.grid(row=0, column=1, sticky="nsew")

        self.character_sheet = CharacterSheet(
            self.right_frame,
            self.character
        )

        self.character_editor = CharacterEditor(
            self.left_frame,
            self.character,
            self.character_sheet.refresh
        )