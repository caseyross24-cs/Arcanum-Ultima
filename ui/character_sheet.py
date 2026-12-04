import tkinter as tk
from game_data.attributes import ATTRIBUTES


class CharacterSheet:
    def __init__(self, parent, character):
        self.parent = parent
        self.character = character

        self.name_label = tk.Label(parent)
        self.name_label.grid(row=0, column=0, sticky="w")

        self.race_label = tk.Label(parent)
        self.race_label.grid(row=1, column=0, sticky="w")

        self.background_label = tk.Label(parent)
        self.background_label.grid(row=2, column=0, sticky="w")

        self.attribute_frame = tk.Frame(parent)
        self.attribute_frame.grid(
            row=3, column=0, columnspan=2, pady=10
        )

        self.attribute_labels = {}

        self.create_attribute_labels()
        self.refresh()

    def create_attribute_labels(self):
        for i, attribute in enumerate(ATTRIBUTES):
            tk.Label(
                self.attribute_frame,
                text=f"{attribute.capitalize()}:"
            ).grid(row=i, column=0, sticky="w")

            value_label = tk.Label(self.attribute_frame)
            value_label.grid(row=i, column=1, sticky="w")

            self.attribute_labels[attribute] = value_label

    def refresh_attributes(self):
        for attribute, label in self.attribute_labels.items():
            label.config(
                text=str(self.character.get_attribute_total(attribute))
            )

    def refresh(self):
        self.name_label.config(text=f"Name: {self.character.name}")
        self.race_label.config(text=f"Race: {self.character.race}")
        self.background_label.config(
            text=f"Background: {self.character.background_name}"
        )

        self.refresh_attributes()