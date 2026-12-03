class Skills:

    def __init__(self, name, attributes):
        self.name = name
        self.attributes = attributes
        self.level = 0
        self.bonuses = {}

    def add_bonus(self, source, bonus):
        self.bonuses[source] = bonus

    def calculate_level(self, character_attributes):
        self.level = max(
            character_attributes.modifier(
                getattr(character_attributes, attribute)
            )
            for attribute in self.attributes
        ) * 5

        bonus_total = sum(self.bonuses.values())
        
        self.level += bonus_total

        return self.level