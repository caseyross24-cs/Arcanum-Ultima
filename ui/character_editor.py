import tkinter as tk
from character import Character
from game_data.backgrounds import BACKGROUNDS

class CharacterEditor:
    def __init__(self, parent, character, refresh):
        self.parent = parent
        self.character = character
        self.refresh = refresh

        # Create UI elements for character name
        self.character_name_label = tk.Label(parent, text="Character Name:")
        self.character_name_label.grid(row=0, column=0, sticky="w")

        self.character_name_entry = tk.Entry(parent)
        self.character_name_entry.grid(row=0, column=1, padx=5, pady=5)
        self.character_name_entry.bind("<Return>", self.set_name)

        # Create UI elements for background selection
        self.background_button = tk.Button(
            parent,
            text="Choose Background",
            command=self.toggle_backgrounds
        )
        self.background_button.grid(row=1, column=0, columnspan=2, pady=5)

        self.background_frame = tk.Frame(parent)
        self.background_frame.grid(row=2, column=0, columnspan=2, pady=10)
    
        for i, name in enumerate(BACKGROUNDS.keys()):
            button = tk.Button(
                self.background_frame,
                text=name,
                width=15,
                command=lambda n=name: self.add_background(n)
            )
    
            button.grid(
                row=i // 6,
                column=i % 6,
                padx=5,
                pady=5
            )
        self.background_frame.grid_remove()
        

    def set_name(self, event):
        name = self.character_name_entry.get()
        self.character.set_name(name)
        self.refresh()

    def toggle_backgrounds(self):
        if self.background_frame.winfo_ismapped():
            self.background_frame.grid_remove()
        else:
            self.background_frame.grid(row=2, column=0, columnspan=2, pady=10)

    def add_background(self, background_name):
        self.character.set_background(background_name)
        self.refresh()