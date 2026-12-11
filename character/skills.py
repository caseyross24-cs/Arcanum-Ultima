from .attribute import Attribute
from game_data.skills import COMBAT_SKILLS
from game_data.skills import NON_COMBAT_SKILLS

class Skills:

    def __init__(self):
        self.base_level = 0


    def calculate_skill_level(self, skill_name, modifiers, attribute_scores):
        level = self.base_level

        if skill_name in COMBAT_SKILLS:
            associated_attributes = COMBAT_SKILLS[skill_name]
        elif skill_name in NON_COMBAT_SKILLS:
            associated_attributes = NON_COMBAT_SKILLS[skill_name]
        else:
            raise ValueError(f"Invalid skill: {skill_name}")
        
        level = self.base_level

        level += max(attribute_scores[attribute_name] - 5 for attribute_name in associated_attributes) * 5

        for modifier in modifiers:
            if modifier.target_type == "skill":
                if modifier.target == skill_name:
                    level += modifier.value

        return level