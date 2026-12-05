from .attribute import Attribute
from .skills import Skills
from .modifier import Modifier
from game_data.skills import COMBAT_SKILLS
from game_data.skills import NON_COMBAT_SKILLS
from game_data.backgrounds import BACKGROUNDS
from game_data.races import RACES

class Character:
    def __init__(self, name, race):
        self.name = name
        self.race = race
        self.race_name = None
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

    def set_race(self, race):
        for modifier in self.modifiers[:]:
            if modifier.source == "race":
                self.remove_modifier(modifier)
        
        self.race = RACES[race]
        self.race_name = race

        for target_type, targets in self.race.items():
            for target, value in targets.items():
                self.add_modifier(Modifier(race, "race", target_type, target, value))

    def get_attribute_total(self, attribute): #returns total value of the attribute, including any modifiers that apply to it
        total = self.attribute.get_attribute(attribute) 

        for modifier in self.get_modifiers("attribute", attribute):
            total += modifier.value

        print(f"Total {attribute} for {self.name}: {total}")

        return total

    def set_background(self, background_name):
        for modifier in self.modifiers[:]:
            if modifier.source == "background":
                self.remove_modifier(modifier)
        
        self.background_name = background_name
        self.background = BACKGROUNDS[background_name]

        for target_type, targets in self.background.items():
            for target, value in targets.items():
                self.add_modifier(Modifier(background_name, "background", target_type, target, value))
        
        print(f"{self.name} has chosen the background: {background_name}")

    def display_character_info(self):
        print(f"Character Name: {self.name}")
        print(f"Race: {self.race}")
        print(f"Background: {self.background_name}")
