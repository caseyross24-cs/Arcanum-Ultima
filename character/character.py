from .attribute import Attribute
from .skills import Skills
from .modifier import Modifier
from game_data.skills import COMBAT_SKILLS
from game_data.skills import NON_COMBAT_SKILLS
from game_data.backgrounds import BACKGROUNDS

class Character:
    def __init__(self, name, race):
        self.name = name
        self.race = race
        self.attribute = Attribute()
        self.background = None
        self.background_name = None

        self.modifiers = []

    def set_name(self, name):
        self.name = name
        print(f"Character name set to: {self.name}")

    def add_modifier(self, modifier): #takes a modifier object and adds it to the character's list of modifiers
        self.modifiers.append(modifier)

    def remove_modifier(self, modifier): #takes a modifier object and removes it from the character's list of modifiers
        if modifier in self.modifiers:
            self.modifiers.remove(modifier)

    def get_modifiers(self, target_type, target):  #returns list of modifier objects that match the target type and target ("skill", "physicality")
        return [
            modifier for modifier in self.modifiers
            if modifier.target_type == target_type
            and modifier.target == target
        ]


    def get_attribute_total(self, attribute): #returns total value of the attribute, including any modifiers that apply to it
        total = self.attribute.get_attribute(attribute) 

        for modifier in self.get_modifiers("attribute", attribute):
            total += modifier.value

        print(f"Total {attribute} for {self.name}: {total}")

        return total

    def set_background(self, background_name):
        for modifier in self.modifiers:
            if modifier.source == "background":
                self.remove_modifier(modifier)
        self.background_name = background_name
        self.background = BACKGROUNDS[background_name]
        if "attribute" in self.background:
            for attribute, value in self.background["attribute"].items():
                self.add_modifier(Modifier(background_name, "background", "attribute", attribute, value))
        print(f"{self.name} has chosen the background: {background_name}")

    def display_character_info(self):
        print(f"Character Name: {self.name}")
        print(f"Race: {self.race}")
        print(f"Background: {self.background_name}")
