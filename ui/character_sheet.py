import tkinter as tk
from game_data.attributes import ATTRIBUTES
from game_data.skills import COMBAT_SKILLS
from game_data.skills import NON_COMBAT_SKILLS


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

        self.stats_frame = tk.Frame(parent)
        self.stats_frame.grid(row=3, column=0, pady=10, sticky="w")

        self.max_hp_label = tk.Label(self.stats_frame)
        self.max_hp_label.grid(row=0, column=0, sticky="w")

        self.ap_label = tk.Label(self.stats_frame)
        self.ap_label.grid(row=1, column=0, sticky="w")

        self.awareness_label = tk.Label(self.stats_frame)
        self.awareness_label.grid(row=2, column=0, sticky="w")

        self.dodge_label = tk.Label(self.stats_frame)
        self.dodge_label.grid(row=3, column=0, sticky="w")

        self.movement_label = tk.Label(self.stats_frame)
        self.movement_label.grid(row=4, column=0, sticky="w")

        self.initiative_label = tk.Label(self.stats_frame)
        self.initiative_label.grid(row=5, column=0, sticky="w")

        self.mana_label = tk.Label(self.stats_frame)
        self.mana_label.grid(row=6, column=0, sticky="w")

        self.attribute_frame = tk.Frame(parent)
        self.attribute_frame.grid(row=4, column=0, columnspan=2, pady=10)

        self.attribute_labels = {}
        self.create_attribute_labels()

        self.skills_frame = tk.Frame(parent)
        self.skills_frame.grid(row=5, column=0, columnspan=2, pady=10)

        self.combat_skills_frame = tk.Frame(self.skills_frame)
        self.combat_skills_frame.grid(row=0, column=0, sticky="nw", padx=10)

        self.combat_skill_labels = {}
        self.create_combat_skill_labels()

        self.non_combat_skills_frame = tk.Frame(self.skills_frame)
        self.non_combat_skills_frame.grid(row=0, column=1, sticky="nw", padx=10)

        self.non_combat_skill_labels = {}
        self.create_non_combat_skill_labels()
        
        self.refresh()


    #stats
    def refresh_stats(self):
        self.max_hp_label.config(text="Max HP: " + str(self.character.get_max_hp()))
        self.ap_label.config(text="AP : " + str(self.character.get_ap()))
        self.awareness_label.config(text="Awareness: " + str(self.character.get_awareness()))
        self.dodge_label.config(text="Dodge: " + str(self.character.get_dodge()))
        self.movement_label.config(text="Movement: " + str(self.character.get_movement()))
        self.initiative_label.config(text="Initiative: " + str(self.character.get_initiative()))
        self.mana_label.config(text="Mana: " + str(self.character.get_mana()))


    #attributes
    def create_attribute_labels(self):
        for i, attribute in enumerate(ATTRIBUTES):
            row = i // 4
            column = (i % 4) * 2

            tk.Label(
                self.attribute_frame,
                text=f"{attribute.capitalize()}:"
            ).grid(row=row, column=column, sticky="w", padx=(10, 2))

            value_label = tk.Label(self.attribute_frame)
            value_label.grid(row=row, column=column + 1, sticky="w")

            self.attribute_labels[attribute] = value_label

    def refresh_attributes(self):
        for attribute, label in self.attribute_labels.items():
            label.config(text=str(self.character.get_attribute_score(attribute)))


    #Skills
    def create_combat_skill_labels(self):
        for i, combat_skill in enumerate(COMBAT_SKILLS):
            tk.Label(
                self.combat_skills_frame,
                text=f"{combat_skill.capitalize()}"
            ).grid(row=i, column=0, sticky="w")

            value_label = tk.Label(self.combat_skills_frame)
            value_label.grid(row=i, column=1, sticky="w")

            self.combat_skill_labels[combat_skill] = value_label

    def refresh_combat_skills(self):
        for combat_skill, label in self.combat_skill_labels.items():
            label.config(text=str(self.character.get_skill_level(combat_skill)))

    def create_non_combat_skill_labels(self):
        for i, non_combat_skill in enumerate(NON_COMBAT_SKILLS):
            row = i % 11
            column = (i // 11) * 2

            tk.Label(
                self.non_combat_skills_frame,
                text=non_combat_skill.replace("_", " ").title()
            ).grid(row=row, column=column, sticky="w", padx=(10, 5))

            value_label = tk.Label(self.non_combat_skills_frame)
            value_label.grid(row=row, column=column + 1, sticky="w")

            self.non_combat_skill_labels[non_combat_skill] = value_label

    def refresh_non_combat_skills(self):
        for non_combat_skill, label in self.non_combat_skill_labels.items():
            label.config(text=str(self.character.get_skill_level(non_combat_skill)))

    #Refresh
    def refresh(self):
        self.name_label.config(text=f"Name: {self.character.name}")
        self.race_label.config(text=f"Race: {self.character.race_name}")
        self.background_label.config(text=f"Background: {self.character.background_name}")

        self.refresh_stats()
        self.refresh_attributes()
        self.refresh_combat_skills()
        self.refresh_non_combat_skills()
