from game_data.attributes import ATTRIBUTES

class Attribute:

    def __init__(self, charisma = 5, constitution = 5, dexterity = 5, intelligence = 5, luck = 5, might = 5, perception = 5, willpower = 5, attribute_points = 2):
        self.charisma = charisma
        self.constitution = constitution
        self.dexterity = dexterity
        self.intelligence = intelligence
        self.luck = luck
        self.might = might
        self.perception = perception
        self.willpower = willpower
        self.attribute_points = attribute_points

    def calculate_score(self, attribute_name, modifiers):
        if attribute_name not in ATTRIBUTES:
            raise ValueError(f"Invalid attribute: {attribute_name}")
        
        score = getattr(self, attribute_name)

        for modifier in modifiers:
            if modifier.target_type == "attribute":
                if modifier.target == attribute_name:
                    score += modifier.value

        return score

    def modify_attribute(self, attribute_name, points, spend_points=True):
        if attribute_name not in ATTRIBUTES:
            raise ValueError(f"Invalid attribute: {attribute_name}")

        if spend_points and points > self.attribute_points:
            return False

        current_value = getattr(self, attribute_name)
        new_value = current_value + points

        if not 1 <= new_value <= 10:
            return False

        setattr(self, attribute_name, new_value)

        if spend_points:
            self.attribute_points -= points

        return True

    def get_attribute_points(self):
        return self.attribute_points
