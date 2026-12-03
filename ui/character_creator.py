import tkinter as tk
from character.character import Character
from character.modifier import Modifier
from game_data.backgrounds import BACKGROUNDS

class CharacterCreator:
    def __init__(self, parent):

        self.character = Character("Tic", "Goblin")

        self.left_frame = tk.Frame(parent) #left frame for character creation inputs
        self.left_frame.pack(side="left", fill="both", expand=True)

        self.right_frame = tk.Frame(parent) #right frame for character sheet display
        self.right_frame.pack(side="right", fill="both", expand=True)
        
        self.background_button = tk.Button(
            parent,
            text="Backgrounds",
            command=self.toggle_backgrounds
        )
        self.background_button.pack()

        self.background_frame = tk.Frame(parent)
        self.background_frame.pack(pady=10)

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
        self.background_frame.pack_forget()

    def add_background(self, name):
        if self.character:
            self.character.background = BACKGROUNDS[name]
            print(self.character.background)

    def toggle_backgrounds(self):
        if self.background_frame.winfo_ismapped():
            self.background_frame.pack_forget()
        else:
            self.background_frame.pack(pady=10)

    def display_character(self):
        print(self.character.name)