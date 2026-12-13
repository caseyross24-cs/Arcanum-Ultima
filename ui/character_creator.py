import tkinter as tk
from tkinter import filedialog

from character.character import Character
from persistence.character_storage import (save_character,load_character)
from game_data.backgrounds import BACKGROUNDS
from ui.character_editor import CharacterEditor
from ui.character_sheet import CharacterSheet

class CharacterCreator:
    def __init__(self, parent):

        self.character = Character("Tic")

        # Create Toolbar
        self.toolbar_frame = tk.Frame(parent)
        self.toolbar_frame.pack(side="top", fill="x")

        self.save_button = tk.Button(self.toolbar_frame, text="Save", command=self.save)
        self.save_button.pack(side="left", padx=5)

        self.load_button = tk.Button(self.toolbar_frame, text="Load", command=self.load)
        self.load_button.pack(side="left", padx=5)

        self.new_character_button = tk.Button(self.toolbar_frame, text="New Character", command=self.new_character)
        self.new_character_button.pack(side="left", padx=5)

        # Configure main layout
        parent.grid_columnconfigure(0, weight=1, uniform="panel")
        parent.grid_columnconfigure(1, weight=1, uniform="panel")
        parent.grid_rowconfigure(0, weight=1)

        # Character editor
        self.left_frame = tk.Frame(parent, highlightbackground="black", highlightthickness=2)
        self.left_frame.pack(side="left", fill="both", expand=True)

        # Character sheet
        self.right_frame = tk.Frame(parent, highlightbackground="black", highlightthickness=2)
        self.right_frame.pack(side="right", fill="both", expand=True)

        self.character_sheet = CharacterSheet(
            self.right_frame,
            self.character
        )

        self.character_editor = CharacterEditor(
            self.left_frame,
            self.character,
            self.character_sheet.refresh
        )

    # replace current character with new blank character
    def new_character(self):
        self.set_character(Character("New Character"))


    # character saving and loading
    def save(self):
        filepath = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("Arcanum Character", "*.json")],
            initialfile=self.character.name
        )

        if filepath:
            save_character(self.character, filepath)

    def load(self):
        filepath = filedialog.askopenfilename(
            filetypes=[("Arcanum Character", "*.json")]
        )

        if filepath:
            character = load_character(filepath)
            self.set_character(character)

    def set_character(self, character):
        self.character = character
        self.character_editor.character = character
        self.character_sheet.character = character

        self.character_sheet.refresh()