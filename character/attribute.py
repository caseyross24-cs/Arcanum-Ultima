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

    def get_attribute(self, attribute_name):
        if hasattr(self, attribute_name):
            return getattr(self, attribute_name)
        else:
            raise ValueError(f"Attribute '{attribute_name}' does not exist.")

    def modifier(self, attribute):
        return attribute - 5

    def modify_attribute_manual(self, attribute_name, points):
        if points > 0 and points > self.attribute_points:
            print(f"Not enough attribute points. You have {self.attribute_points} points remaining.")
            return

        if hasattr(self, attribute_name):
            current_value = getattr(self, attribute_name)
            new_value = current_value + points

            if new_value < 1 or new_value > 10:
                print(f"{attribute_name.capitalize()} must be between 1 and 10.")
                return

            setattr(self, attribute_name, new_value)
            self.attribute_points -= points
            print(f"{attribute_name.capitalize()} has been modified to {new_value}. Remaining attribute points: {self.attribute_points}")

    def modify_attribute(self, attribute_name, points):  
            if hasattr(self, attribute_name):
                current_value = getattr(self, attribute_name)
                new_value = current_value + points
    
                if new_value < 1 or new_value > 10:
                    print(f"{attribute_name.capitalize()} must be between 1 and 10.")
                    return
    
                setattr(self, attribute_name, new_value)
                print(f"{attribute_name.capitalize()} has been modified to {new_value}. Remaining attribute points: {self.attribute_points}")
