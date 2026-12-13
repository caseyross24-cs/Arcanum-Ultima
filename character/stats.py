class Stats:
    def __init__(self, max_hp=0, ap=7, ac = 0, ward = 0, awareness=10, dodge=0, movement=15, initiative=0, mana=0):
        self.max_hp = max_hp
        self.current_hp = self.max_hp
        self.ap = ap
        self.ac = ac
        self.ward = ward
        self.awareness = awareness
        self.dodge = dodge
        self.movement = movement
        self.initiative = initiative
        self.mana = mana

    def calculate_max_hp(self, might, willpower, modifiers):
        self.max_hp = might + willpower

        for modifier in modifiers:
            if modifier.target_type == "stat":
                if modifier.target == "max_hp":
                    self.max_hp += modifier.value
        
        return self.max_hp

    def calculate_ap(self, dexterity, modifiers):
        if dexterity > 5:
            self.ap = 7 + (dexterity-4) // 2
        else:
            self.ap = 7

        for modifier in modifiers:
            if modifier.target_type == "stat":
                if modifier.target == "ap":
                    self.ap += modifier.value
            
        return self.ap

    def calculate_ac(self, modifiers):
        self.ac = 0

        for modifier in modifiers:
            if modifier.target_type == "stat":
                if modifier.target == "ac":
                    self.ac += modifier.value

        return self.ac

    def calculate_ward(self, modifiers):
        self.ward = 0

        for modifier in modifiers:
            if modifier.target_type == "stat":
                if modifier.target == "ward":
                    self.ward += modifier.value

        return self.ward

    def calculate_awareness(self, perception, modifiers):
        self.awareness = 10 + (perception - 5) * 3

        for modifier in modifiers:
            if modifier.target_type == "stat":
                if modifier.target == "awareness":
                    self.awareness += modifier.value
            
        return self.awareness

    def calculate_dodge(self, dexterity, modifiers):
        self.dodge = 10 + dexterity

        for modifier in modifiers:
            if modifier.target_type == "stat":
                if modifier.target == "dodge":
                    self.dodge += modifier.value

        return self.dodge

    def calculate_movement(self, modifiers):
        self.movement = 15

        for modifier in modifiers:
            if modifier.target_type == "condition":
                if modifier.target == "encumbered":
                    self.movement = 0

        return self.movement

    def calculate_initiative(self, perception, modifiers):
        self.initiative = perception - 5

        for modifier in modifiers:
            if modifier.target_type == "stat":
                if modifier.target == "initiative":
                    self.initiative += modifier.value

        return self.initiative

    def calculate_mana(self, willpower, modifiers):
        self.mana = willpower * 10

        for modifier in modifiers:
            if modifier.target_type == "stat":
                if modifier.target == "mana":
                    self.mana += modifier.value

        return self.mana