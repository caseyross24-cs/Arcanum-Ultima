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

        self.modifiers = []

    def add_modifier(self, modifier): #takes a modifier object and adds it to the character's list of modifiers
        self.modifiers.append(modifier)

    def get_modifiers(self, target_type, target):  #creates list of modifier objects that match the target type and target ("skill", "physicality")
        return [
            modifier for modifier in self.modifiers
            if modifier.target_type == target_type
            and modifier.target == target
        ]

    def get_attribute(self, attribute): #
        total = self.base_attributes[attribute]

        for modifier in self.get_modifiers("attribute", attribute):
            total += modifier.value

        print(f"Total {attribute} for {self.name}: {total}")

        return total

    def display_character_info(self):
        print(f"Character Name: {self.name}")
        print(f"Race: {self.race}")
        print(f"Background: {self.background}")
