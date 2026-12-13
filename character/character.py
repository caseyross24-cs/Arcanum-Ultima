from .attribute import Attribute
from .skills import Skills
from .modifier import Modifier
from .stats import Stats
from game_data.skills import COMBAT_SKILLS
from game_data.skills import NON_COMBAT_SKILLS
from game_data.backgrounds import BACKGROUNDS
from game_data.races import RACES
from game_data.attributes import ATTRIBUTES

class Character:
    def __init__(self, name, race = None, background = None, skill_tags = 3):
        self.name = name

        self.stats = Stats()

        self.race = race
        self.race_name = None

        self.attribute = Attribute()

        self.background = background
        self.background_name = None

        self.skills = Skills()
        self.skill_tags = skill_tags

        self.modifiers = []
        self.get_attribute_score


    #name
    def set_name(self, name):
        self.name = name
        print(f"Character name set to: {self.name}")
    

    #stats
    def get_max_hp(self):
        might = self.get_attribute_score("might")
        willpower = self.get_attribute_score("willpower")
        return self.stats.calculate_max_hp(might, willpower, self.modifiers)

    def get_ap(self):
        dexterity = self.get_attribute_score("dexterity")
        return self.stats.calculate_ap(dexterity, self.modifiers)

    def get_awareness(self):
        perception = self.get_attribute_score("perception")
        return self.stats.calculate_awareness(perception, self.modifiers)

    def get_dodge(self):
        dexterity = self.get_attribute_score("dexterity")
        return self.stats.calculate_dodge(dexterity, self.modifiers)

    def get_movement(self):
        return self.stats.calculate_movement(self.modifiers)

    def get_initiative(self):
        perception = self.get_attribute_score("perception")
        return self.stats.calculate_initiative(perception, self.modifiers)

    def get_mana(self):
        willpower = self.get_attribute_score("willpower")
        return self.stats.calculate_mana(willpower, self.modifiers)



    #modifiers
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



    #race
    def set_race(self, race):
        for modifier in self.modifiers[:]:
            if modifier.source == "race":
                self.remove_modifier(modifier)
        
        self.race = RACES[race]
        self.race_name = race

        for target_type, targets in self.race.items():
            for target, value in targets.items():
                self.add_modifier(Modifier(race, "race", target_type, target, value))



    #attributes
    def get_attribute_score(self, attribute_name): #returns total value of the attribute, including any modifiers that apply to it
        return self.attribute.calculate_score(attribute_name, self.modifiers)

    def get_all_attribute_scores(self):
        return {
            name: self.get_attribute_score(name)
            for name in ATTRIBUTES
        }

    def modify_attribute(self, attribute_name, points):
        self.attribute.modify_attribute(attribute_name, points)



    #skills
    def get_skill_level(self, skill_name):
        return self.skills.calculate_skill_level(skill_name, self.modifiers, self.get_all_attribute_scores())

    def toggle_tag_skill(self, skill_name):
        if self.is_skill_tagged(skill_name):
            self.modifiers = [
                modifier for modifier in self.modifiers
                if not (
                    modifier.source == "tag"
                    and modifier.target_type == "skill"
                    and modifier.target == skill_name
                )
            ]
            self.skill_tags += 1
        else:
            if self.skill_tags > 0:
                self.add_modifier(Modifier(skill_name+" Tag", "tag", "skill", skill_name, 10))
                self.skill_tags -= 1

    def is_skill_tagged(self, skill_name):
        return any(
            modifier.source == "tag"
            and modifier.target_type == "skill"
            and modifier.target == skill_name
            for modifier in self.modifiers
        )



    #background
    def set_background(self, background_name):
        if background_name not in BACKGROUNDS:
            return
        for modifier in self.modifiers[:]:
            if modifier.source == "background":
                self.remove_modifier(modifier)

        self.background_name = background_name
        self.background = BACKGROUNDS[background_name]

        for target_type, targets in self.background.items():
            if target_type not in ("feature", "description"):
                for target, value in targets.items():
                    self.add_modifier(Modifier(background_name, "background", target_type, target, value))
        
        print(f"{self.name} has chosen the background: {background_name}")



    #saving character
    def to_dict(self):
        return {
            "name": self.name,
            "race": self.race_name,
            "background": self.background_name,
            "attributes": self.get_all_attribute_scores(),
            "attribute_points": getattr(self.attribute, "attribute_points"),
            "modifiers": [
                modifier.to_dict()
                for modifier in self.modifiers
                if modifier.source not in ("race", "background")
            ]
        }

    @classmethod
    def from_dict(cls, data):
        character = cls(data["name"])

        if data.get("background") is not None:
            character.set_background(data["background"])
        if data.get("race") is not None:
            character.set_race(data["race"])

        for name, value in data["attributes"].items():
            if name in ATTRIBUTES:
                setattr(character.attribute, name, value)
        character.attribute.attribute_points = data["attribute_points"]

        for modifier_data in data["modifiers"]:
            character.add_modifier(
                Modifier(**modifier_data)
            )

        return character
