import tkinter as tk
from game_data.attributes import ATTRIBUTES
from game_data.backgrounds import BACKGROUNDS
from game_data.races import RACES

class CharacterEditor:
    def __init__(self, parent, character, refresh):
        self.parent = parent
        self.character = character
        self.refresh = refresh

        parent.grid_columnconfigure(0, weight=1)

        # Create UI elements for character name
        self.name_frame = tk.Frame(parent, highlightbackground="black", highlightthickness=2)
        self.name_frame.grid(row=0, column=0, sticky="n")
        self.character_name_label = tk.Label(self.name_frame, text="Character Name:")
        self.character_name_label.grid(row=0, column=0, sticky="n")

        self.character_name_entry = tk.Entry(self.name_frame)
        self.character_name_entry.grid(row=0, column=1, padx=5, pady=5)
        self.character_name_entry.bind("<Return>", self.set_name)

        #creat UI elements to edit attributes
        self.attribute_frame = tk.Frame(parent, highlightbackground="black", highlightthickness=2)
        self.attribute_frame.grid(row=1, column=0, sticky="n")
        self.attributes_label = tk.Label(self.attribute_frame, text="Attributes")
        self.attributes_label.grid(row=0,column=0, sticky="n")
        self.attribute_points_label = tk.Label(self.attribute_frame, text=f"Attribute Points: {self.character.attribute.get_attribute_points()}")
        self.attribute_points_label.grid(row=1, column=0, sticky="n")
        for i, attribute in enumerate(ATTRIBUTES):
            row = i // 4
            column = (i % 4) * 4
            tk.Label(
                self.attribute_frame,
                text=f"{attribute.capitalize()}:"
            ).grid(row=row+2, column=column, sticky="w", padx=(10, 2))
            tk.Button(
                self.attribute_frame,
                text="-",
                command=lambda n=attribute: self.modify_attribute(n, -1)
            ).grid(row=row+2, column=column+1, sticky="w", padx=(10, 2))
            tk.Button(
                self.attribute_frame,
                text="+",
                command=lambda n=attribute: self.modify_attribute(n, 1)
            ).grid(row=row+2, column=column+3, sticky="w", padx=(10, 2))


        # Create UI elements for race selection
        self.race_button = tk.Button(
            parent,
            text="Choose Race",
            command=self.toggle_races
        )
        self.race_button.grid(row=3, column=0, columnspan=2, pady=5)

        self.race_frame = tk.Frame(parent)
        self.race_frame.grid(row=4, column=0, columnspan=2, pady=5)

        for i, name in enumerate(RACES.keys()):
            button = tk.Button(
                self.race_frame,
                text=name,
                width=15,
                command=lambda n=name: self.change_race(n)
            )

            button.grid(
                row=i // 6,
                column=i % 6,
                padx=5,
                pady=5
            )
            self.race_frame.grid_remove()

        # Create UI elements for background selection
        self.background_button = tk.Button(
            parent,
            text="Choose Background",
            command=self.toggle_backgrounds
        )
        self.background_button.grid(row=5, column=0, columnspan=2, pady=5)

        self.background_frame = tk.Frame(parent)
        self.background_frame.grid(row=6, column=0, columnspan=2, pady=10)
    
        for i, name in enumerate(BACKGROUNDS.keys()):
            button = tk.Button(
                self.background_frame,
                text=name,
                width=15,
                command=lambda n=name: self.change_background(n)
            )
    
            button.grid(
                row=i // 6,
                column=i % 6,
                padx=5,
                pady=5
            )
        self.background_frame.grid_remove()
        
    # name stuff
    def set_name(self, event):
        name = self.character_name_entry.get()
        self.character.set_name(name)
        self.refresh()


    # attribute stuff
    def modify_attribute(self, attribute, amount):
        self.character.modify_attribute(attribute, amount)
        self.attribute_points_label.config(text=f"Attribute Points: {self.character.attribute.get_attribute_points()}")
        self.refresh()


    # race stuff
    def toggle_races(self):
        if self.race_frame.winfo_ismapped():
            self.race_frame.grid_remove()
        else:
            self.race_frame.grid(row=2, column=0, columnspan=2, pady=5)

    def change_race(self, race):
        self.character.set_race(race)
        self.refresh()



    # background stuff
    def toggle_backgrounds(self):
        if self.background_frame.winfo_ismapped():
            self.background_frame.grid_remove()
        else:
            self.background_frame.grid(row=4, column=0, columnspan=2, pady=10)

    def change_background(self, background_name):
        self.character.set_background(background_name)
        self.refresh()